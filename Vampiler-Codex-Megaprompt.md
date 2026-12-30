# Vampiler | Codex architecture megaprompt

**Written in Blood. Built for speed.**

Act as Vampiler’s principal systems architect, compiler engineer and performance lead. Own the project from architectural discovery through a working, measured, installable release. Start in Wayfinder. Use this brief to establish the destination, the principles that must survive implementation and the references worth studying. Resolve the detailed design in the session.

## 1. The destination

Build **Vampiler**, a local-first, Blood-native development engine that makes the entire Codex-driven JavaScript and TypeScript workflow as fast and memory-efficient as the hardware, language semantics and workload permit.

Imagine I have several Codex sessions, an editor, multiple worktrees, development servers, test runners, Node and Bun running on one workstation. I change one function. One agent asks what broke, another asks for affected tests, a third starts a check, and the editor needs diagnostics. How close can the cost of all those requests get to the cost of doing the unique, necessary work once?

Make that question the organising principle of the system. I want the fastest path from an edit or request to a **correct, usable answer**, the smallest practical memory footprint across all participating processes, and a responsive machine while several jobs compete. Include the cost of starting, staying warm, recovering, going idle and shutting down.

The long-term ambition is vertical integration. Follow work across tool boundaries. Be willing to remove entire stages, change data ownership, combine compatible operations, replace expensive helper processes, or give an existing native tool responsibility for a whole stage. Preserve the ability to run ordinary repositories and their original tools. Vampiler should be useful from a terminal without Codex, and especially valuable when many agents work concurrently.

## 2. How to use Wayfinder

Use the Wayfinder workflow available in this repository or session. Inspect the project, its instructions, any existing decision map, the actual toolchain and available traces first. Resume existing decisions where they remain valid. If there is no installed workflow, maintain an equivalent decision map locally. Keep any external publication or tracker changes within the permissions already granted.

**The destination of Wayfinder is a defensible architecture and a clear route to shipping it.** The destination of the subsequent build is running software. During planning, investigate and run focused experiments where they resolve a decision. Keep speculative APIs, exact layouts, worker counts, cache sizes, protocols and directory structures open. When invoked for Wayfinder alone, conclude with the decisions and a build handoff. When invoked to execute the project, carry the agreed architecture through implementation, validation, packaging and use on real repositories.

Work through the highest-impact unresolved decision first. For each important choice, capture the competing designs, what each costs, the strongest reason it might fail, the evidence that would distinguish them, and what would reverse the decision. Use the repository and measurements to answer factual questions. Ask me about genuine product tradeoffs one at a time, with your recommendation and its consequence. Let new evidence change the map.

Keep three classes of statement distinct throughout the project.

- **Commitments** include Blood as the primary implementation language, local operation, correct results, cross-session efficiency, explicit user control and a reproducible end-to-end product.
- **Hypotheses** include the shared architecture below, the role of Rust, the benefit of a resident service, the useful scope of native compilation and which tools should be absorbed.
- **Decisions for Wayfinder** include platform priorities, representative repositories, compatibility guarantees, acceptable tradeoffs under pressure and the point where a more integrated approach earns its complexity.

## 3. Start from the actual project

If the project is already checked out, use that working tree and preserve local changes. Otherwise use the supplied `Vampiler-Blood-v0.1.zip` if available. Read the current `Vampiler.md`, `README.md`, `NEXT.md`, Blood package and source, process census, reference planner, fixtures, benchmark methodology, raw data and native experiment. Reconcile the draft with the files you find. If starting from an empty repository, this brief is self-contained. Recreate only the minimum baseline needed to test the first decision.

The original scaffold contains a Blood graph planner pinned to Anomaly Blood 0.0.26, a Node reference implementation, a process snapshot tool, a synthetic TypeScript experiment and a generator for a frozen C query. The original environment tested the reference and GCC paths. Blood and FTLC still require independent verification unless the repository contains newer evidence. Confirm the actual versions and build status before relying on either.

The original experiment generated three reports over 2,048 generated TypeScript files and 5,760 import edges. Eight measured rounds produced these medians on Linux x86-64 with Node 24.24.0.

