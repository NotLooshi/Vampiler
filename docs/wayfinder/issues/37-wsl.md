# Does a Windows and WSL split save anything?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 36, 21

## Question

Find out whether the editor, repository and execution owner should stay on one side of the host and guest boundary.

Build on [What does a Linux or container run really cost?](36-linux.md) · [Can two dirty worktrees share a read safely?](21-workspace-views.md).

## Comparison

Compare native Windows, Linux-backed WSL files and a Windows-mounted checkout serving the same edit. Include case-only rename, lost events, path translation, client disconnect and guest idle.

## Acceptance criteria

- [ ] Record guest faults and reclaim alongside host VM charges, watcher behavior, IPC bytes, path identity and latency. Identify overlapping counters and helper processes.
- [ ] Keep a single-side workflow if crossing adds more work than it saves. Reject lost invalidation and never add guest residency to an inclusive host total.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
