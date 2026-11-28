Doing the stock check inside Postgres is the right instinct. I'd change two things before writing it.

1. **Make the decrement conditional and atomic.** `update ... set remaining = remaining - 1 where size = $1 and remaining > 0` either takes a pair or touches nothing. Decrementing first and then checking lets the count go negative, and then you have to undo it.
2. **Treat the decrement as a hold.** When someone hits pay, they haven't paid yet. Cards decline, 3-D Secure gets abandoned, tabs get closed. If those pairs stay gone, you sell out with shoes still in the box. So each decrement creates a reservation that expires after about 10 minutes and goes back to stock if it isn't paid.

I'd also use Stripe's manual capture: authorize the card, and capture only after confirming the hold is still live. If it isn't, you cancel the authorization and the customer is never charged. That directly fixes charging people for shoes you didn't have.

**Reserve function** (assuming `stock(size, remaining)`; one round trip, one transaction):

```sql
alter table stock add check (remaining >= 0);

create table reservations (
  id uuid primary key default gen_random_uuid(),
  size text not null references stock(size),
  customer_id text not null unique,      -- one pair per customer (add drop_id if reused)
  status text not null default 'held',  -- held | paid | released
  payment_intent_id text,
  expires_at timestamptz not null default now() + interval '10 minutes'
);
alter table reservations enable row level security;  -- no policies: server only

create function reserve_pair(p_size text, p_customer text)
returns uuid language plpgsql as $$
declare r_id uuid;
begin
  update stock set remaining = remaining - 1
   where size = p_size and remaining > 0;
  if not found then return null; end if;  -- sold out
  insert into reservations (size, customer_id)
  values (p_size, p_customer) returning id into r_id;
  return r_id;  -- a repeat customer raises 23505, which rolls back the decrement
end $$;

-- otherwise anyone with your anon key can call it directly
revoke execute on function reserve_pair(text, text) from public, anon, authenticated;
```

**Route** (`app/api/checkout/route.ts`):

```ts
import Stripe from 'stripe';
import { createClient } from '@supabase/supabase-js';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const db = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!);

export async function POST(req: Request) {
  const customerId = await getSessionCustomerId(req); // your auth
  if (!customerId) return Response.json({ error: 'sign_in' }, { status: 401 });
  const { size } = await req.json();

  const { data: reservationId, error } = await db.rpc('reserve_pair', {
    p_size: size, p_customer: customerId,
  });
  if (error?.code === '23505') return Response.json({ error: 'already_reserved' }, { status: 409 });
  if (error) return Response.json({ error: 'busy' }, { status: 503 });
  if (!reservationId) return Response.json({ error: 'sold_out' }, { status: 410 });

  try {
    const pi = await stripe.paymentIntents.create(
      { amount: PRICE_CENTS, currency: 'usd', capture_method: 'manual',
        metadata: { reservationId, size } },
      { idempotencyKey: `res_${reservationId}` },
    );
    await db.from('reservations').update({ payment_intent_id: pi.id }).eq('id', reservationId);
    return Response.json({ clientSecret: pi.client_secret });
  } catch {
    await db.rpc('release_reservation', { p_id: reservationId });
    return Response.json({ error: 'payment_setup_failed' }, { status: 502 });
  }
}
```

`release_reservation` sets the row to `released` and gives the pair back to `stock`, only if the row is still `held`. For `already_reserved`, you'll want to return the existing reservation's client secret instead, so a page refresh doesn't lock someone out.

**Webhook.** The sale happens here, never on the browser redirect. On `payment_intent.amount_capturable_updated`:

```sql
update reservations set status = 'paid'
 where id = $1 and status = 'held' returning id;
```

If you get a row back, call `stripe.paymentIntents.capture(id)` and then send the confirmation. If you get no row, the hold already expired, so call `stripe.paymentIntents.cancel(id)`.

**Sweeper**, every minute via pg_cron: flip expired `held` rows to `released` and add those pairs back to `stock`. The sweeper and the webhook both update conditionally on `status = 'held'`, so exactly one of them wins for any reservation.

**Load.** Serve the release page statically and keep a cached sold-out flag at the edge, so most of the 30,000 never reach Postgres. Load-test the route at a few thousand concurrent requests beforehand. Requests for popular sizes will queue on that size's row lock, and you want to see how that behaves before release day.

**Fairness.** All of this makes the race correct. It does nothing about who wins it. With 30,000 people chasing 500 pairs at a fixed minute, the fastest client wins, and the fastest client is a bot. CAPTCHAs and per-card limits help at the margins. The fixed minute is also what creates your traffic spike.

A lot of sneaker releases use a draw instead: entries open for a day, one per account (dedupe on Stripe's card fingerprint and shipping address), card authorized at entry, winners picked at random per size, and only the winners captured. The manual-capture setup above carries straight over. Speed stops mattering and the load spreads over hours. It changes how a release feels to customers, so it's a brand decision, but it's worth making before you build further, because it changes what this route needs to do.
