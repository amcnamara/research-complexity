# Adverse tests, formal coverage and attribution

These checks support [the comparison verdict](review.md). Run from the repository root with the pinned toolchain and built mathlib.

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-hypergraphs/replay.py
```

[The replay](replay.py) reads all eight parent files with `git show` at `b13a690b45258a88d2ca28d03e2f111788923dee`, verifies their recorded SHA-256 digests and builds in a temporary directory. It runs only `dependencies` and `miniature` from [the pinned audit](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/audit.py). The added physical test at `164066a6f4476ae4c0beee22177d8315e4620adf` and the subsequent application are excluded.

## A list with the right marginals can fail

Take one reader, $`\sigma=4`$, $`h_0=k`$ and one slot per pair of a matching leaving one vertex unmatched. Each pair is completed to all triples through it. This fits $`m-4k`$ eventually. With rank three each slot eventually has one pair core and no singleton, so every point is eligible. Let $W$ be $k$ consecutive field points, a valid image. Put $`E=\phi(W)`$.

For an independent uniform list the probability of touching any pair full in $E$ is at most $`2k/m`$ times the expected number of such pairs, $`\binom{k}{2}/m`$, by the two-point law. Now take the list to be $E$ itself. Every point still has inclusion probability $`k/m`$. This list touches every full pair.

To see the asymptotic difference, average over uniform matchings independent of $E$. One specified pair is matched with probability $`1/m`$, and two specified disjoint pairs with probability $`1/(m(m-2))`$. For the number $Z$ of full pairs,

```math
\mathbb E Z=\binom{k}{2}/m,\qquad
\mathbb E Z^2=\mathbb E Z+\frac{6\binom{k}{4}}{m(m-2)} .
```

Since $`k=\Theta(\sqrt m)`$, Cauchy–Schwarz gives $`\Pr[Z\gt0]\ge(\mathbb E Z)^2/\mathbb E Z^2=\Omega(1)`$. Some deterministic matching achieves at least this probability over the affine map. Thus the product draw matters in (20). The coupled list violates its independence premise.

At $`m=101,k=10`$, [stress.py](stress.py) orders the nonzero squares by squaring the first 50 positive representatives, appends the remaining points in order and pairs consecutive entries. Averaging over all 10,100 maps gives probability $`62295857944/773168218375`$ with an independent uniform list and $`176/505`$ with the coupled list. This tests the full-pair event alone at finite size.

## Mixed edges and adaptive witnesses

Work over $`\mathbb F_{11}`$ with $`k=6,c=3`$ and repeated evaluations of $`(i-3)^2`$, giving $`Y=\{0,1,4,9\}`$. For every background $R$ allow $W=Y$ and all minimal qualifying supports inside $`Y\cup R`$ meeting $`Y\setminus R`$. There are 110 minimal supports overall. Give a choice of $W$ one point for every map, deletion from $`W\setminus R`$ and positive quota that falls after adding the background and deleting the mapped point. Use a single map on both sets. Sum the fixed score and, separately, the maximum over allowed witnesses per background **before** knowing the map.

A pair family consists of the pair itself and all triples through it. Test three such pairs in a matching, a hub and a chain. The last two rows below use one pair $`\{0,1\}`$ followed by a star with center one or four and all 28 pairs of eight other points as its link. Use miniature $`D=2`$, rank three and stopping size eight. For the deterministic checks use the integer inequalities that the residual count is at most the level and the background link count at least that level, with levels $`\lfloor(9/10)^3 d_i/2\rfloor`$. For group steps this is also sufficient. There is at most one singleton in these controls.

| Family | Fixed score | Adaptive score | Local checks | Protected implication checks | Falls allowed by checking only the residual at the singleton |
|---|---:|---:|---:|---:|---:|
| Matching | 89,664 | 92,456 | 240,744 | 0 | — |
| Hub | 122,048 | 122,048 | 99,840 | 0 | — |
| Chain | 109,952 | 111,350 | 139,556 | 0 | — |
| Inside center | 117,816 | 117,816 | 64,512 | 72,324 | 0 |
| Outside center | 84,960 | 85,042 | 90,237 | 67,208 | 13,764 |

The last three columns count distinct mapped witness, background, deletion and quota tuples. At a first singleton deletion the local check requires direct background supply away from the point when the quota is within its level. The protected implication check requires the witness count away from the point to be below quota and the retained level to cover it. All indicated implications held. For the outside center, one earlier triple uses four as a leaf, so nine original edges avoid four while no residual edges do. The last column measures failures of substituting that residual family in the implication. The [pinned five-point check](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/audit.py) additionally exercises later singletons, including four falls on omitting that requirement.

A separate rank-four family of 73 edges tests (8) on all 2,048 backgrounds at density one half. Two coordinates are exposed. The formula gives the exact conditional mean on each of the four classes. Two classes pass. Of the 1,024 passing words, 512 fall below the conditional mean minus the specified deviation. The test checks the count implication outside that tail. These miniature parameters do not implement the logarithmic concentration schedule.

## One loser on the full cube

At $`m=17,k=6,c=2`$ omit just the support $`\{0,\ldots,5\}`$ from the positive DNF of the seed. The control leaves 140 winners and there are 69,582 losers. Three readers each have 15 complete quota-one triple stars on visible points, omitting disjoint pairs among the first six points, plus one mixed quota. For the omitted pair take the pair itself, its extensions by one or two other target points, ten edges joining point six to one or two points among the first four, and the pair $`\{5,6\}`$. The reader accepts if the visible stars satisfy the seed or if all visible points among the first five register and the mixed quota passes.

All surviving winners give three ones. At quota ten the individual accepting loser counts are 111, 111 and 517, with 111 common losers. At eleven they are 111, 111 and 154, with **no** common loser. These are finite controls outside the eventual schedule. They illustrate why separate losers do not settle (15). Ordering all slots on a single pair would force every winner point into the loser by the union of the star panels.

## Verification boundary and sources

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with zero trust and warnings as errors. The axiom reports for 19 new declarations and 15 imported ones use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The review checks [degree levels](Layers.lean), [exposure](Exposure.lean), [cutoffs](Cutoff.lean) and [collisions](Collision.lean). The imports include [the two-point count](https://github.com/amcnamara/research-complexity/blob/ceff3e9797550b5f92041b549f4bcc5592a10ce5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-induced/Terminal.lean), [colors](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/Colors.lean), [links](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/Link.lean), [the deletion trace](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/Cores.lean) and [the conditional comparison](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/Join.lean). The last assumes appropriate words and slot certificates and gives equality of the controls. Producing the sample, obtaining control zero, translating set families to traces, concentration, incidence and limits remain hand arguments.

[Kardeş v1, section 3 and Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=6) supplies the seed and scales. No external circuit lower bound enters this comparison. [Cavalar, Kumar and Rossman v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) use one polynomial image and a fair background. The internal transfer here uses a fixed union and small density. [D’yachkov and coauthors, section 1.1](https://arxiv.org/pdf/1607.00507v1#page=2) ask whether a chosen set contains an edge of a hidden hypergraph. [Pham and Ta v1](https://arxiv.org/pdf/2605.09970v1#page=1) study recovery of random triple families. Here the subset is the input and fixed families may differ across slots, with arbitrary integer quotas.

**Priority remains open.** Shared program, historical and public searches covered hyperedge counts, hidden hypergraphs, degree exposure, grid incidences and polynomial image circuits. I checked primary statements and samples of references and citations under available preprint and publication identifiers. Local and DOI vectors were stale. Snapshots included S2AG CS dated 10 November 2026 with citing years from 2020 and abstracts from 2018, July 2026 Crossref links, arXiv updates through 25 December and the 26 December OpenAlex update on Kardeş. The incidence paper had only two mined Crossref citations and no CS match. The hidden hypergraph entries checked lacked CS references. Edition and citation coverage are incomplete.
