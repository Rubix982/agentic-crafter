Two things shape this component.

1. **Don't trust the visitor's clock.** Laptop clocks are often off by seconds, sometimes minutes. So the component asks your server for the time once, works out the offset, and counts down against server time. It also recomputes the remaining time from the clock on every tick instead of subtracting one per second, because browsers throttle timers in background tabs and a decrementing counter drifts.
2. **The countdown is cosmetic. The real gate is the server.** Bots won't load this page; they'll POST to `/api/checkout` directly, a few seconds early, over and over. So the checkout route has to refuse anything before the release time. Add this at the top of the route from before:

```ts
const RELEASE_AT = Date.parse(process.env.NEXT_PUBLIC_RELEASE_AT!);
if (Date.now() < RELEASE_AT) {
  return Response.json({ error: 'too_early' }, { status: 425 });
}
```

**Time endpoint** (`app/api/time/route.ts`):

```ts
export const dynamic = 'force-dynamic';

export function GET() {
  return Response.json({ now: Date.now() }, { headers: { 'Cache-Control': 'no-store' } });
}
```

**The component** (`app/drop/ReleaseGate.tsx`):

```tsx
'use client';
import { useEffect, useState } from 'react';

async function getClockOffset(): Promise<number> {
  const t0 = Date.now();
  const res = await fetch('/api/time', { cache: 'no-store' });
  const { now } = await res.json();
  const t1 = Date.now();
  return now - (t0 + t1) / 2; // server minus client, assuming symmetric latency
}

export function ReleaseGate({ releaseAt, sizes }: { releaseAt: string; sizes: string[] }) {
  const target = Date.parse(releaseAt);
  const [offset, setOffset] = useState<number | null>(null);
  const [msLeft, setMsLeft] = useState<number | null>(null);

  useEffect(() => {
    getClockOffset().then(setOffset).catch(() => setOffset(0));
  }, []);

  useEffect(() => {
    if (offset === null) return;
    let id: number | undefined;
    const tick = () => {
      clearTimeout(id);
      const left = target - (Date.now() + offset);
      setMsLeft(left);
      // wake at the next whole-second boundary so the display flips on time
      if (left > 0) id = window.setTimeout(tick, left % 1000 || 1000);
    };
    tick();
    document.addEventListener('visibilitychange', tick);
    return () => {
      clearTimeout(id);
      document.removeEventListener('visibilitychange', tick);
    };
  }, [offset, target]);

  if (msLeft === null) return <p>Syncing…</p>;
  if (msLeft > 0) return <Countdown ms={msLeft} />;
  return <SizePicker sizes={sizes} />;
}

function Countdown({ ms }: { ms: number }) {
  const s = Math.ceil(ms / 1000);
  const d = Math.floor(s / 86400);
  const pad = (n: number) => String(n).padStart(2, '0');
  const hms = `${pad(Math.floor((s % 86400) / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`;
  return <p className="countdown">{d > 0 ? `${d}d ${hms}` : hms}</p>;
}

function SizePicker({ sizes }: { sizes: string[] }) {
  const [soldOut, setSoldOut] = useState<Set<string>>(new Set());
  const [pending, setPending] = useState<string | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [clientSecret, setClientSecret] = useState<string | null>(null);

  async function pick(size: string) {
    setPending(size);
    setMessage(null);
    try {
      const res = await fetch('/api/checkout', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ size }),
      });
      const body = await res.json().catch(() => ({}));
      if (res.ok) return setClientSecret(body.clientSecret);
      if (body.error === 'sold_out') {
        setSoldOut((prev) => new Set(prev).add(size));
        setMessage(`Size ${size} just sold out.`);
      } else if (body.error === 'too_early') {
        setMessage('Not quite open yet. Try again in a second.');
      } else {
        setMessage('Very busy right now. Try again.');
      }
    } finally {
      setPending(null);
    }
  }

  if (clientSecret) return <PaymentStep clientSecret={clientSecret} />; // your Stripe Payment Element

  return (
    <div>
      <div role="group" aria-label="Choose your size">
        {sizes.map((size) => (
          <button
            key={size}
            disabled={pending !== null || soldOut.has(size)}
            onClick={() => pick(size)}
          >
            {soldOut.has(size) ? `${size} (sold out)` : size}
          </button>
        ))}
      </div>
      {message && <p role="status">{message}</p>}
    </div>
  );
}
```

**The page** (`app/drop/page.tsx`) stays static, so it's served from the CDN:

```tsx
import { ReleaseGate } from './ReleaseGate';

export default function DropPage() {
  return (
    <ReleaseGate
      releaseAt={process.env.NEXT_PUBLIC_RELEASE_AT!} // e.g. 2026-12-12T15:00:00Z
      sizes={['7', '7.5', '8', '8.5', '9', '9.5', '10', '10.5', '11', '12']}
    />
  );
}
```

A few notes:

- The switch from countdown to picker happens in the browser, so the switch itself costs your servers nothing. The spike is the clicks in the first second or two after it.
- I deliberately didn't auto-retry on "busy". If 30,000 browsers retry on a timer, they turn a slow second into a self-inflicted outage. A human pressing the button again is naturally spread out.
- If the offset fetch fails, it falls back to the local clock. That's fine because the server check is what actually enforces the time. Someone with a fast clock just sees "not quite open yet".
- The sizes are hard-coded, so the page doesn't show what's already sold out when someone arrives late. If you want that, poll a small cached endpoint (say, `s-maxage=2`) rather than reading Postgres per visitor.
- `NEXT_PUBLIC_RELEASE_AT` is baked in at build time, so moving the release means a redeploy. Since you only do four drops a year, I think that's fine.
