# Paying for changes to outside pairs

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [signed grid](../../../../MODEL.md) · 2 January 2027 UTC

**Decision.** Retire universal coverage by comparisons keeping the outside pairs fixed. A shared high-rank correction with a separately certified difference works on both genuine ternary families, all the boundary tests and growing overlapping groups. One polynomial lift covers these families at once. The proposed common count test fails on other genuine inputs even with input-dependent partitions. Separate count choices overcome that failure but restricted access to the input can make selecting them exponentially expensive. **Polynomial or quasipolynomial coverage of the whole grid remains open.**

## Positive result

Use [the signed lift](payment.md) at heavy threshold $1/12$ with at most four named rare labels per term. Test the heavy deletion inequality on every 36-element heavy subset. On the remaining cuts decompose the actual homogeneous quadratic coefficient by coefficient into payments, each nonnegative on the entire reduced domain. A payment may use all heavy bits, the named rare bits and two selected counts. Coefficients of either sign are allowed. All gates determining the count classes are forced by the input bits.

For a group of rare labels keep the local payments avoiding that group. This gives **one** quadratic on the outside. Everything removed has its own nonnegativity tests using the same witness. On the ternary lines the correction deletes a diagonal block of interactions up to the uniform perturbation. The finite differences change by more than the earlier tolerance. At a tie both sides vanish. The same lift excludes the strict neighbor even when all singletons and the mass are fixed.

[The combined construction](rows.md) uses one coefficient identity across all generated positions. It covers the following with two row thresholds per intersection and polynomially many inequalities, polynomial coefficient precision and polynomial generation cost.

