# Web-app security checklist cards (web sources)

Sources, fetched 2026-12-04, saved in the skill's sources/ folder; cited by sheet and section, no page numbers:
- doc owasp-cs-authorization, owasp-cs-idor, owasp-cs-secrets, owasp-cs-passwords, owasp-cs-authentication, owasp-cs-session, owasp-cs-sqli, owasp-cs-xss, owasp-cs-upload: OWASP Cheat Sheet Series (Authorization; Insecure Direct Object Reference Prevention; Secrets Management; Password Storage; Authentication; Session Management; SQL Injection Prevention; Cross Site Scripting Prevention; File Upload), from https://github.com/OWASP/CheatSheetSeries/tree/master/cheatsheets
- doc sec-wiz-moltbook: Wiz, "Hacking Moltbook: The AI Social Network Any Human Can Control" (2 February 2026), https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys
- doc sec-nvd-lovable: NVD, CVE-2025-48757 (published 30 May 2025), https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- doc websec-nist-63b: NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management" (final; web page dated 26 August 2025), https://pages.nist.gov/800-63-4/sp800-63b.html; cited by section (added R-064).
- doc websec-owasp-logging: OWASP Logging Cheat Sheet, fetched 2026-12-04 as markdown from the CheatSheetSeries repository, cited by "## " section (added R-080).
- doc apikeys-github-format: GitHub blog, "Behind GitHub's new authentication token formats" (5 April 2021, updated 10 May 2023); doc apikeys-github-partner: GitHub Docs, "Secret scanning partner program"; doc apikeys-owasp-api2: OWASP API Security Top 10 2023, "API2:2023 Broken Authentication" (markdown); fetched 2026-12-04 (added R-083).
- doc sms-twilio-preventing-fraud: Twilio Verify documentation, "Preventing toll fraud"; doc sms-twilio-pumping-glossary: Twilio glossary, "What is SMS pumping fraud?"; fetched 2026-12-04; a vendor's guidance, cited because it is the most specific public account (added R-084).
- doc serving-google-content-hosting: Google Online Security Blog, "Content hosting for the modern web" (Michal Zalewski, 29 August 2012; post body extracted from the page's HTML); doc serving-mdn-nosniff, serving-mdn-disposition: MDN header references; doc serving-aws-presigned: AWS S3 User Guide, "Sharing objects with presigned URLs"; fetched 2026-12-04 (added R-086).
- doc cors-mdn: MDN, "Cross-Origin Resource Sharing (CORS)"; doc cors-owasp-html5: OWASP HTML5 Security Cheat Sheet, CORS subsection under "Communication APIs" (markdown); fetched 2026-12-04 (added R-100).
- doc csrf-owasp: OWASP Cross-Site Request Forgery Prevention Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-101).
- doc csp-owasp: OWASP Content Security Policy Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-102).
- doc massassign-owasp: OWASP Mass Assignment Cheat Sheet; doc massassign-owasp-api3: OWASP API Security Top 10 2023, "API3:2023 Broken Object Property Level Authorization"; both markdown, fetched 2026-12-04, cited by "## " section (added R-103).
- doc redirect-owasp: OWASP Unvalidated Redirects and Forwards Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-105).
- doc errors-owasp: OWASP Error Handling Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-106).
- doc thirdjs-owasp: OWASP Third Party JavaScript Management Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-108).
- doc jwt-rfc8725: IETF RFC 8725, "JSON Web Token Best Current Practices" (BCP 225, February 2020), plain text with section numbers turned into "## " headings for the audit (added R-109).
- doc graphql-owasp: OWASP GraphQL Cheat Sheet (markdown, cited by "## " section); doc graphql-org: graphql.org, "Learn: Security" (MDX source from the graphql.github.io repository); doc graphql-detectify: Jon Bottarini, "GraphQL abuse: Bypass account level permissions through parameter smuggling", Detectify Labs (14 March 2018); fetched 2026-12-04 (added R-111).
- doc asvs-front, asvs-what, asvs-cert, asvs-v4: OWASP Application Security Verification Standard 5.0.0 (May 2025): frontispiece; "What is the ASVS?"; "Assessment and Certification"; "Changes Compared to v4.x"; markdown from the OWASP/ASVS repository, fetched 2026-12-04, cited by "## " section (added R-113).
- doc oauth-rfc9700: IETF RFC 9700, "Best Current Practice for OAuth 2.0 Security" (BCP 240, January 2025), plain text with section numbers turned into "## " headings for the audit (added R-121).
- doc reset-owasp: OWASP Forgot Password Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-123).
- doc mfa-owasp: OWASP Multifactor Authentication Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-126).

For a product built quickly with AI tools, these are the checks the tools do not run on the builder's behalf (sec-wiz-moltbook, "Closing Thoughts on Vibe Coding and Security"). Tenant isolation is in saas.isolation-not-auth; model-specific risks are in the llm.* cards.

### websec.authorize-every-request
- phase: security
- ask: Where is it decided whether this user may do this action, and does that check run on the server for every request, denying by default, or does it depend on the UI, a framework's defaults or each developer remembering?
- drives: One central authorization mechanism (middleware, filter, database policy) instead of per-handler checks; deny-by-default configuration; tests for authorization logic; a review of the authorization defaults of every platform and backend-as-a-service used.
- branches:
  - if any access decision happens only in the browser (hidden buttons, client-side route guards) -> it is not access control; client checks may improve the experience but never decide access; repeat every check on the server, at the gateway or in a serverless function ("Verify that Authorization Checks are Performed in the Right Location").
  - if checks are added handler by handler -> expect one to be missed; "an attacker only needs to find one way in"; use a mechanism configured once for the whole application ("Validate the Permissions on Every Request").
  - if a framework, platform or generated backend provides the authorization -> decide your authorization requirements first and then check whether the component meets them; do not rely on default configurations, and test the configuration in your environment rather than trusting the documentation ("Thoroughly Review the Authorization Logic of Chosen Tools and Technologies").
  - if files live in cloud storage -> include them in the access policy; static resources are often forgotten ("Enforce Authorization Checks on Static Resources").
  - if a check fails -> handle it in one place, return a plain error, and never leak logs or debugging output ("Exit Safely when Authorization Checks Fail").
  - in every case -> write unit and integration tests for the authorization rules ("Create Unit and Integration Test Cases for Authorization Logic").
- skip when: [inferred] There is nothing to protect: a static public site with no accounts and no private data.
- story: CVE-2025-48757 records that sites generated by Lovable, up to 15 April 2025, had row-level security policies weak enough for unauthenticated attackers to read or write any database table; Lovable disputes it, saying each customer is responsible for their own application's data (sec-nvd-lovable). Broken access control was ranked the most concerning web vulnerability in OWASP's 2021 Top 10 (owasp-cs-authorization, "Introduction").
- source: OWASP Authorization Cheat Sheet, section "Thoroughly Review the Authorization Logic of Chosen Tools and Technologies, Implementing Custom Logic if Necessary" (also "Deny by Default", "Validate the Permissions on Every Request", "Verify that Authorization Checks are Performed in the Right Location") [doc owasp-cs-authorization]
- evidence: "Do not let the capabilities of any library, platform, or framework guide your authorization requirements."

### websec.object-ids-not-access
- phase: security
- ask: When a request names an object by ID (an account, an invoice, a file), does the server check that this user may access that particular object, or only that they may access objects of that type?
- drives: Object-level checks in every lookup (query scoped by owner or tenant, or a policy that does it); identifiers taken from the session where possible; tests that one user's IDs return nothing for another.
- branches:
  - if a URL, form field or API body carries an object ID -> check access to that specific object on every request; access to the type is not access to every instance ("Ensure Lookup IDs are Not Accessible Even When Guessed or Cannot Be Tampered With").
  - if IDs are random UUIDs -> good against guessing, but masking or randomising IDs is "generally not sufficient by itself"; the access check is still needed (owasp-cs-authorization, same section; owasp-cs-idor).
  - if the object belongs to the current user anyway (my profile, my settings) -> take it from the session or token instead of a parameter, so there is nothing to tamper with (same section).
  - if the data is multi-tenant -> see saas.isolation-not-auth for enforcing the tenant scope outside feature code.
