**Verdict: request changes.** `shippingCost` is mostly fine. `checkout` has problems that can lose real money.

**Must fix before merge**

1. **A failed charge leaves the order stuck.** If `charge` throws, `status` stays `"paying"` forever. There's no failure state and no clear way to retry. Catch the error, mark the order failed, and rethrow. Also save `"paying"` before charging, or a crash mid-charge leaves nothing to reconcile from.

2. **Nothing prevents a double charge.** A double-click, a retry or a queue redelivery can call `checkout` twice. Check the status first, and pass an idempotency key to the provider. The charge only references `customer.id`, so you also can't match a charge to an order.

3. **Unknown item types ship free.** The `switch` has no `default`, so a new type or a typo adds 0. Make `type` a union and add an exhaustive `never` check so the compiler catches it.

4. **Money is stored as floats.** `0.1 + 0.2 !== 0.3`. Use integer cents. If `price` is already in cents, rename it `priceCents`.

**Should fix**

5. **`status` is a plain `string` on a public mutable field.** Anything can set `"paid"`, typos included. Use a union type. Ideally, only methods on `Order` should change it.

6. **The `getAccount().getMembership().getLevel()` chain** ties shipping to the customer's internal structure. It also throws if any link is null (guest checkout?). Pass `isPrime` in instead. That also makes the function pure and easy to test.

7. **Quantity:** if an item can have quantity > 1, both shipping and the total are wrong.

8. **Empty orders:** right now they charge 0 or get rejected by the provider. Guard against them.

**Check with the business:** should electronics use `> 2` or `>= 2` kg? Is per-item furniture shipping intended (three chairs cost 120)? Either way, test the boundaries.

**Not worth it:** strategy classes per item type. A `switch` is the right size for this.

```ts
type ItemType = "book" | "electronics" | "furniture";
type OrderStatus = "new" | "paying" | "paid" | "failed";

export function shippingCostCents(items: Item[], isPrime: boolean): number {
  if (isPrime) return 0;
  return items.reduce((sum, item) => sum + itemShippingCents(item), 0);
}

function itemShippingCents(item: Item): number {
  switch (item.type) {
    case "book": return 200;
    case "electronics": return item.weightKg > 2 ? 1500 : 800;
    case "furniture": return 4000;
    default: {
      const unhandled: never = item.type;
      throw new Error(`No shipping rule for item type: ${unhandled}`);
    }
  }
}

export async function checkout(order: Order, payments: PaymentClient, attempt: number) {
  if (order.status !== "new" && order.status !== "failed") {
    throw new Error(`Cannot check out order in status ${order.status}`);
  }
  if (order.items.length === 0) throw new Error("Cannot check out an empty order");

  order.status = "paying";
  await orders.save(order);

  const shipping = shippingCostCents(order.items, order.customer.isPrime());
  const total = order.items.reduce((s, i) => s + i.priceCents, 0) + shipping;

  try {
    await payments.charge(order.customer.id, total, {
      orderId: order.id,
      idempotencyKey: `${order.id}:${attempt}`,
    });
    order.status = "paid";
  } catch (err) {
    order.status = "failed";
    throw err;
  } finally {
    await orders.save(order);
  }
}
```

A few assumptions in this code: `Order` gets an `id`, there's an `orders` repository, and `charge` accepts options.

Use one idempotency key per attempt. Many providers remember the result for a key, declines included, so reusing a key just replays the same decline.

Also, a timeout doesn't mean the charge failed. The money may have gone through. Before retrying a `"failed"` order, check its real state with the provider.

The type-safety and Demeter fixes can come in a follow-up PR. Items 1–4 are what I'd block the merge on.