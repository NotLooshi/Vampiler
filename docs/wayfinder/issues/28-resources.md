# Can coordinated admission protect responsiveness under pressure?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 14, 18

## Question

Find whether a common CPU, I/O and memory budget improves the developer’s experience beyond each tool’s own worker limits.

Build on [Which work may overlap, wait or be cancelled?](14-contention.md) · [Which projects change the winner?](18-workloads.md).

## Comparison

Compare direct tools with tuned worker limits, admission alone and shared pure work. Mix editing, a long check, unrelated worktrees, nested workers and a burst of cancellations. Include a slow output consumer.

## Acceptance criteria

- [ ] Record queue age, service, eligible dispatch opportunities, interactive delay, final drain, throughput, memory pressure and orphan cleanup. Preserve failures and timeouts.
- [ ] Reject indefinite overtaking, interference with unrelated work or faster suggestions that hide missed checks. Choose the simplest policy that meets the declared limits.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