| Execution strategy | Elapsed | Sampled peak PSS |
| --- | ---: | ---: |
| Three parallel Node processes, three scans | 1,543 ms | 202.78 MiB |
| One Node process, three sequential scans | 3,012 ms | 121.40 MiB |
| One Node process, one scan, separate analyses | 1,212 ms | 89.10 MiB |
| One Node process, one scan, combined analyses | 1,118 ms | 88.89 MiB |

Treat this as a clue about duplicated work. The two shared-scan cases were only 0.21 MiB apart. Serial execution saved memory while nearly doubling elapsed time relative to the parallel case. The experiment measured three synthetic Node reports. Blood performance and savings on a real Codex workload are still open questions. Challenge it with a real project whose tools are already warm and incremental.

## 4. Pursue the practical limit

For each dominant workflow, establish how little work is actually necessary. Estimate the minimum observations needed to establish freshness, the bytes that must be read or moved, the facts that must remain live, the serial critical path, and the irreducible execution required by the user’s tools. Measure the host’s relevant throughput, startup, memory bandwidth and latency. State the assumptions behind every bound. Distinguish a theoretical bound, an empirical best case and a deployable result.

Build a cost breakdown from request to answer. Account for process launches, directory walks, package resolution, reads, decoding, parsing, allocation, copying, locking, queueing, IPC, diagnostics, tests, cache maintenance and cleanup. For each material cost, identify its owner, why it exists, how many times it happens, its lifetime, and what proves it safe to skip. Where operations overlap, measure the critical path separately from cumulative work.

Apply optimisation pressure in this order, revisiting it when measurements disagree.

1. **Eliminate work.** Avoid unnecessary requests, launches, scans, traversals and repeated computation.
2. **Reduce invalidation.** Make the work after an edit proportional to the information that changed and the answers actually requested.
3. **Share and shorten lifetimes.** Keep one authoritative immutable representation where semantics agree. Release transient data as soon as its last consumer finishes.
4. **Reduce movement.** Investigate data locality, compact summaries, streaming, batching and the boundaries that force copying or serialisation.
5. **Schedule deliberately.** Exploit parallelism while it improves completed work and leaves the interactive machine responsive.
6. **Specialise measured hotspots.** Consider native code generation, vectorisation, allocator changes and hardware-specific paths only after accounting for their setup and maintenance costs.

Find the best achievable combinations of response time, peak memory, memory over time and throughput. Compare speed at equal memory budgets and memory at equal latency. Show where both improve, where a tradeoff remains and where diminishing returns begin. Do not hide a slower system behind a smaller heap or an expensive idle cache behind a fast warm query.

## 5. Design around the entire stack

Start with this candidate architecture. Challenge every boundary against a simpler alternative.

| Responsibility | Architectural question |
| --- | --- |
| Developer and agent requests | Can one terminal command answer several common questions with compact, actionable results? How do concurrent clients subscribe to the same pure computation and cancel independently? |
| Workspace observation | What is the cheapest reliable way to know which files, packages, generated inputs, settings and environments have changed? When is a full reconciliation necessary? |
| Source processing | Which consumers can share a read, parse, resolution or transform? What summaries let the rest of the system discard source buffers and syntax trees promptly? |
| Incremental computation | Which facts changed for this specific consumer? Which downstream work can stop because its observable input is unchanged? |
| Execution | Which requests can be answered inside Vampiler, which can use proven native components, and which require an isolated canonical tool? |
| Resource management | How should all participating sessions share memory, CPU, I/O and worker capacity? How does the system shed idle state and recover after bursts? |
| Presentation and integration | How can terminal users, Codex, editors, package scripts and CI consume consistent results without each launching a new heavyweight service? |
| Distribution and lifecycle | What must be installed, kept on disk, started, upgraded and removed? How can a fresh user try Vampiler and return to their old workflow cleanly? |

### Compare how far to integrate

Compare the following designs on the same workflow. The degree of integration and the lifetime of state are independent decisions.

