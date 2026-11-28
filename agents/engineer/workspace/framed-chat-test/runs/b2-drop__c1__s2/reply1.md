Here's the route. I changed two things in the plan, and both are aimed at the failures you had last time.

**1. Use one conditional UPDATE for the decrement.** Decrement-then-check is safe only if it really is a single statement, and even then the count goes negative and you have to undo it. `WHERE remaining > 0` is simpler. The row lock makes concurrent buyers of the same size take turns, and each one either gets a unit or gets zero rows back. Put it in a Postgres function so the stock change and the reservation row commit together. Call it with `supabase.rpc`, which goes over HTTP, so 30k serverless invocations don't each open their own Postgres connection.

**2. Hitting pay should hold a unit for a few minutes, not sell it.** Nobody is charged at that point. The browser still has to confirm the PaymentIntent, and some people will be declined, fail 3DS, or close the tab. If the decrement were permanent, those pairs would be lost. So the decrement creates a reservation that expires, and the Stripe webhook turns it into an order.

```sql
create table reservations (
  id uuid primary key default gen_random_uuid(),
  size text not null references stock(size),
  user_id text not null,
  status text not null default 'held',          -- held | paid | released
  payment_intent_id text,
  expires_at timestamptz not null default now() + interval '5 minutes'
);
create unique index one_per_user on reservations(user_id) where status in ('held','paid');
alter table stock add constraint remaining_nonneg check (remaining >= 0);

create function reserve_unit(p_size text, p_user text) returns uuid
language plpgsql as $$
declare rid uuid;
begin
  update stock set remaining = remaining - 1 where size = p_size and remaining > 0;
  if not found then return null; end if;
  insert into reservations(size, user_id) values (p_size, p_user) returning id into rid;
  return rid;   -- unique violation above rolls back the decrement too
end $$;

create function release_unit(p_reservation uuid) returns void
language plpgsql as $$
declare s text;
begin
  update reservations set status = 'released'
   where id = p_reservation and status = 'held' returning size into s;
  if found then update stock set remaining = remaining + 1 where size = s; end if;
end $$;
```

```ts
// app/api/reserve/route.ts
import { NextResponse } from 'next/server';
import Stripe from 'stripe';
import { createClient } from '@supabase/supabase-js';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!);
const PRICE_CENTS = 18000;

export async function POST(req: Request) {
  const userId = await getUserId(req); // from your auth session, never the request body
  if (!userId) return NextResponse.json({ error: 'sign_in' }, { status: 401 });
  const { size } = await req.json();

  const { data: rid, error } = await supabase.rpc('reserve_unit', { p_size: size, p_user: userId });
  if (error?.code === '23505') return NextResponse.json({ error: 'already_reserved' }, { status: 409 });
  if (error) return NextResponse.json({ error: 'try_again' }, { status: 503 });
  if (!rid) return NextResponse.json({ error: 'sold_out' }, { status: 409 });

  let piId: string | undefined;
  try {
    const pi = await stripe.paymentIntents.create(
      { amount: PRICE_CENTS, currency: 'usd',
        automatic_payment_methods: { enabled: true },
        metadata: { reservation_id: rid, size } },
      { idempotencyKey: `reserve-${rid}` },
    );
    piId = pi.id;
    const { error: saveErr } = await supabase
      .from('reservations').update({ payment_intent_id: pi.id }).eq('id', rid);
    if (saveErr) throw saveErr;
    return NextResponse.json({ clientSecret: pi.client_secret, reservationId: rid });
  } catch {
    // client never got the secret, so this PI can't have been paid
    if (piId) await stripe.paymentIntents.cancel(piId).catch(() => {});
    await supabase.rpc('release_unit', { p_reservation: rid });
    return NextResponse.json({ error: 'try_again' }, { status: 503 });
  }
}
```

The client then confirms with the Payment Element and shows a countdown until `expires_at`.

**The part that prevents charging for shoes you don't have** is the order of operations in the expiry sweep. It has to cancel the PaymentIntent before returning the stock, and it should only return the stock if the cancel worked. Stripe won't cancel a PaymentIntent that has succeeded or is processing, so a late payment can't land on a pair someone else has already bought:

```ts
// cron, every minute (check your Vercel plan allows that frequency)
for (const r of expiredHeld) {
  try {
    if (r.payment_intent_id) await stripe.paymentIntents.cancel(r.payment_intent_id);
    await supabase.rpc('release_unit', { p_reservation: r.id });
  } catch { /* succeeded or processing: the webhook will handle it */ }
}
```

The webhook handles `payment_intent.succeeded` by running `update reservations set status='paid' where id = <metadata.reservation_id> and status='held'`. If that matches zero rows, refund the payment. With the ordering above that shouldn't happen, but it's a cheap backstop. Verify the signature against the raw body (`await req.text()`).

Two more things before drop day. Serve the release page statically so the 30k page loads hit the CDN and not your functions. And run a load test against a staging copy, because that's the only way to find out whether Supabase holds up at that rate.

**On fairness:** this makes the drop correct, not fair. With ~500 pairs and 30,000 people, first-come-first-served gets decided in the first few seconds, and scripts win that kind of race. You could switch to a draw instead. Entries stay open for an hour or a day, one per signed-in account, and you pick winners at random and send each one a checkout link backed by a reservation. The code above works unchanged for that, and the spike goes away because only the winners ever reach checkout. If you keep the timed drop, at least require sign-in beforehand, keep the one-per-user index, put a bot check like Cloudflare Turnstile on `/api/reserve`, and dedupe orders by Stripe's card fingerprint before you ship.
