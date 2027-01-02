# Two projects editing at once

Reusing one TypeScript reader per project reduced median elapsed time for a three-step importer search from **21.87 s to 19.10 s**. The two projects finished faster in all four paired rounds. Total speedup ranged from 1.04× to 1.33×. The largest improvement came after startup on Zod.

| Combined workload | Fresh batches | Reused readers |
|---|---:|---:|
| Wall time | 21.87 s | 19.10 s |
| CPU time | 22.88 s | 14.30 s |
| Sampled peak private working set | 267.52 MiB | 440.91 MiB |
| Peak job commit | 296.02 MiB | 475.25 MiB |
| Private memory over time | 3,185 MiB·s | 5,342 MiB·s |
| Processes started | 13 | 5 |

Each value is the median of four rounds per mode. All 48 measured responses matched the reference. No missed memory reads were reported. Reuse saved **2.77 seconds** and consumed **173 MiB more peak private memory**. Keeping the smaller reader alive while the larger project worked raised the combined memory cost. This makes the session useful for repeated requests when memory is available. Use one-shot queries when calls are infrequent or memory is tight.

| Per-project request | Fresh | Reused | Speedup |
|---|---:|---:|---:|
| date-fns first answer | 7,050 ms | 7,873 ms | 0.90× |
| date-fns edit and restore | 7,465 ms | 5,138 ms | 1.45× |
| Zod first answer | 1,917 ms | 1,888 ms | 1.02× |
| Zod edit and restore | 1,894 ms | 546 ms | 3.47× |

First answers are medians of four requests. Edit and restore pool eight subsequent requests per project and mode. Speedups divide the medians. The two projects run concurrently, so adding per-project times would double count overlapping work. The overall 1.15× speedup falls short of the 1.8× project target. The smaller project cannot make the slower one finish sooner.

## How to reproduce

Use the [measured CLI and harness](https://github.com/NotLooshi/Vampiler/tree/571991ffe861a9a7ec43a57ac0ce0cfb1433ff79) on Windows x64. [Build the CLI](../cli/README.md#build-from-source) with Blood 0.0.26 and copy the reader beside it. This run used Node 24.14.0, TypeScript 5.4.5 and Python 3.14.3. Set `VAMP_TYPESCRIPT` to the installed TypeScript package directory. Set `$dates` and `$zod` to separate local Git checkouts of [date-fns 4.1.0](https://github.com/date-fns/date-fns/tree/313b902b9a72c64501074db9bc2b9897d2db5140) and [Zod 3.23.8](https://github.com/colinhacks/zod/tree/ca42965df46b2f7e2747db29c40a26bcb32a51d5).

```powershell
python bench/edit_loop.py date-fns $dates 4 --zod $zod --current
```

The [driver](edit_loop.py) extracts each complete source archive into a disposable directory and copies only the TypeScript compiler into each node_modules. It uses both projects' own tsconfig files. This is a source analysis workload. It excludes dependency installation, compilation, npm checks, editor diagnostics and general text search. Omit `--current` to include a separate revision command for each request. Keep logs private.

For each project, collect the original results, insert one comment line before a known import or re-export, then restore the original bytes. A barrier starts both projects together at each stage. Each request asks for three targets.

| Project | Configured roots | Targets | Import rows |
|---|---:|---|---:|
| date-fns | 1,519 | isWeekend, toDate, addDays | 8, 116, 12 |
| Zod | 83 | types, errors, ZodError | 1, 3, 8 |

An excluded reference run generates a separate revision for every request and starts a fresh guarded batch. The measured modes both use current disk contents, capture a revision and check the tree again before responding. Each complete response must match the corresponding reference byte for byte after trimming surrounding whitespace. The driver checks that the edited span moved by exactly one line and that restoration reproduces the original answer. This establishes agreement with the same compiler and reader. It cannot detect a shared resolution bug.

The [Windows job observer](family.py) includes the Python driver, Blood launchers and Node children through process drain. Wall time includes editing, waiting at barriers, response checks and teardown. Request times run from the barrier through complete output, including process exit for one-shot calls. Peak private working set samples all active processes together. Memory over time is the sampled private working set integrated over the run. Short peaks may escape sampling. Idle time between human edits, physical memory release after exit and recovery from failures were not measured.

Four rounds alternate the order of fresh and reused readers. The host and filesystem cache were shared with other activity. Repeat on the intended project before choosing a default. Discard a timing comparison if answers diverge or a command fails. The readers live only for this run and share nothing across clients. No model calls were used.
