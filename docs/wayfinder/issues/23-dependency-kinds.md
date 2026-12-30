# Which dependencies should invalidate each answer?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 20, 21

## Question

Separate imports, facts read by a query and operations owed to a caller before choosing shared storage.

Build on [When do TypeScript, Node and Bun resolve the same import?](20-resolution.md) · [Can two dirty worktrees share a read safely?](21-workspace-views.md).

## Comparison

Trace an unchanged import list with a changed function body, a config-only resolution change, a missing file appearing and a cycle. Include one pure answer and one check that writes output.

For the dependency-boundary report, use a project with an explicit rule forbidding a runtime import across packages. Compare a direct violation, a permitted type-only reference, a re-export and an unresolved dynamic edge. Change the policy without editing any source. Check the project's independent rule implementation or a hand-reviewed fixture.

## Acceptance criteria

- [ ] For each violation identify the policy version, importing span, resolved path and violated rule. Distinguish an unknown edge from a clean result and withdraw obsolete findings after the policy changes.

- [ ] Draw the three paths from change to consumer. Compare affected answers to full recomputation. Count needless invalidations and missed dependencies, including negative lookups.
- [ ] Reject a model that skips required execution or presumes unchanged imports imply unchanged behavior. Retain separate dependency records wherever identity differs.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
