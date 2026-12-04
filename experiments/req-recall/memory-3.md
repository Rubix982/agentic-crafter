# R-157 · Non-functional requirements (Sommerville), from memory

Written 2026-12-05 by Claude from memory, before reading the chapter.

Ian Sommerville, Software Engineering, 9th ed. (2011), ch. 4 "Requirements Engineering"
- NF1 Functional requirements describe what the system should do; non-functional requirements are constraints on the services or functions (timing, development process, standards) and often apply to the system as a whole.
- NF2 Non-functional requirements are often more critical than functional ones: failing one (e.g. reliability for an aircraft system) can make the whole system unusable.
- NF3 Classification: product requirements (usability, efficiency: performance and space, dependability, security), organisational requirements (environmental, operational, development process), and external requirements (regulatory, ethical, legislative: accounting, safety/security).
- NF4 Non-functional requirements are hard to verify when stated as vague goals ("the system should be easy to use"); write them quantitatively so they can be tested.
- NF5 Metrics table: speed (processed transactions/second, user/event response time, screen refresh time); size (megabytes, number of ROM chips); ease of use (training time, number of help frames); reliability (mean time to failure, probability of unavailability, rate of failure occurrence, availability); robustness (time to restart after failure, percentage of events causing failure, probability of data corruption on failure); portability (percentage of target-dependent statements, number of target systems).
- NF6 Non-functional requirements may conflict and interact (e.g. security vs usability, space vs performance) and can generate functional requirements.
