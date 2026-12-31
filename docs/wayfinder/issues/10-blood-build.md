# Establish the native Blood build boundary

Type: task
Label: wayfinder:task
Status: resolved
Assignee: NotLooshi
Blocked by: 04

## Question

Start from [What can pinned Blood substantiate on native Windows?](04-blood-evidence.md); a release description is not a local build.

Can an approved, pinned Blood toolchain actually compile and run the smallest relevant program on the target Windows host? Recover the original package if available; otherwise use only a disposable probe for the capability the decision needs. Check a known result and a discriminating failure, not just successful compilation.

Record tool provenance, exact revision, commands, host, output and missing capabilities. Keep a failed pin distinct from a working alternative and distinguish native execution from WSL or a cross-build. Obtain authorization before installing anything or changing the pin. This supplies evidence for a boundary decision, not a replacement scaffold.

## Comments

**Claimed for evidence review.** Reconcile the [isolated Windows probe](../../implementation/reference.md#what-the-probes-support) with the original prerequisite below. Check execution, the rejecting control, process cleanup and limitations before deciding what this host proves.

**Original prerequisite before review — verify the native host against the [pinned Windows requirements](../research/blood-evidence.md#what-upstream-exercised).** The user authorized project/test dependencies and the Blood 0.0.26 probe, not a pin change. Inventory the actual x64 compiler, linker and SDK/UCRT paths and versions, then verify the Windows archive against the recorded digest and locate its bundled store. Record any missing prerequisite as a provisioning gap, not a failed pin. If ready, the [first discriminating check](../research/blood-evidence.md#discriminating-checks-not-run) is native exit 37 plus one executed passing test and a rejecting control before process-control work. At the time of this prerequisite, local readiness and execution were unverified.

## Answer

**Blood 0.0.26 built and ran a disposable native program on one Windows x64 host.** It also supervised a grouped child through cancellation while a separate check finished. No original Vampiler package was available. This review checked existing receipts and did not rerun the probes.

### Native execution

Windows build 26100, MSVC 14.44.35207, SDK 10.0.26100.0 and [Clang and LLD 21.1.8](https://github.com/llvm/llvm-project/releases/tag/llvmorg-21.1.8) targeted `x86_64-pc-windows-msvc`. The [pinned archive](../research/blood-evidence.md#what-upstream-exercised) matched SHA-256 `99ce754484151e748bb0a02d67c5e2889c25ba56f1b1a805a28bc4d96d3f3cbb`. The executable reported 0.0.26, build `2be6ca2d`, store `33f2e756`. This identifies the packaged binary without claiming a source rebuild.

Raw extraction lacked the store selector. Missing LLVM and a setup error reading an environment key were corrected before testing. The [installation and fixture steps](../../../CONTRIBUTING.md#windows-native-preflight) use the packaged store. The installed selector agreed with the manifest and the executable, sysroot and sealed pack matched the archive.

| Operation | Recorded result |
|---|---|
| `blood --json build app.main -o app.exe` | Exit 0. Launching the executable directly returned 37. |
| `blood --json test src/main_tests.blood` | Native, one executed, zero cached, one pass, exit 0. |
| Same command changing only the expected value from 37 to 38 | Different evaluated revision, native, one executed, zero cached, one failure, exit 1. |

### What the supervisor demonstrated

One matched pair ran Node 20.14.0 with a Unicode filename, 256 KiB of stderr before a location frame and a grandchild that stayed alive. An independent three-case check ran in a separate Windows Job against pinned input. The observer checked process roles, creation identities and Job membership. External cleanup counted as failure.

- Whole capture returned the frame only after natural exit. The observer withheld it as obsolete. This path earns no cancellation credit.
- [Grouped streaming](https://github.com/anomalyco/blood/blob/5e39bf1df33b6f948a10ad29dc8060682bf0233d/std/sys/process/capture.blood#L382-L437) delivered the exact path, revision and location before exit. The observer then superseded the request. [Abort](https://github.com/anomalyco/blood/blob/5e39bf1df33b6f948a10ad29dc8060682bf0233d/std/sys/process/capture.blood#L736-L755) ended the child, grandchild and console host while the owner survived. The independent check returned identical pass/fail/pass output and expected exit 1 in both arms.

Two attempts remain failed. The first expected three members and found four, triggering cleanup. A separate diagnostic identified the console host, without establishing the earlier member's identity. A repeat stopped in cycle two when a termination timestamp was missing. The corrected observer waited for signaled process handles and owner-only membership within one shared two-second deadline.

One corrected three-revision series returned locations 2:3, 3:4 and 4:5 before exit. All nine descendants terminated within their respective deadlines, independent output stayed identical and every Job drained without intervention. Settled owner private bytes were 3,956,736 / 3,444,736 / 3,444,736 with 69 handles each. These snapshots establish neither peak usage nor long-run stability.

### Decision and limits

Keep Blood as a candidate for scoped supervision in [Which responsibilities should stay inside Blood?](39-blood-boundary.md). Retain direct execution as the bypass. Reopen on a digest mismatch, false pass, missing execution, stale frame, orphan, required external cleanup or changed independent result. Compare a narrow process adapter under the same obligations if a native limitation reproduces.

The fixture deliberately superseded after receipt. [Cancellation before delivery](08-real-trace.md), competing subscribers, a real project suite, other hosts and cross-session performance remain unproven. The [ownership decision](12-ownership.md) still needs cost, authority and reuse evidence.
