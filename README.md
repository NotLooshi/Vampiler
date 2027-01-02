# Vampiler

**Feeds on Blood, not RAM.**

We’re building a local engine in [Blood](https://github.com/anomalyco/blood) so your editor, terminal and coding agents can share the work of analysing a JavaScript or TypeScript project.

[Build the CLI](cli/README.md) · [Results and methods](bench/components.md) · [Pick a first task](#where-to-start) · [Roadmap](docs/roadmap.md) · [Contribute](CONTRIBUTING.md) · [MITNC 1.1](LICENSE)

**Developer preview.** Build `vamp` from source to [find direct TypeScript importers or run a trusted project's checks](cli/README.md). The chart measures individual tools. No end-to-end Vampiler speedup has been established.

In a [93-file benchmark of the CLI](bench/vamp-importers.md), three revision-checked importer queries took **1.13 s together vs 2.68 s separately**. Running the same batch directly through Node took 1.02 s. Sharing one TypeScript program avoids repeated startup and analysis.

With [date-fns and Zod running together](bench/edit-loop.md), reusing readers across three saves cut importer search time from **21.87 s to 19.10 s** and CPU time by **37%**. Combined peak private memory rose from 268 to 441 MiB. [Try a session](cli/README.md#reuse-analysis-across-saves) for repeated lookups.

![Six component experiments comparing two ways to run Node.js and Vitest, npm with Gush, tsc with tsb, and the cost of keeping or sharing TypeScript workers.](bench/components.svg)

*Each panel has its own scale. The first four compare median times across 12 pairs each. The last two are separate Windows experiments. [Read the results as text](bench/components.md).*

**Try it yourself.** [Change one package export on Linux](bench/package-probe.md) and see why the same dependency tree can produce a different type error.

## Why build it?

You save one file. Your editor checks it, two agents look for affected code, and a test runner starts more workers. Several processes can end up reading the same files, following the same imports and keeping separate copies of the project in RAM.

Vampiler starts with a question. **How much of that work can disappear while everyone still gets the right answer?**

## One edit, three requests

Imagine a change that accidentally makes Sunday a working day. Your editor is already checking the project. At the same time you want three things.

| Request | What a useful answer looks like |
|---|---|
| Which files import the changed function? | Every direct import and re-export with its resolved target and exact location. |
| Which test should I run first? | The test that adds one business day to Friday. The changed code lands on Sunday instead of Monday. Show the assertion and explain the path to it. |
| Did the project pass? | The actual results of the original type check and full test suite, tied to the revision they checked. |

You should be able to read the prediction and leave while the checks finish. If you save again, the old prediction must stop appearing as current.

## How it would work

```text
Developer, editor or coding agent
                |
         Local request
                |
       Blood coordinator
        /              \
Read-only analysis    Original project commands
        |                       |
Locations and reasons    Test and type-check results
```

1. **Identify the edit.** Bind each request to the files, settings and permissions it can use. Two worktrees on the same commit can contain different changes.
2. **Share safe work.** A TypeScript reader can answer compatible questions from one view of the source. [Blood](https://github.com/anomalyco/blood) coordinates requests, limits competing work and manages the processes it starts.
3. **Return useful information early.** Show the file, line and reason as soon as they are trustworthy. Keep the original checks running for anyone who still needs them.
4. **Handle the next save.** Withdraw outdated advice. Keep a check tied to its original files only when that view can be protected. Otherwise explain the limitation. Release temporary state when the last user is done.

The [first workflow](docs/implementation/spec.md) starts in a terminal on Windows x64 with a controlled project. The existing editor stays independent. Direct editor connections, a persistent background service and an on-disk index are future options.

## What could Vampiler replace?

The first target is the repeated work between tools. A developer could ask one command for an explanation and a list of affected files instead of piecing together search results, dependency reports and test output.

| Part of your stack | What Vampiler could take over | What stays in charge initially |
|---|---|---|
| Terminal, Codex and editor | Repeated project searches, separate analysis requests and manual coordination | You choose the editor and agent. Each caller keeps its own permissions. |
| npm and pnpm | Repeated package and workspace discovery | Your package manager installs dependencies and runs the requested scripts. |
| TypeScript and language services | Finding importers, tracing affected code and reusing compatible source analysis | The project checker decides whether the types pass. |
| ESLint, Prettier and build tools such as Vite or esbuild | Potentially repeated parsing, transforms and file scans | Existing rules, plugins, formatting, builds and hot reload continue to run. |
| Vitest and Playwright | Explaining which tests matter and coordinating worker demand | The original runners own execution, fixtures, isolation and results. |
| Node, Bun and CI | Avoidable helper launches and repeated preparation across jobs | Your runtime executes the app. Your CI system runs the pipeline. |

Longer term, Vampiler could combine compatible compiler steps. A Rust component using Oxc might extract facts once and discard the parse tree. FTLC is an experiment for small, frequently repeated computations. Both have to beat simpler options after startup, memory and recovery costs. **Blood owns the CLI and child processes.** You can bypass Vampiler and run your original tools directly.

See the [architecture and roadmap](docs/roadmap.md) for the alternatives, how we’ll compare them and when we’ll stop.

## What works today

The [Blood CLI](cli/README.md) previews checks with `vamp check`. Only `vamp check --run` starts npm scripts. Even two zero exits leave verification incomplete. The [implementation backlog](docs/implementation/README.md) tracks what remains.

An isolated Blood 0.0.26 probe compiled and ran on Windows x64. It streamed early results and cancelled child processes across three controlled cycles. The [local TypeScript experiments](docs/wayfinder/issues/08-real-trace.md) also found duplicated startup work. Neither result establishes a product speedup.

Our target is **1.8× speed for up to 20% more memory** on comparable, correct work. We measure time to an actionable answer separately from verified completion, and account for peak memory, idle memory and recovery. At equal speed we prefer less memory. [Real-agent benchmarking](docs/implementation/issues/V20.md) is still ahead.

## Where to start

New here? Try the [first exercise](CONTRIBUTING.md#optional-first-exercise-review-one-import-with-git-and-a-text-editor). Use Git and a text editor to check how an import moves when you add a comment. This gives you a small example to test against V02.

Four tickets have no prerequisites. Check the ticket for an assignee and [coordinate your work](CONTRIBUTING.md#choose-work-and-coordinate) before starting.

| If you enjoy… | Start here |
|---|---|
| Tracing behavior through source code | [V01 · Explain a downstream failure before the suite finishes](docs/implementation/issues/V01.md) |
| TypeScript tooling and module resolution | [V02 · List every direct importer at its current location](docs/implementation/issues/V02.md) |
| Blood, Windows and process management | [V03 · Report both original project checks](docs/implementation/issues/V03.md) |
| Testing privacy and quota limits with synthetic data | [V19 · Check benchmark safeguards offline](docs/implementation/issues/V19.md) |

Prefer research? Browse the [open questions](docs/wayfinder/README.md). Find a case where an answer could go stale, challenge a benchmark assumption, or improve a reproduction step. The [contributor guide](CONTRIBUTING.md) explains how to coordinate work and what evidence to include.

## Licence

Vampiler is **source-available** under the [MIT + No Capture License 1.1](LICENSE) (`LicenseRef-MITNC-1.1`). This differs from standard MIT and is not OSI open source. Read the terms before using, redistributing or contributing. Third-party projects and tools retain their own licences.
