# Width nine at the eighth power on the fixed split graph

**PRIOR · compare · candidate.** Yes, with a new grouping and score on the same input graph. The [priced decision](price.md) on nine consecutive **weighted** affine ranks saves 17 NOTs on every sufficiently large order. The first padding bound has leading coefficient below $0.098$ against the literal $P^8$ gate cap. [Using actual dimensions](comparison.md) reduces this to below $0.0031$. Choosing between it and a tightened width-eight count **before building the circuit** gives 18 whenever

```math
 2^{j-1}\lt v\le (2443/4000)2^j.
```

The [reviewed range](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) was through $`(75/128)2^j`$. Most of the extension already follows from counting the older layout more closely. There is no larger all-orders saving here. The new coefficient does **not** price the old 64-cycle groups with their original unweighted rank at width nine. A separate unweighted construction below meets the cap on any supplied four-regular graph.

## What remains fixed

Take the [assigned experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) and [Lift2 convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Preserve every label, skeleton, split tree, owner, matching, order of requests and the charge at the first core vertex alone. There are $P=16v$ tuple ports. Deterministic nonuniform circuits accept all supersets of coherent assignments of binary edge addresses and reject all subsets of any column satisfying the charge equations with common two-entry edge tables. Other answers are free. Charge every physical binary AND, OR and unary NOT once, including input inversions. Inputs, constants, wires, depth and fan-out are free. Use $`H=\lceil\log_2 P\rceil`$. Error is zero throughout.

As in [the cut review](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets), for each group list the strings of crossing bits admitting an internal assignment with every used tuple enabled. The group size is bounded independently of $v$, so local positive enumeration costs $O(P)$ over the host. Isolated zero-coordinate groups need only a nonemptiness test. Impose equality of opposite incidences on crossing edges. A coherent witness survives. On a negative input, sum the local table equations inside a group. Each table is affine, internal contributions cancel and the remaining equation holds throughout the affine hull. Summing over groups contradicts odd charge for any common solution. Thus rejection of empty lists and the affine decision suffice for both closures. No lifting or hardness theorem enters.

**Ordering used.** In the [ordered construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#model-constants-and-dependencies) core positions run by cycle then position on the cycle. Use the [split prescription](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#what-can-be-gained-by-choosing-the-graph-first) matching in order, and [the consecutive link slots](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). The arc argument allows any rotation, reversal, starting phase or ordering of neighbours. It uses cyclic position order for the four consecutive requests of an isolated filler, as in the earlier [strip argument](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-linear-map/strips.md#where-the-four-exterior-edges-come-from). It needs none of that example's degree, alignment or enlargement choices. If only contiguity of the cycles is imposed and arbitrary permutations **inside** each cycle are allowed, the arc estimate is conditional on the stated order. The width-eight count and unweighted control below survive those permutations.

## Why a literal table can lose even without padding

In the [64-cycle calculation](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) retain the batches of $\Delta$ owners intact. Every proper batch has a skeleton link out by connectivity, hence at least $q$ crossing bits from the split cells. Merging whole cycles into it does not remove those bits. There are eventually at least $`v/(200\Delta^2q^3)`$ such groups. If each eight-group terminal builds its own OR over all assignments as written, then **even the eight-batch terminals alone** at a single index and offset have limiting lower coefficient at least

```math
 \frac{2^{8q}-1}{8!(3200\Delta^2 q^3)^8}
```

relative to $P^8$. Indeed the unweighted refinement reaches every eight-set and each full binary tree has one fewer gate than leaves. This exceeds one, for example, for every $`\Delta\le q`$. The sufficient condition is explicit since no relation between those parameters is needed in the new upper bound. A circuit need not instantiate those trees. Splitting a batch into components, omitting impossible assignments or factoring tests would require a new bill. The obstacle to using ordinary elimination on active lists is [the missing complementary inputs](price.md#dense-terminal-with-positive-membership).

## Guest mass and the old selector

Write $`q=2^{32784}`$, $`\Delta\ge3`$ for the fixed degree bound, $`J=1000\Delta`$ and $`n=\lfloor v/(10(4\Delta+6)q^3)\rfloor`$ for the guest skeleton order. Let $Y$ be the guest order before fillers, $X$ its number of requests, $x=X/v$, $r$ the number of core positions after filling and $e\le4$ the number of independent filler edges. The [construction count](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) gives

```math
 \begin{aligned}
 0\le X-Y &\le(\Delta+1)nq^2+2n\le v/q,\qquad Y\le v/10,\\[0pt]
 r&=(4v-4Y+X-4e)/5\le (4/5-3x/5+1/q)v .
 \end{aligned}
```

Indeed every trivalent vertex requests one edge. The excess is from degree-two tuples and the $n$ anchors. Each isolated filler adds five to total order including requests, whereas each filler edge adds eight. In particular $`0\le x\le1/10+1/q`$. For $m$ guest skeleton edges, $`X\ge Y\ge 8m q^3-O_\Delta(nq^2)`$ by the exact tuple and tree count. More directly $`X=4T+4n-2(q((\Delta+1)n+m)+n)`$ for $`T=2m q^3+((\Delta+1)n-2m)q^2`$. The skeleton is connected by its prescribed expansion, so $m\ge n-1$. Consequently for $`\Delta\le214`$, eventually $`x\ge9/10000`$, since the leading ratio is at least $`2/(10\Delta+15)`$ and the subtracted tree term per $v$ is at most $1/q$.

Keep the original unweighted selector at width eight, using runs of $`B=2^{24}`$ consecutive cycles instead of 64. Merge a whole run into its guest owner when possible. At most $n$ mixed runs containing guest positions charge all their requests. An isolate placed with its first request can lose at most three edges, charged to a distinct run boundary. If $l$ is the number of cycles, the score count including zero satisfies

```math
 M_8\le \Delta l+\Delta nq+2B(J+3)n+6\lceil l/B\rceil+41 .
```

This is the same [batching calculation](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#count-whole-runs-of-core-cycles) with another fixed constant. Write $`\epsilon=10^{-6}`$. Using $`Jl\le r\le4v/5`$ gives

```math
 1000M_8/v\le 4/5-3x/5+\epsilon .\qquad (1)
```

For example $`(J+3)n/v\le1001/(40q^3)`$ and $`6\cdot1000l/(Bv)\le1.6/B`$. The fixed larger group bound is harmless at $`O(P^7)`$. This gives 18 by itself up through $`v\le[8000/(16384(4/5+\epsilon))]2^j`$, almost $`(625/1024)2^j`$. A claim that the full extension from $75/128$ needs the new degree-eight calculation would overstate the gain.

## A cut for the weighted score

Give weight two to each guest owner group. Include all cycles whose positions are entirely requested by that owner. Keep other cycles touching guest requests as separate heavy groups. They number at most $n$ since each contains a guest interval end in its interior. Make the bounded number of cycles touching the final filler edges heavy as well. Include each endpoint of those edges with its first matched cycle. These exceptional edges and their requests cost $O(1)$ incidences. The cycles touching guests number at most $X/J+1$.

All remaining cycles receive only isolated-filler requests. They form a consecutive interval. Call these filler cycles. They number at most $(r-X)/J$. Partition them as follows into light groups. Assign a straddling isolate to the side with more of its requests, breaking ties either way. At a cycle-batch boundary only one isolate can straddle and at most two edges cross. This uses at most two incidences on each side. There are only constantly many boundaries with heavy cycles. The interior cuts described below keep all four requests together.

* For $`3\le\Delta\le26`$, take consecutive batches of $`b=\lfloor26/\Delta\rfloor`$ cycles, truncating the last. Each group has at most $`b\Delta+4\le30`$ incidences. As $`b\Delta\ge14`$, the total per cycle is at most $`(1+4/14)\Delta`$ on average, up to a bounded end term.
* Otherwise work cycle by cycle. Let $s\le\Delta$ be the number of skeleton link slots. If $s\le26$ keep the cycle intact. Otherwise the circular link arc gives one or two ordinary intervals in the ordered list. Within an interval of length $u$ at least $u-6$ slots belong to entire four-request runs. Each whole run is available to cut out. Leave **all** nonlink slots, including every chord, in the residual group.
* For $`27\le s\le32`$ remove a single chunk of eight consecutive link slots consisting of two complete runs. One interval has length at least 14. The residual has at most $s-8+2+4\le30$ incidences. The chunk has at most ten. Total extra incidences above $s$ are at most eight.
* For $s\ge33$ remove $`p=4\lceil(s-22)/4\rceil`$ slots in complete runs, contiguous within each of at most two intervals. This is possible because $p\le s-19$ and at least $s-12$ are available. Divide the removed pieces into chunks of up to 28 consecutive slots in multiples of four. Each chunk has at most 30 incidences. The residual has at most $22+4+4=30$, including all possible isolate losses. For $k$ chunks in $u\le2$ nonempty pieces there are at most $k+u$ cut cycle edges, so charge $4+2(k+u)$ extra incidences. For $`33\le s\le47`$ there are at most two chunks, hence at most 12 extra. At $s\ge48$ use $`k\le\lceil p/28\rceil+1`$, giving $`28k\le s+36`$ and at most $`s/14+149/14`$ extra.

The residual group may be disconnected. Local enumeration and affine cancellation work without connectivity. Every counted skeleton link costs at most one incidence at each end even if those ends are ultimately in one group.

Thus per filler cycle, allowing a bounded end correction, there are at most $`\Delta/11`$ light groups and at most $`c\Delta`$ light incidences, where

```math
 c=15/11 \quad\text{always},\qquad c=1123/1000 \quad\text{also valid for }\Delta\ge215.
```

For the latter use $`15/14+11/\Delta\le1123/1000`$ in the large case and at most 59 incidences if $s\le47$. For the group count use $`k+1\le s/11`$ from 33 onward, and the batch bound at small degree. Hence $`L\le(r-X)/11000+O(1)\le v/13500`$ eventually. At most $2n+O(1)$ heavy groups give $N\le v/13000$. Their sizes are bounded since an owner supplies boundedly many requests.

Let $M_9$ include rank zero and charge every heavy incidence twice. The heavy skeleton incidences contribute at most $`2\Delta(X/J+O(1))`$. Guest split-tree links contribute at most $`2\Delta n q`$. Partial owner intervals contribute at most $`4(J+3)n`$. Thus

```math
 1000 M_9/v\le 2x+c(4/5-8x/5)+\epsilon .\qquad (2)
```

In (1) and (2) the explicit error allowance covers all terms involving $q$ already at $q\ge2^{40}$ and the bounded remainders eventually for the frozen parameters. Equation (2) with $c=15/11$ gives $`1000 M_9/v\le12/11+\epsilon\lt9000/8192`$. Hence $`\lceil M_9/9\rceil\le2^{H-17}`$ at every large order. By [the physical account](price.md) this includes the selector, all offsets, preprocessing and final decision at size $P^8$.

## Which interval gains?

For $`2^{j-1}\lt v\le2^j`$ we have $H=j+4$. To save 18 it suffices that $`M_w/w\le2^j/16384`$, since the right side is an integer for large $j$. When $`x\ge9/10000`$, (1) gives $`1000 M_8/(8v)\le0.099932625`$. Otherwise $`\Delta\ge215`$, and (2) at $c=1123/1000$ gives $`1000 M_9/(9v)\lt0.099843`$. Both coefficients times $`16384\cdot2443/4000`$ are less than 1000. These are alternatives chosen from the supplied graph, with no runtime choice. The conclusion includes the old subsequence but still misses powers of two for 18. It does not prove the older construction fails on additional orders.

**Unweighted control.** At one group per physical vertex the ordinary affine rank sum has at most $4v+1$ scores. No link ordering or weights are used. Here $N=L=v$ and $d=4$. In [the split charge](price.md#paying-the-downward-and-upward-sweeps) retain $`\binom{b-1}7\le b^7/7!`$ and $`\sum_{b=8}^{v-1}b^3\le v^4/4`$. Including the dense terminals the leading coefficient relative to $P^8$ is at most

```math
 \frac{2^{16}(1+9\cdot4\cdot4)^4}{4\cdot7!\cdot16^8}
 +\frac{C(4)}{8!\cdot16^8}\lt0.337 .
```

Thus even ordinary width nine fits the cap on every such graph, saving five by this count. The much smaller selector range above uses the ordered grouping. The case of the **unchanged** 64-cycle grid at unweighted width nine with arbitrary large dimensions remains a separate implementation question.
