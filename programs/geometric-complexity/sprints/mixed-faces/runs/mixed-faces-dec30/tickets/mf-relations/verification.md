# Numerical dependence tests, verification and remaining decision

**Author result for [faces](../../../../../../OBLIGATIONS.md) in the [mixed-face experiment](../../../../SPRINT.md), 30 December 2026.** Parent [numerical pool test](../mf-intersect/shared.md) at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a`. The [independent check](../mf-check-sharp/review.md) at `6dd708330572f4ef982f24e467cb1251dfa4b244` confirms the earlier finite sampling lower bound for exact faces. Its verdict does not cover this ticket.

## Decision

The unrestricted order for preserving all dependencies is still open. The current range at $`p=m`$ is $`\Omega(pm^{3/2})`$ through $`O(pm^2)`$. The lower estimate uses just the common mixed readings in [the sampling proof](../mf-intersect/sampling.md). The upper construction in [the relation model](relations.md) uses one section and preserves the values. For actual faces the [paired construction](../mf-red/paired.md) at `a43f110fe3779b652994747a04c86a705a589c6f` gives the same upper order. Here are the additional obstructions.

| Choices allowed | Necessary consequence |
|---|---|
| Arbitrary real sections satisfying (2) | [Large fibers](fibers.md) at `312c26196cfc328a4e949d5b01f1c120347a36c2`. Almost all tests require excess dimension $`\Omega_C(pm^{3/2}/\log m)`$ at width $`Cpm^{3/2}`$. Bounded overhead relative to the displayed face forces cubic width. |
| Arbitrarily coordinated numbers and supports | [Both spaces](spaces.md) at `84e057132c5856f859043de145f8d74d741caf71`. The slack columns and the decoder rows each need rank $`\Omega_C(pm^{3/2})`$ at that width, with pairing rank $`m^2+2pm`$. |
| Arbitrary numerical changes inside the old masks after random address assignments | [List obstruction](lists.md) at `2b10bbf1f0c244a5ee5fb47ce11f1c9469958ad4`. Almost all assignments still need $`\Omega(pm^{3/2})`$ slots contributing outside the masks. |
| Every address assignment with fixed auxiliary supports | [Mask count and construction](addresses.md) at `63ea0322648af15797e4bb81e81ddce5a092ce99`. Exponential rate $`1/2`$ in $m$ for this stronger requirement. |
| Adaptive changes to independently sampled positive entries, counting changed positions and rows | [Numerical distance](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727`. With high probability a repair at this width costs $`\Omega_C(pm4^m)`$ positions in $`\Omega_C(pm^{3/2})`$ rows. |
| Every subset rank agrees, including mixed-label subsets | [Four-column example](finite.md) at `69ec06c0f1828221077c1da736858f02a319be4c`. At $`p=m=2`$ both sections pass the numerical pool comparisons. Only one section preserves the dependencies. |

The extra quantifier over all replacement preimages in (16) is confined to actual face preservation. The geometry concerns the original lift. A variable optimizing translate may change the columns. There is no bound here for unrestricted addition or signed computation.

## Local sharpness and a next test

For the sparse cube lemma (17) alone, the logarithm is necessary. Partition $m$ bits into blocks of $k$ bits, $`k\mid m`$. Use all $`2^k`$ word indicators per block. Every row has density $`a=2^{-k}`$, and linear combinations read the $m$ bits. The rank is

```math
               1+\frac{m}{k}(2^k-1)
                          =\Theta\big(m/(a\log_2(1/a))\big).
```

Indeed share the constant and then omit one indicator per block. Varying each block separately proves independence. The residual differences in (18) have rank exactly this number minus $`m+1`$. The indicated zero and unit columns project to an affine basis under the constant and the $m$ bits, and the residuals lie in the kernel of those readings. This is a **single** free-bank example.

The obstruction to making this control global is simultaneous use on opposite fibers. Fix a qualifying label and a test. For each left word $x$, the active decoder directions together have large mean rank by (21), while the full column differences supported there must contain the common null directions from (18). The same statements apply on the right with the same decoder. A next decision is whether the span of the differences (18) on a **single** label must already have dimension $`\Omega_C(m^2)`$ at the sampled width, improving (19) by the logarithm. The block example prevents deriving this from the sparse rank of one free bank alone. Test intersections between the two families of residual spaces at the same physical slots. Even a positive answer would require a further bound on sharing across labels.

A proposed shortcut of using the [digit addresses](../mf-cubic-norm/proof.md) at `c80e3e38ad2e8fa59e453f7f1675186404552a26` runs into the opposite orientation. In (5) there, a scalar on a specified left-pattern slice can use a coordinate of the right bank depending on the left word. On any active left slice the right support of that scalar contains at least half the words. Combining a left-affine and a right-affine array by fixed linear maps stays inside [the signed sum class, (1)](../mf-shared-digits/sharing.md) at `b017cb3217d5b800b0d5677feca58360bffa3ef1`. For exact faces that result gives cubic order. In (2) one only asks for mixed recoveries, so the additional prescribed singles used in that proof do not come for free. Neither comparison supplies a realization with both projections sparse.

