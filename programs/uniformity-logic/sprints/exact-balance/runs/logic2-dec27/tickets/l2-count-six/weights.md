# Witness multiplicity changes the full middle

COUNT · [construction and equations](plain.md) · [coefficient check](coefficients.py) · [finite cut lemma](Cut.lean)

A tempting variant of (2) selects a covering second-layer point for every selected success. Let $`w_r`$ be the number of such points, zero for a failure. A member of the nonempty spare set has at most two parents, so $`w_r\in\{0,1,2\}`$. For a fixed graph with $b$ successes and $d$ double choices this variant would return

```math
 \prod_r(1+w_r(z-1))=z^{b-d}(2z-1)^d.
```

That is a genuine error even in the **unrestricted labelled middle after summation**. It can be avoided either by dividing locally by the number of choices at each selected root or by the canonical region construction, which makes no choice.

## Equal routes at a cubic point

Use the [two order-34 graphs](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#paired-graphs) with arm lengths $`(2,2,1,3,1,2)`$. Number from zero as in that test. In the first copy the two routes from site zero reach the same third-layer vertex 8 through vertices 6 and 12. It has one more edge. Thus both parents cover the entire spare set. Region (1) includes vertex 8 once with its two incoming edges, leaving its third edge at the cut. In the doubled cycle the spare set instead has vertices 8 and 25 with disjoint parent sets $`\{6\}`$ and $`\{29\}`$. There is no successful region there.

The two graphs have $`(b,d)=(12,2),(10,0)`$. Add two eight-vertex paths and three independent edges to each. The paths contribute sixteen successes and no double choices, the edges none. At order 56 the true middle contributions are one and zero. The witness-counted contributions are four and zero.

## No filter on the hosts

The following table compares **every** coefficient at order eight after the label allocation in (3). The first numeric column counts pairs of a graph and a subset of exactly $j$ successes. The last column counts graphs with exactly $j$ successes.

| $j$ | Selected subsets | Exact distribution |
|---:|---:|---:|
| 0 | 5,651,384 | 1,492,544 |
| 1 | 15,503,040 | 762,720 |
| 2 | 29,646,960 | 697,200 |
| 3 | 36,454,320 | 453,600 |
| 4 | 29,274,840 | 798,840 |
| 5 | 15,130,080 | 388,080 |
| 6 | 4,732,560 | 604,800 |
| 7 | 771,120 | 408,240 |
| 8 | 45,360 | 45,360 |

Equation (4) yields **798,840**. Counting witnesses instead gives **1,053,360**, an excess of 254,520. This calculation differs from the [earlier length-six deletion](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/difference.md) in both the sentence and the incorrect operation. The table gives no claim at untested orders for the discrepancy.

## Scope of the checks

[The script](coefficients.py) uses the pinned [largest-label insertion key](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/direct.py) and [LOCAL literal vote](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.py). It checks their file digests. Each labelled graph has exactly one predecessor when the largest label is removed, and permutations carry available neighbour sets bijectively to those in the chosen representative. Thus the insertion weights count labels without using any region argument.

* Directly compute the success count and the double choices on those hosts.
* Separately, from connected inner classes enumerate numbered exits, partitions, outside degrees and selected subsets covering the piece. Use their label weights in (3). This finite test uses classes in place of the asymptotic layer algorithm. Group identical quotient types by multiplicity, dividing by each multiplicity factorial after the multinomial cancels the quotient naming factor. Use an explicit list of remaining vertices for the source-removal recurrence. Target vertices and ports are iterated individually, with memoization after sorting. It gives 120 nonzero piece rows and 8,743 cached residual states for the indicated cutoff.
* Through order eight compare the resulting selected counts with binomial sums of the direct distribution, then check the signed inverse at all exponents. The finite branches share the class generator and parts of the region test. Direct votes are also compared with the layer oracle.

[Lean](Cut.lean) proves the union bound in (1)'s application. For any graph represented by one pair per edge, `SixCut.charge` charges the union cut plus both internal cuts to the two individual cuts. When both sets are nonempty proper subsets of a connected union, each internal cut has size at least one. Thus `SixCut.merge` and `SixCut.unionCut` give the bound for a merge and a sequence of connected merges. Under Lean 4.19.0 with `Std` the first uses `propext` and `Quot.sound`. The last two also use `Classical.choice`. Connectivity is expressed by its cut condition. The graph-specific construction of a connected order, the breadth-first bound, reconstruction, enumerations and complexity estimates are hand arguments.

Replay from the checkout root.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six
python3 -B "$d/coefficients.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Cut.lean"
```
