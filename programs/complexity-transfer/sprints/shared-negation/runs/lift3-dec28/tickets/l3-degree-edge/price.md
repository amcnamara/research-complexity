# A width-nine circuit with a literal leading coefficient

**PRIOR · candidate.** Start from the [affine feasibility problem](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md) in the [fixed model](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md). At $N$ groups, input flags specify sets of binary strings in bounded positive dimensions $d_i$. Reject an empty set. Otherwise test whether the product of the affine hulls meets a fixed system of binary affine equations, with no sparsity assumption. The flags themselves may be computed by bounded local positive circuits. Count every physical binary AND, OR and unary NOT once, including producers of input complements. Inputs, constants, wires, depth and fan-out are free. All circuits are deterministic, nonuniform and exact.

Give each group weight one or two. Call the former light and the latter heavy. Let $L$ be the number of light groups. Set

```math
 r(U)=\sum_{i\in U}w_i\dim S_i,\qquad D=\sum_i w_i d_i,\qquad R=r(\mathrm{all}),
```

where $S_i$ is the affine hull and the empty contribution is zero. The weight-two version can equivalently duplicate a group's list and identify the two sets of coordinates by fixed equations. It changes the selector range from the original cut size. No graph edge, tuple or required answer changes.

**Price.** Assume $`d_i\le30`$ on light groups. Heavy dimensions may have any fixed bound. Nine successive scores admit a positive decision. Including a shared selector for all scores costs at most

```math
 \begin{aligned}
 &2^{80}N^8 + C(30)\binom L8 + O(P^7),\\[0pt]
 &C(d)=m2^h\left(6m^2+12+32(m+2)\left(\frac{h(h+1)}4+1\right)\right),\\[0pt]
 &m=8d+1,\qquad h=4d+1.
 \end{aligned}
```

Here $N=O(P)$ and the lower-order constant may depend on the entire frozen group bound. The NOT count is $`\lceil\log_2\lceil(D+1)/9\rceil\rceil`$. If $`L\le v/13500,\ N\le v/13000,\ P=16v`$, the first two terms sum to less than $`0.098P^8`$. This leaves room for all fixed lower-order costs on every sufficiently large order. This is one compatible coefficient, with no optimality assertion. The [host count](host.md) supplies these bounds. The [sharper calculation](comparison.md) uses the sum of the light dimensions.

## Why the heavy groups stop one power earlier

