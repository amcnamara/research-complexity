# Full ordinary distance for graphs with even components

FACE · `alg-dec27/bt-even` · obligation [face](../../../../../../OBLIGATIONS.md) · candidate, independent review and priority open

**Decision.** The full ordinary matrix has polynomial nonnegative rank through an inverse logarithmic shift. One fixed greedy order cannot give a constant by the strengthened formulation below. Exact agreement of forest ranks over time would repair the displayed example but would itself require exponentially many inequalities. The question for unrestricted polynomial formulations at any fixed positive shift, including one, remains open.

Take even $n$, all $`N=\binom n2`$ edge bits and real nonnegative factorizations. Use all graphs with every component even as rows $x$ and all other graphs as columns $y$. The ordinary entries are $`|x\setminus y|+|y\setminus x|-t`$, with $`0\lt t\le1`$. The bounds refer to different models.

| Model | Result |
|---|---|
| [Earlier ordinary lift](../bt-face/boundary.md#a-full-ordinary-separator-at-an-explicit-positive-margin) | Full width $`O(n^3)`$ through $`t=1/(n-1)`$. |
| [Greedy forest with bypass flows and exclusion potentials](forest.md) | Full width $`O(N^2)`$ through $`t=1/(1+2\lfloor\log_2 n\rfloor)`$. One common lift per yes graph. |
| [Individual nonnegative payments](prices.md) | Every fixed order requires worst load $`\Omega(\log n)`$ on one added edge, even with two cyclic odd parts. |
| [Margin of the polynomial greedy system](joint.md#exact-order-of-the-margin-for-the-polynomial-lift) | $`\Theta(1/\log n)`$ for every one fixed order, also after adjoining the earlier symmetric reachability control. |
| [One exact joint graph and spanning forest distribution per prefix](joint.md) | Even granting these separate distributions, the margin is at most $`O(1/\sqrt{\log n})`$ for [every one fixed order](order.md). No bound on the cost of granting them is needed. |
| [Earlier graph and later rank](coupling.md) | Requiring the common earlier graph law in (1) there even for each later pair forces a face projecting to a correlation polytope, hence $`2^{\Omega(n)}`$ inequalities. |
| [Odd stars conditioned on the same forest](coupling.md#agreement-of-odd-stars-given-the-forest) | These force the exact yes hull with its hard perfect matching face. |

The loss is genuine for the specified lifts. It is **not** a lower bound on the width of the full ordinary matrix. The fractional counterexample can depend on the order. A distinct next test would ask whether a polynomial collection of orders sharing the **same input vector** can avoid every bad point, without demanding an exact earlier graph law. One would need a common bad point for a negative answer.

Oriented distance keeps only $`|x\setminus y|-t`$. It lacks the missing-edge term used to control false skips and is already exponentially hard at any fixed positive shift on the matching versus odd-cut restriction, as in [the oriented comparison](../bt-face/matching.md#an-oriented-positive-control). Nothing here upper-bounds that oriented minimum or yields a general Boolean circuit lower bound.

## Verification

From the repository root run

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-even
python3 -B "$d/orders.py"
python3 -B "$d/prefixes.py"
python3 -B "$d/terminals.py"
for file in Doubling.lean Terminals.lean
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$file")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [Orders](orders.py) covers the [individual price and greedy checks](prices.md#reproducible-checks). The supervisor supplied the balanced two-spoke test and a homogeneous ordered-star argument. The top-down completion rule removes the need to find homogeneous stars.
* [Prefixes](prefixes.py) uses integer multiples of the common denominator. It checks earlier path lengths, bypass groups and chord capacity conditions, degree-one marginals and the failure of the two-chord test. It builds explicit joint graph and forest samples, checks every edge marginal and tests acyclicity and spanning. For $`k=2`$ it checks all 123 prefixes of the 122 edges of interest with 64 samples each. This is a small control where the same probabilities still fit. For $`k=3`$ it checks three prefixes of 4,090 edges on 2,046 vertices, with 4,608 samples each. For the one-level specializations $`k=5,8`$ it checks the final distributions with 160 and 2,048 samples. These tests concern the core with the indicated order. The change to arbitrary host orders and the symmetric flow argument are by hand.
* [Terminals](terminals.py) enumerates the allowed labels and tight internal edges, then checks all bit assignments for the chosen number of groups in eight orders at each of 16, 32, 48 and 64 vertices, including long suffix matchings. All 1,360 graphs are connected, with exactly three earlier components and both late edges selected. The projected entries agree with the bit products.
* [Doubling](Doubling.lean) verifies growth and the per-endpoint count assuming the stated chain conditions. [Terminals](Terminals.lean) verifies the opposite-label and product identities assuming the sample equalities. Pinned Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` across the four declarations. The graph constructions, polyhedral arguments and asymptotics remain hand proofs.

## Prior evidence and limits of comparison

* The starting point is [the previous result at revision 4972d335b](https://github.com/amcnamara/research-complexity/blob/4972d335b667ca01f595f6931a4209353dbaefba/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-face/boundary.md). [Hrubeš, 2020, Lemmas 3.3–3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12) give the established separation framework. Here the margin is proved for a particular intermediate polyhedron. [Braun and Pokutta, v6, pp. 9–11](https://arxiv.org/pdf/1403.6710v6#page=9) supply the established oriented fixed-shift comparison with perturbation $`1-t`$ and scale two, with [Rothvoß, v4, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) at the exact endpoint. [Part, 31 October 2026 preprint, Theorem 4.2](https://arxiv.org/pdf/2611.01055v1#page=48) concerns an algebraic monotone formula application of oriented overlaps. No quantitative refinement from it is needed here.
* The independent-neighborhood selection in the order embedding is the classical method of [Fox and Sudakov, v2, Lemma 2.1](https://arxiv.org/pdf/0909.3271v2#page=2), with the bipartite count included. The exponential dependency in the two-time argument uses [Kaibel and Weltge, v6, 25 February 2016, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), the corrected version of the 2015 paper. Their [version notice](https://arxiv.org/abs/1307.3543v6) identifies the correction in Lemma 2. The three-terminal requirement is an edge-complement form of multiway cut. [Didi Biha](https://doi.org/10.1137/S0895480104445149) studies integrality of a relaxation. [Min-Max Connected Multiway Cut, Section 2.4](https://kam.mff.cuni.cz/~kolman/papers/MinMaxConCut.pdf#page=8) studies a polytope including a cost coordinate. The step used here is a direct face map for agreement between the real input and two later forest bits. No assertion of priority for terminal gadgets is made.
* The 27 December 2026 UTC search included published program evidence, repository history, Lean sources and semantic search with lexical fallback for stale vectors. Queries covered even components, odd factors, shifted Hamming distance, ordered spanning forests, three-terminal cuts and correlation polytopes. The local academic graph reported S2AG CS v2 dated 10 November 2026, arXiv 316 updated through 25 December and July Crossref links. Reference and citation probes included the Hrubeš DOI, arXiv 2105.11996 and its journal DOI, 2611.01055, 1307.3543 and its journal DOI, 0909.3271 and the three-terminal DOI. Some returned no references. Live primary sources supplemented this partial index. Neither source coverage nor verification is exhaustive.
