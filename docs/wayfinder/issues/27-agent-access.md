# Which client connection removes work across sessions?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 06, 15, 21

## Question

Compare an explicit terminal request with a persistent connection such as MCP without assuming that connection sharing implies shared checks.

Build on [Where can concurrent Codex requests actually meet?](06-codex-boundary.md) · [What should a vamp invocation promise?](15-invocation.md) · [Can two dirty worktrees share a read safely?](21-workspace-views.md).

## Comparison

Use offline scripted clients first. Compare bundled and split questions, background process lifetime, cancellation, reconnection and different permissions. Keep model and transport time separate from local service time.

## Acceptance criteria

- [ ] Count actual launches, tools exposed, payload bytes, duplicate operations and per-recipient results through disconnect. Identify every action outside Vampiler’s control. Reserve live confirmation for [V20](../../implementation/issues/V20.md).
- [ ] Retain the explicit command if a connection adds work or obscures authority. No live calls or claims of real session savings follow from the offline comparison.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
