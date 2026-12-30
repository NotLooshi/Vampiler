# Can lint and format checks share source processing?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 18, 20

## Question

Find a supported subset where repeated reads, tokenization or parsing can be removed.

Build on [Which projects change the winner?](18-workloads.md) · [When do TypeScript, Node and Bun resolve the same import?](20-resolution.md).

## Comparison

Compare the project’s configured lint and formatting commands with one read feeding compatible passes. Include typed rules, ignore files, comments, plugin configuration, suppressed diagnostics and an explicit fix request.

## Acceptance criteria

- [ ] Check diagnostic locations, ordering, exact formatted bytes, second-pass stability and write counts. Attribute extra parsing by tools that cannot consume shared inputs.
- [ ] Share only demonstrably compatible inputs. Keep fixes and arbitrary plugin effects isolated. Reject a faster path that silently omits a rule or changes output.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
