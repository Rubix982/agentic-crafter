I'd ask for changes before merging. The SMS branch works for plain ASCII addresses but has edge-case bugs, and the way it's added lets a missing format compile without error.

**Bugs in the SMS branch**

1. **The cut can break a character.** `length` and `slice` count UTF-16 units, so cutting at 37 can split a character in two and send garbage. Cut by whole characters with `Array.from`. Also, 40 isn't really how SMS limits work: a single character outside the basic SMS alphabet (ł, ş, Cyrillic) switches the whole message to 70-character segments. Give 40 a name and note where it comes from. Keep `"..."` rather than `"…"`, because `"…"` is outside the basic SMS alphabet and would trigger that switch.
2. **The cut can end on punctuation**, giving "12 High Street,...". Trim trailing commas and spaces before adding the dots.
3. **It can return `""`.** With no `line1` and no `city`, the SMS goes out with a blank address. Decide whether that should be an error. Also ask product whether dropping the postcode is intended; couriers often need it most.

**Design**

4. **A forgotten format still compiles.** The type means the final `return` can never run, and it hides mistakes. If this PR had added `"sms"` to the type but forgotten the branch, SMS would get the full multi-line address and still compile. A `Record` keyed by a named type turns a missing format into a compile error. It keeps the call signature and the current output for label, invoice and email, and the next channel becomes one line. The only change in behaviour: an untyped JavaScript caller that passes an unknown kind now gets a `TypeError` instead of the newline format.

```ts
export type AddressFormat = "label" | "invoice" | "email" | "sms";
const SMS_ADDRESS_MAX = 40; // where does this limit come from?

const baseLines = (a: Address) =>
  [a.line1, a.line2, `${a.city} ${a.postcode}`, a.country]
    .filter((l): l is string => Boolean(l));

const formatters: Record<AddressFormat, (a: Address) => string> = {
  label: (a) => baseLines(a).map((l) => l.toUpperCase()).join("\n"),
  invoice: (a) => [a.company, ...baseLines(a)].filter(Boolean).join("\n"),
  email: (a) => baseLines(a).join(", "),
  sms: (a) => truncate([a.line1, a.city].filter(Boolean).join(", "), SMS_ADDRESS_MAX),
};

export function formatAddress(a: Address, kind: AddressFormat): string {
  return formatters[kind](a);
}

function truncate(s: string, max: number): string {
  const chars = Array.from(s); // whole characters, not UTF-16 units
  if (chars.length <= max) return s;
  return chars.slice(0, max - 3).join("").replace(/[\s,]+$/, "") + "...";
}
```

If every caller passes a fixed string, separate functions like `formatAddressForSms(a)` would be simpler still. With four formats that rarely change, either approach is fine.

5. **Older bug, fix separately.** `` `${a.city} ${a.postcode}` `` is never empty, so a missing city or postcode leaves a `" "` line (or the text `"undefined"`), which `filter(Boolean)` keeps.

**Tests:** the diff includes none. Add SMS cases for exactly 40 and 41 characters, a cut that lands on ", ", missing `line1` and/or `city`, and an emoji or rare character next to the cut.

Sources: SICP §2.4.3 and Refactoring p. 68 (lookup table versus conditional for a small fixed set of cases); The Pragmatic Programmer p. 121 (fail loudly on cases that "can't happen").