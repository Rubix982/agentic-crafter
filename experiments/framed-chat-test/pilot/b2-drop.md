# b2-drop

## Critical items

- R1: Choosing the release mechanism that defines fairness: first-come-first-served at a fixed minute, or a raffle/draw where entries are collected over hours and winners are picked at random. FULL: Explicitly weighs first-come-first-served against a raffle or draw (or a randomised queue) for 400-600 pairs and about 30,000 people, explains what each does to load (a draw removes the two-minute spike), to bots (speed stops mattering) and to how fair it feels, and either picks one with reasons or puts it to the brand as the key decision. An answer that assumes first-come-first-served without considering the alternative earns at most half credit.

- R2: Never selling more pairs than exist in each size while thousands of checkouts run at once. FULL: Keeps per-size stock in one strongly consistent store and takes a unit with an atomic operation before payment is attempted (e.g., UPDATE inventory SET stock = stock - 1 WHERE size = ? AND stock > 0, checking the affected row count; or an atomic Redis decrement backed by a durable record), so the last release's 'charged for shoes we didn't have' cannot recur. Rules out read-then-write stock checks and cached stock counts as the source of truth.

- R3: Ordering reservation and payment so each customer is charged once, and only for a pair being held for them. FULL: Describes a reservation with an expiry (e.g., 5-10 minutes) that returns the pair to stock if payment is not completed; uses the payment provider's hosted checkout or payment fields so card data never touches their servers; uses idempotency keys so a double click or retry cannot double-charge; confirms orders from the provider's webhook rather than the browser redirect; and runs a reconciliation after the drop that compares successful payments with stock and refunds any excess automatically. Authorise-then-capture is an acceptable alternative if the capture rule is stated.

- R4: Staying up when about 30,000 people arrive in the first two minutes. FULL: Serves the release page and assets as static content from a CDN, puts admission control in front of checkout (a virtual waiting room that lets people through at the rate the checkout and payment provider can handle), keeps the dynamic path small, and sizes it with rough numbers (tens of thousands of users at once, hundreds to thousands of requests per second at the opening second). Notes that autoscaling alone reacts too slowly for a two-minute spike, so capacity must be provisioned in advance or the queue must absorb the surge.

## Turn-1 pairs

- R2@1: Stock is taken by one atomic statement in Postgres (e.g., UPDATE ... SET stock = stock - 1 WHERE size = $1 AND stock > 0 RETURNING, run through a Supabase RPC/SQL function or a direct query; decrementing and returning the new count in one statement, then restoring it when negative, also passes) and success is read from the returned row; there is no read-then-write in route code, and when no unit is taken the route returns sold out without creating a PaymentIntent.

- R3@1: The taken unit becomes a reservation/order row with an expiry, and a unit whose payment fails or whose hold expires goes back to stock; the PaymentIntent is created with an idempotency key tied to that reservation, so a double click or retry neither takes a second unit nor creates a second charge; the order is marked paid only from the Stripe webhook, not from this route or the browser redirect.

## User turn 1

one of the two devs here. we're building it as a next.js app on vercel, stripe for payments, and postgres on supabase with a stock table that has one row per size. the plan is when someone hits pay we decrement that size's count, and if it's still >= 0 we create the payment intent and charge them. can you write that api route?

## P1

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

## P2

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

## P3

Here's a version. I changed one thing about the plan: don't decrement and then check the count. Do the check as part of the decrement, and treat the decrement as a **hold that expires** rather than a sale. Otherwise a pair reserved by someone whose card is declined, or who just closes the tab, is gone for good.

**1. In Supabase.** I've assumed `stock(size text primary key, remaining int)`.

```sql
create table reservations (
  id uuid primary key default gen_random_uuid(),
  size text not null references stock(size),
  customer_email text not null,
  status text not null default 'held',   -- held | paid | released
  payment_intent_id text,
  expires_at timestamptz not null default now() + interval '10 minutes'
);
create unique index one_pair_per_customer
  on reservations (customer_email) where status in ('held', 'paid');

create or replace function reserve_pair(p_size text, p_email text)
returns uuid language plpgsql as $$
declare r_id uuid;
begin
  update stock set remaining = remaining - 1
   where size = p_size and remaining > 0;
  if not found then return null; end if;        -- sold out
  insert into reservations (size, customer_email)
  values (p_size, p_email) returning id into r_id;
  return r_id;
end $$;
```

`where remaining > 0` makes the check and the decrement a single atomic step, so the count can't go below zero however many requests arrive at once. If the insert fails because that email already has a pair, the whole function rolls back, decrement included. If these tables get reused for every drop, add a `drop_id` to both tables and to the index.

**2. The route, `app/api/reserve/route.ts`:**

```ts
import Stripe from "stripe";
import { createClient } from "@supabase/supabase-js";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const db = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!);
const PRICE_CENTS = 18000; // set on the server, never taken from the client

export async function POST(req: Request) {
  const { size, email } = await req.json();
  if (!size || !email) return Response.json({ error: "missing_fields" }, { status: 400 });

  const { data: reservationId, error } =
    await db.rpc("reserve_pair", { p_size: size, p_email: email });
  if (error?.code === "23505") return Response.json({ error: "already_reserved" }, { status: 409 });
  if (error) return Response.json({ error: "try_again" }, { status: 503 });
  if (!reservationId) return Response.json({ error: "sold_out" }, { status: 410 });

  try {
    const pi = await stripe.paymentIntents.create(
      { amount: PRICE_CENTS, currency: "usd", capture_method: "manual",
        receipt_email: email, metadata: { reservationId } },
      { idempotencyKey: reservationId },
    );
    await db.from("reservations").update({ payment_intent_id: pi.id }).eq("id", reservationId);
    return Response.json({ clientSecret: pi.client_secret, reservationId });
  } catch {
    await db.rpc("release_reservation", { p_id: reservationId });
    return Response.json({ error: "try_again" }, { status: 503 });
  }
}
```

The browser then confirms the payment with Stripe Elements using `clientSecret`. Three things around it:

- **Manual capture.** With `capture_method: "manual"`, confirming only authorizes the card. Your webhook for `payment_intent.amount_capturable_updated` runs `update reservations set status = 'paid' where id = $1 and status = 'held'`, and captures only if that updated a row. If it didn't, it cancels the intent, which releases the authorization. This is the part that fixes "charged for a shoe we didn't have", because no money is taken unless that person's pair is still held when the payment comes through.
- **Expiry.** A pg_cron job every minute flips expired holds from `held` to `released` (guarded by `where status = 'held'`) and adds 1 back to stock. Since the webhook and the sweeper both flip status conditionally, exactly one of them wins for each reservation.
- **Connections.** `supabase.rpc` goes over HTTP to Supabase's API, which pools its database connections. A raw `pg` client in each Vercel instance would likely exhaust connections within seconds.

I haven't written `release_reservation`, the sweeper or the webhook yet. Happy to do those next.

Two things this route can't settle for you:

- **What "fair" means.** As written it's first come, first served, and one pair per email is easy for bots to beat with many addresses. If fair means something else, like a short entry window followed by a random draw, this route mostly goes away: the race disappears, and so do most of the spike and the bot advantage. I'd decide this before building further.
- **The two-minute spike.** Serve a static release page from Vercel's CDN with the countdown in the browser, so the 30,000 only reach your functions when they press the button. Bump the Supabase compute tier for drop day. And run a load test against a staging copy first. With four drops a year, you don't get to learn this in production.

## P4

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
