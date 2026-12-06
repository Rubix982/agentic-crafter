I reviewed only the diff: the working directory is empty, so I couldn't check callers or the `Address` type.

**Overall:** It works for normal input, but the truncation breaks on some edge cases, and the if/else chain is getting harder to maintain.

**Correctness**

1. **Truncation can break Unicode.** `slice(0, 37)` counts UTF-16 code units, not characters. It can cut an emoji or some CJK characters in half and leave a broken character behind. Some SMS gateways reject that or show `?`. Cut on whole characters with `Array.from(short)` or `Intl.Segmenter`.
2. **The city can disappear.** A long `line1` uses up the 37 characters, giving something like `"Flat 4B, The Old Mill Building, Stati..."` with no city. If the city is the point of the short form, shorten `line1` and keep the city whole.
3. **No postcode.** In many countries the postcode says more than the city. That's a product decision, but it should be made on purpose.
4. **Rough edges in the output.** If both fields are missing you get `""`; check whether callers can handle that. The cut can also land mid-word or leave `"Main St,..."`. Cut at a word boundary and trim trailing `", "` before adding `...`.

**Design**

5. **Magic numbers.** Make `40` and `37` a named constant. It's also unclear whether the address formatter should decide the length at all. The code that builds the SMS knows the full message length and the segment limits (160 GSM-7 characters, or 70 if any character is outside GSM-7). One accented or non-Latin character in an address halves the segment size, so a fixed 40 guarantees nothing. Consider passing `maxLength` in, or truncating where the message is built.
6. **Use an exhaustive `switch`.** Typed callers can never reach the final `return`, and it hides missing cases. A `switch` with this default makes the compiler catch the next new kind:
   ```ts
   default: { const _exhaustive: never = kind; throw new Error(`Unhandled ${kind}`); }
   ```
   Also pull the union out as `export type AddressFormat = "label" | "invoice" | "email" | "sms"`. A `Record<AddressFormat, (a: Address) => string>` would work too.

**Tests:** The diff has none. Add cases for:
- exactly 40 characters (not truncated)
- 41 characters
- missing `line1`
- missing city
- emoji or non-Latin text
- a long `line1` (the city should survive)

**Privacy:** SMS isn't encrypted, and carriers and gateways often log message content. Check that sending even part of an address meets your data-minimisation and GDPR rules.

**Verdict:** Approve once points 1, 2 and 6 are fixed and tests are added. The rest can be follow-ups or product decisions.