# Can Blood's query types describe one import answer?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 10, 23

## Question

Can the public types in [Blood's compiler study](../research/blood-compiler.md#what-vampiler-could-reuse) save us from maintaining a second representation of what a TypeScript reader observed?

Build on [Establish the native Blood build boundary](10-blood-build.md) and [Which dependencies should invalidate each answer?](23-dependency-kinds.md).

## Comparison

Take one resolved import with a missing higher-priority candidate. Compare the reader's own record with a mapping to pinned `blood_core` public types. Start on paper. Stop at the first required fake compiler phase, lost observation or dependency on compiler internals. If the mapping survives, round-trip it in a disposable native fixture. Use fresh resolution as the oracle.

## Acceptance criteria

- [ ] Show the caller, revision, resolver settings, failed lookup, target and exact span before and after creating the nearer file. A missing observation must force fresh work. Reject a record from a different worktree.
- [ ] Identify what code or retained data disappears. Charge conversion time, retained bytes and dependency footprint. Prefer the reader record if the mapping loses meaning or merely duplicates it.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Report a reusable type, a design lesson only or a rejection, with the deciding example.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
