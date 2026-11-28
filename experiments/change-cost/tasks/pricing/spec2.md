# Change request

The pricing rules in SPEC.md still hold for regular customers and members; nothing about them changes. Add the following.

1. A new customer type, `"wholesale"`:
   - Each line with qty 10 or more gets 20% off that line's amount. Lines with qty under 10 get no discount. There is no other discount.
   - Shipping is a flat 15.00, whatever the subtotal.
   - The receipt's Discount line shows the total of the line discounts.
2. A new function `discount_breakdown(order) -> list[Decimal]`: the discount applied to each order line, in the order of the lines, for every customer type. For regular customers every entry is 0.00. For members each entry is 10% of that line's amount. For wholesale, the rule above.

Update your tests too.
