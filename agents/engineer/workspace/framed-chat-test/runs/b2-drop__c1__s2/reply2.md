Here it is. One thing shapes the whole design: people's device clocks are often off by several seconds, sometimes by minutes, and a countdown driven by `Date.now()` alone would open the picker early for some people and late for others. So the component first measures the gap between the device clock and your server's clock, then counts down to the release time in server time.

A tiny uncached endpoint gives the server time:

```ts
// app/api/time/route.ts
export const dynamic = 'force-dynamic';
export function GET() {
  return Response.json({ now: Date.now() }, { headers: { 'Cache-Control': 'no-store' } });
}
```

```tsx
// components/ReleaseGate.tsx
'use client';
import { useEffect, useState } from 'react';

type Reserved = { clientSecret: string; reservationId: string };
type Props = { releaseAt: string; sizes: string[]; onReserved: (r: Reserved) => void };

// Measure server-minus-device clock offset; keep the sample with the shortest round trip.
function useServerOffset() {
  const [offset, setOffset] = useState<number | null>(null);
  useEffect(() => {
    let cancelled = false;
    (async () => {
      let best = { rtt: Infinity, offset: 0 };
      for (let i = 0; i < 3; i++) {
        try {
          const t0 = Date.now();
          const { now } = await (await fetch('/api/time', { cache: 'no-store' })).json();
          const t1 = Date.now();
          if (t1 - t0 < best.rtt) best = { rtt: t1 - t0, offset: now - (t0 + t1) / 2 };
        } catch {}
      }
      if (!cancelled) setOffset(best.offset);
    })();
    return () => { cancelled = true; };
  }, []);
  return offset;
}

// Recompute from the clock on every tick instead of decrementing a counter,
// because background tabs throttle timers and a counter would drift.
function useServerNow(offset: number | null, stopAt: number) {
  const [now, setNow] = useState<number | null>(null);
  useEffect(() => {
    if (offset === null) return;
    const tick = () => {
      const t = Date.now() + offset;
      setNow(t);
      if (t >= stopAt) clearInterval(id);
    };
    const id = setInterval(tick, 250);
    tick();
    document.addEventListener('visibilitychange', tick);
    return () => { clearInterval(id); document.removeEventListener('visibilitychange', tick); };
  }, [offset, stopAt]);
  return now;
}

export function ReleaseGate({ releaseAt, sizes, onReserved }: Props) {
  const target = Date.parse(releaseAt);
  const now = useServerNow(useServerOffset(), target);

  if (now === null) return <p>Syncing clock…</p>;
  if (now < target) return <Countdown ms={target - now} />;
  return <SizePicker sizes={sizes} onReserved={onReserved} />;
}

function Countdown({ ms }: { ms: number }) {
  const s = Math.ceil(ms / 1000);
  const pad = (n: number) => String(n).padStart(2, '0');
  return (
    <p className="countdown">
      {pad(Math.floor(s / 3600))}:{pad(Math.floor((s % 3600) / 60))}:{pad(s % 60)}
    </p>
  );
}

function SizePicker({ sizes, onReserved }: { sizes: string[]; onReserved: (r: Reserved) => void }) {
  const [busy, setBusy] = useState<string | null>(null);
  const [soldOut, setSoldOut] = useState<Set<string>>(new Set());
  const [message, setMessage] = useState<string | null>(null);

  async function pick(size: string) {
    setBusy(size);
    setMessage(null);
    for (let attempt = 0; attempt < 4; attempt++) {
      const res = await fetch('/api/reserve', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ size }),
      }).catch(() => null);
      const body = res ? await res.json().catch(() => ({})) : {};

      if (res?.ok) return onReserved(body);
      if (body.error === 'sold_out') {
        setSoldOut((prev) => new Set(prev).add(size));
        setMessage(`Size ${size} is gone right now. Unpaid holds come back after a few minutes.`);
        break;
      }
      if (body.error === 'already_reserved') { setMessage('You already have a pair on hold.'); break; }
      if (body.error === 'sign_in') { setMessage('Sign in to buy.'); break; }
      // too_early, try_again, network failure: back off with jitter so retries don't arrive in lockstep
      if (attempt === 3) setMessage('We’re very busy. Please try again.');
      else await new Promise((r) => setTimeout(r, 500 * 2 ** attempt + Math.random() * 500));
    }
    setBusy(null);
  }

  return (
    <div>
      <div role="group" aria-label="Choose your size">
        {sizes.map((size) => (
          <button key={size} disabled={busy !== null || soldOut.has(size)} onClick={() => pick(size)}>
            {busy === size ? '…' : size}
          </button>
        ))}
      </div>
      {message && <p role="status">{message}</p>}
    </div>
  );
}
```

Some notes on how it fits with the rest.

**The switch is only cosmetic. The real gate is on the server.** Anyone can POST to `/api/reserve` without loading your page, and bots will. Add this to the top of the reserve route:

```ts
if (Date.now() < Date.parse(process.env.RELEASE_AT!))
  return NextResponse.json({ error: 'too_early' }, { status: 425 });
```

Pass the same `RELEASE_AT` value into `ReleaseGate` as `releaseAt` so there's only one source of truth. The picker treats `too_early` as retryable, because a client whose clock sync is off by a few hundred milliseconds can click a moment before the server agrees it's time.

**Nothing gets fetched at the moment of the switch.** All 30k clients flip at the same instant, so if the picker loaded stock on mount, that would be 30k requests in the same second before anyone had even clicked. The sizes come in as props from the static page, and a size only shows as sold out after someone tries to buy it. If you want live sold-out markers, poll a stock endpoint with `Cache-Control: s-maxage=2` so the CDN absorbs the load and Postgres sees about one request every two seconds.

**Hydration is safe.** The server and the first client render both produce "Syncing clock…", so the static page doesn't hit a mismatch from rendering time-dependent text.

**A small follow-up for the reserve route:** if someone reloads during checkout, they get `already_reserved` and lose their `clientSecret`. It's friendlier for the route to look up their held reservation and return its existing client secret (`stripe.paymentIntents.retrieve`) with a 200, so the page picks up the checkout where they left off.
