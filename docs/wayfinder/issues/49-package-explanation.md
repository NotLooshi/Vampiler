# Can Gush explain one installed dependency without another tree walk?

Type: research
Label: wayfinder:research
Status: open
Blocked by: 19, 20

## Question

A developer sees two copies of the same package at the same version. Can we explain which dependency chain placed the copy their importer uses, without asking the installer to rebuild its view?

Build on [Can we avoid repeating package discovery after installation?](19-checkout.md) and [When do TypeScript, Node and Bun resolve the same import?](20-resolution.md). Read the [Gush source review](../research/blood-package-tools.md) before choosing the interface.

## Comparison

On a supported host with a separately provided Gush 0.2.1 executable, use an inert, local fixture with a hoisted dependency and a nested copy. Record a hand-checked chain and fresh Node resolution from each importer. Compare the project's own explanation with a fresh `gush why <pkg> --json` invocation and reuse of a previously captured explanation. Inspect `gush ls --all --json` as a weaker control. Never install, run package scripts or change the project's manager. Keep Windows support unverified in the absence of a native run.

## Acceptance criteria

- [ ] Return the requested package, its project-relative location and the parent chain for the correct instance. Test a linked workspace and a cycle. With ambiguous locations, missing permissions or an unavailable helper, decline attribution and show the original command. Keep raw JSON and absolute paths private.
- [ ] Change only an export target, then retarget a workspace link without changing the version. Compare each answer with the fresh resolver and package-manager view. An unchanged placement can coexist with a changed import target. Reject stale attribution, including after restoration.
- [ ] Issue a second request. Count actual directory walks, manifest reads, launches and bytes retained. Charge JSON parsing, freshness checks, first answer, peak and idle memory and recovery. Verify unchanged fixture contents. Reject the integration if no work disappears or a native manager explanation is as cheap and complete.
- [ ] Follow the [evidence checklist](../README.md#evidence-checklist). Record the executable revision and host, failures and bypass. This decision covers one read-only explanation. Bundling or copying upstream code requires a separate licence review.

[Research queue](../README.md) · [Product roadmap](../../roadmap.md)