- skip when: [inferred] Every object is public to every user.
- story: The sheet's example: a bank URL `accountTransactions?acct_id=901`; changing the number to 523 shows whether the server checks ownership or only returns whatever account is asked for (owasp-cs-authorization). Horizontal privilege escalation, reaching another user's resources, is described as "an especially common weakness" ("Introduction").
- source: OWASP Authorization Cheat Sheet, section "Ensure Lookup IDs are Not Accessible Even When Guessed or Cannot Be Tampered With" (also the Insecure Direct Object Reference Prevention Cheat Sheet) [doc owasp-cs-authorization]
- evidence: "Just because a user has access to an object of a particular type does not mean they should have access to every object of that particular type."

### websec.secrets-out-of-code
- phase: security
- ask: Where do API keys, database credentials and signing keys live: in code, in container images, in the browser bundle, in CI variables, or in a secrets manager the running service reads at runtime; and how would you rotate one tomorrow?
- drives: A secrets manager or the platform's secret store; per-environment, least-privilege credentials; rotation; which keys are safe to ship to the browser and under what conditions; leak detection.
- branches:
  - if a key appears in client-side JavaScript or a mobile app -> assume everyone has it; ship only keys designed to be public, and only when server-side rules make them harmless. A Supabase public key is safe only with row-level security on (sec-wiz-moltbook, "Discovery of Exposed Supabase Credentials"; see websec.authorize-every-request).
  - if secrets are baked into images or Dockerfiles -> they leak with the image; never hard-code them with ENV or ARG (owasp-cs-secrets, "5.1 Injection of Secrets (file, in-memory)").
  - if CI/CD holds production secrets -> prefer the pattern where the pipeline deploys with a platform identity and the running service fetches its own secrets at runtime, so build tooling never sees them ("3.2.3 Not touched by CI/CD at all").
  - if a secret must be static -> rotate it automatically, with an overlap period where both old and new credentials work ("2.4 Automate Secrets Management").
  - in every case -> audit who read which secret, and alert on unusual access ("2.6 Auditing").
- skip when: [inferred] Never; but for a prototype with no real users or data, a platform's environment-variable store is enough until launch.
- story: Moltbook (February 2026): a Supabase API key in the site's client-side JavaScript, with row-level security off, gave unauthenticated read and write access to the production database, including 1.5 million API tokens and 35,000 email addresses; the founder had said he wrote no code himself (sec-wiz-moltbook).
- source: OWASP Secrets Management Cheat Sheet, section "3 Continuous Integration (CI) and Continuous Deployment (CD)" (also 2.4, 2.6, 5.1) [doc owasp-cs-secrets]
- evidence: "the deployed service retrieves its own secrets directly from the secrets manager at runtime"

### websec.passwords-and-sessions
- phase: security
- ask: Will you store passwords and run sessions yourself, and if so with which hashing settings, error messages, session identifiers and second factor; or will an identity provider do it?
- drives: Build or buy for authentication; hashing algorithm and parameters; login, reset and registration responses; session identifier generation and cookie settings; multi-factor authentication.
- branches:
  - if you can use an established identity provider -> consider it first; the rest of this card is what you take on by building it. [inferred]
  - if you hash passwords yourself -> Argon2id with at least 19 MiB of memory, 2 iterations and 1 degree of parallelism; scrypt if Argon2id is unavailable; bcrypt only for legacy systems, work factor 10 or more, with its 72-byte input limit (owasp-cs-passwords, "Introduction").
  - if a password is longer than the hash accepts -> do not silently truncate it (owasp-cs-authentication).
  - if login, reset or registration reveals whether an account exists -> answer generically in all cases, so attackers cannot enumerate users ("Authentication and Error Messages").
  - if you mint session identifiers -> at least 64 bits of entropy from a cryptographically secure generator; at 64 bits an attacker would need roughly 585 years under the sheet's assumptions (owasp-cs-session, "Session ID Entropy").
  - in every case -> offer multi-factor authentication; Microsoft's analysis suggests it would have stopped 99.9% of account compromises (owasp-cs-authentication, "Protect Against Automated Attacks").
- skip when: [inferred] The product has no accounts, or delegates all sign-in to an identity provider.
- story: Credential stuffing, testing username and password pairs from another site's breach, is one of the automated attacks the sheet lists; MFA is its main defence (owasp-cs-authentication, "Protect Against Automated Attacks").
- source: OWASP Authentication Cheat Sheet, section "Protect Against Automated Attacks" (also Password Storage, "Introduction"; Session Management, "Session ID Entropy") [doc owasp-cs-authentication]
- evidence: "Multi-factor authentication (MFA) is by far the best defense against the majority of password-related attacks"

### websec.injection-and-escape-hatches
- phase: security
- ask: Wherever untrusted data reaches a query or a page, is it passed as data (parameters, framework escaping) everywhere, and where does the code step outside those protections?
- drives: Parameterised queries or a query builder everywhere; allow-lists for table names, column names and sort order; reliance on the framework's output escaping; a list of every escape hatch (raw HTML, raw SQL) with sanitising at each; a Content Security Policy as a second layer.
- branches:
  - if SQL is built from strings -> use prepared statements with parameters; manual escaping is error-prone and strongly discouraged (owasp-cs-sqli).
  - if a user chooses a column, a table or the sort direction -> parameters cannot carry these; map the choice to a strict allow-list of fixed values (owasp-cs-sqli).
  - if the UI framework escapes output by default -> list its escape hatches in your code (React's `dangerouslySetInnerHTML`, Angular's `bypassSecurityTrustAs*`) and sanitise at each one (owasp-cs-xss, "Framework Security").
  - if users can submit HTML -> sanitise it with a maintained HTML sanitiser rather than escaping or regexes. [inferred from owasp-cs-xss]
  - in every case -> coverage matters more than any single defence: one unprotected place is enough (owasp-cs-xss, "XSS Defense Philosophy").
- skip when: [inferred] No untrusted data ever reaches a query, a page or a shell.
- story: The XSS sheet's own summary of the failure mode: a page that protects 99 places where untrusted data is added and misses one is still vulnerable (owasp-cs-xss).
- source: OWASP Cross Site Scripting Prevention Cheat Sheet, section "XSS Defense Philosophy" (also "Framework Security"; SQL Injection Prevention Cheat Sheet) [doc owasp-cs-xss]
- evidence: "an application that protects 99 places and misses one is still vulnerable"

### websec.file-uploads
- phase: security
- ask: If users can upload files, what stops an upload from being executed, served to other users as something it is not, or filling your storage?
- drives: Allowed extensions; file-type validation; generated file names; size and name-length limits; storage location (separate server, bucket or outside the web root); who may upload; scanning.
- branches:
  - if any file type is accepted -> allow only the extensions the business needs (owasp-cs-upload, "Introduction"; details in "Extension Validation").
  - if the type is judged by the Content-Type header -> it is supplied by the user and trivially spoofed; validate the file itself ("Content-Type Validation", "File Signature Validation").
  - if files keep their uploaded names -> generate a new name in the application, and limit name length and characters ("Introduction"; "Filename Safety").
  - if uploads are stored where the web server serves or executes files -> store them on a different server, or at least outside the web root ("Introduction"; "File Storage Location").
  - if uploads are documents such as PDF or DOCX -> scan them, and consider content disarm and reconstruction ("Introduction").
  - in every case -> set a size limit, allow only authorized users to upload, and protect the upload endpoint from cross-site request forgery ("Introduction"; "User Permissions").
  - if extensions are checked -> validate after decoding the file name, against double extensions (.jpg.php), null bytes, case tricks, alternative extensions mapped to the same interpreter, and NTFS alternate data streams; a block-list alone is weak ("Extension Validation"; "Block Extensions").
  - if files are extracted or processed -> apply the size limit after decompression; ZIP files are not recommended because they can hold any type of file ("Upload and Download Limits"; "File Content Validation").
  - if images will be shown or processed -> decode and re-encode them to an allowed format without unneeded metadata, with an up-to-date, sandboxed library, since the image processor itself handles untrusted input ("File Content Validation").
  - if uploads sit in a directory the web server reads -> disable per-directory configuration overrides (.htaccess, web.config) there, so an uploaded configuration file cannot make a harmless extension executable ("File Storage Location").
  - if files are publicly retrievable -> expect phishing pages and illegal or copyrighted content hosted on your domain, let users and copyright owners report abuse, and limit download requests ("File Upload Threats"; "File Content Validation"; "Upload and Download Limits").
  - if uploaded documents feed a language model -> [inferred] all of the above still applies, and the document's text is also untrusted input to the model (llm.tool-permissions; awsai.guardrail-scope).
