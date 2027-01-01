# Can an editor supply answers without another project copy?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 02, 21

## Question

Determine whether a cooperating editor can eliminate a second TypeScript program for a real caller.

Build on [Can a warm TypeScript project answer without a second index?](02-warm-owner.md) · [Can two dirty worktrees share a read safely?](21-workspace-views.md).

## Comparison

Compare an explicit reader, a supported editor protocol and an opt-in extension on the same project. Test an unsaved buffer, project reload, two clients and detaching the editor before delivery.

## Acceptance criteria

- [ ] Adapt the [bloody-tsc handover](../research/blood-typescript-tools.md). Change an unsaved buffer and a closed dependency during worker replacement. Delay an old reply until the new worker is serving. Compare with a fresh owner and reject obsolete delivery. Charge both workers' simultaneous memory and compare with a simple restart.
- [ ] Compare complete spans, diagnostics and revision attribution against an independent view. Count extra programs, copied buffers, round trips, input latency and retained bytes after disconnect.
- [ ] Keep editor diagnostics independent if completeness, access or snapshot identity is missing. Drop the extension if no meaningful work disappears.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
