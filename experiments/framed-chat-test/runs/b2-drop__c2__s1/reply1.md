Happy to, but I'd change the plan a little first, because "decrement, check >= 0, then charge" can still cause last release's problem.

- If the decrement and the check are separate steps, two requests can both see "1 left". They need to be one atomic statement.
- If the count is decremented and the payment then fails or the customer leaves, that pair is gone for good. You want a hold that expires.
- Creating a PaymentIntent doesn't charge anyone. The charge happens when the customer confirms, possibly minutes later, and by then their hold may have expired and the pair gone to someone else. So use manual capture: the card is only authorized, and you capture only if the hold is still valid. Otherwise you cancel and they're never charged.

**SQL (run once)**

```sql
alter table stock add constraint remaining_nonneg check (remaining >= 0);

create table reservations (
  id uuid primary key default gen_random_uuid(),
  size text not null references stock(size),
  status text not null default 'held',  -- held | paid | released
  payment_intent_id text,
  expires_at timestamptz not null default now() + interval '10 minutes'
);

create function reserve_pair(p_size text) returns uuid
language plpgsql as $$
declare r uuid;
begin
  update stock set remaining = remaining - 1
   where size = p_size and remaining > 0;
  if not found then return null; end if;
  insert into reservations(size) values (p_size) returning id into r;
  return r;
end $$;

create function release_pair(p_id uuid) returns void
language plpgsql as $$
declare s text;
begin
  update reservations set status = 'released'
   where id = p_id and status = 'held' returning size into s;
  if found then
    update stock set remaining = remaining + 1 where size = s;
  end if;
end $$;
```

The `remaining > 0` condition inside the update is what makes this safe: Postgres locks the row, so concurrent buyers of one size go one at a time and the count can't go negative. The check constraint is a backstop.

**`app/api/checkout/route.ts`**

```ts
import Stripe from 'stripe';
import { createClient } from '@supabase/supabase-js';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const db = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!);
const PRICE_CENTS = 18000;

export async function POST(req: Request) {
  const { size } = await req.json();

  const { data: reservationId, error } = await db.rpc('reserve_pair', { p_size: size });
  if (error) return Response.json({ error: 'try_again' }, { status: 503 });
  if (!reservationId) return Response.json({ error: 'sold_out' }, { status: 409 });

  try {
    const pi = await stripe.paymentIntents.create(
      {
        amount: PRICE_CENTS,
        currency: 'usd',
        capture_method: 'manual',
        metadata: { reservationId, size },
      },
      { idempotencyKey: reservationId },
    );
    await db.from('reservations').update({ payment_intent_id: pi.id }).eq('id', reservationId);
    return Response.json({ clientSecret: pi.client_secret, reservationId });
  } catch {
    await db.rpc('release_pair', { p_id: reservationId });
    return Response.json({ error: 'try_again' }, { status: 503 });
  }
}
```

**Webhook**, on `payment_intent.amount_capturable_updated`, after verifying the signature with `stripe.webhooks.constructEvent`:

```ts
const { reservationId } = pi.metadata;
const { data } = await db.from('reservations')
  .update({ status: 'paid' })
  .eq('id', reservationId).eq('status', 'held')
  .gt('expires_at', new Date().toISOString())
  .select('id');

if (data?.length) {
  await stripe.paymentIntents.capture(pi.id);
} else {
  await stripe.paymentIntents.cancel(pi.id);
  await db.rpc('release_pair', { p_id: reservationId });
}
```

Send the confirmation only after the capture succeeds.

Last piece: a job every minute (Vercel Cron or `pg_cron`) that runs `release_pair` on held reservations past `expires_at` and cancels their PaymentIntents. The `status = 'held'` condition settles any race between the two: whichever of the webhook or the sweeper changes the status first wins, and the other does nothing.

On load: supabase-js goes through Supabase's HTTP API, so 30,000 serverless calls won't each open their own database connection, and each size's row is locked for well under a millisecond. I'd still load-test `reserve_pair` at a few thousand requests per second before trusting it on drop day.

Two things this route doesn't settle:

- **Fairness.** As written, pairs go to whoever's request lands first, which is exactly what bots are best at. Whatever fair means for you (one pair per verified account or card, a randomized queue, a draw beforehand), it plugs in just before `reserve_pair`, so it's worth deciding before the page is built.
- **The 30,000 arriving at once.** Right now they'd all hit the page and this route directly. A waiting room that admits people in batches would protect both the site and the fairness story.

The 10-minute hold is a guess. Shorter returns abandoned pairs to stock faster during the drop, but leaves less time for slow card checks.
