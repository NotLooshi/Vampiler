# Which responsibilities should stay inside Blood?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 10, 12

## Question

Find where native ownership, temporary allocation and streaming improve a real request and where a narrow adapter is safer.

Build on [Establish the native Blood build boundary](10-blood-build.md) · [Who owns each fact, and which representations can disappear?](12-ownership.md).

## Comparison

Compare Blood supervision with direct child execution on the same reader. Exercise bounded output, Unicode paths, slow consumers, cancellation, partial frames, crashes and toolchain version mismatch.

## Acceptance criteria

- [ ] Account for each buffer owner, copy, startup, retained handle, queue and error. Verify native builds from clean inputs and distinguish watchdog cleanup from native cleanup.
- [ ] Keep Blood as the core. Isolate only a demonstrated gap behind the smallest boundary. Require a separate compatibility decision before changing the pin.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the decision, the limits of the evidence and the next step here. Link a sanitized report or a reproducible negative result.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
