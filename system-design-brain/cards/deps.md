# Dependencies: choosing, installing and watching packages

Sources, fetched 2026-12-04, cited as whole documents:
- deps-hallucination: Joseph Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs" (arXiv 2406.10279 v3, March 2025; USENIX Security 2025).
- deps-cox: Russ Cox, "Our Software Dependency Problem" (January 2019).
- deps-npm-ci: npm documentation, "npm ci" (CLI v10).
- deps-pip-secure: pip documentation, "Secure installs" (v26.3).
- deps-nvd-xz: NIST National Vulnerability Database, CVE-2024-3094 (xz), published 29 March 2024.

Licence texts, fetched 2026-12-05, cited as whole documents (added R-169): lic-agpl3: GNU Affero General Public License v3 (SPDX licence list copy; gnu.org timed out); lic-gpl3: GNU General Public License v3 (SPDX copy); lic-apache2: Apache License 2.0 (apache.org); lic-mit: the MIT License (Open Source Initiative). The GNU licence FAQ was not reachable (gnu.org timed out) and is not used.

Build provenance and signed artifacts are in the bsrs.* cards; pinning CI actions is in gha.pin-and-least-privilege.

### deps.invented-packages
- phase: security
- ask: When a model writes code that imports or installs a package, has anyone checked that the package exists, is the one intended, and has a real history, before it is installed on a laptop or in CI?
- drives: A check of every new dependency name against the registry before install; whether agents may run install commands on their own; an allowlist or internal mirror for larger teams; review of lockfile changes in pull requests.
- branches:
  - if generated code adds a dependency -> treat the name as unverified: across 16 models and 576,000 code samples, 19.7% of the 2.23 million packages referenced did not exist, at least 5.2% for commercial models and 21.7% for open-source ones (deps-hallucination).
  - if you hope the invented names are random and so harmless -> they are not: 43% of invented packages came back in all 10 repeats of the same prompt and 58% came back more than once, so an attacker can register a name models keep suggesting and wait (deps-hallucination).
  - if the language is JavaScript -> expect more invented names than in Python (15.8% on average for Python against 21.3% for JavaScript in deps-hallucination).
  - if the model runs at a high temperature -> the rate climbs, sharply at the top of the range (deps-hallucination).
  - if you want the model to check itself -> the stronger models in the study detected their own invented packages with accuracy above 75%, and combining mitigations cut the rate by 85% and 64% for two open models; that reduces the problem but does not end it, so the registry check stays (deps-hallucination).
- skip when: Never for code that will be installed; skip only for pseudocode that nobody runs.
- story: The paper counts 205,474 unique non-existent package names produced by the models it tested, each a name an attacker could publish under (deps-hallucination).
- source: Spracklen et al., "We Have a Package for You!", arXiv 2406.10279, sections 5.1 and 5.3 [doc deps-hallucination]
- evidence: "43% of hallucinated packages were repeated in all 10 queries"

### deps.inspect-before-adopting
- phase: security
- ask: Before a new package becomes a dependency, has someone looked at it the way they would look at a person being hired: its design, tests, maintenance, users, security record, licence and its own dependencies; and is there a case for a few lines of copied code instead?
- drives: A short checklist applied to each new direct dependency; the number of dependencies; which ones are isolated from sensitive data or the network; licences allowed in the product.
- branches:
  - if a package is being added -> inspect it first: documentation and API design, code quality, whether tests exist and pass, how long and by how many people it has been maintained, how widely it is used, its history in the vulnerability database, its licence, and what it pulls in (deps-cox).
  - if the package is tiny -> remember left-pad: an 8-line function whose deletion from the registry broke builds that included Babel, Ember and React; "a little copying is better than a little dependency" (deps-cox).
  - if it will process untrusted input or the dependency looks risky -> isolate it (a separate process or sandbox) or avoid it, as Cox's team did with a regular-expression library for Google Code Search (deps-cox).
  - if it has no clear licence -> it cannot safely ship in the product; a surprising fraction of projects on GitHub have none (deps-cox).
  - if the model chose the package -> [inferred] apply the same inspection; the model picked a name, it did not check references.
- skip when: [inferred] Throwaway scripts; development tools that never touch production data still deserve a glance at maintenance and usage.
- story: Equifax, 2017: a fixed Apache Struts was released on 7 March; scans on 9 and 15 March missed a group of public servers; attackers used the flaw from 13 May, took data on 148 million people over two months, and the breach was noticed on 29 July (deps-cox).
- source: Cox, "Our Software Dependency Problem", sections "Inspect the dependency" and "Watch your dependencies" [doc deps-cox]
- evidence: "You would not hire a software developer you’ve never heard of and know nothing about."

