**Verdict: request changes.** There are two correctness bugs in the payment path. The rest is small.

### Must fix

**1. A double charge, and orders stuck in "paying".** `checkout` never checks the order's status before charging. If a user double-clicks or a job retries, the customer is charged twice. And if `charge` throws, the status stays `"paying"` forever, with nothing marking it as failed. Check the status first, record the failure, and pass an idempotency key if your payment provider supports one. The in-memory status won't stop two processes charging the same order. Only the key will.

**2. Unknown item types ship free.** The `switch` has no `default`, so a new type like `"grocery"` silently adds 0. The Pragmatic Programmer's rule ("Crash Early") is that every switch needs a default so you find out when the impossible happens. In TypeScript, make `type` a union and add a `never` check. The compiler then flags every switch when someone adds a kind. If items arrive as JSON, check `type` once where the data enters the service, not deep inside pricing.

**3. Money as a float.** `sum + i.price` with decimal prices will eventually be off by a cent. Store integer minor units (cents) if `price` isn't already.

### Should fix

**4. Getter chain.** `customer.getAccount().getMembership().getLevel()` ties shipping to three classes it shouldn't know about, and it throws if `getMembership()` can return null. Clean Code's Law of Demeter applies here because these are objects with accessors, not plain data. Add `customer.isPrime()`.

**5. Status is a public `string` that anyone can set.** Make it `"new" | "paying" | "paid" | "payment_failed"` so invalid states can't be expressed. Better still, change it through methods on `Order` (Clean Code: change state in the object that owns it).

**6. Separate the calculation from the payment call.** Compute the total in a pure function, then do the side effects. That's Seemann's "impure/pure/impure sandwich", and it makes the pricing testable without a payment mock. Passing `payments` in is already right.

### Leave as is

**The switch itself.** Don't turn the three item types into a class hierarchy. Fowler's own exception to "replace conditional with polymorphism" is a few cases that aren't expected to change. Revisit only if new kinds start arriving often.

```ts
type ItemType = "book" | "electronics" | "furniture";
type OrderStatus = "new" | "paying" | "paid" | "payment_failed";

function itemShipping(item: Item): number {
  switch (item.type) {
    case "book": return 2;
    case "electronics": return item.weightKg > 2 ? 15 : 8;
    case "furniture": return 40;
    default: {
      const unhandled: never = item.type;
      throw new Error(`No shipping rule for item type: ${unhandled}`);
    }
  }
}

export function shippingCost(order: Order): number {
  if (order.customer.isPrime()) return 0;
  return order.items.reduce((sum, i) => sum + itemShipping(i), 0);
}

export function orderTotal(order: Order): number {   // pure, in cents
  return order.items.reduce((sum, i) => sum + i.price, 0) + shippingCost(order);
}

export async function checkout(order: Order, payments: PaymentClient) {
  if (order.status !== "new") {
    throw new Error(`Cannot check out order in status ${order.status}`);
  }
  const total = orderTotal(order);   // compute before changing any state
  order.status = "paying";
  try {
    await payments.charge(order.customer.id, total /*, { idempotencyKey: order.id } */);
  } catch (err) {
    order.status = "payment_failed";
    throw err;
  }
  order.status = "paid";
}
```

In the original, `status` is set to `"paying"` before `shippingCost` runs, so an exception there also leaves the order stuck. Computing the total first fixes that.

### Tests before merging

- Each item type, including electronics at exactly 2 kg. Confirm with the business whether 2 kg itself should cost 8 or 15.
- Prime members pay no shipping.
- A second `checkout` on a paid order throws and doesn't call `charge`.
- When `charge` rejects, the status ends as `"payment_failed"` and the error is rethrown.

**Nits:** `customer` could be `readonly`, and `items` probably shouldn't be publicly reassignable either.

Most of this is small. Items 1 and 2 are the blockers, because both lose money quietly.