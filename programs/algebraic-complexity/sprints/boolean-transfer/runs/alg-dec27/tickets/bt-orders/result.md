# Many greedy forests can share one bad input

FACE · `alg-dec27/bt-orders` · [ordinary proof](orders.md) · [local witnesses](branches.md) · [shared stars](shared.md) · [prices and upper bounds](prices.md) · [graph laws](laws.md)

**Candidate answer.** Every subexponential list of fixed greedy orders admits **one rejected graph and one common fractional input** at vanishing ordinary distance. This answers the polynomial-list question for the specified lift. The choice of graph and input can depend on the entire list. Only the auxiliary witnesses change with the order.

## Model and bounds

Use all simple graphs on even $n$ vertices with $`N=\binom n2`$ bits. A graph is accepted if and only if every connected component has even order. In each of $r$ orders impose the [greedy constraints](../bt-even/forest.md#one-witness-per-row) with real witnesses, free equations and common $`z\in[0,1]^N`$. Each yes input has a simultaneous lift independent of the reject. For a reject $y$ the ordinary distance is

```math
d_y(z)=\sum_{e\in y}(1-z_e)+\sum_{e\notin y}z_e .
```

The margin is the minimum of this quantity over all rejects and feasible inputs. Put $`D=n/\log(2r)`$. As $D$ grows, the following bounds hold.

| System | Upper bound on margin |
| --- | --- |
| Polynomial greedy system per order | $`O((\log D)^{-1/2})`$ |
| Also exact graph and spanning forest laws separately per prefix and order | $`O((\log D)^{-1/4})`$ |
| Sharing the odd star marginals too, whenever all yes graphs still lift, any list size | $`O(1/\log n)`$ for the polynomial system and $`O(1/\sqrt{\log n})`$ with prefix laws |

The first two bounds survive the [symmetric target flow test](orders.md#additional-symmetric-reachability-check). They even allow **one common law of the final graph** across all orders. The [graph-law comparison](laws.md) shows why requiring that same law throughout one order restores unit margin and incurs exponential cost with the greedy coordinates retained. The [shared-star test](shared.md) characterizes validity by the last edges on cycles. In particular, an order and its reverse already conflict on a triangle with a leaf, as does a collection that puts each vertex's star first in some order.

The common box and greedy copies use at most $`2N+r(10N+2nN+n^2+5\binom N2)`$ inequalities, with $`O(rN^2)`$ variables. Sharing star marginals uses equations. The optional symmetric block adds at most $`4n^2+2nN+3n(n-1)N`$ inequalities once. The exact prefix laws are a separate oracle. Direct enumeration would add at most $`r\sum_{j=1}^N3^j`$ nonnegative weights with normalization and marginal equations. At prefix length $j$, every edge is absent, present outside the forest or in the forest. Keep just the spanning pairs. No polynomial price for this oracle is assumed.

For each fixed $`0\lt t\lt1`$ the number of preselected orders required for ordinary margin $t$ with independent witnesses lies between $`\exp(\Omega_t(n))`$ and $`\exp(O_t(n\log\log n))`$. The lower bound is exponential in $`\sqrt N`$. The [upper bound](prices.md#a-shorter-list-for-fixed-margins-below-one) conditions a sparse family of edge sets on covering a spanning forest of the column. Unit margin is available with at most $`n^n`$ orders by starting with each possible forest. These are explicit inequality costs for using the list, leaving open whether another representation can be smaller.

## Why fixing the input matters

Give each side of a reject many [branches](branches.md). A branch can supply one odd bit at its center if the last edges of its subdivided paths respect prescribed rounds. A fixed carrier leg holds the fractional input even when some other leg is last. A passive branch supplies zero at the center and can use the same input in **every** order. Random labels and differing path lengths give enough usable branches in each order. Choose half the branches privately for each order and activate one of that half uniformly. All other branches can match their required input means passively. This makes the projected point identical even for disjoint choices of the usable half. Both missing gaps and added spokes count toward the loss.

A second obstruction concerns only [individual skip prices](prices.md#one-fixed-added-edge-has-logarithmic-expected-load). For any fixed order distribution, some one rejected graph and one missing edge force $`\Omega(\log n)`$ expected load even with optimized prices. Rotation of a centered path segment and two spokes gives the expectation. The common-input proof works against the entire intersection independently of this pricing restriction.

## Boundary of the conclusion

The [preceding result at cfbd5b355](https://github.com/amcnamara/research-complexity/blob/cfbd5b3554daaa54c4acf12fc5bda61b17c23b54/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-even/result.md) gives a polynomial ordinary separator on this full predicate through shift $`1/(1+2\lfloor\log_2 n\rfloor)`$, and an earlier $`O(n^3)`$ construction through $`1/(n-1)`$. They remain valid. The [separation and slack comparison of Hrubeš, 2020, Lemmas 3.3–3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12) gives an ordinary nonnegative factorization from such an extension. A bad point for these particular lifts leaves unrestricted ordinary nonnegative rank at constant shift open. It also leaves the [face obligation](../../../../../../OBLIGATIONS.md) open. No general Boolean circuit lower bound follows.

The oriented matrix drops the missing-edge term and has entries $`|x\setminus y|-t`$. On perfect matchings against the complements of odd cuts these become the number of matching edges crossing the cut minus $t$. The [earlier oriented comparison](../bt-face/matching.md#an-oriented-positive-control) uses [Braun and Pokutta, v6, pp. 9–11](https://arxiv.org/pdf/1403.6710v6#page=9) at perturbation $`1-t`$ and [Rothvoß, v4, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) at the unit endpoint for exponential nonnegative rank at every fixed $`0\lt t\le1`$. The ordinary upper argument pays for missing edges explicitly.

The immediate decision is to retire independent polynomial lists as a route to constant margin. A different agreement condition would have to preserve all integral yes lifts while blocking passive branch mixtures. Sharing $p$ fails that test. The [earlier two-time and conditional laws](../bt-even/coupling.md) give cost checks for stronger proposed agreements. The exact growth rate of the required list size is a separate quantitative gap.

## Reproduction and verification scope

Run from the checkout root.

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-orders
python3 -B "$d/cycles.py"
python3 -B "$d/mixtures.py"
python3 -B "$d/prices.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Dilution.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [Cycles](cycles.py) compares the criterion to the actual odd factors. It tests all 41 yes graphs and all 258,840 pairs of orders on four vertices, with 66 signatures. On six vertices it tests all 27,289 yes graphs for 36 pairs of orders with seven signatures.
* [Mixtures](mixtures.py) gives two disjoint active sets for star-first lexicographic order and its exact reverse. It uses explicitly scheduled three-leg paths. It checks physical exclusion lengths, route capacities, active and passive stars, and the common input. At $`k=d=2`$ it checks all 311 support prefixes with 64 atoms each, a small example below the stated parameter range. At $`k=4,8`$ and $d=1$ it checks the final distributions with 64 and 2,048 atoms. Forest samples are checked for spanning, acyclicity and the prescribed means. Each active final graph differs from the reference in at most one bit. The passive test reuses its exact distribution in both orders. The resulting two-sided losses are $`7/2,31/16,511/512`$ on 2,242, 2,274 and 36,898 vertices. The arbitrary-order probability estimate is by hand.
* [Prices](prices.py) checks 4,320 and 725,760 two-spoke tests respectively over all labelings on six and eight vertices for three orders. It checks exact conditional product weights on 31,650 forest and outside-edge pairs on six vertices. The sampling bound is by hand.
* [Dilution](Dilution.lean) verifies the phase-sum identities for a common denominator and the arithmetic union budget. Lean 4.19.0 reports only `propext` and `Quot.sound` across the four declarations. The graph, probability and lift arguments remain candidate hand proofs. Independent review is open.

## Related work and priority

The construction adapts the earlier [dyadic witnesses](../bt-even/joint.md) and [path replacement](../bt-even/order.md). The price control adapts the supervisor's two-spoke test in [the previous ticket](../bt-even/prices.md). [Balko and Vizer, v3, 15 April 2021](https://arxiv.org/abs/1906.08698v3) and [Fox and Li, v2, 20 August 2019](https://arxiv.org/abs/1906.08234v2) study finding a monochromatic copy of a prescribed edge order in a suitable ordered host. Here the host orders are arbitrary and fixed in advance. Only completion rounds of subdivided paths matter, and the usable branches can vary with the order.

The 27 December 2026 UTC comparison included published program records, repository and Lean searches, semantic search with lexical fallback for stale vectors, and live primary sources. The partial academic index reported S2AG CS v2 dated 10 November 2026, arXiv 316 through 25 December and July Crossref links. Reference and citation probes included the two edge-order arXiv records, their journal DOIs [10.1016/j.ejc.2020.103100](https://doi.org/10.1016/j.ejc.2020.103100) and [10.1002/rsa.20954](https://doi.org/10.1002/rsa.20954), and [the Hrubeš DOI](https://doi.org/10.1007/s00037-020-00196-6). Some records lacked references. Priority remains open.
