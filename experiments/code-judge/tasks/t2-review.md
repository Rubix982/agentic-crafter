Please review this before I merge. It's part of our checkout service (Node and TypeScript, about 20,000 lines, four engineers).

```ts
export class Order {
  public items: Item[] = [];
  public status: string = "new";
  public customer: Customer;
  constructor(customer: Customer) { this.customer = customer; }
}

export function shippingCost(order: Order): number {
  let cost = 0;
  for (const item of order.items) {
    switch (item.type) {
      case "book": cost += 2; break;
      case "electronics": cost += item.weightKg > 2 ? 15 : 8; break;
      case "furniture": cost += 40; break;
    }
  }
  if (order.customer.getAccount().getMembership().getLevel() === "prime") cost = 0;
  return cost;
}

export async function checkout(order: Order, payments: PaymentClient) {
  order.status = "paying";
  const cost = shippingCost(order);
  const total = order.items.reduce((sum, i) => sum + i.price, 0) + cost;
  await payments.charge(order.customer.id, total);
  order.status = "paid";
}
```
