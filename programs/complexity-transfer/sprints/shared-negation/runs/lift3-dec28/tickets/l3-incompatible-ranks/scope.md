# Incompatible ranks on the coupled sweeps

**SPREAD · candidate for reuse.** Two admissible rank extensions can free a switch when their local directions are combined. Even a list of fixed forcing systems of subexponential length fails on the examples here. Nevertheless **the coupled sweeps alone cannot exclude a short sufficient observation** on these families. One positive preprocessing works for every covered count and order, preserving every actual row and never increasing global height. It makes every fixed step silent, and a sufficient decoder must still distinguish each moving deletion. It also reduces the raw decision to fixed points within the reviewed residual. An unrestricted improvement of either bound remains open.

Use the [brief](../../../../SPRINT.md) through `483da1b1141c73d59476211223d7516fd7637ba3`, the Lift2 comparison fixed at `c060812c806717c8acbca153a2de1d39121b3dfc` and [the parent](../l3-moving-schedules/scope.md) at `2139d0d6124d90480ecb0406e0071046c1f85062`. Keep the labelled ordered split family, first-core singleton charge, $P=16v$ ports, upward coherent-row closure $U$, downward common-table closure $V$ and zero error on both. Count every physical binary AND and OR and unary NOT, including input complements, once. Constants, wires, depth and fan-out are free. No additional oracle, side observation or random circuit is used. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$.

## What the common observer does

