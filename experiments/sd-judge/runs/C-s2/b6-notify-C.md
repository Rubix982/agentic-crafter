I'd build it as one service that teams send events to. The service, not the teams, decides the channel, checks the user's settings and sends. Before building it, price the products that already do this.

**Buy or build.** Braze, Iterable and Customer.io handle marketing campaigns, user settings and limits on how often someone gets messages. Knock, Courier and the open-source Novu route transactional messages through SES or SendGrid, Twilio and FCM/APNs. At 5 million users, expect a marketing suite to cost six figures a year (get real quotes). Compare that with six salaries plus on-call. A common split is to buy the campaign tool and build a small core for transactional messages. If you build, here is the shape.

**One API: teams send events, not messages.** Teams call `notify(type, user_id, data, idempotency_key)` and never choose channels or addresses. Each type (`order.shipped`, `payment.failed`, `security.password_changed`, `promo.*`) is registered once, with one owning team, a category, default channels and templates. One owner per type stops duplicates like two teams both announcing a shipment.

**Duplicates.** You can't guarantee a message arrives exactly once, so make the gap small:
- A team saves the event in the same database transaction as the business change (an "outbox" table). Nothing is lost, and nothing is sent for an order that was rolled back.
- Build the key from the business fact (`order-123:shipped`), not a random ID. A unique constraint on the notification log turns retries into no-ops.
- Each delivery (one notification on one channel) has a status that workers check before calling the provider.

**User settings and the law.**
- Security messages can't be turned off. Users choose channels for transactional messages. Marketing is opt-in per channel.
- Check settings at send time, not when the message is queued. A campaign queued for hours must not reach someone who opted out in the meantime.
- Gmail requires one-click unsubscribe on marketing email from senders of more than 5,000 messages a day, plus SPF, DKIM and DMARC set up for your domain, and a spam-report rate under 0.3%. US law allows 10 business days to honour an opt-out, and the UK and EU need prior consent. Honour opt-outs immediately anyway.
- Keep promotions out of transactional messages. "Your order shipped, 20% off" can count as marketing.
- Limit marketing per user per week across all teams, and send it only in daytime in the user's saved time zone. Security messages skip both rules.

**Separate queues by priority.** Give security, transactional and marketing messages their own queues and workers. Then a campaign to all 5 million users (about 10 million sends) can't delay a password-change alert. Alert on the age of the oldest message in each queue. Spread campaigns over hours, because a push to everyone at once also sends a crowd to your store. Warn the store's on-call before big sends.

**Channels.**
- Email: send transactional and marketing mail from separate subdomains, so spam complaints about promotions don't hurt delivery of receipts. Bounces and complaints go into one list of addresses you no longer send to.
- Push: store each app install's push token with the time it was last seen. Delete it when FCM says it's no longer registered, skip installs idle for about a month, and detach it on logout.
- SMS: it's expensive, and fraudsters target it to run up message charges. Send only to verified numbers, in countries you allow, with per-user limits and a spending alert.
- Don't keep a backup provider that only runs during outages. Use two only if both carry traffic every day.

**Log.** Keep IDs, type, template version and status, but not message bodies, because they contain password-reset links. Delete old rows on a schedule from the first release.

**Rollout.** Start with the settings page, `order.shipped` and one campaign. Then move every marketing sender, because opt-out only works once nothing goes around the platform. Then move transactional messages team by team. The only rule should be that messages to customers go through the platform. Let teams add templates and new types themselves.

**Open questions**
- Buy a campaign tool and build transactional, or build everything?
- Which messages are worth SMS, and in which countries?

Sources: Xu, *System Design Interview* 2E p. 160; Kleppmann, *DDIA* pp. 360–361, 517; Nygard, *Release It!* pp. 88–90; AWS Builders' Library articles on queue backlogs and fallback; Google email sender guidelines; 15 U.S.C. §7704; Firebase guide to push tokens; Twilio on SMS pumping fraud.