# Overlapping restrictions can share the same costly rows

**RIGID · candidate for `faces`.** One positive lift can pass a superpolynomial family of overlapping deletion tests with few negative winners, using the **exact one-test minimum** of common quotient dimensions for separation into independent nonzero normals. This happens even though one price per test can force every pair of serving bases to differ on $`\Omega(D\log D)`$ original inequality indices. The example is a tractable binary image of a correlation face. For the full correlation target there is a conditional gain in **distinct inequalities**.

## What would force the gain

Fix the final pair $`C_n+Q=R`$ and one positive lift with $b$ real inequalities, free equations and possibly unbounded fibers. Use $D=n(n+1)/2$ and $`L=D\log D`$, with binary logs. Take $k$ signed identifications or deletions, with at least a fixed positive fraction of the bits free in each. At a chosen edge in each output count the vertices of the projected negative term, projected further perpendicular to the edge, winning uniquely somewhere on the open wall. Require $`\max_i\log J_i=o(L)`$ for these counts. Every tie in the original identity is preserved.

1. Select a frequent witness in each test by the face law in [the proof](reuse.md#faces-and-row-labels). At the original witnessing edge contract the rows tight throughout the primary exposing face, using whole inverse images in the lift.
2. Order the tests. Charge each surviving active inequality on its first occurrence only. On the **previously seen part** of each test set aside $`\ell_i`$ rows and quotient by $`q_i`$ directions so the remaining normals lie in blocks of bounded size whose spans are in direct sum. The choices may differ across tests.
3. If $`k=D^{o(1)}`$, [the distinct-row bound, (4)](reuse.md#charge-only-the-part-left-over-from-reuse) gives

```math
 \sum_i(\ell_i+q_i)=o(kL/\log(2k))\quad\Longrightarrow\quad b=\Omega(kL/\log(2k)).
```

Thus even $`k=\lceil\log\log D\rceil`$ would suffice. The finite bound permits assigning indices with bounded multiplicity instead. Conversely if $b=O(L)$ then for **any** ordering all but a bounded number of tests must already require $`\ell_i+q_i=\Omega(L)`$ on their reused part. [Equation (5)](reuse.md#a-common-list-of-exceptions-and-directions) measures the contribution of a fixed set of exceptional indices and a fixed subspace after each contraction.

The basis bound needs only the **low-winner and counting-scale hypotheses**, with no block assumption. For $`\log k=o(L)`$ there is a tuple of prices such that any one ball of radius $`\epsilon L`$ in the space of original index subsets contains serving bases for at most a constant number of tuple entries, for some fixed $`\epsilon\gt0`$. This [packing statement](reuse.md#how-far-must-the-bases-move) even allows choosing the bases after seeing all the prices. The next example explains why it gives no sum of inequality costs.

## What fails

The [two-test comparison](common.md#first-compare-two-tests) first tries strict triangular sorting blocks on both projections. These have too many negative winners. Keeping the common group pair strict and using ordinary sorting blocks elsewhere gives one exact pair with $`\log J_i=o(L)`$ on **every** test. Its positive and scalar costs are $O(L)$. A paid switch to ordinary blocks throughout gives a second example with $`J_i=1`$. The graph counts a physical binary maximum just once. Removing a common product is charged at the cost of the actual replacement lift.

The parent has dimension $(1-o(1))D$. Each test keeps about $`\alpha n`$ labels for fixed $`1/2\lt\alpha\lt1`$. There are $`2^{\Theta(\log^2 n)}`$ tests. Every pair shares a constant fraction of the ordinary blocks, and no ordinary block occurs in all tests. A fixed negative vertex yields the same original witnessing edge throughout.

Write $T$ for the number of ordinary sorting blocks, $U$ for the number surviving one deletion, $m$ for the block length and $N$ for the comparator count in one block. For separation into singleton blocks the [simultaneous minima](common.md#exact-cost-of-common-exceptions-or-directions) in this lift are as follows.

| Resource used alone | One test | One original choice for all tests |
|---|---|---|
| Exceptional inequalities | $UN$ | $TN$ |
| Quotient dimensions | $U(N+m-1)$ | $U(N+m-1)$ |

Every comparator slack occurs in a dependence, so it must vanish for the second line. A **single** vector polynomial evaluation space projects onto exactly the required spans on every retained subset. The combined minimum lies between $UN$ and $U(N+m-1)$, a relative gap $`O(1/\log m)`$. The statements use the actual primary contractions. Without contracting, the full edge has all $T$ blocks.

[The basis count, (9)–(11)](prices.md) also distinguishes two quantifiers. One collection of original bases covers the **union** of all the restricted price cones with log size $`(\alpha^2/2+o(1))L`$, the leading cost already necessary for a single test. But for a particular simultaneous tuple every two tests need bases differing on $`\Omega(L)`$ indices in both directions. Prefix ties force one side of each comparator into any serving basis. Each additional price may use another subset of the same printed rows. Even pairwise extensive changes of basis fail to force a gain.

**First gap and next decision.** No argument here forces the separation of reused rows, or the small projected winner counts, in every cheap redesigned correlation pair. The example discards the within-group products of a free payload and gives no such representation on the full target. For a further test retain those products. Seek many original edges whose shared normal directions already vanish on the later primary faces, as in the dimension-increment criterion after (5). Whole-block deletions of the tagged image cannot justify that step.

## Comparisons and verification

**Local inputs.** [The one-wall bound](../wall-bases/result.md), [original-edge selection](../wall-bases/restriction.md), [section sign estimate](../wall-bases/cover.md) and [mixed lift](../wall-bases/exchange.md) are at `a2a8a71b338d3bbf07d7e7921c1cef3a39d51ec0`. The change is to separate the **reused** part after each primary contraction, compare one choice of original directions across these contractions and force actual differences of basis supports. The [edge review](../check-incidence/review.md) at `284975aebb9755f68ebe889f6e1a7004b269d9bd` covers the assigned incidence claims from [the earlier edge proof](../merged-fan/edge.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. The [strict construction](../uniform-cost/cubes.md) is used at `4448b49025b64b90868e8493df51e546f64e0346` with [its limited review](../check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a`. Neither review covers this result.

**Published methods.** The ordinary lift is already available from [Pashkovich, Proposition 2.16 and p. 28](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=34), using [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1)) and the [reflection construction, v1, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8) ([conference](https://doi.org/10.1007/978-3-642-20807-2_23)). The simultaneous array upper bound is a direct instance of [Moura, Raaphorst and Stevens, v2, Theorem 1.3](https://arxiv.org/pdf/1901.05386v2#page=3) ([journal](https://doi.org/10.1016/j.tcs.2019.10.022)), with [Godbole, Skipper and Sunley](https://doi.org/10.1017/S0963548300001905) as a general covering-array comparison. The elementary Vandermonde fact in (7) is recorded, for example, in [Alexeev, Cahill and Mixon, v2, Lemma 2](https://arxiv.org/pdf/1110.3548v2#page=5) ([journal](https://doi.org/10.1007/s00041-012-9235-4)). The claims for review concern a single active normal configuration, its forced supports, simultaneous lower bounds and the failure of addition. Priority remains open.

**Search coverage.** Program and cumulative searches, including semantic search, covered active normal sections, simultaneous basis covers, projected faces and sorting lifts. The offline academic graph covered reflection relations, cardinality lifts, simplicial covers, variable-strength covering arrays and full spark frames. Snapshots were arXiv 316 updated through December 29, 2026, S2AG CS v2 from November 10, 2026 with citing years from 2020 and abstracts from 2018, and July 2026 Crossref links. The array and frame preprint and journal identifiers returned respectively nine and 40 incoming S2AG records, no outgoing S2AG references, and one Crossref reference for the frame paper. The reflection preprint and conference ID matched eight incoming S2AG records. The [other chapter ID](https://doi.org/10.1007/978-3-642-38189-8_4) lacked a matching S2AG seed. The dissertation was checked in its primary text. Local extracted text included `1901.05386` p. 3. Text requests for `1011.3597`, `1110.3548` and `math/0310142` and supplementary citation requests were pending at comparison. These searches do not establish completeness.

**Author checks.** From this directory run `python3 -B overlap.py`. Exact elimination checks all 1,024 exception sets at length three, the ranks at lengths three and seven and all 37 bases at length three. There were 13,122 price refinements including 11,394 with price or size ties. All 5,040 length-seven orders gave distinct forced words. A common 135-dimensional choice projects correctly onto each of four tests with 27 of 42 ordinary blocks. In the length-seven instance all six pairs of tests force at least 35 new indices each way. The replay uses small insertion networks, with the asymptotic size argument using the network theorem separately. I also reran [the parent replay](../wall-bases/rows.py), including 93,312 width endpoint checks and 250 cone tests.

[Simultaneous.lean](Simultaneous.lean) proves the finite index count, forced-support implication and comparator change bound. On the checkout with Lean `v4.19.0` and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, from the ticket directory run

```sh
ticket="$PWD"
cd ../../../../../../../../lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$ticket/Simultaneous.lean"
```

All three `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`. The geometry, network realization, rank formulas, asymptotics and packing arguments remain hand proofs. Independent verification is open.
