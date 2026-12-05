## Design decisions and trade-offs

1. **`Order` is a mutable class with public fields.** It's simple, but nothing protects it. Any code can set `status` to anything, or add items while payment is in progress. You could use private fields with methods, or immutable data with pure functions. For a team of four, a typed status gets you most of that protection at almost no cost.

2. **`status` is a `string`.** That's flexible, but a typo still compiles, and there's no state for a failed payment. A union type fixes both for free.

3. **Shipping uses a `switch` on `item.type`.** The alternatives are methods on each item type or a rate table. The `switch` keeps all shipping rules in one place, which is right because shipping is checkout policy, not item behavior. Methods on items would spread the rules across classes. A rate table is data-driven but handles the weight rule poorly. Keep the `switch`, but make it fail when a type isn't handled.

4. **The prime check reaches through `customer.getAccount().getMembership().getLevel()`.** It's direct, but it ties shipping to the shape of three other objects and crashes if any of them is null. `customer.isPrime()` or an `isPrime` argument avoids that. Passing it in makes `shippingCost` a pure function that's easy to test.

5. **Money is a plain `number`.** It's convenient, but decimals drift (`0.1 + 0.2 !== 0.3`). Storing whole cents is the cheap, standard fix. A money library adds currency safety but is one more dependency.

6. **`PaymentClient` is passed in.** This is good and easy to test. Keep it.

7. **Status changes in memory around the charge call.** It's simple, but there's no failure path and nothing stops the same order being charged twice.

## Review: request changes

**Blockers**
- **A failed charge leaves the order stuck in `"paying"`.** Nothing catches the error, and there's no `"failed"` status.
- **An order can be charged twice.** Nothing stops a double-click or a retry from charging again. Check the status before charging, and send an idempotency key to the payment provider (a key that makes repeat requests charge only once). A status check alone won't help across multiple server processes. The key also makes it safe to retry after a timeout where the charge actually went through. `Order` has no `id`, so it needs one.
- **Unknown item types ship free.** The `switch` has no `default`. Add a check so that a new item type fails to compile until it has a rate.
- **Money is stored as decimals.** Use whole cents, at least for the amount sent to the payment provider.

**Should fix**
- Replace the long `getAccount()...getLevel()` chain with `isPrime`, and decide on purpose what happens when there's no membership.
- Make `status` a union type.
- Name the magic numbers. Also check whether an item weighing exactly 2 kg is meant to get the cheaper rate.
- If `Item` has a quantity field, both shipping and the total ignore it.
- Confirm with product that prime members get free furniture shipping.

**Suggested shape** (the `never` check only works if `Item.type` is a union of string literals, not a plain `string`):

```ts
type OrderStatus = "new" | "paying" | "paid" | "failed";

const RATE_CENTS = { book: 200, light: 800, heavy: 1500, furniture: 4000 };
const HEAVY_KG = 2;

export function shippingCostCents(items: Item[], isPrime: boolean): number {
  if (isPrime) return 0;
  return items.reduce((sum, item) => sum + itemShipping(item), 0);
}

function itemShipping(item: Item): number {
  switch (item.type) {
    case "book": return RATE_CENTS.book;
    case "electronics":
      return item.weightKg > HEAVY_KG ? RATE_CENTS.heavy : RATE_CENTS.light;
    case "furniture": return RATE_CENTS.furniture;
    default: {
      const unhandled: never = item.type;
      throw new Error(`No shipping rate for ${unhandled}`);
    }
  }
}

export async function checkout(order: Order, payments: PaymentClient) {
  if (order.status !== "new" && order.status !== "failed") {
    throw new Error(`Cannot check out order in status ${order.status}`);
  }
  order.status = "paying";
  const total =
    order.items.reduce((s, i) => s + i.priceCents, 0) +
    shippingCostCents(order.items, order.customer.isPrime());
  try {
    await payments.charge(order.customer.id, total, { idempotencyKey: order.id });
    order.status = "paid";
  } catch (err) {
    order.status = "failed";
    throw err;
  }
}
```

One more question: does `status` get saved anywhere? If it only lives in memory, a crash in the middle of a payment loses it. The idempotency key is what keeps a retry from charging the card twice.