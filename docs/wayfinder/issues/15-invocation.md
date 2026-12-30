# What should a vamp invocation promise?

Type: grilling
Label: wayfinder:grilling
Status: open
Blocked by: 06, 07

## Question

Distinguish [Where can concurrent Codex requests actually meet?](06-codex-boundary.md) from [What makes a finding safe to share?](07-safe-answer.md).

Should `vamp` be the primary terminal entry point, and what must a developer, Codex session or script receive for the same request? Compare one composite request against independent subscriptions. How do callers distinguish evidence, snapshot, uncertainty, supersession, fallback, verified completion and bypass without parsing a human story?

Which integration removes an actual launch or transfer relative to an explicit CLI? Consider conflicts, permissions, cancellation, output cost and exit semantics before committing to command spelling, protocol, editor integration or MCP. Absence on one PATH is not a distribution-name clearance.
