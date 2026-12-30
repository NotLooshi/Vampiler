# Can Windows prove freshness without another directory walk?

Type: research
Label: wayfinder:research
Status: resolved
Assignee: NotLooshi

## Question

On native Windows, what evidence can a normal local process obtain from notifications, file identities, metadata and the NTFS change journal? What can each prove about a snapshot after silence, overflow, restart or journal loss? Separate supported filesystems and privileges from assumptions.

Trace a rename, a new file satisfying a negative lookup and two dirty worktrees. Identify the minimum safe reconciliation when observations are incomplete, the race with an edit during analysis, and a negative control that would expose a stale answer. Use Microsoft’s documented contracts, not proposed implementation code.

## Answer

[Windows freshness: what survives a missed edit?](../research/windows-freshness.md) distinguishes change evidence from snapshot consistency and authorization. A retained, readable journal can narrow recovery, but NTFS coalesces writes and unprivileged coverage is not assured. After a gap, recheck uncertain content and failed lookups; enumerate where membership is unknown. Neither a quiet watcher nor a live walk proves one coherent revision. The proposed test separates a rename that satisfies a miss in one dirty root from an unchanged second root.