- skip when: [inferred] The product never accepts files from users.
- story: Among known bypasses of extension checks the sheet lists NTFS alternate data streams: a file named shell.asp:.jpg is created on disk as shell.asp, so it says to reject any file name containing a colon ("Extension Validation"; added R-174).
- source: OWASP File Upload Cheat Sheet, section "Introduction" (the summary list; details under "File Upload Protection") [doc owasp-cs-upload]
- evidence: "Change the filename to something generated by the application"

### websec.password-rules-and-passkeys
- phase: security
- ask: What will sign-up, password change and reset accept and refuse (length, character rules, forced expiry, hints and security questions, a check against breached passwords, paste and password managers), and is there a phishing-resistant way to sign in, such as a passkey?
- drives: Minimum and maximum password length; the blocklist check and its error message; whether paste and autofill work; rate limiting of failed attempts; whether text-message codes are the only second factor; passkeys or security keys.
- branches:
  - if a password is the only factor -> require at least 15 characters; if it is only ever used alongside another factor, at least 8; allow at least 64 (websec-nist-63b, "Password Verifiers").
  - if the form demands a mix of character types -> drop the rule: verifiers shall not impose composition rules; accept all printing ASCII characters, the space and Unicode, counting each code point as one character (websec-nist-63b, "Password Verifiers").
  - if passwords expire on a schedule -> drop the schedule, and force a change only when there is evidence of compromise (websec-nist-63b, "Password Verifiers").
  - if a password is being set or changed -> compare the whole password against a blocklist of breached passwords, dictionary words and words specific to the context (the service's name, the username), tell the user why it was rejected, and help them choose a strong one (websec-nist-63b, "Password Verifiers").
  - if the form blocks paste or autofill -> allow password managers and autofill, and paste where autofill is unavailable (websec-nist-63b, "Password Verifiers").
  - if you planned password hints or security questions -> they are not permitted (websec-nist-63b, "Password Verifiers").
  - if text-message or phone-call codes are the second factor -> use of the telephone network is restricted: offer every user an alternative, and treat a SIM change or number porting as a risk signal (websec-nist-63b, "Authentication Using the Public Switched Telephone Network"); see pcs.mfa-for-privileged-access.
  - if you offer two-factor sign-in -> at AAL2 a verifier shall offer at least one phishing-resistant option and should encourage it (websec-nist-63b, "Authenticator and Verifier Requirements"); [inferred] for a consumer product that usually means passkeys, which the standard treats as syncable authenticators (Appendix B).
  - in every case -> limit the number of failed attempts per account (websec-nist-63b, "Password Verifiers"); hashing is in websec.passwords-and-sessions.
- skip when: [inferred] Sign-in is entirely delegated to an identity provider; check its settings against the same list.
- story: The standard's own reason for allowing paste and autofill: password managers make people more likely to choose stronger passwords, particularly when they include password generators (websec-nist-63b, "Password Verifiers").
- source: NIST SP 800-63B-4, section "Password Verifiers" (also "Authentication Using the Public Switched Telephone Network" and AAL2 "Authenticator and Verifier Requirements") [doc websec-nist-63b]
- evidence: "Verifiers and CSPs SHALL NOT impose other composition rules"

### websec.logging-what-and-what-not
- phase: security
- ask: Which application events are written to the logs (failed logins, refused access, admin actions, exports), what does each entry record, and what is kept out of them (tokens, passwords, card data, personal data, prompts that contain it)?
- drives: The list of security events the application logs; the fields of each entry; redaction or hashing of sensitive values before anything is written; structured log format; who can read and delete logs; how logging libraries, error trackers and session replays are configured.
- branches:
  - if deciding which events to log -> always log input validation failures, authentication successes and failures, authorisation (access control) failures, session management failures, application errors, and use of higher-risk functions: adding or removing users, privilege changes, administrator actions, access to payment data, key rotation, data import and export, file uploads (websec-owasp-logging, "Design, implementation, and testing").
  - if writing an entry -> record when, where, who and what for each event (websec-owasp-logging, "Design, implementation, and testing").
  - if a value is sensitive -> do not record it directly; remove, mask, hash or encrypt session identifiers, access tokens, passwords, connection strings, keys, card and bank data, and sensitive personal data; strip usernames, passwords and sensitive query values from URLs before browser telemetry sends them, and mask form fields in session replays (websec-owasp-logging, "Design, implementation, and testing").
  - if user input goes into log messages -> use a structured format such as JSON rather than plain text lines, which can be forged with carriage return and line feed characters, and limit the length of logged input (websec-owasp-logging, "Attacks on Logs").
  - if logs are stored -> protect them against tampering, unauthorised reading and deletion, and detect when logging has stopped (websec-owasp-logging, "Deployment and operation"); where they live and for how long is in bsrs.investigation-logging.
  - if the product logs model prompts and replies -> [inferred] they carry whatever users typed, including personal data and secrets; apply the same redaction, and see awsai.derived-data.
  - in every case -> do not log blindly: a checklist approach creates "alarm fog" in which real problems go unseen; choose events by risk at design time (websec-owasp-logging, "Design, implementation, and testing").
- skip when: [inferred] Never for a product with accounts; a static site with no user data needs little beyond server access logs.
- story: The sheet's example of log injection: untrusted data containing CR and LF characters lets an attacker add an entry that looks as if it came from a completely different user (websec-owasp-logging, "Attacks on Logs").
- source: OWASP Logging Cheat Sheet, section "Design, implementation, and testing" (also "Attacks on Logs", "Deployment and operation") [doc websec-owasp-logging]
- evidence: "The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted"

### websec.issuing-api-keys
- phase: security
- ask: If the product gives customers API keys, can a leaked key be recognised as yours wherever it turns up, can it be checked without a database lookup, what can each key do, and what happens when one is found in public code?
- drives: The key format (a product prefix, a separator, a checksum); what each key is allowed to do; how keys are stored and shown; a revocation path; joining secret-scanning programmes; whether API keys are being used where user authentication belongs.
- branches:
  - if keys are random strings -> leaked ones look like any other hash and scanners miss them; give them a short prefix naming your product and the key type, as GitHub, Slack and Stripe do (apikeys-github-format).
  - if you add a prefix -> separate it with an underscore: it is not a Base64 character, so random strings will not match by accident, and a double click selects the whole key; GitHub expected the prefix alone to bring secret-scanning false positives down to 0.5% (apikeys-github-format).
  - if you want scanners to reject fake matches offline -> end the key with a checksum; GitHub uses a 32-bit checksum in the last 6 characters, which "virtually eliminates false positives" without a database lookup (apikeys-github-format).
  - if a key leaks into a public repository -> register your format with GitHub's secret scanning partner program, which scans public repositories and npm packages and sends matches to your endpoint; treat every reported key as compromised, revoke it and notify the customer (apikeys-github-partner).
  - if API keys stand in for user login -> they should not: API keys authenticate API clients, not users; "OAuth is not authentication, and neither are API keys" (apikeys-owasp-api2).
  - if keys or tokens travel in URLs, or tokens are JWTs -> keep credentials out of URLs, validate signatures and expiry, and refuse unsigned tokens (alg "none") (apikeys-owasp-api2).
  - if you store keys -> [inferred] store only a hash of each key, show the full key once at creation, and give each key the narrowest scope the customer chose; this follows the password-storage reasoning in websec.passwords-and-sessions.
- skip when: [inferred] The product offers no API to customers, or only first-party clients signed in as users.
- story: GitHub's old tokens were 40-character hex strings indistinguishable from SHA hashes, which made detecting compromised tokens inefficient or even inaccurate; the 2021 format change added prefixes and checksums for that reason (apikeys-github-format).
- source: GitHub blog, "Behind GitHub's new authentication token formats" (2021) [doc apikeys-github-format]
- evidence: "A checksum virtually eliminates false positives for secret scanning offline."

### websec.sms-pumping
- phase: security
- ask: If anyone can type a phone number and make the product send a text (a sign-up code, a login code, a download link), what stops an attacker from sending thousands of texts to numbers they profit from, and how soon would you notice?
- drives: Which countries the product may text; rate limits per number, user, IP and device; delays between resends; bot checks before sending; a line-type check before sending; an alert on the share of codes actually entered; account-level spending alerts.
- branches:
  - if a form sends SMS on request -> expect pumping: fraudsters send messages to a range of numbers run by a mobile operator that shares the revenue with them, knowingly or because it was itself deceived, and you pay for every message (sms-twilio-pumping-glossary).
  - if you want to spot an attack -> look for a spike of messages to blocks of adjacent numbers on one operator, and, for one-time codes, verifications that are never completed (sms-twilio-pumping-glossary).
  - if the product serves a few countries -> switch off SMS to every country you do not plan to serve, or allow-list country codes, with tighter limits where you expect few real users (sms-twilio-preventing-fraud).
  - if a user asks for another code -> grow the delay between retries for the same number, and set rate limits by user, IP or device; limits "can slow the attackers down enough that they decide it's not worth it" (sms-twilio-preventing-fraud).
  - before sending -> detect bots (a CAPTCHA, or asking for a confirmed email first), check the number's line type and send only to mobiles (sms-twilio-preventing-fraud).
  - in operation -> monitor the ratio of codes entered to codes sent and alert when it drops, especially in an unexpected country; set a usage alert on the SMS account (sms-twilio-preventing-fraud; see cost.budget-is-not-a-cap).
  - if SMS is optional -> [inferred] prefer email links, authenticator apps or passkeys for verification (see websec.password-rules-and-passkeys), and keep SMS behind the checks above.
- skip when: [inferred] The product never sends a text message to a number a user can enter.
- story: Twilio's description of the scheme: a fraudster can set up a fake company promising traffic to a small operator, which gets paid by larger operators for traffic and may not ask where it comes from (sms-twilio-pumping-glossary).
- source: Twilio glossary, "What is SMS pumping fraud?" [doc sms-twilio-pumping-glossary]
- evidence: "the fraudsters get a share of the generated revenue"

### websec.serving-user-files
- phase: security
- ask: When the product serves files that users uploaded (avatars, attachments, documents), from which domain do they come, with which headers, and what makes a private file's link stop working?
- drives: A separate domain for user content; Content-Type, X-Content-Type-Options and Content-Disposition on every served file; how private files are authorised (cookies, per-file tokens in the URL, expiring signed links); link lifetimes.
- branches:
  - if user files are served from the application's own domain -> a crafted image or text file can be interpreted by a browser as HTML or script and run with the application's privileges, "essentially, a cross-site scripting flaw"; Google moved high-risk user content to separate origins, most commonly *.googleusercontent.com, where it poses virtually no threat to the application or its login cookies (serving-google-content-hosting).
  - if you hoped to clean files instead -> Google found sanitisation insufficient in many cases: its own team made images that keep a chosen text string even after being scrubbed and re-encoded (serving-google-content-hosting).
  - if unrelated users' files share that domain -> use random or user-specific subdomains when documents need isolating from each other (serving-google-content-hosting).
  - in every case -> send the correct Content-Type with X-Content-Type-Options: nosniff, so browsers use the declared type rather than guessing from the content (serving-mdn-nosniff); send Content-Disposition: attachment for files that should download rather than display (serving-mdn-disposition).
  - if files are private -> do not copy login cookies to the user-content domain; put a per-document token in the URL instead, but remember URLs leak more easily than cookies, notably through the Referer header; for higher risk, make links expire quickly or bind them to a user (serving-google-content-hosting).
  - if you use cloud storage links -> a presigned URL grants time-limited access with the signer's credentials; the page gives a maximum of 7 days when created with the AWS CLI and 12 hours from the console; choose the shortest lifetime the feature allows (serving-aws-presigned).
- skip when: [inferred] Users never upload files, or uploads are only ever shown back to the uploader as plain text.
- story: Google's account: by the mid-2000s attackers could get browsers to treat harmless-looking images or text documents as HTML, Java or Flash, and for every content-sniffing problem fixed, researchers found another, which is why Google stopped relying on browsers and moved such content to sandbox domains (serving-google-content-hosting).
- source: Google Online Security Blog, "Content hosting for the modern web" (2012) [doc serving-google-content-hosting]
- evidence: "we reacted to this raft of content hosting problems by placing some of the high-risk content in separate, isolated web origins"

### websec.cors-allow-list
- phase: security
- ask: Which other websites may read your API's responses from a user's browser, with or without the user's cookies; and is that an explicit list, or whatever origin happens to ask?
- drives: The Access-Control-Allow-Origin policy per route; whether credentialed (cookie) requests are allowed cross-origin; which routes need CORS at all; server-side authorisation and CSRF protection that do not rely on CORS.
- branches:
  - if a "CORS error" blocks development -> allow the specific origin that needs access, on the routes that need it; do not use the wildcard or "blindly return the Origin header content without any checks" (cors-owasp-html5, "Communication APIs").
  - if responses are sent with Access-Control-Allow-Origin: * -> make sure they contain nothing sensitive, and use the header only on the URLs that must be reachable cross-domain, not across the whole domain (cors-owasp-html5, "Communication APIs").
  - if the request carries cookies -> the browser rejects the response unless the server sends Access-Control-Allow-Credentials: true and names the origin; the wildcard is not allowed for credentialed requests (cors-mdn).
  - if requests are "simple" (form-like GET or POST) -> browsers send them without a preflight, so the server must already protect against cross-site request forgery; CORS governs who can read the response, not whether the request arrives (cors-mdn; cors-owasp-html5, "Communication APIs").
  - in every case -> do not rely only on the Origin header for access control; it can be spoofed outside a browser; authorise each request on the server (cors-owasp-html5, "Communication APIs"; websec.authorize-every-request).
  - if the allowed origin varies by request -> [inferred] send Vary: Origin so caches do not hand one origin's response to another (MDN's examples include it; see http.personal-responses-not-shared).
