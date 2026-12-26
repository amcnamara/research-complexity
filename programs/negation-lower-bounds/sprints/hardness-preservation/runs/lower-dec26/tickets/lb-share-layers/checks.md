# Verification and attribution for the Hamming profile comparison

## What supports the claim

* The [local construction](repair.md) and [K3 comparison](result.md) are hand derivations. The route via compressing individual blocks was proposed before testing. The ordered three-bit edit replaced an initial idea of trading counts between distinct outside assignments. It preserves counts separately **within** each outside assignment of the already compressed host. Preserving them within each original assignment of K3's used bits would preclude any change at all, since on that fiber the original output is constant.
* [Layers.lean](Layers.lean) covers the four implications listed in the [local replay](repair.md#falsification-and-replay). [Prices.lean](Prices.lean) proves `full` for the two real matrices on any finite type with at least two elements, `box` for a parity sum on one product of unary masks, and `pairing`, `support` and `mass` for the encoded layer. These take the representation after substitution, for either color and any positive bit length. The proof factors the matrix through the terms and independently bounds the absolute pairing. The printed theorems in the two files use at most `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0.
* The transfer to and from the actual circuit, aggregation of the counts, the outside fixes, availability of all layers in (8), the map to unary masks, the alternating tail on the full cube and the asymptotics remain hand arguments. The [earlier formal disjoint expansion](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/Sharing.lean) supports the per-term loss. Its expansion is independent of testing on a domain. A complete formalization of the K3 result and independent review are open.

## Computation

Run [the local replay](repair.md#falsification-and-replay) from the checkout root. Its loop checks both Lean files. Then run

```sh
ev=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-layers
python3 -B "$ev/host.py"
node --test graph/test_markdown_math.cjs
```

[host.py](host.py) is an integration test on a deliberately small two-level host. Use pivots $`x,y,z`$, three outside inputs $`a,\beta,e`$, one sibling $s$, and three further inputs $`u,v,w`$. The original output is
```math
\mathrm{Maj}_3\big(\mathrm{Maj}_3(x\land a,\ y\lor \beta,\ z\land e),\ s,\ u\land(v\lor w)\big).
```
Twelve unused bits bring the total to 22. Eleven join the pivots and one stays unused. Use $`N=14`$ and $`b=5`$ in the notation of the local construction. The compressed last input to the root is $`w\land(u\lor v)`$. The three two-bit seeds already have final segments on each layer. The test charges all binary gates emitted for the replacement, including the three comparisons per summand even if trivial, reusing common tables and threshold gates.

All 256 outside settings gave the prescribed layer counts of the edited inner majority. The final output at 2,504 positive gates differed on 1,037,768 out of 4,194,304 words. Both outputs accepted 1,507,328 words and independently had this sequence from weight zero up to weight 22.

```text
0 0 0 2 41 403 2490 10743 34203 83093 157421 235907
282117 270435 207913 127773 62289 23775 6959 1511 230 22 1
```

All increasing edges of the new output passed, including those involving outside coordinates. [layers.py](layers.py) separately tests a failed wider interval and all 20 increasing three-bit functions through 20-bit tables. These computations test the construction on finite examples. There is no enumeration of K3 at its asymptotic lengths.

## Source comparison

* For the target I used [Kardeş v1, equations (1) and (6) and the p. 6 seed](https://arxiv.org/pdf/2612.00464v1#page=6) at the [pinned digest](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/checks.md). Only the definition is imported. [The earlier result](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/result.md) distinguishes matching the total count from matching the essential set. Its turn from tournament witnesses to one-output decisions, definitions of signed prices, shared-gate expansion and open priority questions apply here. Compare [the earlier tensor argument](https://github.com/amcnamara/research-complexity/blob/e37e47b1ae5987745a06a2876cdfffe3218eeeed/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/Tensor.lean) for disjointness. Here the matrix on one layer is equality or its complement and the mass test is parity.
* The [2012 preprint, Theorem 2 and algorithm](https://arxiv.org/pdf/1208.4702#page=9) and [D'Andrea and De Sanctis, 2015, Theorem 5.1 and construction](https://iris.uniroma1.it/bitstream/11573/817387/6/DAndrea_preprint_Kruskal-Katona_2015.pdf#page=6) treat system signatures via the sizes of the levels of a simplicial complex. This already gives a realization principle. The [Kruskal–Katona theorem](https://arxiv.org/pdf/2305.10152#page=2) and the fact that an initial segment has initial shadow are standard. The extra requirement here is to keep the order across different sections **while creating an expensive signed restriction** at the correct counts.
* [Valiant, SIAM Journal on Computing 15, pp. 531–535, abstract](https://doi.org/10.1137/0215037) bounds the monotone circuit cost of slice functions in terms of ordinary circuit cost. Equation (9) of the comparison is itself a slice function. This precedent concerns the cost of realizing such a function. A separate argument is required to expose it inside one function with K3's profile and to prove the two exact signed prices large.
* I checked program and historical records, semantic search, the cited originals and local mathlib source. Academic graph searches included Kruskal–Katona, system signatures and slice functions, with reference and citation queries on the cited identifiers. The graph covers S2AG CS of 2026-11-10, citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. S2AG returned one citing item for `2305.10152` and three for `10.1137/0215037`. It did not resolve the system-signature preprint, its journal DOI or the Kardeş preprint. Crossref reported one citing item for `1208.4702`. These gaps and the limited full text available for the slice comparison leave priority open. No claim of novelty for compression, dual encodings, matrix rank or parity tests.
