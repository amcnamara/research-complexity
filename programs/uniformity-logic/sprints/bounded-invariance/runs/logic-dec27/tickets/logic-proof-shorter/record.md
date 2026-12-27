# A uniform decision at exactly the requested size

**Candidate theorem.** Let $`\theta`$ be an ordinary first-order sentence using just two reusable variable names, equality, simple undirected adjacency and a unary predicate naming the first vertex. For every fixed nonnegative integer threshold $`f(n)=o(\log(n+1))`$ computable in polynomial time on unary input, there is **one deterministic algorithm** on $`\theta,1^n`$, $`n\ge1`$, deciding the following question in time polynomial in $n+1$ for each fixed sentence.

Does one labelled graph on **exactly** $n$ vertices give true on at least $f(n)$ choices of the first vertex and false on at least $f(n)$ choices?

In particular the answer to the algorithm question for
```math
 f(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil
```
is **yes, unconditionally**. Count vertices, with each evaluation using its own singleton on the same edge table. All computations are charged, including setup and writing. No advice, effective degree or supplied rate of convergence is assumed. The statement also permits oscillating thresholds.

## Why uniformity is possible

Let $`W_\theta(n,k)`$ express this graph condition with count $k$ held fixed independently of $n$.

1. [Projection and realization](projections.md) give an explicit $`H_\theta(k)=2^{O_\theta(k+1)}`$ above which all sizes have the same answer $`U_\theta(k)=W_\theta(H_\theta(k),k)`$ for positive $k$. A point that can be singled out by two evaluations may have to be kept. The ordinary words with all two-view projections doubled admit a common legal edge bit on each pair, even when the full words never occurred. Testing whether one row meets all requests to the exceptional vertices costs singly exponential time in $k$ per sentence. Existence of the tables would still need to be decided.
2. [Homogeneous selection and fallback](ramsey.md) do that in $`2^{O_\theta(k+1)}`$ deterministic time. Only four positions can occur in any one lookup. If arbitrarily large counts occur, finite Ramsey supplies a successful description of the selected tables in a fixed finite search space for every $k$. Otherwise an increasing exhaustive search on failure never needs to go past the first impossible count. The algorithm uses neither a decision of unboundedness nor an input bound on this search.
3. For the assigned count, once $`k\ge10q+8`$, with $q$ the number of quantified occurrences rounded up to one, the envelope is **strictly below** the first size $`2^{(k-1)^2}`$ in the block. The whole block has one answer. Since the eventual fixed-count bits decrease weakly with $k$, each fixed sentence here gives a finite or cofinite set of sizes. The uniform algorithm works without knowing which. For general sublogarithmic thresholds, there are only finitely many early sizes per sentence below the corresponding envelope.

## What follows for first words

Let $`X_2`$ denote length nonemptiness for every $`\mathrm{NE}`$ language, and $`M_2`$ recovery of the lexicographically least accepted word at that length or absence. Use input $`1^h`$ and deterministic time $`2^{O((h+1)^2)}`$, per language.

* [The comparison](comparison.md) shows that even $`X_2`$ suffices. At the shorter count the old offset test fails already for an empty language. A graph missing all grid edges still has enough passing selectors. Enlarging the block cannot repair the test.
* [The matched clocks](clocks.md) identify what the earlier exact-size construction captures **at its original logarithmic count** if allowed a quadratic exponent in binary size. Under the pinned window theorem, testing its last offsets is equivalent to $`X_2`$, while testing all offsets is equivalent to $`M_2`$. One fixed sentence suffices.
* [The recursive oracles](oracles.md) show that even deducing $`X_2`$ from the new graph algorithm fails relative to a common oracle. In another oracle $`X_2`$ holds and $`M_2`$ fails even on a language with words at every length. These are limitations on relativizing proofs. An ordinary implication from the new graph algorithm to $`M_2`$ would prove $`M_2`$ unconditionally. That assertion remains unresolved here.

## Verification and next decision

[Sources and pins](sources.md) distinguish the earlier inclusive review, the earlier exact-size estimate and the published ingredients. This candidate has no independent verdict. Priority is unresolved. The result is confined to a fragment under the proof and endpoint obligations. It leaves the full bounded-invariance question and polynomial translation of proofs open.

The next decision is whether an independent check confirms the unconditional theorem for **all** polynomial-time unary sublogarithmic thresholds. The mathematical checks needed are the restriction of the tables while keeping the whole graph, simultaneous fulfillment of exceptional incidences, and the uniform fallback bound. A separate question is whether one can obtain an effective bound for the bounded branch. The decision here requires none.

**Lean 4.19.0.** All three local files checked with warnings as errors. [Projection.lean](Projection.lean) covers the compatibility, row and preservation lemmas. [Assembly.lean](Assembly.lean) constructs one simple graph from the stipulated local choices. [Uniform.lean](Uniform.lean) covers the envelope bounds, block arithmetic, logical decision and fallback cap under the stated hypotheses. The printed axioms for `preserved` and `decision` were empty. `envelope` uses `propext` and `Quot.sound`. The other printed local lemmas use `propext`, `Classical.choice` and `Quot.sound`. I also reran the pinned [trial lemma](../logic-proof-prescribed/Diagonal.lean). `stable` uses `propext`, and `stage` uses all three. Formula induction, table extraction, Ramsey, size accounting, machine clocks and oracle construction are hand arguments.

**Finite checks.** [The controls](controls.md) exercise single-view failure, absent words, all 127 nonempty restrictions in a seven-position example, 112,576 row cases, 21 oracle budgets and [828 offset comparisons](clocks.md). [Edited graphs and endpoint checks](offsets.py) test 450 windows, 240 blocks and two relabelled graphs of sizes 49,151 and 49,152. Erasing 224 grid edges from each and changing the tile codes leaves 15 true starts, above the new requirement four and below the old 16. These controls check the specified examples, without deciding arbitrary instances.

### Replay from the repository root

```sh
set -e
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
d=$t/logic-proof-shorter
rev=eaa4402520b36eeb742822d662dc4bb589f2e7fb
git diff --exit-code "$rev" -- "$t/logic-proof-prescribed/grids.py"
python3 -B "$d/controls.py"
python3 -B "$d/offsets.py"
for f in Projection Assembly Uniform
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/$f.lean")
done
git show "$rev:$t/logic-proof-prescribed/Diagonal.lean" |
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 --stdin)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Intermediate revisions preserve the [main construction](https://github.com/amcnamara/research-complexity/commit/fb0d6074f7ad280221bdfff426721fa1de6b6bf2), [oracle and offset comparison](https://github.com/amcnamara/research-complexity/commit/2d231326a810745cd2a7c1be8086d5b48c0c50dc), [formal assembly and stress tests](https://github.com/amcnamara/research-complexity/commit/6fe463f2966c5666b6c83a4e8a374cdbabbe3dee) and [matched time bounds](https://github.com/amcnamara/research-complexity/commit/c7745aa40f604715ef3c021dc9ea4357e6e29617). Use the accompanying result revision for the final cost accounting and evidence.
