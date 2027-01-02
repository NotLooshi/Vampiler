# Three importer queries in one Vampiler request

On a synthetic 93-file TypeScript project, batching three guarded queries through `vamp.exe` gave a **2.38× speedup** over three separate guarded calls (ratio of median times). Direct Node execution of the same batch was quickest by median time. These measurements cover importer discovery only.

| Method | Wall time | CPU time | Peak private working set | Peak job commit | Processes |
|---|---:|---:|---:|---:|---:|
| Vampiler, three calls | 2,680 ms | 2,328 ms | 49.57 MiB | 62.54 MiB | 8 |
| Vampiler, one batch | 1,128 ms | 891 ms | 48.53 MiB | 62.13 MiB | 4 |
| Node running the same batch directly | 1,021 ms | 914 ms | 47.93 MiB | 59.12 MiB | 2 |

Each column shows the median of 12 measured rounds on one Windows x64 machine. The batch beat separate calls in all 12 rounds (paired speedups 1.75× to 3.82×), and beat direct Node in 4. The small memory difference does not establish a general RAM saving.

## What ran

The measured [CLI, reader and harness](https://github.com/NotLooshi/Vampiler/tree/ee67d7c4fe595621baaaeac9c6b720df36047b29) ran through job drain. First correct feedback, idle memory and time to physical memory release were not measured separately.

Each method first computed a revision once, then queried the same three targets against that ID. Separate calls repeat process startup, snapshot capture, compiler setup, scanning and final revision checks. The batch shares all of those costs. The Node control bypasses the Blood launcher for both commands. Every method uses the same reader and TypeScript compiler. This comparison cannot isolate parsing costs or establish an advantage over Node or tsc.

The [harness](vamp_importers.py) generates three exports and 90 static imports with NodeNext resolution, no standard library and no ambient types. It checks each answer against independently generated paths, kinds, specifiers, targets and UTF-16 spans, including multiplicity. After one excluded warm-up round, the test cycles through baseline, shifted lines and restoration four times. Each of the six method orders occurs twice. All answers passed.

The [Windows job observer](family.py) measures launch through process drain. Times and process counts sum across sequential invocations. Peaks take the maximum across invocations. Private working set is sampled across the job with zero reported missed reads, though short peaks can escape sampling. Fixture generation and result validation are outside the timing window. The machine and filesystem cache were not isolated. No resident process or reuse across requests was tested.

## Reproduce

[Build the CLI and copy the reader](../cli/README.md#build-from-source) with Blood 0.0.26. Use Node 24.14.0 on PATH and set `VAMP_TYPESCRIPT` to an installed TypeScript 5.4.5 package directory. From the repository root run `python bench/vamp_importers.py`. Keep raw observations private.

Repeat on representative installed projects before extrapolating. Reject the comparison if answers differ, a process fails or the measured work diverges. Full project verification, concurrent clients and recovery remain unmeasured here.
