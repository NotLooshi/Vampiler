# How can Windows account for the whole tool family?

Type: research
Label: wayfinder:research
Status: resolved
Assignee: NotLooshi

## Question

Which native Windows observations can distinguish aggregate physical footprint, private commit, shared pages, memory-time, CPU, I/O and pressure across concurrent jobs, existing helpers and an idle service? Where do job membership, short-lived processes, privileges, shared mappings and sampling defeat exact attribution?

Use Microsoft primary sources to define a defensible paired measurement and bounds, including what cannot be compared to the brief’s Linux PSS. Specify a counterexample that catches double counting or shifting memory out of the measured family. No host-wide trace or process inventory.

## Answer

[Windows family accounting: what the counters can prove](../research/windows-accounting.md) distinguishes cumulative job CPU/I/O (including exited workers) from sampled private commit and residency. Count declared outside helpers once through idle. Private and total working-set sums bracket distinct pageable residency only under simultaneous, complete accounting assumptions; sequential sweeps yield estimates, not Linux PSS or true peak bounds. The paired controls test shared views and moving a buffer to an existing helper.
