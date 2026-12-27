# Unlimited public randomness at inverse-square error

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof · [Local estimates and first test](local.md)

**The optimum returns to $`\Theta(ht)`$.** For integers $`t\ge2`$, put

```math
n=2^{4t},\qquad h=2^n,\qquad B=2^{n-t},\qquad s=B-1.
```

Compute $`[x=i]V_i`$ on every pair of $n$-bit addresses and every binary table of length $h$. An independent public seed after the input is fixed chooses an acyclic binary branching program. Each nonterminal gate queries one input wire. There is no other state. Each path reads all address wires once and at least $h-s$ distinct table wires with no repeats. Order is arbitrary, with no layer or run bound. Descriptions are free. Count all gates including terminals in the worst seed. With pointwise error at most $`1/n^2`$ and no restriction on seed support, the minimum size satisfies

```math
\frac{ht}{16000}\le N_{\min}\le(8+2t)h-4.
\qquad (2)
```

The [exact upper bound](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction) compares address bits in pairs, retaining the prefix of $i$ and agreement. Read cell $i$ and save the answer, omitting the other $B-1$ cells of its aligned block. Read the sibling block, merge at the doubled block, and repeat for $t$ stages. The address gates cost at most $6(h-1)$, the target gates $2h$, each stage $2h$ with the two answers, and the terminals two.

