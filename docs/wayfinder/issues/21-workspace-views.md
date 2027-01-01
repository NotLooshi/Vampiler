# Can two dirty worktrees share a read safely?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 03, 07

## Question

Find the smallest unit of evidence that can cross worktrees while protecting uncommitted edits and access rights.

Build on [Can Windows prove freshness without another directory walk?](03-windows-freshness.md) · [What makes a finding safe to share?](07-safe-answer.md).

## Comparison

Use the same commit with different file bytes, generated inputs, root settings and permissions. Race a rename, branch change, dropped notification and observer restart against publication. Compare a controlled writer, isolated view and fresh reconciliation.

## Acceptance criteria

- [ ] Test in-place writes and replacement separately against a [hard-linked package and independent copy](../research/blood-package-tools.md#local-counterexamples) in disposable roots. Verify both views after each operation. A distinct path alone cannot establish independent bytes.
- [ ] Log which version each recipient could observe, the cost of acquiring it, writer delay, and every invalidation or refusal. Include an identical-content case where disclosure rights differ.
- [ ] Reject even transient cross-delivery. If a coherent view cannot be established, narrow support to controlled inputs and decline overlapping pins.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