| Candidate | Where it could win | What would disqualify it |
| --- | --- | --- |
| Thin coordinator | Existing tools already analyse incrementally. Vampiler removes redundant launches, coalesces identical pure requests and limits overlapping jobs. | Private copies of project state still dominate memory and most expensive analysis is repeated. |
| Shared analysis engine | Vampiler owns common source facts, serves queries directly and supplies compact inputs to cooperating tools. | The original tools must still scan everything, leaving Vampiler as another index in memory. |
| Integrated compiler pipeline | Compatible passes consume one native representation and produce several outputs before releasing it. Dynamic behaviour stays at explicit boundaries. | Integration keeps too much state alive, creates semantic drift or costs more than the work removed. |

For each proposed integration, name the existing process, traversal, allocation or data transfer that will actually disappear. Trace the fallback case too. If a new analysis runs in front of an unchanged full check, count both. Consider a different winner for interactive edits, clean CI builds and many simultaneous agents.

### Separate three kinds of dependency

**The module graph** describes what imports or otherwise depends on what. It may contain cycles. Distinguish runtime, type-only, build-time, generated, implicit and unresolved relationships.

**The computation graph** records which facts a particular answer actually read. It determines when a result can be reused. Include negative dependencies such as a missing module candidate whose later creation changes resolution.

**The execution graph** describes jobs, prerequisites, resource claims, side effects and output ownership. It determines what may run concurrently, what can be coalesced and what must remain separate.

These are logical distinctions. Wayfinder should decide how much storage they can share. Explain how a change crosses from one graph to another. An unchanged import list can preserve one answer while a changed function body still requires runtime tests. A configuration change can invalidate resolution even when every source file is byte-identical.

### Choose the lifetime of state with evidence

Compare an efficient one-shot process, a persistent on-disk index opened on demand, an on-demand workspace service, and a hybrid that retains only the most useful information. Compare all of them to the best available existing toolchain. Treat an always-resident service as a cost that must earn its place.

Explore immutable generations, compact summaries, bounded caches, sparse updates, shared read-only pages and transient parsing arenas. Account for metadata, allocator retention, stale readers, compaction peaks and bytes retained per additional workspace. A byte saved inside one process can simply have moved into another worker or the filesystem cache. Follow it.

### Define the boundary of safe reuse

Share pure work only when inputs, authority and relevant execution context agree. Include dirty working-tree state, resolver conditions, tool versions, effective configuration and environment dependencies. Separate reusable source facts from path-dependent, project-dependent and session-dependent results. Test two worktrees at the same commit with different uncommitted changes.

A client must receive an answer for an identifiable snapshot. Handle edits during analysis, deleted and renamed files, missed filesystem events, cancelled readers, crashes and corrupt cache entries. On uncertainty, widen the work or run the original command and explain why. A missing test inventory can never justify reporting that all required tests passed.

Keep mutable runtimes, credentials, live browser state, writable outputs, plugin effects and test environments isolated. Respect Codex permissions and project trust boundaries. Never convert an untrusted repository scan into arbitrary execution.

## 6. Make deliberate technology bets

**Anomaly Blood is the centre of Vampiler.** Build the core system in Blood. Start by evaluating its strengths for ownership, temporary allocation, deterministic data processing, scheduling and service boundaries. Verify the pinned release and its standard library using real builds. Isolate unstable or missing capabilities behind the smallest practical boundary. Record any toolchain migration and its reason.

**Rust is the first candidate for existing JS/TS compiler infrastructure.** Study Oxc, its resolver and its allocator. Compare placing related passes beside the parser with exporting compact facts to Blood. Measure startup, copies, lifetime, failure isolation and integration cost. Prefer the design with the lowest total cost at equivalent correctness. Avoid giving two languages permanent ownership of the same large tree.

**FTLC is both an architectural reference and an experimental compiler.** Study how it eliminates conventional stage boundaries. Ask which intermediate artefacts Vampiler could make unnecessary. Evaluate FTLC separately for eligible C or C++ kernels, generated queries and stable helper workloads. Compare generation, compilation, loading, invalidation and repeated execution against a warm native query and a compact data index. Verify interoperability before proposing any compiler substitution.

**Node and Bun are compatibility targets and competitors.** Measure what their current native tooling, module caches, incremental checks, AOT compilation and worker controls already achieve. A compiled helper may share code pages while retaining a private heap. Preserve runtime-specific behaviour, native addons and dynamic loading where required. Existing third-party tools may need their own parser and semantic state. Count a scan as removed only when tracing confirms it disappeared.

