# Can browser and integration workers share setup safely?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 28, 33

## Question

Determine which setup work is pure and which must be repeated for isolation.

Build on [Can coordinated admission protect responsiveness under pressure?](28-resources.md) · [How far can affected-test suggestions be trusted?](33-test-discovery.md).

## Comparison

Use a disposable local integration suite and a pinned browser runner such as Playwright. Vary workers, retries, fixture scope, cancellation, local server startup and coverage collection. Use synthetic identities only.

## Acceptance criteria

- [ ] Compare tests executed, state leakage, screenshots or traces where required, coverage, server ports, nested child lifetimes and cleanup. Include browser memory in synchronized totals.
- [ ] Never transfer credentials, live pages or writable fixtures between callers. Retain runner isolation on any observable difference or orphan.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
