# Establish the native Blood build boundary

Type: task
Label: wayfinder:task
Status: open
Blocked by: 04

## Question

Start from [What can pinned Blood substantiate on native Windows?](04-blood-evidence.md); a release description is not a local build.

Can an approved, pinned Blood toolchain actually compile and run the smallest relevant program on the target Windows host? Recover the original package if available; otherwise use only a disposable probe for the capability the decision needs. Check a known result and a discriminating failure, not just successful compilation.

Record tool provenance, exact revision, commands, host, output and missing capabilities. Keep a failed pin distinct from a working alternative and distinguish native execution from WSL or a cross-build. Obtain authorization before installing anything or changing the pin. This supplies evidence for a boundary decision, not a replacement scaffold.
