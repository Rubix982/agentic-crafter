# E-038 questions (written after variants.md and synonyms.json were frozen, before any search was run)

Each line: id | question in a founder's words | expected card IDs (chosen from knowledge of the cards, not from search results).
Limitation: the author also wrote most of the expected cards, so wording may lean toward card vocabulary despite the attempt to write as a non-specialist.

Q1 | Someone keeps requesting signup codes to weird foreign numbers and our text message bill jumped overnight | websec.sms-pumping, cost.budget-is-not-a-cap
Q2 | Our database was left open and some customer emails may have been seen, who do we have to tell and how fast | privacy.breach-72-hours
Q3 | We put several companies' data in the same tables, how do we make sure one company never sees another company's records | saas.isolation-not-auth
Q4 | When a user clicks pay and the network hiccups, could we end up charging them twice | pay.idempotency-keys, ddia.retry-twice
Q5 | Stripe says it called our endpoint but we never recorded the order | pay.webhook-events
Q6 | Our cloud bill was huge after a bug looped all weekend, can we set a hard limit on spending | cost.budget-is-not-a-cap
Q7 | The site went down because the HTTPS certificate ran out | tls.automate-certificate-renewal
Q8 | After we added a CDN one user saw another user's account page | http.personal-responses-not-shared
Q9 | The coding assistant told me to install a library I can't find anywhere online | deps.invented-packages
Q10 | We have dozens of on/off switches in the code from old experiments and nobody knows which are safe to remove | flags.kinds-and-removal
Q11 | We need to rename a column in a busy table without the app breaking during the deploy | migrate.expand-contract, hpm.blocking-schema-changes
Q12 | Customers in other countries say their appointments show up an hour off | time.instants-and-zones
Q13 | Our nightly invoice job ran twice last week and on another night it didn't run at all | cron.scheduled-jobs
Q14 | Our secret key got pushed to GitHub by mistake | websec.secrets-out-of-code
Q15 | What rules should our sign up form enforce for passwords | websec.password-rules-and-passkeys
Q16 | Our homework app might be used by eleven year olds, what changes for us | privacy.children-and-age-checks
Q17 | Apple rejected our iPhone app because people can't remove their account | appstore.rules-that-shape-design
Q18 | Japanese users say their names get cut off and the plural messages look wrong | webq.text-for-many-languages
Q19 | People upload PDFs and images, can a malicious file attack other users when we show it | websec.serving-user-files, websec.file-uploads
Q20 | Our search box doesn't find running when someone types run, and it is slow on big tables | search.keyword-search-in-product
