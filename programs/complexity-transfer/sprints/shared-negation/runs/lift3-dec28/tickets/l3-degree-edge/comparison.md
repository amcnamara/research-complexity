# Price the terminal by its actual dimensions

**PRIOR · candidate comparison.** On the [fixed ordered split instance](host.md) the nine-score weighted construction costs less than $`0.0031P^8`$ for all sufficiently large orders after a different padding choice. It saves 17 NOTs everywhere. In combination with the tightened eight-score count it saves 18 for $`2^{j-1}\lt v\le(2443/4000)2^j`$. The latter is an extension of the earlier subsequence. This is a bound on an explicit physical implementation. It gives neither a growing saving nor an optimal leading coefficient.

The score counts rank twice on the heavy groups and once elsewhere. For **ordinary** rank, the [singleton calculation](host.md#which-interval-gains) costs below $`0.337P^8`$ and saves five. The weighted result keeps the graph, both closures, singleton charge, zero error, every selector and the output gate. It changes the partition and the rank assigned to an interval. Retaining the original 64-cycle unweighted score poses a further question. Even an unpadded layout with literal OR trees [can fail](host.md#why-a-literal-table-can-lose-even-without-padding). In particular the width-nine result does not justify substituting nine in the old selector numerator without redoing the cut.

## A sharper coefficient at no selector cost

Use [the mixed-weight refinement and signed-key sorter](price.md). All eight-group terminals consist solely of light groups. For one such set order its dimensions $`30\ge d_1\ge\cdots\ge d_8\ge1`$ and put $`z_i=d_i/30`$. Use the odd positions on the left and the even positions on the right. Only pad the smaller assignment list to the larger length, by repeating one record. The depth parameter can now be taken as $`h=1+d_1+d_3+d_5+d_7`$. The key lengths, comparator costs, number of indices and levels per record are at most the original ones. Thus with $C(30)$ as in the [first price](price.md), the entire terminal costs at most

```math
 C(30) 2^{h-121}\ \le\ C(30)\prod_{i=1}^7 z_i.
```

Indeed $`2^{d-30}\le (d/30)^2`$ for the thirty possible dimensions. At index one drop one factor $z_1$. At each other odd index, bound the square by its product with the preceding, larger factor.

For each of the $L$ light groups put $`z_i=d_i/30`$ in its original order, and $`T=\sum_i z_i`$. For a tuple of eight indices, the product of its largest seven normalized dimensions is bounded by the symmetric expression

```math
 \prod_i z_i + \sum_i (1-z_i)\prod_{j\ne i}z_j .
```

The first term plus just the summand for a smallest coordinate already equals the desired product. All terms are nonnegative. Sum over ordered distinct tuples and relax to all ordered tuples with repetitions. Division by $8!$ accounts for each unordered terminal once. The price is at most

```math
 \frac{C(30)}{8!}\left(T^8+8(L-T)T^7\right).
```

No randomness is used. First increase $L$ to $`\Lambda=v/13500`$. The expression is increasing in $T$ up to that point. Light incidences alone are at most $`1091v/10^6`$ by [the weighted cut](host.md#a-cut-for-the-weighted-score), so $`T\le\rho\Lambda`$ with $`\rho=1091\cdot13500/(30\cdot10^6)`$. The price including all terms of degree eight relative to $P=16v$ is bounded by

```math
 \frac{C(30)(8\rho^7-7\rho^8)}{8!(16\cdot13500)^8}
 +\frac{2^{80}}{(16\cdot13000)^8}
 \lt 0.003057 \lt 0.0031 .
```

All remaining terms are $`O(P^7)`$ at fixed construction constants. Sorting on keys uses only signs available from the exterior, and only AND and OR on the membership payloads. There is no fresh input complement to pay. The score spacing, last incomplete block, ties and rank-zero case are unchanged. The coefficient gives headroom even for the [434-gates-per-vertex completion](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#a-local-map-into-the-promise) if one asks for the total bit rejecting exactly the negative closure.

## Comparisons and limits of import

* [Kardeş, 30 November 2026 v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) clips an increasing total function on $w$ successive weights for $`n^{w+O(1)}(s+1)`$ gates from ordinary size $s$. The polynomial can vary with the saving. The [Lift2 account](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#count-the-two-recursions) counts raw calls, and [the grouped method](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) shares the original interval start for $`O_w(P^{w+2})`$. Neither fixes a usable coefficient at exponent eight and width nine. [Local boundary span](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/boundary.md) prices membership and rank loss for Hamming windows under different boundary restrictions. A local table paid once is inexpensive here. Copying such a table into every degree-eight leaf is the issue.
* [Lift2's literal translation prices](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/transport.md#what-is-compared) require slack even under wire-only changes of order. The [prior exact-composition count](https://github.com/amcnamara/research-complexity/blob/95936cd9c54e2411219628f3c54511442cc9fa6c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prior/gap.md) concerns imposing two total extensions. Here there is one decision on the original ports. [MERGE's arithmetic](https://github.com/amcnamara/research-complexity/blob/27896986554cbc30c260a9548d2489eaf730a204/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md#slack-at-the-original-cap) prices replay and selection separately. Its width-four shared module has exponent slack. None of those cap arguments supplies an eighth-degree terminal circuit.
* [WINDOW](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md) already shares projections and reuses each offset across all selected starts. Its [independent review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) covers four files on the pinned revision. The [later guarded count](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/limit.md#a-counting-inequality) can force exponent eight for bounded active sets. It leaves the leading coefficient open. The [coupled test](https://github.com/amcnamara/research-complexity/blob/85e695ffa6f0d166946bb62737eaeb487b90b001/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-coupled-windows/coupled.md#interface-and-claim) imposes additional conditions for joint signed observations. No lower bound for arbitrary redesign follows here.
* [Batcher 1968, Figures 6–7](https://doi.org/10.1145/1468075.1468121) supplies the bitonic merging recurrence. [Krastnikov, Kerschbaum and Stebila, PVLDB 2020, v3 pp. 5–7 and Algorithm 1](https://arxiv.org/pdf/2003.09481v3#page=5) sort records by selected attributes and join tables with repeated keys. They count oblivious operations and produce records. Our application requires positive routing on an unsigned payload, all key bits paid in two signs, one existence bit and a literal count of binary gates. No database runtime is imported as circuit size.

The additions claimed as candidate deductions are the weighted bin rule, the actual host cut, a single degree-eight offset, dense signed-key routing with unsigned membership and the seven-factor price above. Independent review is still needed, especially on the two arc cuts of a wrapped cycle and the transition from bin weight ten to nine. No priority claim.

## Search and checks

I searched the shared program index including semantic matches and the historical index for leading constants, affine rank windows, thresholds, sorting networks and bitonic routing. Historical vectors were stale, so I also checked the original files and commits. The local academic graph reports S2AG CS v2 dated 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv changes through 25 December and Crossref-to-arXiv links through July. In both directions the Batcher DOI yielded 494 citing records and zero references in S2AG. The join paper under [the published DOI](https://doi.org/10.14778/3407790.3407814) and arXiv each yielded 59 citing and 44 reference records plus six Crossref citations. The Kardeş preprint had five OpenAlex citing records dated 26 December and no resolved S2AG corpus entry. I inspected the primary statements through current public sources. A broad local text query exhausted temporary space after returning some matches. Title and identifier searches succeeded. The coverage is incomplete.

* [Volume.lean](Volume.lean) checks the integer dimension discount, monotonicity of the summed majorant and the rational coefficient below $0.0031$. [Cut.lean](Cut.lean) checks the selector inequalities given the stated incidence and guest bounds, as well as chunk and batch arithmetic. At trust zero `discount` and `batch` use `propext`, `all_orders` and `suffix` add `Quot.sound`, and `slope`, `price` and `chunks` use all of `propext`, `Classical.choice` and `Quot.sound`. The graph partition, tuple majorant, sorting network and general asymptotics are hand deductions.
* [volume.py](volume.py) passed 22,500 volume checks and 256 varying dense systems for each of three mixed dimension patterns. [sorter.py](sorter.py) now multiplies the comparator rate by the gate charge before division by four. Its first numerical replay rounded a half-comparator per record down for odd depths. The displayed formula in [the price](price.md) already included the fraction. Corrected coarse leading coefficients are below $0.097431$ and $0.336913$, preserving both claims. [cuts.py](cuts.py) additionally passed 165,168 arc placements, testing independent start phases, and the rational selector controls.
* [mixed.py](mixed.py) tests 48 layouts with 4,235 nodes having multiple parents. It passed 528 cases including both incoming choices, 2,372 masked or omitted offset terms and opposing values on unprotected reads. Projected solution sets model the equations semantically. The test is separate from key-gate replay and does not formally check elimination.

Run from the checkout with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-degree-edge
for file in sorter volume cuts mixed; do python3 -B "$d/$file.py" || exit 1; done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  for file in Weighted Cut Volume; do
    "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```