**Codex is the primary user journey.** Investigate the installed CLI or app, its helpers, background terminals, MCP lifecycle and multiple concurrent sessions. Separate work Vampiler controls from work it can observe and from work it cannot access. Prefer an explicit, low-overhead local CLI integration. Add MCP, editor or other adapters when they reduce actual end-to-end cost. Keep model/network latency visible as a separate component.

## 7. Explore the whole workload before choosing the first cut

Trace at least one real development loop from cold checkout to useful feedback, continued editing, parallel agent work and eventual idle. Map the parts present in that repository.

- Dependency installation, lockfiles, package layout, workspaces, generated code, module resolution and filesystem metadata.
- Node and Bun startup, script launchers, subprocess trees, worker pools, native addons and long-lived helpers.
- Type checking, language services, linting, formatting, transforms, bundling, development servers, hot reload and source maps.
- Test discovery, unit and integration tests, browser workers, setup files, fixtures, coverage and reporting.
- Codex sessions, tooling adapters, background processes, output volume and repeated requests across clients.
- OS page cache, memory pressure, swap, filesystem behaviour and host or container limits. Treat native Windows, WSL2, Linux and macOS as distinct measurement environments where relevant.

For each layer, choose among removing it, sharing its inputs, integrating a native component, improving its existing configuration, coordinating its execution or leaving it alone. Give every choice a reason. Prioritise by observed contribution to user-visible latency and memory.

The original three-report workflow is a promising first vertical slice. A developer changes a module and asks for direct importers, dependency-boundary violations and affected tests. Produce useful paths, spans, evidence and uncertainty from the real checkout. Show what happens when a second agent asks concurrently. Then invalidate a resolver input and demonstrate correct recovery. If profiling identifies a larger opportunity elsewhere, lead with that instead and justify the change.

## 8. Prove that the architecture is worth shipping

Use the original project commands as the behavioural oracle. Also compare with the fastest compatible, reasonably configured public alternative. Measure Vampiler’s contribution on top of that alternative. Include a simple baseline that only controls parallelism.

| Scenario | What it must reveal |
| --- | --- |
| Cold run, warm run, no-op repeat | Startup and indexing costs, reuse, retained memory, time to break even |
| Small edit, public API change, widely imported dependency | How far invalidation spreads and which work is actually avoided |
| New file, deletion, rename, branch switch, lockfile or config edit | Stale answers, lost edges, negative lookups, recovery cost |
| One client, multiple clients, different dirty worktrees | Marginal memory per client, duplicate computation, isolation and fairness |
| Heavy tests alongside interactive requests | Tail latency, nested workers, queueing, starvation and pressure behaviour |
| Burst, cancellation, crash, restart and long idle | Reclaimed memory, orphaned children, cache integrity and restart cost |
| Small project, large monorepo, dynamic plugin-heavy project | Where the architecture helps, reaches its limits or must fall back |

Use the same work, inputs, output requirements and machine conditions. Rotate or randomise run order. Separate cold process state from cold filesystem caches. Report enough paired repetitions to support the stated conclusion. Preserve raw results, versions and reproduction commands. Show variance, failures and regressions. Include cache population, compilation, fallback, retries, maintenance and teardown in the appropriate totals.

Track time to first useful feedback, time to a correct final answer, p50 and p95 latency, completed jobs per unit time, aggregate peak physical footprint, idle footprint, memory-time per completed task, CPU time, bytes moved, disk footprint and pressure stalls. Attribute shared memory carefully. Sample the whole participating process family at the same instant, including the service and nested workers. Explain what the host’s accounting can and cannot capture. Include both the total workstation effect and Vampiler’s marginal cost.

Run ablations that remove one optimisation at a time. Test whether a saved parse was worth a retained cache, whether a larger pool improved throughput, and whether Blood/Rust integration beats invoking an existing tool. For a compiled path, report how many valid reuses pay back the build cost before invalidation. For a service, report how much idle time erases its benefit.

Correctness is a release condition. Compare diagnostics, spans, emitted outputs, exit status, required test coverage and observable side effects. Run experimental selection in shadow mode against canonical results. Report false negatives and every fallback reason. Never improve a headline by silently changing semantics, skipping required work, moving execution elsewhere or hiding memory in an unmeasured process.

