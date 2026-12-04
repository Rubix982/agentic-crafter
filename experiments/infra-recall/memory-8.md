# R-128 · FCM registration token management, from memory

Written 2026-12-04 by Claude from memory, before reading the page (it was fetched to check the site serves it, not read).

Firebase, "Best practices for FCM registration token management"
- PT1 Retrieve the registration token on app start and send it to your server with a timestamp; store tokens with the time they were last updated.
- PT2 Tokens can change (app restore on a new device, uninstall/reinstall, clearing app data); listen for token refresh (onNewToken) and update the server.
- PT3 Update the timestamp regularly (e.g. once a month) to show the token is still active; consider tokens stale after a period of inactivity (Firebase uses about one month; tokens inactive for 270 days expire on Android).
- PT4 Remove tokens when FCM returns errors such as UNREGISTERED (404) or INVALID_ARGUMENT for the token, which mean the token is no longer valid.
- PT5 Stale tokens inflate delivery metrics (fan-out counts) and waste sending; unsubscribe stale tokens from topics.
- PT6 Store tokens server-side per user and device, since one user can have several devices.
