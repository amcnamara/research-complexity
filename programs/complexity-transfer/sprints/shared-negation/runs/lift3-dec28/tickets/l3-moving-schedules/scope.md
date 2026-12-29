# Moving switch schedules and the remaining decision

**SPREAD · candidate for reuse.** On the same physical pieces with the routed coordinate counts fixed, the answer to the schedule question is **no**. A single small scalar detects all moving deletions for every adaptive choice of switch sites and active nonswitch weights. There is also a negative answer with **all counts variable** under a local rank condition, and for a separate family with linearly many rank changes. If changing the weights permits simultaneous redesign of the counts, local rank defects and incompatible systems without restrictions, the general question stays open.

Use the [fixed Lift2 comparison](fusion.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [revised brief](../../../../SPRINT.md) through `483da1b1141c73d59476211223d7516fd7637ba3`. Keep the labelled ordered split graph, first-core singleton charge, upward coherent-row and downward common-table closures $U,V$, zero error, nonuniform binary AND and OR and unary NOT including input complements, counting each physical gate once. Wires, constants, depth and fan-out are free. Put $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`h=\ell`$ or $`h=\sqrt\ell`$.

## Findings and implications

| Result | Quantifiers and price |
|---|---|
| [Tree count](trees.md) and [terminal count](terminals.md) | One scalar for $`O(P/h)`$ proposed piece and count pairs, at $`O(P^4/h)`$ positive gates. The second count need only be the number of logical coordinates. Neither uses the active raw weight. |
| [All counts](coarse.md) | On the geometric pieces with arbitrary bounded routes, independent switch units and nondecreasing local rank excess (14), $`O(P^5/h)`$ positive gates handle all layouts together. Independent local rows without later pins suffice and are attainable at every large scale. |
| [Common larger systems](envelope.md) | Even a matching of independently released local rows changing the rank excess at linearly many sockets can be covered at $O(P^3)$ per larger system when tested permissions remain forced there. |
| [Interval test](adaptive.md) | For arbitrary producers, fractional loss forces one threshold per trial persistent over all subsets of $`\Omega(h)`$ extra routes at positive density. Easy change tests at just one nearby count every $o(h)$ counts already exclude fractional loss by (11), even when the choice varies by time, switch and exterior. |
| [Residual filter](filter.md) | At $`\ell-L+O(1)`$ NOTs and $O(P^5)$ gates one joint circuit keeps all positives and rejects the inconsistent monitored installations under the stated rank condition. This strictly reduces the reviewed residual and also leaves an explicit negative in it. |

For full coverage the first three constructions have positive chain height $`H=\Theta(P/h)`$ and discrepancy sum at least $`T-O(P/h)`$ on the two coupled sweeps of length $`T=\Theta(P)`$. Their actual seven-rank loss is **zero** by the unread core conflict. The joint grid decision fits $O(P^7)$. These are counterexamples to forcing small change discrepancy by varying only the indicated data. They are compatible with a theorem ruling out fractional loss itself. They impose no witness duty on the final decoder. The sweeps use the original two initial row laws and uniform translations. Pinning a separate internal edge places all tested pairs in the reviewed residual.

[The conversion](fusion.md) takes an actual raw signed decision on either $Z$ or the whole promise, with $k$ NOTs and $`u+k\le P^8`$, to one scalar of positive height $`H\le 2^k+O(P/\ell)`$ retaining at most this many grid levels. The positive price from the signed layers is $`\sum_i 2^i u_i`$ plus $`O(2^k k+P^{7/2}+(2^k+P/\ell)^2)`$. Even including the grid, at $`2^k=O(P/h)`$ this fits $`O(P^9/h)`$ and hence $P^9$ eventually. A source with $u=O(P^7)$ fits $P^8$ here. There is no guarantee of that last budget for arbitrary signed sources at the literal cap.

Thus excluding fractional loss for **all** ninth-power producers at one sufficiently small fixed multiple of $`P/\sqrt\ell`$ implies $`K_8(P)\ge\ell-L/2-O(1)`$ and the same bound for a raw residual decision. Excluding every fixed multiple of $`P/\ell`$ implies an unbounded excess over $`\ell-L`$. An exclusion on every sublinear-height subsequence gives $`\ell-O(1)`$. The conversion uses the actual certified words. It asks for no uniform prefix savings on fresh minima, which face [the width-four example](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927`.

In the upper direction, supplying a raw answer on the smaller residual at either target count and $`o(P^8/L)`$ gates would give a full decision at the same NOT scale within $P^8$ by (18). The fixed-degree unbounded upper saving proved here is **restricted** to the covered task. There is no unrestricted gain on all orders or a subsequence at eight or another fixed exponent. Keep the current $`\ell-L-O(1)`$ lower comparison under induced packing, fixed-alphabet Index lifting and rational Tseitin degree, and the reviewed $`\lceil\ell\rceil-17`$ upper comparison. The routing and localization here use the supplied packing. The interval and filter deductions require no new lifting premise.

## Remaining obstruction

The first unsuccessful general step is (16) of [the search proof](coarse.md#the-rank-calculation-on-extra-coordinates). An allowed duplicate draw can make a new component of constant size contribute a genuine free direction. Repeating it on a matching can escape a narrow list of aggregate ranks. A common larger system still defeats that example. Simple summation of individually admissible directions need not preserve switch independence. The next useful test would force mutually incompatible extensions while retaining the two coupled laws, then either certify a sublinear sum for the actual producer or find another simultaneous implementation. Another independent possibility is to bound the decision loss directly despite the high discrepancy. No size bound on the change event follows here from gate count alone.

## Comparison and coverage

* The [parent](../l3-many-levels/scope.md) at `0079027df0c55f4d355b505175fe9be5f99a1d14` gives the charge on two chains, rank bridge and fixed-weight detector. The [switch source](../l3-observation-height/result.md) through `128979c9f3766ebd265e26e2909f9d77a3f79d3b` supplies the installation and projection. These are candidate inputs. The new steps concern hidden sites and weights, recovery at unknown counts, simultaneous changes and a safe physical rejection test.
* [Concurrent switch work](../l3-dependent-switches/transfer.md) at `222803f8fc162f9ea8a157d280d557fcbf5d25d2` also converts an actual residual circuit to positive data. Its [refinement](../l3-dependent-switches/refine.md) at `2b21e1ca791181dd16cbb68b5f43519ed548335b` uses the same selector substitution and omitted-count recovery on different data. Its [overlapping tests](../l3-dependent-switches/overlap.md) at `8cb290589cabca7a2630c02bc460d508ac99342b` seek a common comparison using code shifts. The [result](../../results/l3-dependent-switches.json) at `ffaa5b465627671d3302e976da40e021897242e5` concerns sufficient vectors and particular ranges of fixed-sign chains. Here one scalar has small height on **all** positive chains but need not suffice. [Parity inside the residual](../l3-total-reads/residual.md) at `4d728c2a4ef92d0b5e23c47678f092f3b58af200` also exploits the actual regional tests. Count the comparison, projection and selector ideas once. The reviewed [pair](../l3-review-projections/review.md) and [merge](../l3-review-residual/review.md) are inputs. Their verdicts do not cover the new constructions.
* [Power of Decision Trees with Monotone Queries, Theorems 4.3 and 5.1](https://arxiv.org/pdf/2301.00136#page=17) gives the adaptive simulation with $k+1$ queries and relates nonadaptive height to alternation for total functions. Here the physical positive network for all cuts, positive-only chain height and the promise are charged separately. [Harsha and Srinivasan v2, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8) supplies the shallow special case as in the parent. Its [literature record](../l3-many-levels/scope.md#pins-comparison-and-priority) covers that identifier and DOI and the short walk comparison. No external priority is claimed.
* Searches included program and historical semantic queries on switch sites, weight clipping, hidden affine data, masks and paired signals, with a stale local index warning. The academic snapshot is S2AG CS v2 dated November 10, 2026 with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv metadata through December 25. Title searches included inversion complexity and monotone queries. Both arXiv `2301.00136` and DOI `10.1007/978-3-030-58150-3_23` returned one S2AG citation and 23 references with zero Crossref links in either direction. The consulted text is the preprint. Markov's DOI `10.1145/320941.320945` returned eleven S2AG citations and no outgoing references. Edition differences and wider priority remain open.

## Pinned artifacts and reproduction

| Evidence | Revision |
|---|---|
| [Fusion](fusion.md) | `d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0` |
| [Tree tables](trees.md) | `c34a15f3b98ca2859dd56adddaddb100c8c4acfa` |
| [Terminals](terminals.md) | `42ea8f9a312b4af6f84649055a5d811c31f06d78` |
| [Intervals](adaptive.md) | `90a92f6166142d2f3a39a16ea56bbc23b6a66f43` |
| [Coarse bins](coarse.md) | `58b600fce011cc459422c1232e475225310c23b8` |
| [Filter](filter.md) | `e03b709cfe01e944976cc1cd7c724077c8edecad` |
| [Larger systems](envelope.md) | `746dedb259552fd5b551a593a175b723719cd49c` |

Use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the repository root.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-moving-schedules
for f in fusion trees terminals adaptive coarse filter envelope; do python3 -B "$ticket/$f.py"; done
(
 export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
 cd lean || exit 1
 "$HOME/.elan/bin/lean" --version
 for f in Fusion Trees Terminals Adaptive Coarse Filter Envelope; do "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$f.lean"; done
)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

All seven finite controls and Lean files passed. Individual notes give the counts, scope and adverse examples. Axiom reports are empty for `Fusion.pin`, `TreeScore.component`, `Terminals.carry`, `FilterTest.safe`, `FilterTest.forced`, `FilterTest.signs` and both envelope lemmas. They show `propext` and `Quot.sound` for the remaining fusion declarations except `rise`, for `Adaptive.topChange`, `Adaptive.persistent`, `Coarse.sandwich` and `FilterTest.liftRank`. All other printed declarations also use `Classical.choice`. The proofs cover local implications including search and fixed point steps. Physical recognition, wiring, conditional laws, rank arguments, elimination implementations, composition and asymptotics remain hand arguments. This is not an independent review.