## Reproduction

Run from the repository root with the pinned toolchain.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-relations
python3 -B "$d/replay.py"
for f in Relation Fibers; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[replay.py](replay.py) uses integer elimination, preserving exact real ranks for these rational examples. It checks the following.

* All 64 prices on the 64 atoms at balance two, including inactive atoms. It checks the two sections on all 1,024 restrictions of special columns per section, verifies the separate ordinary singletons, and finds eight kernel failures versus zero. The decomposition into singleton and special columns and the pool argument are by hand. An explicit common decoder on the 71 undoubled auxiliary rows of the successful section gives ranks $`64,16,12`$ for the columns, decoder rows and pairing.
* All 576 pairs of permutations for (11) with two bits, both orientations, all bit pairs and every choice of words, totaling 294,912 entry recoveries. Also 288 tests reading a bit from the rank on the intersection in (9), using all permutations of the last-bit-zero subcube at three bits.
* Five block sizes in the local control above, with ambient bit lengths four through nine. It checks the rank, support density, linear recovery and exact residual dimension. These finite computations do not establish asymptotic probability bounds.

[Relation.lean](Relation.lean) proves the common linear decoder equivalence, cancellation of fewer than $m$ extra rows, the span test for reading a bit, the rank lost under quotient by extra directions, and the scalar tilt estimate. [Fibers.lean](Fibers.lean) proves (17) from the support probability cap and the mean sparsity bound, and the missed-incidence estimate of (21). On Lean 4.19.0 all seven `#print axioms` outputs list only `[propext, Classical.choice, Quot.sound]`. The earlier [weighted-sampling formalization](../mf-intersect/Sample.lean) checks its own moment argument. The geometric statements, conditioning and counting, applications to the lifts, and the asymptotic conclusions here remain hand proofs.

## Comparisons and limits of the search

Searched 30 December 2026. Program-index queries included `mixed readings shared slot dependencies` and `dimension preimage face affine section`. The earlier [local rank comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/rank.md) at `e0f51f10ec2fd7f33230d68b56eb276bbd3ff139` counts directions **in the output of an added summand**. The excess in (16) lies in the kernel of projection in a single lift. The two counts have different resources and different quantifiers.

Academic index snapshots reported S2AG CS v2 of 10 November 2026, arXiv bulk 316 through 29 December, Crossref to arXiv through July, and selected dated updates. Searches included `linear data structures systematic rigidity`, `number zero patterns polynomials`, `matrix rigidity` and title variants on dimension, variables and hidden vertices in extended formulations. Some broad abstract queries exceeded the local temporary-space cap. Title-only searches and external primary texts were used to narrow the comparison. Sampled citation and reference searches under the preprints and publication identifiers below. The zero-pattern and ITCS publication identifiers had no local match. Several reference lists were empty, and for the hidden-vertex article the partial incoming set was from an OpenAlex update. Priority and complete version reconciliation remain open.

* [Rónyai, Babai and Ganapathy, JAMS 2001](https://doi.org/10.1090/S0894-0347-01-00367-8), [author copy](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2), Theorem 1.1 and Section 3. Their sum-of-degrees bound gives exactly the estimate used in (7) after bounding all degrees. Their Section 9, Theorem 9.4, already uses zero patterns to count projective representations. Here (8)–(10) count assignments to given supports, and (13) includes lists of supplementary spaces.
* [Rothvoß, Mathematical Programming](https://doi.org/10.1007/s10107-012-0574-3), [arXiv v1](https://arxiv.org/pdf/1105.0036v1#page=8), Theorems 3–4, counts possible binary hulls via encodings of small formulations. Our projected words are fixed. The randomized objects are assignments to masks or numerical values on a section.
* [Natarajan Ramamoorthy and Rashtchian, ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.35), [arXiv v1](https://arxiv.org/pdf/1910.11921v1#page=17), Theorems 2–3 and Lemma 14, provide rank-one queries and cell sampling comparisons. The systematic binary rigidity theorem uses distinguished coordinates. The present argument allows arbitrary real directions and samples whole fibers in (21).
* [Pashkovich and Weltge, Operations Research Letters](https://doi.org/10.1016/j.orl.2015.01.004), [arXiv v1](https://arxiv.org/pdf/1404.2752v1#page=4), Theorems 2.2 and 3.1. They study vertices of minimum extensions that project to nonvertices. Here the additional directions are forced even **within the hull of selected preimages of winning vertices**. No assertion about hidden vertices is made.