The [two chains](../l3-many-levels/switches.md) through `0079027df0c55f4d355b505175fe9be5f99a1d14` have $T=\Theta(P)$ padding steps. A moving deletion goes from $U$ to $V$. The fixed law starts from the all-closed solution and both words belong to $U$. Uniform translations, permutations, exterior releases and the [residual pin](../l3-moving-schedules/fusion.md#a-sweep-wholly-inside-the-remaining-promise) are retained. The adverse discrepancy $\Delta_q$ averages the positive part of the conditional difference of change probabilities, moving minus fixed. The following conclusions give **different** quantifiers.

1. **Without a supplied observer.** [One timed scalar](timed.md) and [the layout-independent extension](universal.md) are globally sufficient. For the prescribed geometry and public timing, all independent switch installations may be chosen after this scalar, including arbitrary counts, rank defects, layouts and translations **between trials**. Hold one installation on a piece for its tested sweep. The scalar has $O(P/\ell)$ changes on each tested trajectory, is silent at every fixed switch step and gives $\sum_q\Delta_q=T$. Positive size is $O(P^5)$ and a parity decoder costs at most $`3\ell-L+O(1)`$ NOTs with $O(P^3/\ell)$ gates. Global positive height is linear and actual seven-rank loss is zero. The counterexample is to deductions from those trajectories alone. The combined count can change linearly during an arbitrary in-path redesign.
2. **With any sufficient observation.** [The one-copy argument](prune.md) applies to the prescribed classes below, independently of timing. It costs $O(P^6)$ extra positive gates even for $O(P)$ overlapping monitors. It gives the same pointwise discrepancy at **unchanged global height bound**, for positive chains and separately for all raw chains. A decoder on the old outputs alone still works. The transformation assumes a supplied observer. An observer already saturating a size cap may exceed it after preprocessing. The signed conversion below leaves explicit slack. For the unique-row examples, even linearly many nested activations at a fixed exterior give a single image. [The earlier substitutions](masks.md) give a separate three-copy argument on guarded feasible faces.
3. **A direct restricted decision.** The positive bit (14) conjoined over these same monitors accepts all $U$ and rejects the downward closure of all indicated moving negatives, including those in the original residual, with zero NOTs and $O(P^5)$ gates. The critical relaxation fills a fixed coset from a single hit. This keeps singleton rows that a complete-coset requirement could lose. The remaining unrestricted negatives need separate treatment.

| Class covered by the one-copy argument | Why the test works |
|---|---|
| [Small cut dimension](projection.md) and [two incompatible choices](fork.md) | Join actual assignments only on the shared projected directions. A linear number of independent rank changes can have width zero and need exponentially many fixed forcing systems even at equal count. |
| [Repeated restrictions](reduced.md) | Remove images that cannot match the outside span, intersect inside each option before summing. If the remaining sum avoids the permissions this forces their values. Prediction alone need not certify existence. |
| [Linear shared dimension](wide.md) | Two rounds remove all projected variation despite linear width on every binary tree of the prescribed blocks. The actual labelled installation has a unique upper row. |
| [Grouped basis choices and a final join](colors.md) | A common projection giving a basis for every selection forces elimination, including coupled groups. One extra dimension can allow a stall. A small cut dimension after the restrictions still suffices for the join. |

## Scaling and first missing implication

Let $Z$ be the original disagreement set of [the reviewed pair](../l3-review-projections/review.md). It suffices to provide a raw $G$ on $`Z_Q=Z\cap\{x:Q(x)=x\}`$ for the idempotent preprocessing above. It is strictly smaller for the geometric examples. A negative on one additional unmonitored piece with singleton rows at every monitor is a fixed point in $Z$, even with the same residual pin. This is the first failure of complete coverage.

For an actual signed source on $Z_Q$, $Z$ or the full problem with $k$ NOTs, $u$ binary gates, $u+k\le P^8$ and $N=2^k$, [equations (16)–(17)](prune.md#it-suffices-to-decide-fixed-points-of-the-residual) give one sufficient positive scalar with at most $N+r-2$ strict changes on positives and $F\le N+r-1$ in the original grid. Here $r=\Theta(P/\ell)$ counts the raw weight bins. For $N=O(P)$ the joint positive cost even with the grid is at most $`\sum_j 2^j u_j+O(P^7)`$, using the actual last NOT ancestor layers. This is at most $P^9$ eventually for $N\le P/2$. For larger $N$ the endpoint lower target already holds. At $N=O(P/\sqrt\ell)$ it costs $O(P^9/\sqrt\ell)$. An arbitrary saturated source gives no assurance of positive price $P^8$.

* A uniform ninth-power exclusion of even constant fractional grid loss at some positive constant times $P/\sqrt\ell$ would imply $`k\ge\ell-L/2-O(1)`$. At a small positive fraction of $P$ it would imply $`k\ge\ell-O(1)`$, choosing the fraction small compared to $F_0/P$ if necessary. At all fixed multiples of $P/\ell$ it would imply an unbounded excess over $`\ell-L`$. The implications hold even if the exclusion is limited to the normalized records. A small discrepancy estimate there would have to exclude the records outright since their discrepancy is maximal.
* For the upper direction, [the reviewed merger](../l3-review-residual/review.md) transfers either $`\ell-L/2+O(1)`$ or $`\ell-L+O(1)`$ on $Z_Q$ to one full decision at the same NOT scale within $P^8$ if the raw circuit costs $o(P^8/L)$. Preprocessing is shared once. No circuit meeting this premise is supplied.
* The restricted zero-NOT and short-trajectory results hold at all sufficiently large orders at fixed degree. There is **no unrestricted unbounded gain**, even on a subsequence or at another fixed degree here. Retain the induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises for the current $`\ell-L-O(1)`$ lower comparison and the [reviewed](../l3-review-windows/review.md) $`\lceil\ell\rceil-17`$ upper one. The installation uses the supplied packing. The order arguments need no new lifting premise.

A discriminating next test would require movement of the hidden rank data on one trajectory, persistent shared dimension even **after** (11), and avoidance of a polynomial family of overlapping positive support tests. A different route is to prove a direct grid bound for globally short records already fixed under $Q$. Neither requires a fresh minimum to improve after conditioning a prefix.

## Related evidence and priority

* The [original omission test](../l3-observation-height/escape.md) through `3a60baa0cb214d27c2014763f1ae555378cd8f70` hides permission flips on an individual installation. The joint timed scalar here also handles the changing exterior without exposing its raw bits or publishing any older scalar. The [prefix minimum example](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` and [many layouts on a coupled component](../l3-coupled-marginals/layouts.md) at `30d77c0d44c932568a569cd464ab1b99287d877d` concern prefix gains. Our statements allow redesign of the entire observation.
* [Dependent switches](../l3-dependent-switches/result.md) through `ffaa5b465627671d3302e976da40e021897242e5` also use exterior counts, small projections and fallback on disagreement. All-prefix independence through the first dependency and rare individually independent paths concern variation of the permissions inside a given system. Here the layouts themselves can have incompatible directions. The universal timed argument extends to small opened projections under the stated sign laws. The unconditional trials proved here use independent switch units in each selected layout.
* [Tuple pruning](../l3-independent-bins/dimensions.md) at `c80a2355b02ae48f859d9c97c5b211158f274afb` preserves consistent assignments and diagnoses possible loss of odd coefficient solutions. [Hidden slopes](../l3-hidden-slopes/detector.md) at `19bde25d69ca3e17ee773ff0bf6461c13b6c589d` use positive deletion on sites. In (14)–(17) preservation is required for actual raw rows. The negative closure is downward. No coefficient completeness is used. Exact upper support on the affine installations permits silence by one monotone input change.
* Semantic and lexical searches covered the program and local history for coupled paths, projected choices, tree realizations, preservation of supported tuples and rank-many-color binary matroids. The local history index reported staleness. [The projection proof](projection.md#provenance-and-checks), [the support proof](prune.md#precedents-and-checks) and [the basis argument](colors.md#a-common-projection-with-full-rank-on-each-transversal) give the primary locators. The academic snapshot was S2AG CS v2 2026-11-10, citing years from 2020 and abstracts from 2018, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Title and both-direction citation searches gave no indexed links for Kashyap under `0711.1383` or `10.1109/TIT.2009.2023718`. Bessiere and coauthors gave 16 citing records and no indexed references under `0905.3757` and its arXiv DOI, with no independent proceedings identifier resolved. Bérczi and Schwarcz gave one citing record and six references for `2012.05037`, two and seven respectively for `10.1016/j.disc.2022.112830`. We used the indicated preprints. Equivalence of numbering across editions and priority for this application remain open.

## Reproduction

Use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the repository root.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-incompatible-ranks
for f in projection fork timed masks universal reduced wide prune colors; do python3 -B "$ticket/$f.py"; done
(
 export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
 cd lean || exit 1
 "$HOME/.elan/bin/lean" --version
 for f in Join Fork Timed Masks Universal Reduced Wide Prune Colors; do "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$f.lean"; done
)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

All nine Python replays and nine Lean files passed. The individual notes specify counts, finite scopes and adverse cases. Axiom reports are empty for the three Boolean fork lemmas, `SharedMasks.growing`, `Universal.positive`, `Universal.representative`, `Prune.below`, `Prune.preserves` and `Prune.negative`. They give `Quot.sound` alone for `Fork.inj` and `propext` alone for the join and reduction lemmas and the first three wide lemmas. They give `propext` and `Quot.sound` for `Fork.capacity`, `Timed.parity`, `Timed.chain`, `SharedMasks.select`, `SharedMasks.charge`, `Universal.masked`, the wide numerical bounds and `Colors.eliminates`. The remaining printed results also use `Classical.choice`. Physical realization, couplings, rank and cost arguments and the full transfer remain hand proofs. This is a candidate with no independent review.

### Evidence revisions

| Note and accompanying checks | Commit |
|---|---|
| [Projection](projection.md) | `ffe49538cd05a0854a0db2a9b8694500fc6fd6af` |
| [Incompatible directions](fork.md) | `5c0b6b2d72fec07475b13215393b778ca7c7a1b2` |
| [Timed scalar](timed.md) | `9f7ccb3bc07adc7b653191e98dddcb7c981c95c2` |
| [Three copies](masks.md) | `63a6fa5cffccd794c10420c07db2e4e83980b1f6` |
| [Independent layouts](universal.md) | `4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2` |
| [Repeated restrictions](reduced.md) | `47569b1b22843cd34844ce9cc050e7808afcec42` |
| [Linear dimension](wide.md) | `8fb41ca5ca840cc14c50b3d241d5a5d04c777a93` |
| [One copy](prune.md) | `c0014b8a447b4195732e774fdb159015c592e2bc` |
| [Projected bases](colors.md) | `b06e914842d462730bb3dd241465c05b58829fb5` |
