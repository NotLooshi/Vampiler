# From one edit to a shared development workflow

[Project overview](../README.md) · [First workflow specification](implementation/spec.md) · [Implementation queue](implementation/README.md) · [Research queue](wayfinder/README.md) · [Original brief](../Vampiler-Codex-Megaprompt.md)

The [developer CLI](../cli/README.md) can inspect TypeScript imports and observe npm checks. Revision verification and a public release are still ahead. Stages 1–3 have implementation issues. The live study has its own deferred milestone. The wider roadmap is a set of research decisions. Its order expresses what we need to learn, with no delivery dates or promise to adopt every idea.

## The destination

A developer installs Vampiler on a supported machine, points it at a repository and sees what each tool does today. They save an edit, ask for affected code and tests, and get an explanation while requested checks run. Another authorized client can ask about that edit without paying again for anything safely reusable. The developer can inspect resource use, recover from a failed check, bypass Vampiler and remove it without damaging the project.

## Delivery path

| Stage | What a person can demonstrate | Work and exit condition |
|---|---|---|
| 1 · Answer one question | Get a downstream prediction before a suite verdict, locate direct importers, or request both original checks. | [V01](implementation/issues/V01.md), [V02](implementation/issues/V02.md) and [V03](implementation/issues/V03.md) can start independently. Each must deliver the right result to its caller and reject a plausible wrong one. |
| 2 · Survive another save | Compare clean and edited results. Restore the file, leave a request, lose a watcher, keep separate views or switch back to the original tools. | [V04–V12](implementation/README.md#revision-changes-isolation-and-recovery). No stale results, borrowed passes, replayed writes or abandoned checks. Missing test evidence stays visible. |
| 3 · Prove the local workflow | Try it from a clean Windows workspace, measure the full cost, recover, upgrade and remove it. | [V13–V18](implementation/README.md#integration-and-local-release-review). Demonstrate the complete loop, compare alternatives, review a fresh installation independently and publish only supportable conclusions. |
| Live milestone · Verify cross-session gains | See whether one, two and three actual Codex sessions doing the same work benefit. | [V19](implementation/issues/V19.md) is an offline prerequisite. [V20](implementation/issues/V20.md) also needs V18, enforceable controls and separate quota approval. This gates cross-session claims. Local work continues independently. |

A failed comparison is useful. If the existing tools are better, keep them and document where Vampiler adds no value. The [first decision record](wayfinder/issues/01-first-edit.md) defines the workload. The [current trace](wayfinder/issues/08-real-trace.md) records what remains unproved.

## Wider roadmap

Each track below can lead to a small new product specification, a recommendation to configure an existing tool, or an explicit decision to stop. Follow the dependencies in the [research queue](wayfinder/README.md). These tracks do not all have to finish before the first local release.

### 4 · Expand the kinds of projects we understand

Start with a [representative project set](wayfinder/issues/18-workloads.md). Compare a small package, a large workspace with shared dependencies and a plugin-heavy app. Trace [installation and discovery](wayfinder/issues/19-checkout.md), [module resolution](wayfinder/issues/20-resolution.md), [dirty worktrees](wayfinder/issues/21-workspace-views.md) and [editor access](wayfinder/issues/22-editor.md).

**Decision:** which project shapes can receive complete answers? Exercise new and missing files, renames, generated inputs, package links, branch switches, unsaved buffers and config changes. Exclude unsupported combinations or send them through an explicit fallback.

### 5 · Share only work that can disappear

Test [dependency tracking](wayfinder/issues/23-dependency-kinds.md), [incremental updates](wayfinder/issues/24-incremental.md), [compact summaries](wayfinder/issues/25-summaries.md) and [storage across requests](wayfinder/issues/26-storage.md). Compare terminal and [agent connections](wayfinder/issues/27-agent-access.md) and [resource limits](wayfinder/issues/28-resources.md) across independent clients.

**Decision:** can a developer request importers, dependency-boundary violations and likely affected tests without paying for three walks? Locate each eliminated read, parse or transfer. Compare doing nothing extra, limiting parallelism, sharing only overlapping work and retaining state. Stop at the simplest option that delivers the benefit through idle and recovery.

### 6 · Test the boundary of the JS and TS toolchain

For example, after `npm ci`, two tools might walk the same installed packages. Test whether the second walk can disappear and whether a changed workspace link forces a fresh lookup. The [package discovery study](wayfinder/issues/19-checkout.md) leaves installation, linking and lifecycle scripts with the package manager.

Likewise, a native helper might save a Node startup while the app still runs on its declared runtime. An independent package manager or a general Node.js replacement would require a separate proposal and compatibility evidence. Neither is a planned deliverable in the first workflow.

Investigate [Node and Bun launch costs](wayfinder/issues/29-runtime.md), [project type checks](wayfinder/issues/30-type-checking.md), [lint and format](wayfinder/issues/31-lint-format.md), [builds and hot reload](wayfinder/issues/32-build-server.md), [test discovery](wayfinder/issues/33-test-discovery.md), [browser workers](wayfinder/issues/34-browser-workers.md) and [CI](wayfinder/issues/35-ci.md).

**Decision:** for each operation, keep it unchanged, tune it, share a pure prerequisite or replace a proven subset. Compare against the best compatible configuration. Require the same diagnostics, outputs, effects and test obligations. A related-test suggestion cannot discharge a full test request.

### 7 · Establish support one environment at a time

Windows x64 is the first controlled environment. Investigate [Linux and containers](wayfinder/issues/36-linux.md), [Windows with WSL](wayfinder/issues/37-wsl.md) and [macOS](wayfinder/issues/38-macos.md) separately. Carry through the same edit, cancellation, path handling, pressure, idle and removal checks.

**Decision:** which rows deserve a support claim? Report process and filesystem warmth separately. Include external helpers and shared pages. A VM and its host can describe the same memory, and a cross-compile cannot establish native behavior.

### 8 · Specialize only the expensive parts that remain

Compare [Blood ownership boundaries](wayfinder/issues/39-blood-boundary.md), [Rust and Oxc](wayfinder/issues/40-oxc.md), [combined compiler passes](wayfinder/issues/41-fusion.md), [FTLC and generated queries](wayfinder/issues/42-ftlc.md) and [hardware-specific changes](wayfinder/issues/43-hardware.md). These are alternatives, not a required stack of dependencies.

**Decision:** does a faster kernel or shared representation actually improve the developer's result? Charge compilation, startup, copying, invalidation, extra heaps and fallback. Keep the portable implementation when the measured benefit disappears before the next edit.

### 9 · Support the product through its lifecycle

Maintain a [versioned support matrix](wayfinder/issues/44-support.md), design [private-by-default diagnostics](wayfinder/issues/45-diagnostics.md) and require a [repeatable release review](wayfinder/issues/46-release.md). Test installation, conflict handling, interrupted upgrades, crash recovery, explicit bypass and removal.

**Decision:** can a fresh user reproduce the result and return to ordinary tools? Require CI on claimed targets, a documented compatibility boundary and a record of regressions. Release only the behaviors that pass. Keep untested platforms and cross-session performance claims out of release messaging.

## How one edit moves through the architecture

The [process diagram](implementation/spec.md#one-edit-through-the-system) shows the initial proposal. Three different questions determine how far a change travels.

| Question | What the system needs to know | Example |
|---|---|---|
| What imports what? | Module relationships, including type-only, generated and unresolved edges | Changing the weekend rule can leave every importer location unchanged. |
| Why is this answer still true? | The inputs an answer actually used, including files whose absence mattered | A newly created higher-priority file can redirect an import even when the importer is untouched. |
| What still has to run? | Accepted jobs, ownership, side effects, permissions and remaining recipients | The weekend rule changed, so the script is still owed both checks even after the developer leaves. |

These are logical distinctions. They do not require three stored graphs. The first design keeps request state in Blood and source analysis with the reader. Deciding who performs the work is separate from deciding how long to keep its state.

| Approach | What would disappear | When to reject it |
|---|---|---|
| Coordinate existing tools | Duplicate launches and avoidable worker overlap | Expensive work still repeats and coordination only adds waiting. |
| Share analysis | Repeated reads, resolution, parsing and facts across compatible requests | Downstream tools rebuild everything anyway or access and freshness cannot be established. |
| Combine compatible passes | Intermediate files, copies, processes or traversals | Any unexplained semantic difference, expensive fallback or lifetime that erases the gain. |

## How to move from research to an issue

For each recommendation, attach a versioned comparison, the strongest counterexample and a reversal condition. Specify the smallest user-visible change, its independent correctness check, dependencies, affected support rows and rollback. Link the decision from the implementation issue. A negative finding can close a research question without adding product work.

Use the [performance contract](implementation/spec.md#performance-contract) for all tradeoffs. Compare speed at equal memory and memory at equal latency. Include p50 and p95 when sample counts support them, jobs completed per unit time, first correct feedback, first verified failure, completion, peak and idle memory, memory-time, disk footprint and pressure stalls. Keep theoretical limits, best observed runs and deployable results separate. Remove one optimization at a time to find what actually helped.
