# What does a Linux or container run really cost?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 05, 18

## Question

Establish Linux accounting and a credible comparison with native Windows without adding incompatible counters.

Build on [How can Windows account for the whole tool family?](05-windows-accounting.md) · [Which projects change the winner?](18-workloads.md).

## Comparison

Replay one identical controlled edit on Linux directly and inside a constrained container. Include a short-lived worker, shared pages, reclaim, swap and cancellation.

## Acceptance criteria

- [ ] Reconcile concurrent process PSS, cgroup charges and pressure stalls. Record kernel, filesystem, limits, helper membership and remaining uncertainty. Verify process-group cleanup and the same recipient outcomes.
- [ ] Withhold portability and savings claims when the workload, hierarchy or pressure differs. Keep separate totals for process attribution and host impact.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
