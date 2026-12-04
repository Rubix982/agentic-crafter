# R-164 · Iron Cross (Clean Agile) and Brooks's law (MMM ch. 2), from memory

Written 2026-12-05 by Claude from memory, before reading the chapters.

IC1 Clean Agile (Robert C. Martin, 2019): the Iron Cross of project management: good, fast, cheap, done — pick any three; you can't have all four.
IC2 A good manager drives a project to a "good enough" result by adjusting the four attributes, not by demanding all four; Agile gives the data to do this.
IC3 Agile's purpose is to produce data early: each iteration's measured output (velocity, burn-down chart) shows the real completion date; this kills hope, which is the project killer.
IC4 The date is usually fixed by business reasons; changing schedule is rarely possible; adding staff makes things worse at first (Brooks's law); quality cannot be lowered without slowing everything; so scope is the usual lever.
IC5 Martin's line: "Hope is the project killer" and Agile aims to destroy hope early, replacing it with data.
MM1 The Mythical Man-Month ch. 2 (Brooks, 1975): more software projects have gone awry for lack of calendar time than all other causes combined.
MM2 Causes: estimating techniques are poorly developed and assume all will go well (optimism, "all programmers are optimists"); they confuse effort with progress, assuming men and months are interchangeable; managers lack the "courteous stubbornness" to defend estimates (gutless estimating); progress is poorly monitored; when slippage is recognised, the response is to add manpower — like dousing a fire with gasoline — "regenerative schedule disaster".
MM3 Men and months are interchangeable only when a task can be partitioned among workers with no communication; sequential tasks don't speed up ("bearing a child takes nine months no matter how many women are assigned"); added people bring training cost and intercommunication cost, n(n-1)/2 channels.
MM4 Rule of thumb for scheduling: 1/3 planning, 1/6 coding, 1/4 component test and early system test, 1/4 system test with all components in hand.
MM5 Brooks's law: "Adding manpower to a late software project makes it later."
MM6 The worked example: a 12 man-month task given to 3 men for 4 months, with milestones each month; when the first milestone slips, adding people (e.g. 2 more men) makes it worse because of training and repartitioning; the alternatives are to reschedule or trim the task.
