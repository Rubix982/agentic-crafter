# R-086 · Serving user-uploaded files, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Google Online Security Blog, "Content hosting for the modern web" (Michal Zalewski, 2012)
- UC1 Hosting user-supplied files on the application's own domain is dangerous because browsers may interpret them (content sniffing, plugins) as HTML or script that runs with the application's origin; Google moved such content to separate "sandbox" domains such as googleusercontent.com.
- UC2 Even a separate domain has limits; the post discusses per-file or per-user subdomains and signed, short-lived URLs for private content.

MDN
- UC3 X-Content-Type-Options: nosniff tells browsers not to guess the type and to follow the declared Content-Type; with it, scripts and stylesheets with the wrong type are blocked.
- UC4 Content-Disposition: attachment makes the browser download the file instead of displaying it, optionally with a filename.

AWS, sharing objects with presigned URLs
- UC5 A presigned URL grants time-limited access to an object using the signer's permissions; anyone who has the URL can use it until it expires; the maximum lifetime is 7 days with Signature Version 4, and a URL signed with temporary credentials stops working when those credentials expire.