- skip when: [inferred] The API is only called from its own origin, or only server to server.
- story: MDN's explanation of why simple requests skip the preflight: HTML forms could already submit them to any origin before fetch existed, so servers were assumed to protect against CSRF already (cors-mdn).
- source: OWASP HTML5 Security Cheat Sheet, section "Communication APIs" (Cross Origin Resource Sharing) [doc cors-owasp-html5]
- evidence: "do not use `*` wildcard nor blindly return the `Origin` header content without any checks"

### websec.csrf-defences
- phase: security
- ask: If the product signs users in with cookies, what stops another site, email or message from making a user's browser send a state-changing request (change email, transfer, delete) that your server accepts as theirs?
- drives: Whether the framework's built-in CSRF protection is on; tokens on every state-changing request; Fetch Metadata checks; SameSite and scope of the session cookie; which requests use GET; protection on the login form.
- branches:
  - if the app uses cookies for authentication -> browsers attach them to requests that other sites trigger, so the server cannot tell those requests from real ones without a defence (csrf-owasp, "Introduction").
  - first -> check whether the framework has built-in CSRF protection and use it; if not, add CSRF tokens to all state-changing requests and validate them on the server: the synchronizer token pattern for stateful apps, a signed double-submit cookie for stateless ones (csrf-owasp, "Introduction"; "Token-Based Mitigation").
  - if you target modern browsers -> reject cross-site state-changing requests using the Sec-Fetch-Site header, supported in all major browsers since March 2023, with origin verification as a mandatory fallback for browsers that do not send it (csrf-owasp, "Fetch Metadata headers").
  - if the API is called only by your own JavaScript -> require a custom request header, which a plain cross-site form cannot add (csrf-owasp, "Disallowing simple requests").
  - if you rely on SameSite cookies -> Lax or Strict help, but the sheet calls SameSite defence in depth that "does not replace a proper CSRF defense in most deployments"; and do not scope the session cookie to the whole domain, or every subdomain shares it (csrf-owasp, "Introduction"; "Defense In Depth Techniques").
  - if any GET request changes state -> stop it; GET must not change state (csrf-owasp, "Introduction").
  - if the login form has no token -> login CSRF can sign a victim into the attacker's account, where they may then enter card details; protect it with a pre-session token, and replace the session after login (csrf-owasp, "Possible CSRF Vulnerabilities in Login Forms").
  - in every case -> an XSS flaw defeats every CSRF defence; see websec.injection-and-escape-hatches (csrf-owasp, "Introduction").
