# R-058 · Choosing and installing dependencies, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Spracklen et al., "We Have a Package for You!" (arXiv 2406.10279; USENIX Security 2025)
- PH1 16 code models tested on Python and JavaScript, about 576,000 code samples.
- PH2 Average share of recommended packages that do not exist: about 19.7%; commercial models about 5.2%, open-source models about 21.7%.
- PH3 205,474 unique invented package names.
- PH4 Many invented names recur when the same prompt is re-run (a majority repeat at least once in 10 runs), which is what makes registering them an attack ("slopsquatting").
- PH5 Mitigations tested (retrieval, self-refinement, fine-tuning) reduce the rate but do not remove it.

Russ Cox, "Our Software Dependency Problem" (2019)
- RC1 Adding a dependency hands part of your program, and your trust, to strangers; the cost of using code is now near zero but the risk is not.
- RC2 Inspect before adopting: design, code quality, testing, debugging, maintenance, usage, security record, licensing, and its own dependencies.
- RC3 After adopting: isolate it, keep checking it (upgrades, vulnerabilities), and consider avoiding it if a small amount of code would do.
- RC4 Cites left-pad (2016), event-stream (2018) and Equifax/Apache Struts (2017).

npm and pip documentation
- NPM1 `npm ci` installs exactly what package-lock.json says, errors if package.json and the lock disagree, removes node_modules first, never writes the lock.
- PIP1 pip hash-checking mode (`--require-hashes`) requires every package pinned with == and carrying a hash; it is turned on automatically when any requirement has a hash.

NVD, CVE-2024-3094
- XZ1 Malicious code in the upstream release tarballs of xz 5.6.0 and 5.6.1 (not in the git repository), injected at build time into liblzma; could affect sshd through systemd; CVSS 10.0; found March 2024 by Andres Freund.