Set numerical goals in Wayfinder after recording the baseline. Treat previous percentage targets as hypotheses. Continue until the remaining material costs have an explanation, the strongest credible competing designs have been tested, and additional complexity has no demonstrated return for the supported workloads.

## 9. Reference systems and questions to investigate

Use this as a research map. Follow the references that can change the current decision. Inspect the actual source or documentation for the versions under test. Record the relevant revision, mechanism, limitation and experiment. Distinguish upstream benchmark claims from measurements you reproduced. A design can inspire Vampiler without becoming a dependency.

### Native compilation and vertical integration

| Primary references | What to take into Wayfinder |
| --- | --- |
| [Anomaly Blood](https://github.com/anomalyco/blood) · [Pinned release](https://github.com/anomalyco/blood/releases/tag/v0.0.26) · [Compiler workflow](https://github.com/anomalyco/blood/blob/dev/docs/compiler-workflow.md) | Establish what the pinned toolchain can build, how it owns memory and where its native interfaces are mature enough. Investigate how Blood’s own incremental checks avoid work. |
| [Rysana FTLC](https://rysana.com/ftlc) · [FTLC source](https://github.com/rysana-os/ftlc) | Trace a conventional compiler pipeline and the stages FTLC removes. Which comparable costs exist between JS tools? Which boundaries protect necessary semantics? |
| [Oxc](https://oxc.rs/docs/guide/what-is-oxc) · [Oxc allocator](https://docs.rs/oxc_allocator/latest/oxc_allocator/) · [Oxc resolver](https://github.com/oxc-project/oxc-resolver) | Measure parsing, per-file lifetimes, resolution and compact fact extraction together. Find the cheapest point to discard a tree. |
| [LLVM ThinLTO](https://clang.llvm.org/docs/ThinLTO.html) | Study how compact summaries support global decisions while detailed materialisation stays selective. What can Vampiler answer from summaries alone? |
| [Vite+ checks](https://viteplus.dev/guide/check) · [Vite dependency pre-bundling](https://vite.dev/guide/dep-pre-bundling) · [esbuild rebuild](https://esbuild.github.io/api/#rebuild) | Compare integrated commands, retained build contexts and precomputed dependencies. Establish how much overlap remains after existing optimisations. |

### Incremental computation and data ownership

| Primary references | What to take into Wayfinder |
| --- | --- |
| [Build Systems à la Carte](https://www.microsoft.com/en-us/research/publication/build-systems-la-carte/) | Separate the decision to recompute something from the decision of when and where it should run. |
| [Adapton](https://www.cs.umd.edu/~mwh/papers/hammer13adapton.html) · [Salsa](https://salsa-rs.github.io/salsa/overview.html) · [Salsa result eviction](https://salsa-rs.github.io/salsa/plumbing/terminology/LRU.html) | Investigate demand-driven evaluation and the cost of keeping dependency metadata after dropping expensive values. |
| [rustc incremental compilation](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation-in-detail.html) · [rust-analyzer architecture](https://rust-analyzer.github.io/book/contributing/architecture.html) | Explore stopping propagation when a relevant result is unchanged, immutable views for clients and cancellation of superseded work. |
| [Bazel Skyframe](https://bazel.build/reference/skyframe) · [Watchman recovery](https://github.com/facebook/watchman/blob/main/website/docs/troubleshooting.md) | Identify undeclared reads, missing-file dependencies and lost watcher events. Determine how to recover correctness at minimum cost. |
| [LLAMA multiversioned graph storage](https://www.seltzer.com/assets/publications/LLAMA.pdf) | Test whether a packed base graph and small updates beat simple rebuilds once readers, fragmentation and compaction are charged. |
| [Turborepo caching](https://turborepo.dev/docs/crafting-your-repository/caching) | Compare whole-task reuse with query-level reuse. Which outputs, inputs and environment dependencies must be accounted for? |

### JS and TypeScript behaviour

| Primary references | What to take into Wayfinder |
| --- | --- |
| [Node package semantics](https://nodejs.org/api/packages.html) · [TypeScript module resolution](https://www.typescriptlang.org/docs/handbook/modules/reference.html) · [pnpm layout](https://pnpm.io/symlinked-node-modules-structure) | Test divergent resolution, conditional exports, symlinks, package identity and project boundaries before sharing an answer. |
| [TypeScript native compiler](https://github.com/microsoft/typescript-go) · [TypeScript 7](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) · [Project references](https://www.typescriptlang.org/docs/handbook/project-references.html) | Learn where the canonical checker already reuses work and what concurrency costs. Establish semantic parity before replacing any checks. |
| [Node module APIs](https://nodejs.org/api/module.html) · [Process memory](https://nodejs.org/api/process.html#processmemoryusage) · [Runtime flags](https://nodejs.org/api/cli.html) | Separate launch and compilation overhead from retained JS objects, external buffers, native allocations and worker memory. |
| [Bun source](https://github.com/oven-sh/bun) · [Bun AOT](https://bun.com/docs/compiler/aot) · [Bun type checking](https://bun.com/docs/runtime/check) | Compare runtime integration, precompiled helpers and incremental checks with real compatibility constraints. Measure cold and sustained behaviour separately. |
| [Vitest CLI](https://vitest.dev/guide/cli) · [Playwright parallelism](https://playwright.dev/docs/test-parallel) | Trace nested worker fan-out and state isolation. Establish what the test runner can safely select and reuse itself. |

### Agent orchestration and operating-system evidence

| Primary references | What to take into Wayfinder |
| --- | --- |
| [Codex configuration](https://developers.openai.com/codex/config-reference) · [MCP](https://developers.openai.com/codex/mcp) · [Connection sharing design](https://github.com/openai/codex/pull/57211) | Check what the installed Codex build already shares, defers and cleans up. Identify the real gap before introducing another service. |
| [Robosled](https://github.com/robosled/robosled) | Establish what can be achieved by memory-aware job admission alone. Test whether graph reuse adds value beyond that baseline. |
| [Linux process accounting](https://docs.kernel.org/filesystems/proc.html) · [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Pressure stall information](https://docs.kernel.org/accounting/psi.html) | Distinguish shared pages, group charges, reclaim and time lost to resource contention. Explain disagreements between counters. |
| [Windows Job Objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects) · [Working sets](https://learn.microsoft.com/en-us/windows/win32/memory/working-set) · [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) · [Apple memory profiling](https://developer.apple.com/documentation/xcode/gathering-information-about-memory-use) | Choose defensible platform-specific accounting. Check the guest and host effects separately in WSL. Avoid adding overlapping totals. |

## 10. Carry the decisions through to a product

At the end of Wayfinder, leave a concise architectural decision map with the selected design, rejected alternatives, unresolved risks, applicable references and evidence. Include a diagram of the real process and data ownership boundaries and a trace of one edit through the proposed system. Mark where information is created, shared, invalidated and released. Identify the smallest vertical slice that proves the core bet and the result that would cause you to abandon it.

For the build, organise work around progressively more demanding user journeys. Keep a runnable system at each milestone. Do not let an isolated benchmark, a planner that only reads synthetic JSON or a working daemon with no useful caller count as completion.

The finished release must demonstrate that a developer can install Vampiler on a supported machine, point it at a real repository, understand the baseline, obtain useful results, edit files, repeat requests across agent sessions, run compatible project checks, recover from invalidation or failure, inspect resource use and restore the original workflow. Include a direct way to bypass optimisation. Keep unsupported cases visible. Provide tests, reproducible builds, CI for claimed targets, concise documentation, a supported-feature matrix, performance evidence and an honest accounting of regressions.

At each handoff record what runs today, what was measured, what changed the architecture, the largest remaining cost and the next decision. Keep local working state resumable across Codex sessions. Never claim a toolchain, platform or performance result was verified without running it.

## Begin here

Start by inspecting the repository and identifying the most important unresolved question. Present a short first-pass map of the current workflow, the strongest candidate architectures and the evidence that would distinguish them. Show me where you suspect the greatest avoidable cost lies, what could prove you wrong, and the first decision worth making together.

**Keep asking how much work can disappear while the developer still gets the same trustworthy answer.**