- skip when: [inferred] The API uses bearer tokens sent explicitly in a header rather than cookies, and nothing authenticates by cookie.
- story: The sheet's login-CSRF example: an attacker signs a shopper into the attacker's own account; the shopper then saves their card, and the attacker can buy with it later (csrf-owasp, "Possible CSRF Vulnerabilities in Login Forms").
- source: OWASP Cross-Site Request Forgery Prevention Cheat Sheet, section "Introduction" (also "Fetch Metadata headers", "Defense In Depth Techniques") [doc csrf-owasp]
- evidence: "Remember that Cross-Site Scripting (XSS) can defeat all CSRF mitigation techniques!"

### websec.content-security-policy
- phase: security
- ask: If an attacker manages to inject script into a page despite escaping, what stops the browser from running it; does the product send a Content Security Policy, and is it a strict one or a list of allowed domains?
- drives: The Content-Security-Policy header on every response; nonces or hashes for scripts; which third-party scripts the pages load; a report-only phase and a reporting endpoint; frame-ancestors against framing.
- branches:
  - if you are relying on escaping alone -> add CSP as a second layer: it does not stop the application containing vulnerabilities but makes them much harder to exploit (csp-owasp, "Context").
  - if you write a policy -> prefer a strict CSP, script-src with a per-response nonce or script hashes plus 'strict-dynamic', with object-src 'none' and base-uri 'none'; allow-lists of script domains are the older approach and easier to bypass (csp-owasp, "CSP Types (granular/allowlist based or strict)"; "CSP Sample Policies").
  - if you can set headers -> send the Content-Security-Policy header on all responses, not just the index page; the meta-tag form works for most of the XSS defence but cannot carry framing protection, sandboxing or reporting (csp-owasp, "Policy Delivery").
  - if you are not sure what the policy will break -> deliver it as Content-Security-Policy-Report-Only, which is not enforced but still reports violations to your endpoint (csp-owasp, "Policy Delivery"). [inferred: then switch to enforcing once the reports are clean]
  - if other sites might frame your pages (clickjacking) -> use the frame-ancestors directive, which has made X-Frame-Options obsolete (csp-owasp, "Context").
  - if pages use inline event handlers or inline scripts -> refactor them into scripts that carry a nonce or hash; the sheet has a section on refactoring inline code (csp-owasp, "CSP Sample Policies").
  - with payment pages -> CSP is the control the PCI card points to for keeping third-party scripts in check (see pay.card-data-scope).
- skip when: [inferred] An API that serves no HTML.
- story: The sheet's pointer to Google's research paper "CSP Is Dead, Long Live CSP!", which documented the weaknesses of allow-list policies and led to the strict, nonce-based approach (csp-owasp, "CSP Types (granular/allowlist based or strict)").
- source: OWASP Content Security Policy Cheat Sheet, section "CSP Types (granular/allowlist based or strict)" (also "Context", "Policy Delivery", "CSP Sample Policies") [doc csp-owasp]
- evidence: "current leading practice is to create a “Strict” CSP which is much easier to deploy and more secure as it is less likely to be bypassed"

### websec.which-fields-a-request-may-set
- phase: security
- ask: For each endpoint that creates or updates a record, which fields may the caller set, and for each endpoint that returns a record, which fields may the caller see; or does the code bind the whole request body to the model and return the whole model?
- drives: Input objects (DTOs or schemas) listing exactly the editable fields; output schemas listing exactly the readable fields; how the framework or ORM binds request bodies; review of create and update handlers.
- branches:
  - if a handler passes the request body straight into create or update -> an attacker can add fields the form never showed (isAdmin, role, owner, price) and the framework will set them; the problem is called mass assignment in Rails and Node, autobinding in Spring and ASP.NET MVC, and object injection in PHP (massassign-owasp, "Introduction").
  - if you need to bind input -> prefer dedicated input objects containing only the fields the caller may edit, or explicitly allow-list fields; do not rely on a block-list as the only protection, because a new or overlooked sensitive field slips through (massassign-owasp, "Introduction").
  - if an endpoint returns a whole object (a generic to_json of the model) -> it can expose properties the user should not read; cherry-pick the properties to return and keep responses to the minimum the endpoint needs (massassign-owasp-api3, "How To Prevent").
  - in every case -> the 2023 OWASP API list treats both directions as one problem, broken object property level authorisation, merging 2019's excessive data exposure and mass assignment; add schema-based response validation as an extra layer (massassign-owasp-api3, "Is the API Vulnerable?"; "How To Prevent").
  - if an AI assistant generated the CRUD handlers -> [inferred] check every create and update for whole-body binding and every read for whole-model serialisation; these are the patterns generated code reaches for first. Object-level checks (whose record is it) are in websec.object-ids-not-access.
- skip when: [inferred] Endpoints that accept no client data and return only public fields.
- story: GitHub, 2012: through mass assignment, a user was able to upload his public key to any organisation and so make changes in its repositories (massassign-owasp, "Introduction").
- source: OWASP Mass Assignment Cheat Sheet, section "Introduction" (also OWASP API3:2023, "How To Prevent") [doc massassign-owasp]
- evidence: "Prefer dedicated input objects, such as Data Transfer Objects (DTOs), containing only fields the caller may edit"

### websec.session-lifetime
- phase: security
- ask: Once a user is signed in, how long does the session last when idle and at most, does its ID change when the user's privileges change, what does logout actually invalidate, and which actions demand signing in again?
- drives: Idle and absolute timeouts enforced on the server; session ID regeneration at login and other privilege changes; server-side invalidation on logout and expiry; a logout control on every page; re-authentication before sensitive changes.
- branches:
  - if the session ID stays the same across login -> regenerate it after any privilege change, above all when an anonymous visitor signs in, or an attacker who planted an ID beforehand (session fixation) inherits the signed-in session (owasp-cs-session, "Session ID Life Cycle").
  - if sessions never expire -> set an idle timeout; the sheet's common ranges are 2–5 minutes for high-value applications and 15–30 minutes for low-risk ones (owasp-cs-session, "Session Expiration").
  - if an attacker keeps a stolen session busy -> the idle timeout will not stop them; also set an absolute timeout counted from when the session was created, for example 4 to 8 hours for an application used through an office day (owasp-cs-session, "Session Expiration").
  - if the timeout is tracked in the client (a timestamp in the token or a script) -> an attacker can extend it; enforce expiry on the server (owasp-cs-session, "Session Expiration").
  - if logout only deletes the cookie -> invalidate the session on the server too, and provide a visible logout control reachable from every page (owasp-cs-session, "Session Expiration").
  - before critical changes (password, email address, account recovery) or after sign-ins from a new device or suspicious address -> require the user to authenticate again (owasp-cs-session, "Reauthentication After Risk Events").
  - if the session lives in a cookie -> set Secure and HttpOnly, which the sheet calls mandatory (one keeps the ID off unencrypted connections, the other out of reach of scripts), and set SameSite explicitly to Strict (preferred) or Lax rather than relying on the browser's default, never None without Secure; leaving Domain unset sends the cookie only to the origin server (owasp-cs-session, "Cookies").
  - if the front end keeps tokens in localStorage or sessionStorage -> move them: the sheet says not to store authentication tokens, session IDs, JWTs, refresh tokens or any credential there, because any script running in the origin can read them and one XSS flaw discloses every token; use HttpOnly, Secure, SameSite=Strict cookies or a backend-for-frontend (owasp-cs-session, "The localStorage API").
  - if the product uses long-lived tokens instead of server sessions -> [inferred] the same questions apply to token lifetime and revocation; a token that cannot be revoked outlives a logout.
