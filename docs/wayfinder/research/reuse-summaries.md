# What can a shared finding forget?

**Inference:** Two revisions can share an answer only to the extent that the distinctions lost between them cannot change that answer **or its explanation**. A current route to a test and a current reason to run it are separate claims.

## Skyframe: a miss can be an input

[Bazel’s Skyframe reference, Evaluation and Incrementality](https://bazel.build/reference/skyframe#evaluation) warns that unregistered reads can produce incorrect incremental results. Bazel invalidates dependents of changed inputs, then can stop propagation through a recomputed value equal to its old value. Equality cuts off that reason for invalidation, not another independent change. [Mapping to Bazel concepts](https://bazel.build/reference/skyframe#mapping-to-bazel-concepts) distinguishes directory entries used for globs from file contents: editing a matched file need not change membership; adding a new match can.

In Bazel 8.4.0, [package lookup tries candidate names in priority order and requests file values through the environment](https://github.com/bazelbuild/bazel/blob/8.4.0/src/main/java/com/google/devtools/build/lib/skyframe/PackageLookupFunction.java#L172-L204). [An unavailable value suspends evaluation; a known non-file permits fallback](https://github.com/bazelbuild/bazel/blob/8.4.0/src/main/java/com/google/devtools/build/lib/skyframe/PackageLookupFunction.java#L311-L323). The winning file alone does not justify the choice. Earlier misses matter; candidates after the first success need not be examined for that choice.

**Failure case:** Under [TypeScript’s file extension substitution](https://www.typescriptlang.org/docs/handbook/modules/reference.html#file-extension-substitution), `./isWeekend.js` can resolve to `isWeekend.js` until `isWeekend.ts` appears. Neither the import nor the old winner changed. Reusing just those two facts now points to the wrong TypeScript target. This says nothing by itself about what the test runner loads.

## ThinLTO: the summary answers a narrower question

[Clang 18.1.8, ThinLTO introduction](https://releases.llvm.org/18.1.8/tools/clang/docs/ThinLTO.html#introduction) separates analysis of merged summaries from subsequent importing and transformation of function bodies. The thin link can omit reading bodies for that analysis; the summary does not replace the bodies. [LLVM 18.1.8, `computeLTOCacheKey`](https://github.com/llvm/llvm-project/blob/llvmorg-18.1.8/llvm/lib/LTO/LTO.cpp#L86-L241) considers compiler version, code generation settings, the current module hash, exports, imported module hashes **and** imported symbol sets, among other inputs. Even the same imported symbols can come from changed modules; even unchanged modules can supply different selected symbols. This is evidence about backend reuse, not a guarantee that every change affects behavior.

## Applying the distinction to the Friday test (inference)

A candidate needs one current, supported path: the test calls the business-day calculation, which consults the changed `isWeekend` when deciding which days to count. It does not need an inventory of every caller. Unchanged imports alone establish neither call nor the decision. If the calculation advances day by day, skipping Saturday, excluding Sunday from `isWeekend` makes Sunday eligible before the Monday the test expects for Friday + one business day. **Run this test to check that boundary.** This is not an observed failure, a pass, or a claim that no other test matters.

A route can survive the edit while the old explanation cannot. If the Sunday change, the caller’s use of the predicate, or the Monday assertion is no longer supported in the relevant revisions, the route alone cannot justify that explanation. Conversely, missing evidence for a route is not evidence that no route exists.
