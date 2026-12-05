## Main design decisions and their trade-offs

1. **Order is a class with public, changeable fields.** It's simple and easy to serialize. The downside is that any code can set `status` or add items in the middle of checkout. Private state with transition methods is safer but adds boilerplate.

2. **Shipping is priced with a `switch` on `item.type`.** It's easy to read, and editing one function per new type is fine at your size. Giving each item its own `shippingCost()` method spreads pricing rules across your domain classes. A rate table keyed by a union type sits in between: it's data-driven, and the compiler checks that every type is covered.

3. **Prime is found by chaining through `customer.getAccount().getMembership()`.** It needs no new API. But it ties shipping to three object shapes and crashes if any link is null. `customer.isPrime()` hides that chain.

4. **Money is stored as `number`.** It's convenient, but floating-point maths drifts (0.1 + 0.2 ≠ 0.3). Integer cents costs very little. A decimal library is safer still but heavier.

5. **Status is a plain `string`.** It's flexible, but typos still compile. A union type costs nothing.

6. **The payment client is passed in and `charge` is awaited directly.** Passing the client in is good because it makes testing easy. But there's no failure handling or idempotency (making a retry safe so it can't charge twice). A full saga or outbox pattern would be overkill here. An idempotency key plus a failure status is enough.

## Review: request changes

**Blockers**
- **Orders get stuck or charged twice.** If `charge` throws, the order stays `"paying"` forever. If it times out *after* the charge went through and someone retries, the customer pays twice. Pass the order ID as an idempotency key. Note that `Order` has no `id` yet, so you'll need to add one.
- **Nothing stops a second checkout.** A double-click runs `checkout` twice. Check that status is `"new"` first. Across several processes you also need a conditional database update, because this in-memory check won't protect you.
- **Unknown item types ship free.** There's no `default`, so adding `"appliance"` quietly costs 0.
- **Prices are floats.** Totals will drift by fractions of a cent.

**Should fix**
- Replace the getter chain with `customer.isPrime()`.
- Make status a union type, and move the magic numbers into a named table.
- Ask product: should Prime really make furniture shipping free (40 per item)?
- There are no tests. Cover each item type, Prime, and the failure path.

```ts
type OrderStatus = "new" | "paying" | "paid" | "payment_failed";
type ItemType = "book" | "electronics" | "furniture";

const SHIPPING_CENTS: Record<ItemType, (i: Item) => number> = {
  book: () => 200,
  electronics: (i) => (i.weightKg > 2 ? 1500 : 800),
  furniture: () => 4000,
};

export function shippingCostCents(items: Item[], isPrime: boolean): number {
  if (isPrime) return 0;
  return items.reduce((sum, i) => sum + SHIPPING_CENTS[i.type](i), 0);
}

export async function checkout(order: Order, payments: PaymentClient) {
  if (order.status !== "new") {
    throw new Error(`Cannot check out order in status ${order.status}`);
  }
  order.status = "paying";
  const subtotal = order.items.reduce((s, i) => s + i.priceCents, 0);
  const total = subtotal + shippingCostCents(order.items, order.customer.isPrime());
  try {
    await payments.charge(order.customer.id, total, { idempotencyKey: order.id });
    order.status = "paid";
  } catch (err) {
    order.status = "payment_failed";
    throw err;
  }
}
```

**Notes on the fix:**
- Using `Record<ItemType, …>` means a missing item type won't compile, as long as `Item.type` is typed as `ItemType`.
- After a timeout, `payment_failed` really means "unknown". The idempotency key is what makes a retry safe. Better still, ask the payment provider for the real status before you mark the order failed.
- Passing `isPrime` in as a boolean keeps `shippingCostCents` pure, so you can test it without building a customer.

Overall the structure is reasonable for your team size. Fix the payment and money problems before merging, and leave bigger refactors for later.