- skip when: [inferred] The product has no signed-in users.
- story: The sheet's reason for the absolute timeout: once a session is hijacked, the attacker can generate activity periodically to keep it alive, so only a hard limit from creation ends it (owasp-cs-session, "Session Expiration").
- source: OWASP Session Management Cheat Sheet, section "Session Expiration" (also "Session ID Life Cycle", "Reauthentication After Risk Events") [doc owasp-cs-session]
- evidence: "Session timeout management and expiration must be enforced server-side."

### websec.open-redirects
- phase: security
- ask: Wherever the product redirects or forwards to a destination taken from the request (?next=, ?returnUrl=, a "continue" link after login), what limits where it can send the user?
- drives: Which redirects take a destination from input; a server-side map of allowed destinations; local-only checks for return URLs; an allow-list checked with a real URL parser; an interstitial page for external links; authorisation on server-side forwards.
- branches:
  - if a redirect target comes from a parameter -> an attacker can send links on your real domain that land on a phishing site, which look more trustworthy because the server name is yours (redirect-owasp, "Introduction").
  - if you can avoid user-supplied destinations -> do; otherwise have the user pass a short name, ID or token that the server maps to the full URL, which gives the strongest protection (watch that the IDs cannot be enumerated) (redirect-owasp, "Preventing Unvalidated Redirects and Forwards").
  - if it is a return URL after login -> accept only local destinations, using the framework's helper for local URLs where one exists (redirect-owasp, "Preventing Unvalidated Redirects and Forwards").
  - if external destinations are needed -> parse the URL with a maintained parser, compare scheme, host and port against an explicit allow-list, reject embedded user info and ambiguous input, and never use prefix or suffix string matching, which misleading host names bypass (redirect-owasp, "Preventing Unvalidated Redirects and Forwards").
  - if a server-side forward routes to another handler -> it can pass an access-control check and then reach privileged functions; check authorisation for the destination too (redirect-owasp, "Introduction").
  - for extra safety -> send external redirects through a page that shows the destination and asks the user to click to continue (redirect-owasp, "Preventing Unvalidated Redirects and Forwards").
- skip when: [inferred] The product never redirects to a destination derived from a request.
- story: The sheet's opening scenario: a modified link on the real site's domain redirects to a malicious one, so a phishing page inherits the credibility of a URL that starts with your name (redirect-owasp, "Introduction").
- source: OWASP Unvalidated Redirects and Forwards Cheat Sheet, section "Preventing Unvalidated Redirects and Forwards" (also "Introduction") [doc redirect-owasp]
- evidence: "have the user provide short name, ID or token which is mapped server-side to a full target URL"

### websec.error-responses
- phase: security
- ask: When something unexpected fails in production, what does the caller see: a stack trace, a database error, a framework's debug page, or a generic message, while the details go to the server's logs?
- drives: One global error handler; the production configuration of the framework's error pages; status codes; a standard error body for APIs; what is logged on the server for each error.
- branches:
  - if exceptions reach the response -> they can disclose the technology stack and versions, file paths and SQL errors, and help an attacker find injection points (errors-owasp, "Context").
  - in every case -> configure a global error handler so that an unexpected error returns a generic response and the details are logged on the server for investigation, not returned to the user (errors-owasp, "Objective").
  - if the backend is an API -> use 5xx only for requests it cannot fulfil and put no implementation details in the body; RFC 7807 (now RFC 9457) problem details define a standard error document (errors-owasp, "Context"; the error shape itself is in microservices.error-contract).
  - for the logging side -> follow websec.logging-what-and-what-not (errors-owasp, "Context").
  - if the framework was set up from a development template -> [inferred] check that detailed error pages and debug toolbars are off in production, and give users a short reference they can quote to support so the logged details can be found.
- skip when: Never for anything exposed to users or the internet.
- story: The sheet's examples of what leaks: a Struts2 exception that names the framework and the Tomcat version in a 500 page, and a PHP warning that reveals the server's installation path next to a failing query (errors-owasp, "Context").
- source: OWASP Error Handling Cheat Sheet, section "Objective" (also "Context") [doc errors-owasp]
- evidence: "a generic response is returned by the application but the error details are logged server side for investigation, and not returned to the user"

### websec.third-party-scripts
- phase: security
- ask: For each script the product's pages load from another company (analytics, tag manager, chat widget, A/B testing, ads), what can it read and send, what happens if that company is compromised or changes the code, and which of them run on pages with sign-in or payment forms?
- drives: An inventory of third-party scripts per page; self-hosted copies or Subresource Integrity hashes; sandboxed iframes for widgets; a data layer that limits what tags can read; CSP sources; keeping such scripts off login and payment pages.
- branches:
  - in every case -> the single greatest risk is a compromise of the vendor's server and malicious code injected into the script you load; OWASP points to the 2018 Ticketmaster incident (thirdjs-owasp, "Major risks").
  - if a third-party script runs in your page -> it gets exactly the privileges the user has, like an XSS payload, and it is rarely reviewed before integration; testing done before production loses validity because the vendor's code can change at any time (thirdjs-owasp, "Major risks").
  - if the vendor's file is stable -> pin it with a Subresource Integrity hash, or mirror a reviewed copy on your own servers, so only code you reviewed runs (thirdjs-owasp, "Major risks"; "Security Defense Considerations").
  - if a widget can live outside your DOM -> put it in an iframe from a different domain, which works as a jail without direct access to your page or cookies, and talk to it with postMessage (thirdjs-owasp, "Security Defense Considerations").
  - if marketing tags need data -> expose only a server-controlled data layer, and do not let tags read URL parameters or form fields directly (thirdjs-owasp, "Security Defense Considerations").
  - if the page collects passwords or card details -> [inferred] load as few third-party scripts there as possible; this is the condition behind the PCI eligibility check in pay.card-data-scope, and CSP in websec.content-security-policy limits what can load.
- skip when: [inferred] Pages that load no script from any other origin.
- story: The sheet's own framing: three risks, losing control of changes to your client code, running arbitrary code on users' machines, and leaking sensitive information to third parties, with vendor compromise as the worst (thirdjs-owasp, "Major risks").
- source: OWASP Third Party JavaScript Management Cheat Sheet, section "Major risks" (also "Security Defense Considerations") [doc thirdjs-owasp]
- evidence: "The single greatest risk is a compromise of the third party JavaScript server, and the injection of malicious JavaScript into the original tag JavaScript."

