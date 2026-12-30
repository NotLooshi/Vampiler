# Which configurations can we promise to support?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 16, 18

## Question

Define a small versioned support matrix that a developer can rely on, starting with the local Windows workflow.

Build on [What is the smallest reversible route to shipping?](16-handoff.md) · [Which projects change the winner?](18-workloads.md).

## Comparison

For each proposed combination of host, runtime, package layout and project features, collect a clean install, edit, verified outcome, unsupported case, bypass, upgrade interruption and removal result. Compare a fresh workspace with an existing installation.

## Acceptance criteria

- [ ] Mark each row tested, limited, unsupported or unknown with evidence links, versions, CI coverage, fallback owner and last verification. Require separate evidence from platform studies before adding targets.
- [ ] Keep untested combinations outside the promise. Remove a support claim if the original tools cannot be restored or a clean environment cannot reproduce it.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
