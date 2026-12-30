# When should reusable state stop existing?

Type: grilling
Label: wayfinder:grilling
Status: open
Blocked by: 09, 17

## Question

Use [Measure when reuse costs more than reconstruction](17-reuse-crossover.md) to price evidence and maintenance between requests.

Use the same workload and budgets as [Which measured cost should disappear first?](09-first-cost.md); do not infer lifetime from the degree of integration.

Holding the requested answer and semantic work constant, compare an efficient one-shot process, on-demand read-only disk state, an on-demand workspace service and a hybrid. Can overlapping clients share only the in-flight computation and retain nothing afterwards?

At what observed reuse rate do startup, revalidation, idle memory-time, page cache and maintenance pay back? Include marginal workspaces, stale readers, cancellation, compaction peaks, corruption, crash and restart. What is released on the last reader, on pressure and at idle? A faster warm query alone does not justify residency.
