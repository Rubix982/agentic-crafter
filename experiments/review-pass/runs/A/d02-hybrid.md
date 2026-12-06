I looked in the working directory, but it's empty, so this review covers only the code you pasted.

## Review: loyalty discount in `checkout`

### Bug: the `"discounted"` status is overwritten right away
`invoice.send()` always sets `self.status = "sent"`, so `status = "discounted"` is lost one line later. Nothing after checkout will ever see it. It only shows up if `send()` raises, and then the invoice is left as "discounted" instead of "draft", so failed sends look like a normal state.

Also, "discounted" describes the invoice's contents, not its place in the lifecycle (draft → sent). Putting both in one field means an invoice can't be both discounted and sent. **Fix:** remove the status line. If you need to know an invoice was discounted, add a separate field (e.g. `invoice.discount = discount`) or check for the `LOYALTY` line.

### Money is stored as floats
`round(total * 0.05, 2)` on floats gives wrong cents in some cases. Python's `round` uses banker's rounding, and floats can't store most decimal values exactly (e.g. `round(2.675, 2) == 2.67`). If prices are floats, this was already a risk, but the change adds a percentage calculation on top. Use `Decimal` with `quantize(Decimal("0.01"), ROUND_HALF_UP)`, or store amounts as whole cents.

### Business rules to confirm
- **Points are never used up.** Any customer with 1000+ points gets 5% off every order forever. If that's intended (a tier perk), fine. If points are meant to be redeemed, they need to be deducted, and that should happen in the same transaction as the invoice being created or sent.
- **Tax and other discounts:** is the 5% taken before or after tax, and can it be combined with promo codes? Calculating the total inline makes those rules hard to add later.
- **Empty cart:** if the cart is empty, you add a `LOYALTY` line of `-0.0`, which may show up as "-0.00" on the invoice. Only add the discount when it's greater than zero.

### Downstream effects
- A line with a made-up SKU and a negative price may break other code that assumes real SKUs or positive amounts: inventory lookups, revenue-by-SKU reports, accounting exports, mailer templates. Check what reads `invoice.lines`.
- Guest customers or old records may not have `loyalty_points` set (missing or `None`), which would crash checkout.

### Design
- `1000` and `0.05` are hard-coded numbers. Move them into named constants or config.
- `checkout` changes `invoice.lines` and `invoice.total` directly. An `Invoice.add_line()` or `Invoice.apply_discount()` method that recalculates `total` from the lines would keep the two in sync. Right now they only match because both updates happen to be done correctly here.

### Tests needed
- Threshold edges: 999 points gets no discount, 1000 does.
- Rounding cases (amounts ending in 5 in the third decimal place).
- Final `status == "sent"` and `total == sum(lines)`.
- What happens to status when `send()` fails.
- Empty cart, and a customer with no points value.

**Verdict:** the change needs work before merging. Remove the status assignment, switch the money math to `Decimal` or cents, and confirm whether points should be deducted.