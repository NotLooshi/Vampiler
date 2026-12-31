# Contributing to Vampiler

Start with a result you can show another person. For the [Sunday edit](docs/implementation/spec.md), that could be an explanation delivered before the test suite finishes, an exact importer location, or evidence that a cancelled request left no child processes behind.

## Choose work and coordinate

1. Open the [implementation backlog](docs/implementation/README.md). Each V-numbered Markdown file is an issue with dependencies and acceptance criteria. Start with a row marked **None** in the Needs column. [V01](docs/implementation/issues/V01.md), [V02](docs/implementation/issues/V02.md) and [V03](docs/implementation/issues/V03.md) are independent starting points.
2. Search [open pull requests](https://github.com/NotLooshi/Vampiler/pulls) for the ID and check the file on current main for an assignee. Join the discussion if someone is already working on it.
3. For substantial work, open a draft PR titled with the ID and outcome. A first commit proposing an `Assignee: @your-handle` line on the issue is enough. Describe your proposed demonstration and ask the maintainer, **@NotLooshi**, to confirm the claim. A draft alone does not reserve it. Keep the issue file as the source of truth and use the same PR for the work.
4. For a small documentation fix, send a focused PR directly. For a new bug or idea, search [GitHub Issues](https://github.com/NotLooshi/Vampiler/issues) first. Explain the observed problem, expected result and smallest reproduction. Link an existing V-ID where relevant instead of copying the backlog into GitHub.

## Contribute research

Use the [product roadmap](docs/roadmap.md) to find a topic and the [research queue](docs/wayfinder/README.md) to see prerequisites. Numbered research questions use the [Wayfinder claim rules](docs/wayfinder/map.md#notes). Coordinate the next eligible claim with the maintainer before starting an investigation. For a blocked topic, you can still contribute a counterexample or point to a relevant existing result.

Use the [evidence checklist](docs/wayfinder/README.md#evidence-checklist). A good result can explain why Vampiler should leave a tool alone. Record the comparison, its limits and what would change the decision. Keep unproven capabilities separate from product commitments. An open research question need not prevent local work on an independent V-numbered issue.

## Set up a working copy

Fork the repository on GitHub. In PowerShell, replace `YOUR-HANDLE` and the branch name as appropriate.

```powershell
git clone https://github.com/YOUR-HANDLE/Vampiler.git
Set-Location Vampiler
git remote add upstream https://github.com/NotLooshi/Vampiler.git
git fetch upstream
git switch -c v02-import-locations upstream/main
```

Documentation and design reviews need only Git and a text editor. No agent subscription, private fixture or global installation is required. There is no root build or test command yet. If you introduce a runnable slice, include the exact build, test and invocation instructions in your PR.

| Work | Read first |
|---|---|
| Explain or review expected behavior | [Specification](docs/implementation/spec.md), [fixture expectations](docs/implementation/reference.md) and [glossary](GLOSSARY.md) |
| Build the first native slice | [Blood 0.0.26 toolchain notes](docs/wayfinder/research/blood-evidence.md) and [native build question](docs/wayfinder/issues/10-blood-build.md) |
| Reproduce a measurement | [Benchmark instructions](bench/README.md), [Windows observations](bench/windows-proof.md) and [scorecard](docs/wayfinder/issues/01-first-edit.md#scorecard-and-rejection-conditions) |

For native experiments the starting environment is Windows x64 with Visual Studio C++ Build Tools, a Windows SDK, Clang and LLD. For the Sunday fixture use the pinned versions in the reference. The initial Node 24 experiment intentionally records a failing baseline. Keep it separate from the Node 20 comparison.

Run experiments only on a disposable, authorized checkout. The harness can change files, execute project scripts and exhaust memory in pressure tests. Keep other writers out of the fixture and follow the recovery instructions if interrupted. Live model calls require separate approval. [V19](docs/implementation/issues/V19.md) is offline work.

### Optional first exercise: review one import with Git and a text editor

1. Use a separate disposable checkout of `date-fns/date-fns` at the [fixture commit](docs/implementation/reference.md). Confirm `git rev-parse HEAD` matches the full pin. Skip the benchmark setup: install nothing and run no project scripts.
2. Open `src/differenceInBusinessDays/index.ts`. Count UTF-16 code units from column 1 on the `isWeekend` import line. Include both quotes and stop just after the closing quote. Compare with the [importer table](docs/implementation/reference.md#reader-a): `6:27–6:50` (exclusive end).
3. Insert one comment line at the top of the editor buffer. Both endpoints should move to `7:27–7:50`. An end still at `6:50` is wrong even if the start moved. Discard the edit and recheck the original span.

Share only the fixture commit, relative path, expected and observed spans, and any discrepancy. This checks one location, not module resolution or completeness. It cannot close [List every direct importer at its current location](docs/implementation/issues/V02.md).

## Working with Blood

For Blood contributions, including probes, follow the [official v0.0.26 skill](https://github.com/anomalyco/blood/blob/v0.0.26/skills/blood/SKILL.md). You can read it directly. For local agent discovery, copy the [whole skill directory](https://github.com/anomalyco/blood/tree/v0.0.26/skills/blood) and [upstream licence](https://github.com/anomalyco/blood/blob/v0.0.26/LICENSE) into `~/.agents/skills/blood/`. Verify the release commit against [our pin](docs/wayfinder/research/blood-evidence.md). Avoid overwriting a different version.

Run the relevant `blood test` while iterating. Before handoff run `blood check`, `blood lint` and, for binaries, `blood build` on the affected target. Report the version, commands, executed cases, failures and any missing checks. A selected test can miss the entry point, so exercise the binary too.

Blood can [replay a previous pass](https://github.com/anomalyco/blood/blob/v0.0.26/compiler/drive/test_run/verdicts.blood#L1-L11). When demonstrating fresh execution, set `BLOOD_NO_VERDICT_CACHE=1` for the test process only and verify the execution record. This can refresh stored verdicts. Use an isolated fixture and retain the failing control.

### Windows native preflight

This checks the Blood toolchain, not Vampiler. Use an x64 C++ build environment with SDK/UCRT headers and libraries, Clang 16+ and `lld-link.exe`. The [later isolated Windows probe](docs/implementation/reference.md#what-the-probes-support) used LLVM 21.1.8; the earlier release research covered upstream evidence only.

1. Create `SHA256SUMS.txt` locally as one plain ASCII line: the [independently recorded SHA-256](docs/wayfinder/research/blood-evidence.md), exactly two spaces, then `blood-0.0.26-windows-x86_64.zip` without a directory. Separately hash the downloaded ZIP and stop if it differs from the recorded digest. Never use the download to generate the expected value.
   Extraction alone does not create the installed store selector. Run the [pinned PowerShell installer](https://github.com/anomalyco/blood/blob/5e39bf1df33b6f948a10ad29dc8060682bf0233d/tools/install/install.ps1#L2509-L2585) with `-ArchivePath` pointing to the local ZIP, `-ChecksumsPath` to your local `SHA256SUMS.txt`, `-ExpectedSha256` set to the recorded digest, `-InstallRoot` set to a fresh disposable directory outside the checkout, and `-NoPathUpdate -SkipDoctor`.
2. Under that root, read `share/blood/std-store.current`. Require the named directory under `share/blood/` to contain a `sysroot.k2` byte-identical to the ZIP’s `share/blood/std-store/sysroot.k2`. Stop on absence or mismatch; do not guess a directory. Use that installation’s `bin/blood.exe` by full path for `blood` below, without a store override.
3. Recreate the [upstream smoke fixture](https://github.com/anomalyco/blood/blob/5e39bf1df33b6f948a10ad29dc8060682bf0233d/.github/workflows/windows.yml#L1854-L1910) in a separate empty directory outside the checkout. From the fixture root, run `blood --json build app.main -o app.exe` (exit 0), then launch `.\app.exe` directly (expected exit **37**). Run `blood --json test src/main_tests.blood` and require exit 0 with **one native test executed, one passed, zero failed**. Listing a test is not execution.

## Show that the change works

- Keep each PR focused on one observable outcome. Explain what the user can do and what would disprove your approach.
- For a behavior change, write the smallest meaningful test first. Observe the intended failure on the previous revision. Implement the change, rerun the same test, review for simplification and rerun after final edits. A broken environment is a setup failure.
- Include an adverse case. For example, move the predicate without changing its importers. A cached answer pointing to the missing file must be withdrawn. Restore the file and show that resolution recovers.
- Compare performance only at equal work and correctness. Include versions, sample count, failures, first correct feedback, completion, peak and idle memory, and what happened after release. Label unmeasured costs. No benchmark is needed for a prose-only change.
- For documentation, check the rendered Markdown, follow changed links, and verify any commands that can safely run in your environment. State what you could not check.

## Protect private data

Use `.private/` for disposable fixtures and raw evidence and `.scratch/` for local working files. Review the actual diff, including screenshots and attachments. Remove personal paths, credentials, session invitations, machine identifiers, raw model conversations and third-party source trees. Share the smallest sanitized example that demonstrates the problem. If a secret or vulnerability is involved, avoid public issues and PRs. Use GitHub private vulnerability reporting if available or request a private channel from the maintainer without disclosing details.

## Submit for review

Push your branch to your fork and open or update its PR against `NotLooshi/Vampiler` on `main`. Use the [PR checklist](.github/pull_request_template.md). Link the issue file, identify the exact acceptance checks covered and leave unverified items open. The maintainer reviews scope, reproduces the result or records gaps, and confirms closure. Include rollback steps for changes affecting processes, state or installation.

## Contribution terms

Read the [MIT + No Capture License 1.1](LICENSE) before submitting. Submit only work you have the right to offer under those terms. By submitting a contribution for inclusion, you agree that it may be distributed under the project licence. Identify third-party material and preserve required notices. Flag any licensing uncertainty before including the material.
