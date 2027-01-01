# What can we save by sharing work?

[Vampiler](../README.md) · [Full-size chart](components.svg) · [Run the Linux correctness check](package-probe.md)

**1 January 2027.** Running two Vitest files together nearly halved the median wait and caught the same seven failures after an edit. Keeping a TypeScript worker warm also saved time, but increased idle memory. These experiments inform the design. None ran a Vampiler executable.

## Four command comparisons

Each row covers 12 paired runs. Times include process launch and output collection. The ratio divides the baseline median by the alternative median before rounding. A pair below 1× means the alternative took longer.

| Task | Baseline | Alternative | Ratio | Alternative faster | Paired range |
|---|---|---|---:|---:|---:|
| Resolve two imports | Two Node.js processes, 122.26 ms | One process, 67.37 ms | 1.81× | 10/12 | 0.89–2.22× |
| Run 21 tests | Two Vitest commands, 11.60 s | One command, 5.93 s | 1.96× | 12/12 | 1.21–2.75× |
| Explain two installed copies | npm, 688.33 ms | Gush, 5.09 ms | 135.32× | 12/12 | 53.64–1,509.21× |
| Check one TypeScript file | tsc, 1,070.32 ms | tsb, 28.33 ms | 37.78× | 12/12 | 20.36–60.24× |

We excluded one warmup cycle, then repeated clean, edited and restored states four times. We alternated which command ran first. Processes started fresh, filesystem caches could stay warm and host load varied. One npm run took 7.43 seconds. Startup can dominate tiny tasks. These runs measured neither package installs nor whole-project builds. We did not measure RAM for these four comparisons.

### Linux x64

We used the [package fixture and release versions](package-probe.md) in an offline Docker Desktop container with two CPUs and 1 GiB of memory. Container startup and unpacking were outside timing. Only the root dependency’s export target changed. The nested copy, importer and types field stayed fixed. We checked file names and contents after each alternative.

- **Node.js 24.14.0.** Run the same script with `node -e` to call `require.resolve` from the root and nested directories, once per process or twice in one process. Verify both absolute targets.
- **npm 11.9.0 and Gush 0.2.1.** Compare `npm explain dep --json` with `gush why dep --json`. Include JSON parsing and extraction of both parent chains. Check names, versions, locations and parents. Other output fields may differ.
- **TypeScript 5.9.3 and tsb 0.1.0.** Run each with `-p tsconfig.json`, Node16 resolution, `noEmit` and `skipLibCheck`. Require clean exits before and after the edit, and the same TS2322 message at line 1, column 30 with exit 2 while edited. This covers one diagnostic.

The published probe checks correctness. It does not replay the timing loop.

### Windows x64

**Vitest 1.3.1** ran under Node 20.14.0 with the original [date-fns 4.1.0 configuration](https://github.com/date-fns/date-fns/blob/313b902b9a72c64501074db9bc2b9897d2db5140/vitest.config.ts), installed dependencies and Europe/London time zone. We compared the sum of two sequential invocations with one invocation carrying both paths.

```sh
node node_modules/vitest/vitest.mjs run --reporter=json src/isWeekend/test.ts src/addBusinessDays/test.ts
```

We checked test names and outcomes outside timing. All 21 passed before and after the [Sunday edit](../docs/wayfinder/issues/01-first-edit.md). Both approaches caught the same seven failures during the edit. Combining files can affect isolation. This result covers only these files.

## Two earlier Windows experiments

The [Windows trace](../docs/wayfinder/issues/08-real-trace.md) records the original comparisons and their limits.

| Question | Baseline | Alternative | What changed |
|---|---:|---:|---|
| Time from save to an explained failure | Rebuild worker, 18.89 s | Keep warm, 1.49 s | Best of four pairs, 12.68× feedback speed at 47.6% more idle memory |
| Mean private memory before save | Separate analysis, 1,069.43 MiB | Shared analysis, 721.54 MiB | 32.5% less across sampled workers, two runs per setup |

Feedback speed ranged from 7.79× to 12.68× against rebuilding. In the highlighted pair, all checks finished in 42.92 s versus 50.84 s. Across pairs, completion speed ranged from 0.82× to 1.18×. Routing the request to an already warm worker beat keeping a second one for feedback in both routing comparisons.

The memory sample excluded the driver and external helpers. We have no evidence that both gains occur together or that total system RAM falls by the same percentage.

## What would change the conclusion?

Repeat the comparisons on representative projects with the same required outputs. Reject an apparent saving if a stale import, missed test or omitted process accounts for it. Keep the original commands available throughout.