Fix a lower score $a$. Retain [WINDOW's exterior guarantee](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#a-monotone-test-on-one-window). A bit $T_U(t)$ is used only under $`r(\bar U)+t=a`$. Require acceptance for feasible words of inside score $t$ and rejection for infeasible words of inside score in $[t,t+8]$. Values elsewhere may be arbitrary. Empty lists are masked at the end.

Maintain bins of groups of a single weight. For a partition of $U$ into bins $B$ with weight sum **over bins** greater than eight, put $V=U\setminus B$ and let $w_B$ be the common weight in $B$. Compute

```math
 p_B=\max\left(\{0\}\cup\{j+w_B: w_B\mid j,\ 0\le j\le\min(t,r(B)),\ T_V(t-j)=1\}\right).
```

Invalid child indices return zero. Use suffix ORs of gated candidates to supply unary counts. Accept at $`\sum_B p_B\ge t+\sum_B w_B`$.

* At a matched true case $j=r(B)$ works in every bin. At a matched false case it fails whenever in range, since the child is matched with the same surplus. Every smaller candidate is at least $w_B$ below the actual score because **both are multiples** of $w_B$. Thus $`p_B\le r(B)`$ even if the actual score exceeds $t$. The sum is at most $t+8$.
* Start with one bin per present weight. While any bin is nonsingleton split a largest into two balanced halves. At each stage keep unions of bins whose total bin weight is at most eight, following only those needed from the root. When a union splits, its new weight may still be at most eight. Then it persists as the same node. Otherwise it has weight nine or ten. Use the rule above, omitting each bin in turn. If a child still has weight nine, immediately apply the rule once more. The smaller children now have weight at most eight. Terminal unions consist of singleton bins only.
* During a split the parent partition is the one **after** bisecting. All needed unions of weight at most eight have a unique first subsequent split exceeding eight, or end as terminal unions. This selection depends only on the union and the global refinement order, since merging its two included halves at an earlier stage could only decrease its weight. Reuse that node across incoming paths. Transient weight-nine children may be duplicated at constant cost per parent. Every edge removes a nonempty bin, so a downward projection sweep followed by an upward decision sweep is acyclic.
* A retained union touching a heavy group has at most seven bins. The same holds for any retained union with fewer than eight light bins. At stage $b$ there are $`O(b^6)`$ such affected unions since the split bin must occur. Each outgoing computation costs $`O((N/b)^4)`$ with fixed constants. Indeed each weight class is internally split largest first. For a global bound, once a largest bin of size $s$ is present, every previously cut bin still present as a child has size at least $`\lfloor s/2\rfloor`$. At most one untouched initial bin is smaller. Thus the maximum size is at most $`4N/b`$ for $b\ge2$ since $`s\le2N/(b-1)+1`$ when $b\ge3$, and $b=2$ is immediate. This proves $`O(N^7)`$ after summation. The at most seven-group terminals also cost $`O(N^7)`$ even with full enumeration. Arbitrarily large heavy dimensions occur only in these lower-order terms and local preprocessing.

## Paying the downward and upward sweeps

Use the [reviewed transfer](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#passing-the-exterior-equations-down-once) through **one** incoming edge for each node. Under its exterior equality, the node receives the two signs of every bit of the system projected onto it after imposing only the exterior hulls. The root has the original equations reduced to a basis of augmented rows. For $V=U\setminus B$ and child index $t$ the guards are

```math
 [r(\bar U)+t+j\ge a]\land[r(B)\ge j].
```

OR over all $j$ to obtain the child exterior threshold. At child equality only the actual bin score passes, so selecting either sign by these guards reads a matched parent. This threshold identity works with weight two as well.

Precompute for each group and each possible dimension $k$ the two signs of a canonical defining matrix of its hull **at that dimension**. For each sign and entry, OR the tests for containing $k+1$ independent affine points spanning a hull of that dimension with that sign. On dimension $k$ any such spanning set gives exactly the actual hull. Membership in the hull and each dimension threshold also have positive enumerations. Pay once per group, with no constraint on the large fixed constant. Within a dropped bin of matched score $j$ select the two signs at group $i$ by the guards

```math
 [\dim S_i\ge k]\land[r(B\setminus\{i\})\ge j-w_i k].
```

They isolate the correct $k$. These selectors and the preceding parent guards can both be wrong outside their equality domains. The active hulls at the terminal never receive those signs.

Append the dropped equations and pivot on dropped columns first, including a possible contradiction in the augmented column. Keep all rows pivoted later. Back substitution extends every solution of the kept equations. Thus arbitrary dense input systems and redundant rows are covered.

For clarity, here is a loose numerical charge for a split of eight light bins into nine, with $`M=1+\sum_{i\in U}d_i`$.

1. There are at most $M$ groups, $M$ indices and $M$ rows in each reduced matrix. For each of nine children build bin and leave-one-out rank tables by unary counting, at most $`4M^3`$ gates. For every $j$, each local matrix entry can select from at most $M$ dimensions, with at most $4M$ gates per sign. The total number of entries is at most $M^2$ per $j$, so allow $`8M^4`$ gates.
2. Per child index select the parent and dropped matrix rails from at most $M$ possibilities using ANDs and ORs. Include the exterior flags and allow $`16M^3`$ gates. Insert at most $2M$ rows through $M$ positions on two rails. At a position test occupancy and the current bit. Store at a vacant pivot and clear the working row, add the pivot row on an occupied hit, otherwise pass through. Each XOR costs six gates for both signs. Two-sign routing costs six gates per bit per binary choice. Even allowing $128M$ gates per position including control, the insertion uses at most $`256M^3`$ gates per index.
3. The upward summation uses at most $`9M`$ unary bits per index and quadratic counting. Including suffixes and gates, the whole split costs less than $`2^{16}M^4`$. With at most $`\binom{b-1}7`$ affected eight-light unions and $`M\le(1+9\cdot30\cdot4)N/b`$, summing over stages costs less than $`2^{80}N^8`$. This covers even redundant outgoing work for nonchosen parents.

## Dense terminal with positive membership

Naive enumeration of all assignments for eight groups of dimension $d$ lists $`2^{8d}`$ candidates per terminal. For instance, take a uniform vertex bound $G\ge2$ for the reviewed groups and pad every group to $4G$ coordinates. Even one full binary OR tree per eight-group terminal of that unpruned layout gives a limiting lower coefficient at least $`(2^{32G}-1)/(8!(16G)^8)\gt1`$, since there are at least $v/G$ groups. The inequality holds at two and increases thereafter. This is a failure of the padded layout, with no implication for optimized unpadded terminals. More seriously, at an active terminal even a feasible target index need not be the actual rank on a false input. Picking a canonical system at that index can mix signs of several different smaller hulls. The polynomial signed elimination above has lost its premise.

For eight light groups split into two sets of four. Use $m=8d+1$ padded equations. Write the known system as $`Ax+By=c`$. Form one record per left assignment with key $Ax$ and two payloads consisting of its positive membership conjunction and zero. On the right use key $c+By$ and reverse the payload roles. Pad each half to $`2^{4d}`$ assignments by duplication. Only the keys have both signs. Sort the $2^h$ records on their keys. Each compare-exchange uses signed key comparisons to route the **positive** payloads. Within each run of equal keys carry the OR on each side, resetting on a key change. Some position has both flags precisely when a feasible pair exists. This handles arbitrary ties, including a common zero key and incompatible duplicate rows. It does not rely on adjacency of the two live records.

* Per record $`6m^2+12`$ gates suffice for the signed binary matrix product and membership. [Batcher's bitonic merge, Figures 6–7](https://doi.org/10.1145/1468075.1468121) has $h$ layers. Sorting from scratch has $`h(h+1)/2`$ layers with $`2^{h-1}`$ comparators each.
* Per comparator compute strict greater and its opposite from low to high using equality of the next bits, each strict comparison and the previously computed result. Allow $12m$ gates. Route both signs of both output keys and two positive payloads per output at three gates per wire, giving at most $`32(m+2)`$ in all. The same allowance per record covers the run scan, including equality and final OR.
* There are at most $m$ terminal indices. This yields $C(d)$, independent of any heavy dimension. At $d=30$ the terminal coefficient at $`L=v/13500`$ is below $0.098$ with room for the internal term. Larger estimates failing a cap give no gate lower bound on redesign.

## One offset at full degree

Compute the original score thresholds once in $`O(P^2)`$ gates. For $`K=\lceil(D+1)/9\rceil`$ intervals of length at most nine pad to $`Q=2^{\lceil\log_2 K\rceil}`$ leaves. At each depth with $h'$ parents gate midpoint comparisons by parent flags, OR, invert once and use the two signs to route both children. This costs $4(Q-1)$ total including every NOT.

For offset $i$ set $a$ to the selected start plus $i$ and guard the result by $R\ge a$. The root thresholds use prefix ORs of the flags. Select the corresponding root answer by those same flags, omitting indices past $D$. These readouts cost $`O(P)`$. OR the guarded responses and AND nonemptiness. At a feasible input the exact offset accepts. On an infeasible input the unmasked surplus is at most $8-i$, also in the last partial interval. Hence **only offset zero uses the degree-eight construction**. For offsets one through eight use the same proof with ordinary bin threshold $8-i$ and weighted score, or the weight-one omission rule with weighted scores and $8-i+1$ bins. The latter permits every integer candidate and gives $`O(P^7)`$ by the [reviewed sum](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#price-including-selection) for positive gaps. At gap zero select every local system at its actual weighted rank using the exterior threshold guards, then perform one signed feasibility test. No fresh NOT is needed.

## Checks and limits

[Weighted.lean](Weighted.lean) proves the multiple-of-weight contribution bounds, final rejection, the seven-bin count and two routing identities. At trust zero the first three use `propext`, `Classical.choice` and `Quot.sound`, the count uses `propext` and `Quot.sound`, and the last two use `propext`. [sorter.py](sorter.py) executes the actual key and payload gates against full assignment enumeration. It passed all 65,536 one-dimensional flag inputs and 1,024 two-dimensional samples in each of five systems including varying dense coefficients, contradictions and repeated keys. These checks leave the general DAG, projection, counting and physical estimates as hand arguments. The [WINDOW verdict](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) covers the four pinned files there. The weight rule, price and terminal are separate candidates.
