# Charging defects to the intervals where they occur

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate converse · [Matching construction](upper.md)

Use the same model and [parameters](upper.md#which-checks-must-be-carried) as in (1). Thus $`t\ge2`$, $`n=2^{4t}`$, $`h=2^n`$, $`B=2^{n-t}`$ and $s=B-1$. Require pointwise error at most $`\varepsilon`$ on $`[x=i]V_i`$ under independent public coins of unrestricted support. Every path through the seed's acyclic binary program reads both addresses completely and at least $h-s$ table wires without repeats. Charge all gates in the worst seed. Each gate has one query or is a terminal. Descriptions are free, with no other state or limits on order, layers or runs.

**The minimum size satisfies**

```math
\frac{ht}{18000(1+r)}\le N_{\min}\le\frac{200ht}{1+r}.
\qquad (4)
```

For the ticket, $`\varepsilon=t^2/n^2`$ and $`r=\lfloor\log_2 t\rfloor`$. This gives $`\Theta(ht/\log t)`$. We retain the parameter to distinguish the cost of defects on a whole path from their cost in one interval.

## First test of the earlier converse

The [inverse-square argument](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/proof.md) used bounded overlap of radius-one balls of visiting words. At the requested error its elementary count gives order $`t^2`$ possible defective supports per good index. Plugging that into the old packing estimate can give a bound above one at the first positive group. The constant loss estimate then fails. Enlarging all group thresholds by $`t^2`$ would already give a logarithmic loss at the assigned point. We instead charge defects to **fresh positions in disjoint intervals**. This places the relevant budget near $`n^2\varepsilon/t`$ and gives the same argument down to the scale where a defect allowance linear in $t$ still costs a constant factor.

We give the detailed adaptation. For $`r=t`$ or $`t\lt32`$ the path bound $`N_{\min}\ge h-s\ge3h/4`$ suffices. Otherwise suppose worst size below $th$. Write

```math
k=\lfloor t/2\rfloor,\qquad F=h/2^k,\qquad L=h+2n,
\qquad S=2^r,\qquad A=2^8 S .
```

By maximality in (1), $`n^2\varepsilon\lt2tS\le t2^t`$ even for $r=0$.

## Fixing the program and table

Keep the [two-table tests](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/local.md#one-seed-and-one-table). For an index $i$, use $V$ and $`V^{(i)}`$ obtained by flipping just cell $i$. Require correctness on both diagonals $`(i,i)`$. A support of one or two positions is defective at $i$ if some test on it errs on either table. The tests start with this diagonal and flip the first bit, second bit or both at each position of the support.

Choose the seed and an independent uniform table. The expected diagonal failure count is at most $`2h\varepsilon`$. The expected sum of defective support counts over all indices is at most

```math
2h\varepsilon\left(3n+9\binom n2\right)
\le9hn^2\varepsilon\le18htS .
```

By Markov, the chances of more than $h/n$ failed indices or more than $h/32$ indices with at least $4096tS$ defects are at most $`2n\varepsilon\lt1/16`$ and $`18\cdot32/4096`$, respectively.

At a reachable gate $v$ let $R(v)$ be the union of earlier table sets, and let $P(v)$ be the prior address wire set. Every history to $v$ has the same $P(v)$, since every suffix avoids the whole prior union and must finish both addresses. Indeed any prefix prescribes replies to fresh wires, so a first repetition on any extension would violate the read rule. Write $U(v)$ for the positions touched in either address and $C(v)$ for those completed in both. For a fixed seed with $N$ reachable gates the same two prediction lists as in the linked argument work unchanged.

* If $`|C(v)|\ge t`$, list all diagonal arrivals at $v$ whose indices are outside $R(v)$. Given the table on $R(v)$ the arrivals are fixed. Group by index bits outside $C(v)$. Within each group the remaining computation agrees on the fixed table. There are at most $B$ groups and $`2^B`$ ways to propose their answers.
* Otherwise at a table gate follow the table to the next address gate or terminal $w$. List diagonal arrivals at $v$ with indices in $`R(w)\setminus R(v)`$. For each possible $w$ their membership and proposed continuations from $w$ on the same address depend only on the table outside that difference. The actual exit gives the program outputs. Use an empty list at other gates.

The first mask is the complement of $R(v)$ and the second is the displayed difference. For each proposal condition on the outside of its mask. For $a$ predicted bits with $e$ errors, $`\mathbb E\,2^{a/4-e}=(2^{1/4}3/4)^a\le1`$. A union bound gives failure probability at most $`(N+N^2)2^{-6n}\lt1/16`$ for the inequalities $`a\le4e+4(B+6n)`$ in the first case and $`a\le4e+24n`$ in the second, simultaneously. This allows selecting the actual answers and exits after seeing the table.

Fix a seed and table meeting all these bounds. Let $G$ consist of the indices passing both diagonal tests with fewer than $4096tS$ defects. The actual lists $D(v)$ have at most $h/n$ wrong answers each. Hence

```math
|G|\ge15h/16,\qquad |D(v)|\le4h/n+4B+24n\le F .
\qquad (5)
```

Here $`n^2\le h`$ and $`32B\le F`$. Each $`i\in G`$ queries its own cell on the diagonal, since skipping would preserve the answer under the flip. Call this query the pivot. Strictly before the pivot, $`i\notin R(v)`$. If also $`i\notin D(v)`$, then fewer than $t$ pairs have been completed and some address test at or after $v$ precedes the pivot. Otherwise the table run from $v$ would include the pivot in its exit difference.

## Comparisons before and after the pivot

Use the [rank convention and comparisons](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/proof.md#comparisons). A gate has rank $`|P(v)|+|R(v)|`$. Ranks strictly increase, since an edge adds the queried wire. Thus each path misses at most $s$ ranks through $L$ by its length. Nested table unions differ in size by at most the rank difference. Use an auxiliary endpoint with all cells at every rank above $L$.

For each good index with pivot rank $z$, let $`b=F\lfloor z/F\rfloor`$. Propose weight $1/d$ at every integer time indicated by

```math
d=F,2F,\ldots,h/2,\qquad b+d\lt\tau\le b+2d .
\qquad (6)
```

Each index has total weight $k$ and occurs at most once at each time. The right endpoint at $`\tau`$ contains cell $i$ in its union. For $`b\lt5d`$ use the root on the left. Otherwise take $u,v$ at ranks $`\tau-6d,\tau-5d`$ respectively, both before the pivot. On the left we may use $v$ or **any ancestor of $v$ at the rank of $u$**. Its union excludes $i$ by containment in $R(v)$. Its difference from the right set has at most $6d$ elements by following the ancestor to $v$ and then the original suffix. For a root comparison at most $7d$ elements differ.

Drop comparisons missing any required rank, losing at most $`3s/d\le1/64`$ per scale per index by the three injective rank lists. For comparisons with two early gates and $`i\in D(v)`$, charge directly. Each $v,i$ fixes one time per scale, giving summed weight at most $2/F$. Thus (5) bounds all direct charges by $2N$.

## A support can be spent only once across scales

For a remaining comparison with $u,v$, set

```math
Q=|P(v)\setminus P(u)|,\qquad H=U(v)\setminus U(u),\qquad f=|H|.
```

The $Q$ tests from $u$ inclusive to $v$ exclusive comprise $f$ new positions and $Q-f$ completions. Define the restriction at $v$ to be **thin for this transition** when fewer than $4096A$ other diagonal restrictions reaching $v$ differ on a nonempty subset of $H$ of size at most two, agreeing elsewhere in $U(v)$. Visiting restrictions depend only on $U(v)$ since no other positions have been read.

For a good index on this path every such difference support is defective. Feed the other restriction up to $v$ and the diagonal suffix for $i$ thereafter. Both prefixes are unchanged under the cell flip since $`i\notin R(v)`$. At least one copy changes at each differing position, and no other position changes. The required mixed answer is independent of cell $i$, including when both copies change. Yet on each table the continuation gives that table's correct diagonal answer for $i$, so one mixed test errs. Distinct restrictions give distinct supports by binarity.

For a fixed pivot, all intervals of tests at one scale lie inside

```math
(b-5d,b-3d].
\qquad (7)
```

These ranges are disjoint over scales. At the first touch of a position there can be only one such range. Discard nonthin comparisons. At each scale with a discard, choose just one witness. Its $4096A$ defective supports are nonempty subsets of its fresh positions. Hence the witnesses use disjoint sets of defective supports across scales, even when the times within each scale are chosen adversarially. The total weight lost per good index is bounded by

```math
\frac{4096tS}{4096A}=t/256\le k/64 .
\qquad (8)
```

This payment uses goodness only for the discarded weight. The definition of thinness tests a visiting restriction without revealing the pivot.

**Conditional packing.** For a uniform diagonal index fix any history to $u$, including all earlier replies. The remaining positions are free and uniform. For a specified later $v$, the assignments on $H$ reaching $v$ with thin restriction have radius-one balls of overlap at most $4096A$. Indeed centers through a common word differ in at most two new positions. All other tested bits are fixed by the history. Each ball has size $f+1$, so the conditional probability is at most $`4096A/(f+1)`$. The property is decided by the history through $v$ and the fixed graph and table. No conditioning on the future bin or goodness has occurred.

## Rescaling the endpoint argument

Use the [same two-rank cover](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/proof.md#sharing-the-earlier-endpoint) with the following changes in thresholds. Write $`m=2^j`$ in group $j$. Group zero uses $`Q\lt2^{36}A`$. For $`j\ge1`$, use

```math
2^{32}A m^4\le Q\lt 2^{36}A m^4.
\qquad (9)
```

In positive groups discard $`f\lt Q/2`$. At least $`2^{35}`$ of the first $t$ pair completions then occur in this interval by (5) and exclusion from $D(v)$. Again choose one witness per affected scale. By (7) this costs at most $`t/2^{35}\le k/64`$ per index.

**Delay.** For a gate let $`\lambda`$ be one plus the rank delay to the next address query, zero delay allowed, and infinity if absent. This depends only on the gate and table. Require at both early gates

```math
d/(2^{48}A m^8)\le\lambda\le7d .
\qquad (10)
```

The upper bound follows from the address before the pivot and $`z\lt b+F`$. Fix an index, scale and group. The $u$ ranks lie in $`(b-5d,b-4d]`$ and $v$ ranks in $`(b-4d,b-3d]`$. From $u$, all remaining tests of address wires in its interval contribute to $Q$. From $v$, all earlier ones in its interval contribute. Thus the next address for $u$ is among the last $`2^{36}A m^4`$ there or the first beyond. For $v$ use the first that many there or the first beyond. Per next address and per end, the positive integers $`\lambda`$ are distinct across times. The loss at the lower threshold is therefore at most

```math
\frac{2(2^{36}A m^4+1)}{2^{48}A m^8}\le 2^{-10}/m^4 .
```

This sums to less than $1/64$ per index per scale. The factor $A$ cancels.

**Cover.** At fixed $`\tau,d,j`$, take the sets $X,Y$ of eligible gates at the two ranks in (10), earlier first. In group zero use all of $Y$ on the left. In positive groups join every ancestor pair satisfying (9) with $`f\ge Q/2`$. Only the graph, ranks and fixed table enter these choices. A destination can be covered by itself or any neighbor in $X$. For destinations of degree at least $`m^2`$, repeatedly take a source covering at least $m$ new ones, costing at most $`|Y|/m`$. Take the remaining such destinations themselves, at most $`|X|/m`$ by counting edges. Also take every source with at least $`m^3`$ neighbors of degree below $`m^2`$, costing at most $`|Y|/m`$. This selects at most $`(|X|+2|Y|)/m`$ endpoints and leaves fewer than $`m^3`$ uncovered destinations per source. The same price covers group zero.

**Uncovered transitions.** Drop comparisons still uncovered. For a uniform diagonal index, fix a proposed $`b,d,\tau`$. Consider the event of visiting the two ranks along an uncovered transition with a thin restriction for that transition. Use the empty event in the root case or when a rank is absent. Do not require any particular pivot. Given any history to the earlier rank, $u$ is fixed. Each possible uncovered destination in group $`j\ge1`$ has $`f\ge2^{31}A m^4`$. By conditional packing, summing the bounds gives

```math
\sum_{j\ge1} m^3 \frac{4096 A}{2^{31}A m^4}=2^{-19}\le2^{-18}.
\qquad (11)
```

Again $A$ cancels. All the newly dropped comparisons on good paths imply the corresponding event by the earlier removal of nonthin transitions.

Apply the [pivot-bin count](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/proof.md#paying-for-the-pivot-time). For clarity, fix one offset in $`\{1,\ldots,d\}`$ at each scale and add it to $b+d$. In each fixed bin, events in decreasing order of scale are determined in chronological order by (7). Whenever the first endpoint of the next transition exists, its history determines all preceding events, so (11) multiplies for any subset of scales. Missing the endpoint prevents the event. The probability of at least $k/4$ events in some bin is at most $`(2^k+1)2^k 2^{-18k/4}\le1/32`$ by a union bound, since $`2n\lt F`$ allows at most $`2^k+1`$ bins. Hence the maximum count over bins has mean at most $`9k/32`$. Now average over uniform offsets independent of the word, common across bins. The weight lost for any index equals its expected count of drops in its actual bin and is bounded by the expected maximum. The new loss over good indices is at most $`9hk/32`$.

## Where the logarithm enters

The direct and retained weights together are at least

```math
W\ge (15/16-4/64-9/32)hk\ge hk/2 .
```

The four small losses pay respectively for missing ranks, nonthin transitions, excess completions and short delays. At each gate and group (10) allows at most $`52+\log_2 A+8j=60+r+8j`$ dyadic scales, by the ratio of the largest and smallest possible scale. A fixed gate, scale and role fixes the time. Summing the cover prices over all times and scales costs at most

```math
3N\sum_{j\ge0}\frac{60+r+8j}{2^j}=(408+6r)N .
\qquad (12)
```

Add $N$ for right gates and $8N$ for root and auxiliary endpoint through time $`L+h\le4N`$. At any one time the [contraction lemma](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Contract.lean) bounds retained weight by seven times the endpoint count. Indeed delete all coordinates where a heaviest pair differs and identify its endpoints. At most $7d$ labels of weight at most $1/d$ are lost. The remaining pairs still distinguish their coordinates. Repeat until no pairs remain.

Adding direct charges gives $`W\le (7(417+6r)+2)N=(2921+42r)N`$. Since $`t\le3k`$, this proves the lower bound in (4). Thus the extra factor from the defect allowance appears in the number of scales at which a single gate is eligible, while the packing, cover and delay-loss estimates retain uniform constants.
