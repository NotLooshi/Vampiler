# Can a developer explain a slow result without exposing their project?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 15, 05

## Question

Define the smallest local diagnostic report that distinguishes repeated work, necessary checks and time waiting.

Build on [What should a vamp invocation promise?](15-invocation.md) · [How can Windows account for the whole tool family?](05-windows-accounting.md).

## Comparison

Compare a normal request and opt-in diagnostics for a stale answer refusal, cancelled client, expensive fallback and a slow check. Use synthetic paths and sensitive markers to test disclosure.

## Acceptance criteria

- [ ] Check that a reader can identify the target, decision, uncertainty, timing, memory scope and next action. Measure observer overhead and inspect every emitted field, including errors and nested logs.
- [ ] Keep detail local and opt-in. Reject reports exposing source, credentials, paths or another client’s data. Disable counters whose cost or ambiguity obscures the result.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
