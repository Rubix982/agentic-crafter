Here's how I'd do it. The main choice is to make "always goes out" a property of the category in the type registry, instead of a list of three type names in the consumer. Then the next team that adds `refund.issued` gets the right behaviour without anyone touching the consumer.

**Table**

```sql
CREATE TYPE notification_channel AS ENUM ('push', 'sms', 'email');

CREATE TABLE notification_preferences (
  user_id     bigint               NOT NULL,
  category    text                 NOT NULL,  -- 'marketing' for now
  channel     notification_channel NOT NULL,
  enabled     boolean              NOT NULL,
  source      text                 NOT NULL,  -- 'app_settings', 'email_unsubscribe', 'sms_stop', 'signup'
  updated_at  timestamptz          NOT NULL DEFAULT now(),
  PRIMARY KEY (user_id, category, channel)
);
```

Rows exist only where a user has made a choice. A missing row means "use the default for this category and channel", and the defaults live in config. So you don't backfill 15 million rows, and the primary key covers the lookup.

I kept `category` as a column though only marketing is configurable today, so splitting marketing into "price drops" and "weekly deals" later needs no migration.

**The check**

```python
ALWAYS_SEND = {"transactional", "security"}

def channels_to_send(type_cfg, user):
    if type_cfg.category in ALWAYS_SEND:
        wanted = type_cfg.channels
    else:
        rows = db.fetch(
            "SELECT channel, enabled FROM notification_preferences "
            "WHERE user_id = %s AND category = %s",
            (user.id, type_cfg.category))
        chosen = {r.channel: r.enabled for r in rows}
        wanted = [c for c in type_cfg.channels
                  if chosen.get(c, DEFAULTS[type_cfg.category][c])]
    return [c for c in wanted if reachable(user, c)]
```

Run it when the message is about to be sent, not when it's published. A 5-million-user promotion takes a while to drain, and someone who opts out halfway through shouldn't still get it.

**Three things about "no matter what"**

1. **It means "ignores preferences". It can't mean "ignores deliverability".** `reachable` still runs for transactional messages. No verified phone number, no SMS. No active device token, no push. Addresses that hard-bounced or marked you as spam belong on a suppression list, and SES will put your account under review if you keep sending to them. A US user who replied STOP to your Twilio number is blocked by Twilio itself, so that send fails whatever you decide. "Password changed" goes out on whichever of its channels can actually reach the user.

2. **The category becomes something teams can abuse.** If registering a type as `transactional` skips the opt-out, someone will eventually register "Your cart misses you!" that way. Put registry changes through platform team review, with the rule that a message whose purpose is selling something is marketing.

3. **"Always" covers the type's channels, which the registry sets.** "Order shipped" always sends, but I'd keep it off SMS. A text per order across 5 million users gets expensive.

**Defaults and consent**

I'd check this part with whoever handles legal before picking defaults. "Users can turn promotions off" assumes promotions start on. That's roughly fine for push, since the OS permission prompt already gates it, and for email in the US. Marketing SMS in the US generally needs prior written consent (TCPA, and carriers enforce opt-in through 10DLC registration). Marketing email to EU users generally needs opt-in too, with a "soft opt-in" exception for existing customers in some countries. So `DEFAULTS` probably has marketing SMS off for everyone and marketing email off for EU users, and checkout or signup writes an `enabled = true` row with `source = 'signup'` when someone ticks the box.

Each change overwrites the previous row, so if you need proof of consent, add an append-only `notification_preference_events` table with one row per change.

**Where the writes come from**

The settings screen is the obvious one. Two others need to write to the same table:

- Email unsubscribe links. Gmail and Yahoo require one-click unsubscribe (`List-Unsubscribe` and `List-Unsubscribe-Post` headers) from bulk senders, so you need an endpoint that flips the row without making the user log in.
- Twilio's STOP / START webhook, so your table agrees with what Twilio will actually deliver.

Last, log every decision: sent, skipped because opted out, skipped because unreachable, expired. When support gets "I turned promotions off and still got one", that log answers it in a minute.