The lower bound has to distinguish this regime from the [linear construction at error one over the address length](https://github.com/amcnamara/research-complexity/blob/9eab9d53cd3c8b62ac3d73db466125e209b26d73/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-errors/upper.md). We compare histories at several distances from the target query. Many address tests in a short interval can make one gate useful for many distances. To pay for these uses we either replace that gate by a shared earlier gate, or show that reaching it would require too many unlikely transitions. We count these transitions before learning the target query time.

## Comparisons

One path already costs at least $`h-s\ge3h/4`$. Assume $`t\ge32`$ and worst size below $th$. Fix the seed, table, reachable gate count $N$, good indices $G$ and lists $D(v)$ from the [local estimates](local.md#one-seed-and-one-table). In particular

```math
k=\lfloor t/2\rfloor,\quad F=h/2^k,\quad L=h+2n,\quad
|G|\ge 15h/16,\quad |D(v)|\le F .
```

At a gate $v$, rank is the number of wires in the union of past histories, $`r(v)=|R(v)|+|A(v)|`$. Here $R$ is the table part and $A$ the common set of address wires. Each edge adds at least its queried wire to this union. Thus ranks increase strictly. At most $s$ ranks in $`[0,L]`$ are missing on any path by the minimum read count. Along a path the table sets are nested and their difference has size at most the rank difference. This holds as well for a common auxiliary endpoint at every rank above $L$ with the full table set, since at most $L-r(v)$ wires are outside the union.

For $`i\in G`$ the pivot is the query of its own table bit on its diagonal path. Let its rank be $p$ and put $`b=F\lfloor p/F\rfloor`$. At every one of the $k$ scales and every integer time indicated below propose a comparison of weight $1/d$.

```math
d=F,2F,\ldots,h/2,\qquad b+d\lt \tau\le b+2d .
\qquad (3)
```

There is initial weight $k$ per index. At fixed $`\tau`$ each index occurs at most once. Use its gate at $`\tau`$ as right endpoint, so its table set contains $i$.

* If $`b\lt5d`$, use the root on the left. Then $`\tau\lt7d`$.
* Otherwise take two gates $u,v$ on the diagonal path at ranks $`\tau-6d,\tau-5d`$, respectively. Both precede the pivot. We may use $v$ on the left, or **any ancestor of $v$ at the rank of $u$**. All their table sets are contained in $R(v)$, which excludes $i$. Their difference from the right set has size at most $6d$, by following that ancestor to $v$ and then the original suffix.

Drop a comparison missing any required rank. By injectivity of each rank list this loses at most $`3s/d\le1/64`$ per index per scale. When $v$ is used in setting up the comparison and $`i\in D(v)`$, charge the weight directly. At a fixed $v$ and $i$, each scale specifies just one time. Their summed weight is at most $2/F$ by the geometric series. Thus all direct charges together cost at most $2N$.

## Counting the tests between the two gates

Consider remaining comparisons with two gates $u,v$ before the pivot. Let $q$ count address queries from $u$ inclusive to $v$ exclusive and $f$ the number of newly touched positions there. Both numbers are determined by the two gates, as differences in the sizes of $A$ and of the sets $U$ of touched positions. The other $q-f$ tests finish pairs. Before $v$ fewer than $t$ pairs have been finished, by exclusion from $D(v)$.

Group the comparisons by integers $`j\ge0`$, writing $`m=2^j`$ within group $j$. Use group zero when $`q\lt2^{36}`$. Otherwise take the unique $`j\ge1`$ with

```math
2^{32}m^4\le q\lt2^{36}m^4 .
\qquad (4)
```

For $`j\ge1`$ discard comparisons with $`f\lt q/2`$. For fixed $i$ the ranges containing the transitions at different scales are disjoint. Indeed all the tests lie at ranks in

```math
(b-5d,b-3d],
\qquad (5)
```

and $`5d\lt3(2d)`$. Each scale with such a discard has a witnessing interval with at least $`2^{35}`$ completed pairs among the first $t$ completions. Choose just one witness per such scale. Thus the total loss is at most $`t/2^{35}\le k/64`$ per index.

Let $`\lambda(z)`$ be one plus the rank delay to the next address query, including a query at $z$ itself. Give it value infinity if none occurs. It depends only on the gate and table. For the actual $u,v$ an address still occurs by the pivot, by exclusion from $D(v)$. Consequently both values are at most $7d$, using $`p\lt b+F`$. Keep only comparisons with both gates eligible, meaning

```math
\frac{d}{2^{48}m^8}\le\lambda(z)\le 7d .
\qquad (6)
```

To bound this loss fix $i,d,j$. The ranks for $u$ range over $`(b-5d,b-4d]`$ and those for $v$ over $`(b-4d,b-3d]`$. In the first interval the next address at or after $u$ must be among the last $`2^{36}m^4`$ addresses there or the first beyond it, since every remaining address there contributes to $q$. In the second interval the next address at or after $v$ must be among the first $`2^{36}m^4`$ there or the first beyond it, since every previous address there contributes to $q$. For each next address rank and each end, distinct times give distinct positive integer delays including the added one. Thus the loss at the lower threshold in (6) is at most

```math
\frac{2(2^{36}m^4+1)}{2^{48}m^8}\le\frac{2^{-10}}{m^4}.
```

Summing over all groups costs less than $1/64$ per scale per index. The added one handles zero delay and keeps this counting valid for fractional thresholds.

## Sharing the earlier endpoint

Fix time $`\tau`$, scale $d$ and group $j$ wherever the two ranks are defined. Use the sets $X,Y$ of all eligible gates at the ranks of $u,v$, respectively. Group zero simply uses $Y$. For $`j\ge1`$ make a bipartite graph on $X,Y$ using all ancestor pairs satisfying (4) and $`f\ge q/2`$. This graph is fixed before selecting an index. In particular the conditions do not ask which target will be read.

There is a set of at most

```math
\frac{|X|+2|Y|}{m}
\qquad (7)
```

available left endpoints, with the following exception. For each $`u\in X`$ fewer than $`m^3`$ destinations $v$ of its edges may still be uncovered. Here a transition to $v$ is covered if **either $v$ itself or any of its neighbors in $X$** is available. This is the freedom to replace the ancestor in (3).

* For destinations of degree at least $`m^2`$, repeatedly take a source hitting at least $m$ still uncovered such destinations. This takes at most $`|Y|/m`$ sources. Take all remaining uncovered high-degree destinations themselves. Counting their incident edges gives at most $`|X|/m`$ of them.
* Destinations of degree below $`m^2`$ have in total at most $`m^2|Y|`$ edges. Take every source incident to at least $`m^3`$ of these edges. This costs at most $`|Y|/m`$ more. The other sources have fewer than $`m^3`$ such destinations each.

Fix choices once and for all. Drop comparisons with uncovered transitions. The number of uncommon destinations per source is only useful if an address cannot be chosen to force them repeatedly at low cost. We next prove this for almost all indices, including the effect of the pivot time.

## Paying for the pivot time

Let $I$ be a uniform diagonal index with the seed and table still fixed. For a **specified** $`b,d,\tau`$ as in (3), consider the event that the two ranks exist on this path, the transition is uncovered in one of the positive groups, and the restriction at $v$ is thin as defined in the [local proof](local.md#nearby-changes-restrict-a-prefix). Take the event to be empty for $`b\lt5d`$. We neither require a particular pivot nor require $`I\in G`$. Every newly dropped comparison for an index in $G$ implies this event at its own parameters.

Condition on any history to the earlier rank. If absent there is no event. Otherwise the history fixes $u$. For each positive group and each possible uncovered $v$, the conditional packing bound [(1)](local.md#a-conditional-packing-estimate) applies with $`f\ge 2^{31}m^4`$. Summing first over destinations, then groups, bounds the conditional probability by

```math
\sum_{j\ge1}m^3\frac{4096}{2^{31}m^4}
=2^{-19}\le 2^{-18},\qquad m=2^j .
\qquad (8)
```

For a fixed bin $b$, fix one offset from $1$ to $d$ at each scale to specify $`\tau=b+d+\text{offset}`$. In decreasing order of scale the tested intervals (5) are disjoint and chronological. The event at a scale is decided by the history through its later rank. All earlier events are therefore determined by any history to the next earlier endpoint in the sequence, even if ranks can be skipped. Missing that endpoint makes the new event impossible. Summing (8) over histories proves inductively that the probability of events at all of any $a$ specified scales is at most $`2^{-18a}`$.

There are at most $`2^k+1`$ bins, since $`p\lt h+2n`$ and $`2n\lt F`$. Union over bins and subsets of scales gives

```math
\Pr[\text{some bin has events at at least }k/4\text{ scales}]
\le (2^k+1)2^k\,2^{-18k/4}\le 1/32 .
\qquad (9)
```

Now average over uniform offsets independent of $I$, using the same offsets for all bins. The maximum count over bins has expectation at most $`k/4+k/32`$. For each good index the loss from uncovered transitions equals the expected number dropped at the sampled times in its actual bin, since each comparison there weighs $1/d$. This count is bounded by that maximum. Summing over indices, including the possibility of exceptional indices in (9), the new loss is at most $`9hk/32`$.

This is where rounding matters. A union over all individual pivot ranks could have cost a factor of order $h$. Also, applying (8) after revealing the pivot would condition on information from later in the path.

## Total charge

Let $W$ include both the direct charges and the retained comparisons. From the initial weight, the three losses for missing ranks, completed positions and ineligible delays, and (9), we get

```math
W\ge \frac{15}{16}hk-\frac{3}{64}hk-\frac{9}{32}hk
\ge \frac{hk}{2}.
\qquad (10)
```

Count available endpoints over times. For a fixed actual gate and group, (6) puts the dyadic scales in an interval with ratio at most $`7\cdot 2^{48+8j}`$. There are at most $52+8j$ choices. For each role in $X$ or $Y$, its rank and the scale specify the time uniquely. Thus summing (7), also an upper bound for group zero, costs at most

```math
3N\sum_{j\ge0}\frac{52+8j}{2^j}=360N.
```

The actual right gates cost at most $N$ since each has its own rank. Allow both root and auxiliary endpoint at every time through $`L+h\le4N`$. Total endpoint count summed over times is at most $369N$.

At fixed time each retained comparison distinguishes its own coordinate $i$ on a pair of available endpoints differing in at most $7d$ coordinates. Choose a heaviest comparison, erase every coordinate on which its endpoints differ, and identify those endpoints. The weight lost is at most seven because each coordinate occurs at most once as a comparison label and all remaining weights are at most $1/d$. Surviving comparisons still distinguish their coordinates, and the number of differences cannot increase. Induct on the endpoint count. Equivalently apply the [weighted contraction lemma](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Contract.lean) with all weights multiplied by $h$.

Adding back direct charges, $`W\le(7\cdot369+2)N=2585N`$. Since $`t\le3k`$, (10) yields $`ht\le15510N`$, sufficient for (2). The argument needed both address copies and the ability to vary the requested table cell on a fixed address pair. The coins were used only to obtain one seed together with a typical table. No single seed was assumed correct on all nearby pairs.
