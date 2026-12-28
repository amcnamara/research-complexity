# One repeated address test preserves the full table cost

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof

Fix $`n\ge2`$ and $`h=2^n`$. On every pair of $n$-bit addresses $x,i$ and every binary table $V$ of length $h$, compute $`[x=i]V_i`$ exactly. A deterministic finite acyclic binary branching program tests one input wire per nonterminal and has no other state. On every **actual input**, each table bit is tested exactly once, all address bits are tested and the number of address tests is at most $2n+1$. The repeated wire, if any, can depend on the input. Descriptions are free, with no restrictions on order, runs or layers. Count all gates including terminals.

**The minimum size satisfies**

```math
\frac{nh}{1352}\le N_{\min}\le(2n+8)h-4 .
\qquad (1)
```

The lower bound uses exactness only on equal addresses. The coverage and repetition conditions are used on the full domain. No ratio to $nh$ tending to zero is possible.

## The control and the obstruction

If one fixed wire contains every possible repeat, query it at the start. In each of two copies bypass all its tests along the corresponding reply, following chains of bypasses if necessary. The resulting graph of size at most $2N+1$ has every wire read exactly once on every execution. A first repetition on any directed path would be reachable by prescribing its earlier fresh answers. So all paths are realizable, and the [checked complete-read bound](https://github.com/amcnamara/research-complexity/blob/7bfe14060fee16af91f0e79b0d34048164ad223a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-omissions/review.md) at $s=0$ applies. Guessing the repeated wire among all $2n$ choices would lose the factor of interest.

Even a fixed reread can break the older [prefix argument](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md#ranks-with-gaps). For $n=2$, test the high bit of $i$. On zero read and discard cell $3$. On one read and discard cells $0,1$. Merge at a test of cell $2$, save its value and retest the high bit of $i$. Then read the other address wires once, scan the untested cells in increasing order and give the exact answer using the saved value if needed. All control can be encoded in gates. The different past sets at cell $2$ even have different sizes. The directed path taking zero then one on the high bit reads cell $3$ twice and misses cells $0,1$. It is impossible on any input.

There can also be arbitrarily many previous **address** sets at a single table gate. For $`n\ge3`$, first test the high bit of $i$. On zero use $`\lceil\log_2 n\rceil`$ discarded cells from the upper half to choose one of the $n$ bits of $x$ surjectively. Test that bit and forget its value and identity. Merge at a test of another upper-half cell, then scan all of $x$, the remaining bits of $i$ and the remaining table with the usual exact answer. There is room since $`\lceil\log_2 n\rceil+1\le 2^{n-1}`$. On high bit one use an ordinary exact scan with that bit fixed. The merged branch uses its single repetition when scanning $x$. Simply remembering all previous wire sets could therefore cost a growing factor.

## Two possible table pasts

For an actual prefix ending just before gate $v$, let $R$ consist of the previously read table coordinates. Include terminal gates in this convention. There are **at most two different sets** $R$ at $v$.

Unfold the continuation from $v$ into a tree, keeping both edges even at equal successors. Label each leaf by the set of table coordinates tested on that continuation. Consider the distribution obtained by choosing a fair edge independently at each test, regardless of consistency. This distribution depends only on $v$.

Now fix one actual prefix to $v$. In the tree retain both edges at a fresh wire and only the consistent edge at a previously tested wire, remembering replies from the prefix and the continuation so far. Every retained partial path is realizable, as any unassigned wires can be filled arbitrarily. Thus every retained leaf has label $`\overline R`$, the complement in the table, and every retained path has at most one forced edge. Giving equal probability to the retained children at each step defines a distribution of total mass one. A leaf at depth $d$ with $b$ forced edges has probability $`2^{b-d}`$ under this distribution and $`2^{-d}`$ under independent edges. Since $`b\le1`$, the independent distribution gives label $`\overline R`$ probability at least $1/2$. Distinct pasts yield disjoint label events. This proves the bound, attained by the first example.

Use a **record** $`(v,R)`$ only when some input realizes it. If the graph has size $N$, there are at most $2N$ records in total. The record is a label for counting. No transition is assumed to determine the next record on an arbitrary directed path. Along actual paths the table count $`|R|`$ advances by one at each table read. Along a stretch of table reads alone, the gate, table and initial $R$ determine both the ending gate and the ending set, regardless of which addresses reached the record.

## Targets deep in a table run

Assume $`n\ge32`$ and $`N\lt nh`$. Otherwise (1) follows on the lower side from $`N\ge h`$ or the assumed size. Use only diagonal inputs $x=i$. Write

```math
m=n+1,\qquad F=2^{\lfloor m/2\rfloor}\ge n^2 .
\qquad (2)
```

The last inequality holds at $32,33$ and persists by doubling every two steps. For a table record $u=(v,R)$, follow consecutive table gates up to the first address gate or terminal. Call the record there the exit. On a fixed table every actual visit to $u$ has the same exit. A target is served from $u$ if its diagonal path visits $u$ and reads that target during this stretch, including the starting test.

**There is a table on which every table record serves fewer than $4n$ targets.** Draw the table uniformly. Fix $u$ and a proposed exit $`w=(v',W)`$ with $`R\subseteq W`$. Set $`D=W\setminus R`$. Condition on all table bits outside $D$.

1. The set $J$ of indices in $D$ whose diagonal execution visits $u$ is determined. Indeed, any prefix witnessing a visit uses only table bits in $R$, so the same visit persists after any change inside $D$. This applies from either table to the other.
2. For each $`i\in J`$, run from gate $`v'`$ with both addresses $i$ and fill $D$ with zeros. These predictions are fixed by the conditioning. The simulation need have no consistent prefix. **If** $w$ is the actual exit and $J$ is nonempty, then all these paths use that exit. Their actual suffixes read no wire in $D$, so the simulations match the actual answers even though the modified table might change the earlier route. Exactness forces every prediction to equal $`V_i`$.
3. For the actual exit, $D$ is exactly the set read in the stretch and $J$ consists of exactly the targets it serves. The event that this particular exit serves at least $4n$ targets therefore has probability at most $`2^{-4n}`$. The event is empty if $`|J|\lt4n`$, and otherwise requires guessing at least $4n$ independent fair bits. We did not condition on the exit being selected.

There are at most $`(2N)^2`$ pairs, and $`(2N)^2 2^{-4n}\lt1`$ since $`2n\lt2^n`$. The assertion follows by a union bound.

Fix such a table for the rest of the proof. Let the pivot $`p_i`$ be the number of preceding table tests when the diagonal run queries cell $i$. Call a pivot late if at least $F$ table tests immediately precede it without any intervening address query. Each late target is served from all $F$ preceding records, which are distinct. Thus the number $B$ of late targets satisfies

```math
FB\le 2N\cdot4n,\qquad nB\le8N.
\qquad (3)
```

## Targets close to an address query

Let $G$ be the set of the other indices. Use the [weighted contraction estimate](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Volume.lean) for abstract traces. Here are the traces and the proof of the estimate in the present variables. The key change from the [complete-read argument](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/proof.md#common-read-sets) is to use **only table rank**.

Use one artificial root at rank zero with empty past. For ranks $`1\le s\lt h`$ take the actual table record at the test with $s$ previous table reads. Include an endpoint with the full table set at each rank $`h,\ldots,2h`$, reusing the last endpoint beyond $2h$. Extra ranks are solely to apply the pinned estimate with parameter $m$ so it allows $2n+2$ markers. The number $C$ of available labels, including all table records, satisfies

```math
2h+1\le C\le 2N+h+2\le4N.
```

Indeed any execution has $h$ distinct table gates. Along a trace the past sets grow by inclusion, differ by at most $t-s$ cells from rank $s$ to $`t\ge s`$, and contain $i$ precisely at ranks $`t\gt p_i`$.

Mark rank zero. Whenever an address query follows exactly $`j\ge1`$ table reads, mark $j-1$. Ignore duplicate markers. There are at most $`2n+2=2m`$. For $`i\in G`$ with $`p=p_i\ge F`$, some marker $a$ satisfies $`p-F\le a\lt p`$. This includes an address test immediately before the pivot, which marks $p-1$. From a positive unpadded rank $s$, the distance to the next marker at or after $s$, if there is one, is a function of the record on the fixed table. Count the tests **after** the current test until the first address query, counting just intervening table tests. If the next gate is an address query the distance is zero. Use zero also at the root and when no marker remains. Hence whenever a marker exists at $`a\ge s`$, the prescribed lag $`\delta`$ gives a marker $`s+\delta\le a`$. These facts supply the hypotheses of `Slack.Traces.volume` with length $`2h=2^m`$.

For completeness, the counting argument is as follows.

* For each $`i\in G`$ use powers of two $`F\le d\lt2^m`$. At each integer $`p+d\lt t\le p+2d`$ give coordinate $i$ weight $1/d$. Delete that weight if some marker $a$ has $`a+5d-d/16\lt t\le a+5d`$. This requires $`47d/16\le p-a\lt4d`$, so each marker costs at most $1/16$ at just one scale. At least $`m/2-2m/16\ge m/4`$ total weight per index survives.
* Compare the label at $t$ with the root if $`p\lt4d`$, otherwise with the label at $s=t-5d$. In either case the pasts differ on $i$ and on at most $6d$ coordinates altogether. In the second case $`1\le s\le p-3d`$, so a marker occurs between $s$ and $p-1$. Surviving weights have $`d/16\le\delta\le4d`$ at that left label. At most seven dyadic scales fit and each determines $t$ from the label's rank. A label is a right endpoint at its own rank, with the root and final endpoint additionally allowed at every time. Over $`0\le t\le 2h+2\cdot2^m`$ the sum of the available endpoint counts is at most $`8C+2(6h+1)\le14C`$.
* At fixed $t$ each index occurs at most once by disjointness of its bands. Choose a heaviest surviving pair of weight $1/d$. Delete the coordinates where the two labels differ, removing comparisons for those coordinates. The lost weight is at most $6$. The labels now agree and may be identified. All other comparisons still distinguish their own coordinates. Induction gives total weight at most six times the endpoint count.

Consequently

```math
n|G|\le m|G|\le 336C\le1344N .
\qquad (4)
```

Together (3) and (4) prove $`nh=n(B+|G|)\le1352N`$. The proof never assumes that arbitrary prefixes and suffixes can be spliced, or even that the address queries before a record are determined by it.

## Upper bound

Use the [exact sibling scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction) with no omissions. Compare addresses in pairs, retaining the prefix of $i$ and an agreement flag. Read $`V_i`$ and conjoin it with the flag. At each of the $n$ levels, read the entire sibling of the current aligned block, retaining the answer. Replace the block by its parent. This reads the table once, starting at the target. The address tests cost at most $`6(h-1)`$ gates, the target at most $2h$, the sibling chains $2h$ per level for both answers, and the terminals two. All retained information is encoded by gate choice. This gives (1) without needing the extra query.
