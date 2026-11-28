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
