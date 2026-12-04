# App store rules that shape a mobile product

Sources, fetched 2026-12-04, cited as whole documents by guideline number:
- appstore-apple-guidelines: Apple, "App Store Review Guidelines" (page last updated 16 October 2026).
- appstore-gplay-deletion: Google Play Console Help, "Understanding Google Play's app account deletion requirements".

Store policies change several times a year; check the live pages before submission. Deleting personal data in general is in ddia.personal-data and privacy.processors-and-requests; payments on the web in pay.*.

### appstore.rules-that-shape-design
- phase: scale-and-stakes
- ask: If the product ships as an iOS or Android app, which store rules decide its design before review: deleting an account from inside the app, how digital goods are paid for, which sign-in options must be offered, and what users must agree to before their data goes to an outside AI model?
- drives: An in-app account-deletion flow (and on Google Play a web page for deletion requests); whether paid features are bought through the store's in-app purchase or elsewhere; the sign-in options offered; consent screens before sending personal data to a model provider; privacy policy links in the store listing and inside the app.
- branches:
  - if users can create an account -> they must be able to delete it from within the app (Apple 5.1.1(v)); on Google Play there must be an in-app path and also a web link where users can request deletion of the account and its data (appstore-gplay-deletion).
  - if the account is deleted -> the data tied to it must be deleted too, except what you must keep for security, fraud prevention or regulatory compliance (appstore-gplay-deletion).
  - if the app unlocks digital features or content (subscriptions, premium content, a full version) -> Apple requires in-app purchase, and forbids unlocking by licence keys, QR codes or other own mechanisms (Apple 3.1.1); goods and services consumed outside the app (a ride, a delivery, a physical product) must use other payment methods (Apple 3.1.3(e)).
  - if you want to send US users to your own website to pay -> apps on the United States storefront may include buttons and external links to other purchase methods without Apple's link entitlement; elsewhere the entitlement rules for specific regions apply (Apple 3.1.1, 3.1.1(a)).
  - if you offer a third-party or social login (Google, Facebook, X, LinkedIn) as the primary account -> also offer an equivalent login that limits data to name and email, lets users keep their email private, and does not collect app interactions for advertising without consent (Apple 4.8).
  - if personal data will be sent to a third-party AI (a model API that sees user content) -> disclose where it goes and get explicit permission first (Apple 5.1.2(i)).
  - in every case -> link the privacy policy in the store metadata and inside the app, naming what is collected and every third party it is shared with (Apple 5.1.1(i)).
- skip when: [inferred] A web-only product; a mobile web app added to the home screen is not reviewed by the stores.
- story: Google Play's deletion rule was phased in with dates: Data deletion questions in the Data safety form were due 7 December 2023, extensions ran to 31 May 2024, and after that new apps and updates without them could not be published (appstore-gplay-deletion).
- source: Apple, "App Store Review Guidelines", guideline 5.1.1(v) (also 3.1.1, 3.1.3(e), 4.8, 5.1.1(i), 5.1.2(i)) [doc appstore-apple-guidelines]
- evidence: "If your app supports account creation, you must also offer account deletion within the app."
