# What can pinned Blood substantiate on native Windows?

Type: research
Label: wayfinder:research
Status: resolved
Assignee: NotLooshi

## Question

For Anomaly Blood 0.0.26, what do the release, pinned source and standard library actually establish about native Windows distribution, building and running a local CLI, memory ownership and temporary allocation, filesystem access, process control and interop? Separate evidence for this pin from later development and source-level possibilities from working binaries.

Identify the smallest independent build check and which missing capability would force an adapter or explicit toolchain reconsideration. Record unavailable sources and unsupported claims rather than inferring success. No installation or migration.

## Answer

The original upstream-only finding follows. See the later [native Windows review](10-blood-build.md#answer) for local execution and its limits.

[Blood 0.0.26 on native Windows: release evidence and open gates](../research/blood-evidence.md) ties the experimental x64 archive to a successful upstream packaged-CLI check. The tag exposes scoped scratch, filesystem access, grouped streaming children and C interop; neither local builds nor cancellation under contention are verified. Reproduce the exit-37 check independently before testing grouped cleanup and early output alongside full verification. A reproducible native build failure with prerequisites met reopens the pin; a process-control gap warrants an adapter comparison.