* The genuine ternary examples in [the previous slope proof](../cc-design-bundle/slopes.md) at `bfa4fa47513101ba876a19e953bf9f3e590945d1`, their positive smoothings and all relabelings.
* The disjoint rare cells in [the recovery bound](recovery.md), laminar rare groups, and equal-weight rows and columns with no private label in [the crossing example](rows.md#conditions-on-a-law). Arbitrary heavy completions are allowed subject to the stated rare grouping. Intersections of logarithmically many rows give a quasipolynomial variant.
* The hidden layouts of [the selector obstruction](switch.md) with their prescribed centers. [The full-field generator](layout.md) recovers classes and a suitable orientation, including when there is a choice. Each comparison can depend on the partition recovered by earlier comparisons.
* The common parity array, zero, the block tie and free point, the coupled positive trades and an unbounded family of free points. The [control proof](payment.md#the-coupled-trade-and-remaining-controls) uses the pinned layouts at `40d790857fd93590e367000b2fee15cab73212bc`. The positive witnesses need no distinguished hidden distribution.

For each of these assertions the input is a **pair of unsigned fields per edge**. Equivalent names, including cancellations, get the same tests. Every input with a negative entry or a negative cut reading fails, across the entire grid. The other word modes retain the common winner. The construction permits fractional auxiliary variables, with all physical gates and tests paid in [bound (3)](payment.md#one-physical-lift). No claim uses a chosen shift of the Hamming table. Making a total transfer would require one common lift accepting **every** genuine name. The lower bounds here concern particular comparisons and impose no restriction on the true optimum over real redesigns and admissible positive shifts.

## Four limits and what they leave open

| Evidence | Necessary cost and first escape |
|---|---|
| [Rank](rank.md) and [sampling](sample.md) | At $`s=3^d`$, on groups with $`2^{d-2}`$ to $`2^{d-1}`$ options, inverse-polynomial near-tie coverage with quasipolynomially many records safe under simultaneous flips requires correction rank at least $`2^d/(\log s)^{O(1)}`$ somewhere. No bound on magnitudes or fixed partition is needed. One rank-one square passes the weak one-flip test. |
| [Sharing](sharing.md) | With fixed weights over an outside section of $n$ free lines, retaining a constant fraction of strict readings on an inverse-polynomial fraction of inside words costs $`q\,2^{\Omega(n/q)}`$ records at shared pair dimension $`1\le q=o(n)`$ in the stated growth regime. Blocks attain this order on the section. It is possible instead to pay for the discarded strict readings as above. |
| [Common state](recovery.md) | Disjoint rare cells force recovery of their counts from individual quadratic payments. For cell size $p$ and $t$ adaptive membership probes per payment, a common state admitting updates on insertion has $`\log_2 K\ge (l/2)(1-2t/(p-1))\log_2 p`$ for $l$ paid cells. This survives smoothing. Separate counts escape. |
| [Separate choices](separate.md) and [reversible changes](switch.md) | Two cut evaluations recover a ternary character. At $`m=\lfloor s^{1/11}\rfloor`$, $`3^{m-o(m)}`$ positions are necessary in the quadratic model when the number of probes and the logarithm of the state count are polylogarithmic, when each position sees the allowed numerical signs and its own raw reads missing enough bits at a level in the prescribed band. Together the positions may see every bit. Arbitrary nonlinear payments also require exponentially many positions if they cover every disjoint strict test. Unrestricted bit use escapes on these examples. |

The remaining constructive question is to generate enough separate count classes from unrestricted signed fields for **every** genuine array, or certify the difference without these classes. A direct test of a successor is whether it can expose overlapping long rare groups whose pair neighborhoods do not separate any of their outside labels and whose designated polynomial admits several signed generators at once. Failure to recover one proposed law alone would be inconclusive. The proof needs just one sound coefficient identity, and the counts do not have to describe masks.

## Checks

The [sprint controls](../../../../controls.py) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e` and the [coupling checks](../cc-marginal-coupling/coupling.py) passed. From this ticket directory run

```sh
for name in cross shared paid recovery separate layout rows
do
    python3 -B "$name.py" || exit 1
done
```

| Replay | Coverage |
|---|---|
| [cross.py](cross.py) and [shared.py](shared.py) | 81 partitions, 5,184 paired readings, 13,824 free-line configurations, 53,248 interpolation checks |
| [paid.py](paid.py) | 1,056 simultaneous original and smoothed readings, both neighbors four bits away, 27 coupled cases, 14 block names through depth 2048, parity, cancellation, zero, negative difference and three larger free points |
| [recovery.py](recovery.py) | 99,840 insertion readings and 7,560 disjoint swap checks |
| [separate.py](separate.py) | 6,561 character entries, all four-variable column families, 2,736 digit changes and the reverse mass calculation |
| [layout.py](layout.py) and [rows.py](rows.py) | Four layout counts, 1,040 signed profiles, disjoint and nested sets, crossings with equal weights and a dense recovery failure |

[Cross.lean](Cross.lean), [Shared.lean](Shared.lean), [Payment.lean](Payment.lean), [Recovery.lean](Recovery.lean) and [Separate.lean](Separate.lean) passed Lean 4.19.0 using the checkout mathlib and `--trust=0 -DwarningAsError=true`. The 24 printed results use only `propext`, `Classical.choice` and `Quot.sound`. They cover the finite inequalities, algebra and weighted counting steps listed in each note. The constructions, probability and dimension arguments, general selection bounds and physical costs are hand proofs. No large lift was generated. Independent review is open.

## Source and priority boundary

See [the determinant comparison](sample.md#checks-and-sources), [block-count indexing](recovery.md#counting-the-necessary-states) and [dimension and rectangle sources](separate.md#source-boundary). The [heavy deletion step](../cc-moment-superposed/cover.md) at `3b11ff17ae31ac9ae6d65053b4670caf6451242d` and [approximate partitions](../cc-marginal-exchange/counts.md) at `ddb9de090ad290c67d2572e7a4a6ad3bf3b6394b` are related positive approaches. The tests here certify the removed quadratic terms on reduced cuts. In particular the choices of count classes can differ across terms of one identity. The selector argument depends on the earlier tight span and comparison boxes pinned in [switch.md](switch.md#one-layout-with-many-representatives-for-every-term).

Searches in the programs and older local indexes included low rank, maximum determinants, cut profiles, selectors missing bits, block queries and rare groups. The local index reported staleness. The academic snapshots are described in [the source note](separate.md#source-boundary). For the basis argument the two [conference](https://doi.org/10.1145/1007352.1007367) and [journal](https://doi.org/10.1016/j.jcss.2007.04.016) identifiers had 75 and 101 local citing records. For the [matrix comparison](https://arxiv.org/abs/2411.13510) the preprint lacked a matched local publication. [Golynski's journal record](https://doi.org/10.1016/j.tcs.2007.07.041) had 18 citing records. The conference identifier `10.1007/11786986_33` did not resolve locally. Reference lists were incomplete and broad discovery was limited by temporary space. These checks give context, with priority unresolved.
