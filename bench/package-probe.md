# Can a package explanation stand in for a fresh import?

**No in this fixture.** Gush and npm agreed about which parents installed the two copies in every phase. Only the root copy's export changed. Node followed the new target and both compilers caught its incompatible declaration. Reusing the parent chain as a cache key would have hidden a real error.

## Repeat the comparison

Use a disposable Linux x64 environment without credentials, network or project mounts. Copy [the probe](package-probe.cjs) and [its tests](package-probe.test.sh) into a bench directory. Supply trusted tools on PATH, including the full tsb distribution with its library directory. No project install is needed. The scripts do not create a sandbox. Skip both commands to bypass the experiment.

```sh
node bench/package-probe.cjs
sh bench/package-probe.test.sh
```

Tested 2027-01-01 with Docker Desktop Linux, Node 24.14.0 bookworm-slim, npm 11.9.0, TypeScript 5.9.3, [Gush 0.2.1](https://github.com/Grandbusta/gush/releases/tag/v0.2.1) and [tsb 0.1.0](https://github.com/mjackson/tsb/releases/tag/v0.1.0). Release archive SHA-256 values checked before execution.

| Linux x64 archive | SHA-256 |
| --- | --- |
| gush-0.2.1-linux-x64.tar.gz | `1f8dd1d03d1dbc947aa890fbb36b0e2ea9fc5af5458cfce879c00361e55d29f9` |
| tsb-0.1.0-linux-x64.tar.gz | `04c6b3b5be8579ac20d00a6a340e9196c103ab8fbda84d347130eb077935285f` |

## Observations

The probe creates an inert tree and starts fresh commands for every row. Both copies of dep are 1.0.0. The importer assigns the exported value to a number. Only the top manifest's exports field changes. The types field continues to point at a.d.ts.

| Root target | Target inside `via` | Gush why and npm explain | tsc and tsb |
| --- | --- | --- | --- |
| a.js | a.js | Both chains match | Clean |
| b.js | a.js | Both chains match | TS2322 at 1,30 |
| a.js | a.js | Both chains match | Clean |

The JSON uses 0 for clean and 2322 for the diagnostic code. Both compilers exited 2 on the error. tsc wrote to stdout and tsb to stderr. An initial standalone tsb invocation failed without tsconfig.json. Both now use the same explicit Node16 project with noEmit and skipLibCheck. A preliminary run changing both exports and types also left raw Gush why and ls output unchanged.

The empty baseline failed the three-row assertion. The full test checks the real commands first and then rejects a failed helper, empty explanation and false compiler success. It checks fixture bytes and names before and after each phase. A nonzero probe exit means no usable result. Keep running the project's normal checks regardless.

## What this leaves open

- [Gush placement](../docs/wayfinder/issues/49-package-explanation.md) still needs its prerequisites, workspace retargeting, cycles, permission failures and measured work saved. This fixture compares selected chain fields only. No upstream code is bundled.
- [tsb source review](../docs/wayfinder/research/blood-typescript-tools.md) covers a different revision from the release. On native Windows x64 one upstream test passed on [b1e5684](https://github.com/mjackson/tsb/tree/b1e56849849a6e63c1660ca2602f3afb5877b1a7) in a disposable source copy with the toolchain changed from 0.0.22 to 0.0.26. Command was `blood test src/api_tests.blood -k "standalone module request extraction"`. This tested in-memory requests and resolution only. Native CLI parity, changed edges in a warm session and performance remain unverified.
- Keep both tools outside the product until a comparison with direct project commands demonstrates less work with equally fresh answers. Reject reuse on any stale edge or missing diagnostic.