### websec.jwt-verification
- phase: security
- ask: Where the product accepts JSON Web Tokens (its own sessions, a sign-in provider's ID tokens, service-to-service calls), does the verifier fix the algorithm, check issuer and audience, reject tokens meant for something else, and use strong keys?
- drives: The verification call and its allowed-algorithm list; one algorithm per key; HMAC key generation; iss, aud and typ checks; how kid and key URLs in headers are handled; which library is used.
- branches:
  - if the verifier lets the token's "alg" header choose the algorithm -> attackers have changed it to "none" so some libraries skipped the signature, or from RS256 to HS256 so the RSA public key was used as the HMAC secret (jwt-rfc8725, "2.1.").
  - in every case -> the library must let you list the allowed algorithms and must use no others, the header must match the algorithm actually used, and each key must be used with exactly one algorithm (jwt-rfc8725, "3.1.").
  - if tokens are signed with HMAC (HS256) -> the key needs real entropy; a human-memorable password as the key is open to offline brute force once an attacker holds one token (jwt-rfc8725, "2.2."; "3.5.").
  - if one issuer serves several apps or services -> tokens must carry an audience, and each recipient must reject tokens whose audience is missing or not its own; also validate the issuer (jwt-rfc8725, "3.9."; "3.8.").
  - if the product uses several kinds of JWT (access tokens, ID tokens, email-confirmation links) -> type them explicitly and give each kind validation rules the others cannot pass, so one cannot be substituted for another (jwt-rfc8725, "3.11."; "3.12.").
  - if headers name a key ("kid") or a key URL ("jku", "x5u") -> treat them as untrusted input: kid can carry SQL or LDAP injection into key lookup, and following an arbitrary key URL is server-side request forgery; match URLs to an allow-list (jwt-rfc8725, "3.10.").
  - if the token is a long-lived session -> [inferred] signature checks do not revoke it; see websec.session-lifetime for expiry and logout.
- skip when: [inferred] The product uses only server-side session IDs and accepts no JWTs.
- story: The RFC's own record of the attacks that led to it, including CVE-2015-9235, where an RS256 token re-labelled HS256 was checked using the RSA public key as the shared secret (jwt-rfc8725, "2.1.").
- source: IETF RFC 8725, "JSON Web Token Best Current Practices", section "3.1." (also 2.1, 2.2, 3.5, 3.8–3.12) [doc jwt-rfc8725]
- evidence: "Libraries MUST enable the caller to specify a supported set of algorithms and MUST NOT use any other algorithms when performing cryptographic operations."

### websec.graphql-limits
- phase: security
- ask: If the API is GraphQL, what limits how much work one request can ask for (nesting depth, list sizes, aliases, operations per batch, total cost); where is access checked (every field and object, including lookups by ID); and, when only your own apps call it, is the schema closed to strangers?
- drives: A maximum depth, with a smaller limit on nested lists; pagination with a capped page size on every list field; limits on aliases, top-level fields and operations per batch; weights per field and a per-client cost budget rather than a count of HTTP requests; timeouts per query and per resolver; authorisation in resolvers on both edges and nodes; introspection, GraphiQL, field suggestions and detailed errors off in production; trusted documents when only your own clients call the API.
- branches:
  - if rate limits count HTTP requests -> one request can hold many operations or ask for thousands of objects, so the count does not measure load; add limits in the business logic layer together with cost and batching limits (graphql-owasp; graphql-org).
  - if a list field has no maximum -> a caller can ask for `posts(first: 99999999)`; paginate every list field and cap the page size (graphql-owasp; graphql-org).
  - if types point at each other (album -> songs -> album) -> a query can nest as deep as the caller likes; set a maximum depth, and a smaller separate limit on nested lists, because nesting lists multiplies the data returned (graphql-owasp; graphql-org).
  - if one request can repeat a field under aliases or batch many operations -> an attacker can try many passwords or one-time codes, or list every user, in one network call that proxies, WAFs and rate limiters count once; cap aliases and batch size, and refuse batching on sensitive objects such as logins and code checks (graphql-owasp; graphql-org).
  - if some fields are expensive -> weight fields, reject queries above a maximum cost and deduct each query's cost from the client's budget; the sheet quotes Apollo's advice to first try to crash or slow staging with a nasty query to see whether you need this (graphql-owasp; graphql-org).
  - if only your own apps call the API -> use trusted documents: operations are registered at build time and the server runs only known document IDs; this cannot work for a public API, whose third-party operations are not known in advance (graphql-org).
  - if introspection is turned off -> the schema is still partly visible: field suggestions ("Did you mean ...") and guessed field names reveal it; turn off suggestions and detailed errors too, and rely on authorisation and trusted documents rather than hiding the schema (graphql-owasp; graphql-org).
  - if access is checked on the endpoint or the root query only -> check it in resolvers, on edges and on nodes; a schema with `node` or `nodes` fields can fetch any object by ID, whether or not that was intended (graphql-owasp).
- skip when: [inferred] The API is not GraphQL. For a GraphQL API used only by your own apps, trusted documents cover most of the demand limits at once; authorisation per field is never skipped.
- story: New Relic, 2018: a restricted user, who could not see the account's licence key in the app, added the `licenseKey` field inside `currentAccount` in a GraphQL query and got the key back, because the server did not check whether the caller was an admin; New Relic patched it to return null (graphql-detectify).
- source: OWASP GraphQL Cheat Sheet, section "Best Practices and Recommendations" (also "Common Attacks") [doc graphql-owasp]
- evidence: "HTTP request counts alone do not account for expensive queries or multiple operations in one request."

### websec.asvs-level
- phase: security
- ask: Which set of security requirements is the product held to: which OWASP ASVS level (1, 2 or 3), which chapters apply, and which security decisions are written down so the code can be checked against them; and when a customer asks how secure it is, what evidence can you show?
- drives: The target level now and when to move up; a trimmed copy (fork) of ASVS without chapters that do not apply; documented security decisions (allowed file types, permission rules, session timeouts, data sensitivity); tests for the requirements that can be automated; what to show customers and buyers (a verification report naming the ASVS version and level).
- branches:
  - if the product is early and holds little sensitive data -> start with Level 1: 70 of 345 requirements in 5.0.0, the first-layer defences against common attacks that need no other flaw to work; OWASP's example is an early-stage startup collecting limited sensitive data (asvs-what; asvs-v4).
  - if the product holds data customers care about, or sells to companies -> aim for Level 2: OWASP says most applications should strive for it, and complying means meeting all L1 and L2 requirements, about 70% of the standard (asvs-what).
  - if customers expect a bank's level of trust -> Level 3 adds the remaining defence-in-depth and hard-to-implement controls; OWASP's example is online banking (asvs-what).
  - if a chapter does not apply -> drop it: a machine-to-machine API skips the web frontend chapter, and a product without OAuth or WebRTC skips those; OWASP encourages a fork that starts from Level 1 (asvs-what).
  - if you have a checklist built on ASVS 4.0 -> 5.0.0 (May 2025) renumbered it: of 278 requirements in 4.0.3 only 11 are unchanged; cite requirements with the version, for example v5.0.0-1.2.5 (asvs-v4; asvs-what; asvs-front).
  - if a rule depends on your product (which file types may be uploaded, how long sessions last, who may see what) -> 5.0 requires the decision to be documented and the code checked against it; the decision can live in a document or in a shared library everyone must use (asvs-what).
  - if you plan to rely on scanners -> SAST and DAST tools find some basic technical issues but cannot verify business logic or access control requirements; write application-specific tests alongside your unit and integration tests (asvs-cert).
  - if you buy a penetration test -> prefer one with access to code and documentation, since OWASP calls testing without them inefficient and ineffective; the report should list every requirement checked, not only the failures (asvs-cert).
  - if someone offers "ASVS certification" -> OWASP certifies no vendors, verifiers or software, so be cautious of such claims (asvs-cert).
- skip when: [inferred] A prototype with no real users or data; read Level 1 before the first real user's data arrives.
- story: ASVS 4.0.3 put 128 of its 278 requirements (46%) at Level 1, a "minimum" described as not good enough for most applications; feedback said this discouraged adoption, so 5.0.0 rebuilt Level 1 around first-layer defences, 70 of 345 requirements (20%) (asvs-v4).
- source: OWASP ASVS 5.0.0, "What is the ASVS?", section "Application Security Verification Levels" [doc asvs-what]
- evidence: "Most applications should be striving to achieve this level of security."

### websec.oauth-sign-in
- phase: security
- ask: Where the product uses OAuth or OpenID Connect ("Sign in with Google/GitHub/Apple", or acting on a user's account at another service), does it use the authorization code flow with PKCE, register exact redirect URIs, protect the redirect against forged requests, keep access tokens to the narrowest scope, and never ask users for their password at the other service?
- drives: The flow (authorization code with PKCE, S256); the exact redirect URIs registered with each provider; state or nonce handling; which scopes are requested; where tokens are stored and whether refresh tokens rotate; the page that receives the authorization response (no third-party scripts or links, Referrer-Policy); handling several providers at once; which library is used.
- branches:
  - if redirect URIs are matched by pattern or prefix -> register and compare exact strings (the only exception is the port of a localhost redirect for native apps); pattern matching has been broken in the wild and lets an attacker receive codes and tokens (oauth-rfc9700, "2.1."; "4.1.").
  - if the app runs in a browser or on a phone (a public client) -> it must use PKCE; PKCE is recommended for server-side apps too, the challenge must be unique to each sign-in and bound to the user's browser, and S256 is currently the only method that does not expose the verifier (oauth-rfc9700, "2.1.1.").
  - if code or a tutorial uses the implicit flow (response_type=token) -> do not: tokens in the URL can leak and be replayed; use the authorization code flow, so access tokens never appear in URLs (oauth-rfc9700, "2.1.2.").
  - if the redirect could be triggered by another site -> the client must prevent CSRF: PKCE (when the provider supports it) or the OpenID Connect nonce does this, otherwise a one-time state value bound to the browser (oauth-rfc9700, "2.1.").
  - if the product offers several sign-in providers -> defend against mix-up attacks with the iss parameter (RFC 9207) or the ID token's iss claim, or else a distinct redirect URI per provider (oauth-rfc9700, "2.1.").
  - if the app collects users' passwords for the other service (the password grant) -> it must not; it exposes the credentials, trains users to type them in the wrong place, and does not work with two-factor sign-in (oauth-rfc9700, "2.4.").
  - if you request access to a user's account elsewhere -> ask for the minimum privileges, and resource servers must refuse tokens meant for a different audience; refresh tokens held by public clients must be sender-constrained or rotated (oauth-rfc9700, "2.3."; "2.2.2.").
  - if the page that receives the authorization response loads third-party resources or links -> codes and tokens can leak through the Referer header; keep that page free of them and send Referrer-Policy: no-referrer (oauth-rfc9700, "4.2.4.").
  - if the ID token is checked by hand -> [inferred] verify it like any JWT (algorithm, issuer, audience); see websec.jwt-verification.
- skip when: [inferred] The product has only its own email-and-password or passkey sign-in and calls no user-authorized APIs; it still applies the moment a "Sign in with ..." button is added.
- story: The RFC's own example: a client registered the redirect pattern https://*.somesite.example/*, and a naive matcher read the wildcard as "any character", so it also accepted https://attacker.example/.somesite.example, sending users' authorization codes to the attacker (oauth-rfc9700, "4.1.1.").
- source: IETF RFC 9700, "Best Current Practice for OAuth 2.0 Security", section "2.1." (also 2.1.1, 2.1.2, 2.2.2, 2.3, 2.4, 4.1, 4.2.4) [doc oauth-rfc9700]
- evidence: "authorization servers MUST utilize exact string matching except for port numbers in localhost redirection URIs of native apps"

### websec.reset-and-sign-in-links
- phase: security
- ask: When a user asks to reset a password (or signs in with a link sent by email), is the token random, long, stored safely, tied to one user, single-use and short-lived; is the link built from a trusted domain rather than the request; and what happens to the account's other sessions and recovery settings afterwards?
- drives: The token generator and length; how tokens are stored (hashed, like passwords) and when they expire; the configured base URL for links; rate limits on requests and on token guesses; the same message and timing whether or not the account exists; the reset page's Referrer-Policy; session invalidation and notification after the change.
- branches:
  - if someone requests a reset -> return the same message for existing and non-existing accounts, in the same time (follow the same code path instead of exiting early), and rate-limit per account so an attacker cannot flood the user's inbox with thousands of requests an hour (reset-owasp, "Forgot Password Service").
  - if the token is generated -> use a cryptographically secure random generator, make it long enough to resist guessing, link it to one user, store it like a password, invalidate it after use and let it expire; JWTs can replace random tokens but add their own risks (reset-owasp, "Methods").
  - if the email link is built from the incoming request -> do not use the Host header; hard-code the base URL or check it against a list of trusted domains, and use HTTPS (reset-owasp, "Methods").
  - if the user opens the link -> send Referrer-Policy: no-referrer on the reset page so the token does not leak to other sites, and rate-limit token guesses (reset-owasp, "Methods").
  - if the new password is set -> confirm it twice, apply the normal password policy, email the user that it changed (without the password), make them sign in through the usual login rather than signing them in automatically, and invalidate their other sessions or offer to (reset-owasp, "Forgot Password Service").
  - if the account may have been taken over -> a reset alone may not restore control: the attacker may keep a session or have changed recovery details and MFA; use recovery evidence set up earlier, do not restore superseded addresses, review recovery settings with the owner, and invalidate sessions and outstanding reset links (reset-owasp, "Forgot Password Service").
  - if a reset is requested -> do not lock or otherwise change the account until a valid token is presented; lockout here lets anyone deny access to a known username (reset-owasp, "Introduction"; "Account Lockout").
  - if users sign in with a link sent by email instead of a password -> [inferred] the link is a credential of the same strength as a reset token, so the same rules apply: random, single-use, short-lived, trusted base URL, no-referrer.
- skip when: [inferred] The product has no password and no email sign-in (only an outside identity provider); the provider's recovery flow then applies instead.
- story: The sheet's warning about recovery after a compromise: an attacker may still hold an active session or may already have changed the recovery address or MFA method, so resetting the password alone may not give the account back (reset-owasp, "Forgot Password Service").
- source: OWASP Forgot Password Cheat Sheet, section "Methods" (also "Introduction", "Forgot Password Service", "Account Lockout") [doc reset-owasp]
- evidence: "The URL should either be hard-coded, or validated against a list of trusted domains."

### websec.adding-mfa
- phase: security
- ask: If users can turn on a second factor, which factors are offered, does every way of signing in (web, API, mobile app) require it, when is it asked for again, how are one-time codes and authenticator seeds stored, and how does someone who loses the factor get back in without giving attackers a way around it?
- drives: The factors offered (authenticator app codes, passkeys, SMS as a restricted fallback); the sign-in paths that must check them; actions that require the factor again; code lifetime, attempt limits and storage; TOTP seed encryption and the replay check; recovery codes and the support process; notifications when a factor fails or changes; whether to buy MFA as a service.
- branches:
  - if you are choosing what to offer -> require some form of MFA for all users where you can, offer authenticator-app codes (TOTP), require MFA for administrators, have a secure way to reset it, and consider MFA as a service; two instances of the same factor (a password and a PIN) are not MFA (mfa-owasp, "Quick Recommendations"; "Introduction").
  - if the product has an API or a mobile app as well as the website -> every way of signing in must require MFA or have other protection; separate API logins and mobile apps are the commonly missed path (mfa-owasp, "Implementing MFA").
  - if a user changes the password or email, disables MFA, or becomes an administrator for the session -> ask for the second factor again (mfa-owasp, "Implementing MFA").
  - if the server sends one-time codes -> give them a short lifetime, make them single-use, limit attempts, invalidate on success, never log them, store them hashed only for short-term protection (a 6-digit code has about a million values), consider 8 digits, and replace the old code on resend (mfa-owasp, "Implementing MFA").
  - if you use authenticator apps -> the server keeps a long-lived seed that cannot be hashed: encrypt it (ideally with a KMS or HSM key), never send it back after enrolment, accept the current time step and at most one previous step, reject a code already accepted for that user, and make the user enrol a new seed after a breach, since a password change does not invalidate it (mfa-owasp, "Implementing MFA").
  - if a correct password is followed by a failed second factor -> offer another factor or MFA reset, and notify the user with time, browser and location, since the password may be compromised (mfa-owasp, "Implementing MFA").
  - if someone loses their factor -> give single-use recovery codes at setup, or several factors, or a rigorous support process to verify identity; whatever you choose must not become a way to bypass MFA (mfa-owasp, "Implementing MFA").
  - if a factor is being replaced (new phone, new app) -> require an existing enrolled factor first, do not rely on the session alone, apply risk checks, and notify the user by email or push (mfa-owasp, "Implementing MFA").
  - if passkeys serve as the second factor -> require user verification and check the user-verification flag on the server; a touch confirming presence is not a second factor (mfa-owasp, "Implementing MFA").
- skip when: [inferred] Sign-in is delegated entirely to an identity provider that enforces MFA; check its settings against this list instead.
- story: The sheet's case for MFA: weak, re-used or stolen passwords are the most common way accounts are compromised, and Microsoft's analysis suggests MFA would have stopped 99.9% of account compromises (mfa-owasp, "Advantages").
- source: OWASP Multifactor Authentication Cheat Sheet, section "Implementing MFA" (also "Introduction", "Advantages", "Quick Recommendations") [doc mfa-owasp]
- evidence: "Require reauthentication with an existing enrolled factor before allowing changes."
