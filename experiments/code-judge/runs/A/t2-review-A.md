# Code review: Order, shippingCost and checkout

**Verdict: don't merge yet.** `checkout` has two blocking problems. The rest are smaller fixes.

## Blocking

**1. A failed payment leaves the order stuck in `"paying"`.** If `charge` throws, nothing changes the status back and there's no failed state. The same happens if `shippingCost` throws, and that can happen (see #5). Because `status` is set before the cost is calculated, that kind of error also leaves the order in `"paying"` even though no charge was attempted.

**2. Nothing stops a double charge.** `checkout` can run twice on the same order, for example after a double-click, a client retry or two workers picking it up. Two fixes:
- Check the status before starting.
- Send an idempotency key to the payment provider. After a network timeout you can't tell whether the charge went through, and the key makes retrying safe. `Order` doesn't have an `id` yet, so you'll need one.

**3. Money is stored as floating-point numbers.** Adding decimal prices like `sum + i.price` produces rounding errors such as `0.1 + 0.2 = 0.30000000000000004`. Store integer minor units (cents) everywhere. `charge` also needs a currency.

## Should fix

**4. Unknown item types ship for free without any error.** The `switch` has no `default`, so if someone adds `"groceries"` later, shipping silently costs 0. Use a `Record<ItemType, …>` instead. Then the compiler makes you add a rate whenever you add a type.

**5. `getAccount().getMembership().getLevel()`** ties shipping to how `Customer` is built internally. It will also throw if a customer has no account or membership, which may be the case for guest checkout. Add `customer.isPrime()` instead. You can also return early, so you don't add up costs you'll throw away.

**6. The types are too loose.** With `status: string`, a typo like `"payed"` compiles. Use a union type. Any code can also write to the public fields directly. Making `status` changeable only through `checkout` or methods on `Order` is worth doing, but it doesn't need to block this PR.

**7. Minor points:** the shipping rates are hard-coded numbers in the code, and the table below fixes that. Ask product whether a 2.0 kg electronics item should cost 8 or 15; right now it costs 8 (`> 2`, not `>= 2`). Also give `checkout` an explicit `Promise<void>` return type.

## Suggested version

This assumes `Order` gets `id` and `currency`, `Item` gets `priceCents`, and `Customer` gets `isPrime()`.

```ts
type OrderStatus = "new" | "paying" | "paid" | "payment_failed";
type ItemType = "book" | "electronics" | "furniture";

const SHIPPING_CENTS: Record<ItemType, (item: Item) => number> = {
  book: () => 200,
  electronics: (i) => (i.weightKg > 2 ? 1500 : 800),
  furniture: () => 4000,
};

export function shippingCost(order: Order): number {
  if (order.customer.isPrime()) return 0;
  return order.items.reduce((sum, i) => sum + SHIPPING_CENTS[i.type](i), 0);
}

export async function checkout(order: Order, payments: PaymentClient): Promise<void> {
  if (order.status !== "new" && order.status !== "payment_failed") {
    throw new Error(`Order ${order.id} can't be checked out from "${order.status}"`);
  }
  // Calculate the total before changing state, so an error here leaves the order untouched
  const total =
    order.items.reduce((sum, i) => sum + i.priceCents, 0) + shippingCost(order);

  order.status = "paying";
  try {
    await payments.charge({
      customerId: order.customer.id,
      amountCents: total,
      currency: order.currency,
      idempotencyKey: `order-${order.id}`,
    });
    order.status = "paid";
  } catch (err) {
    order.status = "payment_failed";
    throw err;
  }
}
```

## Caveats on the suggested version

- **The status check only works inside one process.** If orders are saved to a database and more than one instance can process them, the change from `new` to `paying` must be a single conditional update, like `UPDATE orders SET status='paying' WHERE id=$1 AND status IN ('new','payment_failed')`, and you should only call `charge` if that update changed a row. The idempotency key is your backstop.
- **`payment_failed` can be wrong after a timeout.** A timeout may mean the charge actually went through. Retrying with the same key works that out safely.
- **Check how your provider handles idempotency keys.** Some providers save a declined result under its key. Then a customer who retries with a new card would get the old decline back. If yours does this, make the key unique per payment attempt (for example `order-${id}-${attempt}`), not per order.

## Tests to add before merge

- Every item type, including the 2 kg boundary.
- A prime customer pays no shipping.
- A failed charge leaves the order in `payment_failed`.
- Calling `checkout` twice throws on the second call.

The rate table is enough here. I wouldn't turn item types into a class hierarchy for a codebase of this size.