### deps.install-what-you-reviewed
- phase: operate
- ask: Do CI and production install exactly the dependency versions (and bytes) that were tested, from a committed lockfile, and does someone keep track of which versions are running so a fix can be applied in days rather than months?
- drives: A committed lockfile; frozen installs in CI and deploys; hashes for every package where the tool supports them; an inventory of versions running in production; a routine for small, frequent upgrades.
- branches:
  - if CI runs a normal install -> it may resolve different versions from the ones tested; use the frozen install: `npm ci` exits with an error when the lockfile and package.json disagree and never writes either file (deps-npm-ci).
  - if the project is Python -> use pip's hash-checking mode: every requirement pinned with == and given a hash, and an error for any dependency not spelled out (deps-pip-secure).
  - if someone republishes a version you already use -> recorded hashes stop the silent swap; that is why the event-stream attacker had to publish a new version, 3.3.6, rather than alter 3.3.5 (deps-cox).
  - if a release archive is not the same as the public source -> checking the repository is not enough: the xz backdoor sat in the upstream release tarballs from version 5.6.0, and the build extracted a prebuilt object from a disguised test file (deps-nvd-xz).
  - if a vulnerability is announced -> you need to know where the affected version runs in production, not only what the build used; upgrade in small, frequent steps so the urgent one is not also a large one (deps-cox).
- skip when: [inferred] Never for code deployed to users; a solo prototype can wait until it has a CI pipeline.
- story: CVE-2024-3094: malicious code in xz's release tarballs modified the liblzma library, so any software linked against it could have its data intercepted; rated 10.0 (deps-nvd-xz).
- source: npm documentation, "npm ci" [doc deps-npm-ci]
- evidence: "installs are essentially frozen"

### deps.licence-obligations
- phase: security
- ask: Which licences do the product's dependencies carry, and what does each oblige you to do given how the product reaches people: installed or downloaded copies (an app, a binary, a container image you hand over), a hosted service people use over a network, or internal use only?
- drives: An allowed-licence list checked when a dependency is added; a notices file or screen shipped with the product; whether copyleft code may be modified, and where; how the product is delivered.
- branches:
  - if a dependency is MIT-licensed -> the copyright notice and permission notice must be included in all copies or substantial portions of the software, so ship them with the product (lic-mit).
  - if a dependency is Apache 2.0 and you distribute it -> give recipients a copy of the licence, mark files you changed, keep its copyright, patent, trademark and attribution notices, and carry the attribution notices of its NOTICE file if it has one (in your own NOTICE file, the documentation or a display); the licence grants no trademark rights (lic-apache2).
  - if you might ever sue over patents -> the Apache 2.0 patent licence from contributors terminates for anyone who starts patent litigation alleging the work infringes (lic-apache2).
  - if GPL v3 code is in something you convey (an app, a binary or a device that others receive a copy of) -> the whole work must be licensed under the GPL to anyone who gets a copy, and object code must come with the Corresponding Source by one of the ways section 6 lists (lic-gpl3).
  - if GPL v3 code only runs on your own servers -> running and modifying copies you do not convey carries no conditions, and mere interaction with users over a network, with no transfer of a copy, is not conveying (lic-gpl3).
  - if AGPL v3 code is modified and users reach it over a network -> the modified version must prominently offer those users its Corresponding Source, at no charge, from a network server (lic-agpl3, section 13).
  - if you are unsure whether embedding or linking an AGPL or GPL library in your service counts as modifying or conveying it -> [inferred] treat it as needing a lawyer's answer before the dependency is adopted, not after launch; the texts define the terms but not every combination.
  - if a dependency has no licence -> it cannot safely ship (deps.inspect-before-adopting).
- skip when: [inferred] Never for code that ships or serves customers; internal scripts only need the no-licence check.
- story: The AGPL's own preamble gives its reason: "The GNU General Public License permits making a modified version and letting the public access it on a server without ever releasing its source code to the public", and the AGPL requires the operator of a network server to provide the modified source to that server's users (lic-agpl3; the GPL's definition of conveying is in lic-gpl3, section 0).
- source: GNU Affero General Public License v3, section "13. Remote Network Interaction" (also section 0) [doc lic-agpl3]
- evidence: "your modified version must prominently offer all users interacting with it remotely through a computer network (if your version supports such interaction) an opportunity to receive the Corresponding Source of your version"

