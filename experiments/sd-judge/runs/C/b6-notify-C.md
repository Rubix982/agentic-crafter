**Build or buy first.** Sending notifications doesn't set your store apart from competitors. Knock or Courier already handle routing, user preferences, templates and duplicate removal. At your volume expect roughly tens of thousands of dollars a year; get quotes, because this is a rough guess. Braze or Iterable add marketing campaign tools, at six figures a year. Six engineers cost more than any of these. If a quote fits, buy, and the team's job becomes integration and migration. If you build, build only the core below, and don't build a campaign editor.

**1. One API: teams send events, not emails.**
Teams call `notify(user_id, type, data, dedup_key)`. They never choose a channel or write HTML. A catalog of notification types lives in version control. Each entry has one owning team, a category (security, transactional or marketing), allowed channels, templates per language and an expiry. Today two teams can both send "shipped"; with one owner per type, the catalog shows that. Services write the event to an "outbox" table in the same database transaction as the order change. A failed publish then can't lose a message, and a rolled-back order can't send one.

**2. Duplicates.** Exactly-once delivery isn't possible, so aim for "once almost always":
- Build the key from the business event (`order-123:shipped`), not from each attempt, so retries merge. Enforce it with a unique constraint, and keep keys longer than any retry window.
- Check again per (key, channel) just before calling the provider, and pass the key on where the provider supports one.
- A worker must finish or renew its claim on a message before the queue's timeout. Otherwise a slow provider leads to the same message being sent twice in parallel.
- Campaign sends use `campaign_id:user_id` as the key, so a scheduler that runs twice can't send twice.

**3. Preferences.** One store, with a setting per user, category and channel.
- Security messages (password changed, new device) can't be turned off.
- Marketing is opt-in where the law requires it (EU, UK).
- Check preferences when each message is sent, not when it is queued. A campaign to 5M people queued at 9:00 must respect an opt-out made at 9:05. US law allows 10 business days to honour an opt-out; users expect seconds.
- Every marketing email needs one-click unsubscribe (Gmail requires it above 5,000 messages a day) and your postal address.
- Apple forbids promotional pushes unless users opted in through wording in your app and can opt out inside the app. So the preference screen has to be in the apps as well as the web.

**4. Priority lanes.**
- Use separate queues and workers for security and transactional messages versus marketing. A 5M-user blast must never delay "payment failed".
- Give each type an expiry: a flash-sale push that arrives after the sale has ended is dropped.
- Alert on the age of the oldest waiting message in each queue.
- Send campaigns gradually and cap promotions per user per day. The taps they cause land on your store, so tell the store's on-call before large sends, and link to cached landing pages.

**5. Channels.**
- **Email:** put transactional and marketing mail on separate subdomains, so complaints about promotions don't hurt password resets. Set up SPF, DKIM and DMARC, and keep spam complaints below 0.3%. Feed the provider's bounce and complaint callbacks into a suppression list; verify their signatures and handle repeats safely.
- **Push:** store each app install's push token with a last-seen time. Delete it when FCM answers `UNREGISTERED` or APNs answers 410, and clean out stale tokens daily.
- **SMS:** the most expensive channel and the easiest to abuse. Text only verified numbers, allow only the countries you serve, and set spending alerts.
- **Logs:** record delivery details, not message bodies, which contain personal data and links.

**6. Rollout.** Move one area at a time, not everything at once.
1. The preference store plus marketing email. This fixes the complaint that carries legal risk.
2. The order notifications that are duplicated today.
3. The remaining teams one by one, switching off each team's old sending code as it moves.

**Open questions**
- Buy Knock/Courier, or build?
- Which countries do your users live in? That decides opt-in versus opt-out for marketing and which countries SMS may reach.
- Does marketing already use a campaign tool that must read this same preference store?

Sources: Xu, *System Design Interview* 2E, ch. 10, pp. 160–161; Kleppmann, *DDIA*, p. 453; AWS Builders' Library, "Avoiding insurmountable queue backlogs"; Nygard, *Release It!*, pp. 88–90; Google "Email sender guidelines"; 15 U.S.C. 7704; Apple App Store Review Guideline 4.5.4; Firebase, "Best practices for FCM registration management"; Twilio on SMS pumping fraud.