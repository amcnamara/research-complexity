# A third balanced partition can prevent short count-preserving exchanges

**Supervisor · [family](../../../../../OBLIGATIONS.md) · stress test of the [two-partition bound](https://github.com/amcnamara/research-complexity/blob/4c387922c71c32aadc152b50f486f8a0cf891f08/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/cross-counts.md).** The construction there fixes the live sets before seeing which system certifies the current score. It supplies many short moves for *every* listed system on those sets. With three partitions a polynomial list can prevent such a supply on **every** possible choice of live sets. This limits that proof strategy. The linear-span question for three partitions remains open.

## A finite obstruction

Take $m$ positions and integers $`1\le b,q\le m`$, $`J\ge1`$. A system comprises three partitions into $b$ cells each, with all cell sizes differing by at most one. On a set $W$ of at most $q$ positions a change deletes a nonempty set $A$ of current ones and adds a disjoint set $B$ of zeros, with $`A,B\subseteq W`$. If it preserves every cell count then $`|A|=|B|=t`$. Count the ordered supports $`(A,B)`$ once regardless of the other bits. Put

```math
a=8q^2/b^3,\qquad T=\lfloor 1/(4a)\rfloor.
```

Suppose $`a\le 1/4`$ and $`4T+b\le m`$. There is a list of at most $`mJ+1`$ systems such that for **any** sequence $`W_1,\ldots,W_J`$ with $`|W_i|\le q`$, some **one** system on the list has fewer than $J$ count-preserving changes with $`t\le T`$ in total, summed over these sets. Count separately in each block. Repeating the same $W$ in all blocks shows that on every single live set of the prescribed size some listed system permits no such change at all.

Draw one partition by a uniform permutation with fixed balanced cell sizes. For fixed supports, expose the labels on $A$ and then on $B$. Equality of the count vectors requires a bijection matching the labels. For a given bijection, each successive required label has conditional probability at most

```math
\frac{\lceil m/b\rceil}{m-2t+1}\le\frac{2}{b}.
```

The inequality follows from $`4T+b\le m`$. Thus the probability of matching in three independent partitions is at most $`(t!)^3(2/b)^{3t}`$. There are at most $`q^{2t}/(t!)^2`$ ordered support pairs in a block. The expected number of short changes there is at most

```math
\sum_{t=1}^{T} t!\,a^t \le \frac{4a}{3}.
```

The first term is $a$ and the ratio up to the last term is at most $`Ta\le1/4`$. For a fixed sequence the expected sum is at most $`4aJ/3`$. The probability of a sum at least $J$ is therefore at most $`1/3`$. Draw $`mJ+1`$ independent systems. The probability that any of the at most $`2^{mJ}`$ sequences defeats the entire list is at most $`2^{mJ}3^{-(mJ+1)}\lt1`$. This proves the assertion without relying on a typical sequence of live sets.

## Consequence for the ordered reserves

Use the [same polynomial-image seed and blocks](https://github.com/amcnamara/research-complexity/blob/4c387922c71c32aadc152b50f486f8a0cf891f08/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/cross-counts.md#from-slots-to-actual-bits-uniformly-over-the-lists). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$, $`r=\lfloor\epsilon m/L\rfloor`$ for fixed small $`\epsilon\gt0`$, $`J=\Theta(m/r)`$. Leave the planted image $S$ and one reserve $`R_i`$ live in each block. Fix $`0\lt\eta\lt1/3`$. With

```math
b=\lfloor k^{1-\eta}\rfloor,\quad q=k+r=k^{1+o(1)},\qquad
T=\left\lfloor\frac{b^3}{32q^2}\right\rfloor
=k^{1-3\eta+o(1)},
```

the finite hypotheses hold eventually, $`T\to\infty`$ and $`T=o(r)`$. Even writing all the labels of every listed system costs only a polynomial in $m$, hence $`n^{o(1)}`$. This example uses no exceptional bits or signed queries.

Consider any fixed sequence of blocks. In the exchange proof, before the repair, a move removes exactly one point of $S$ and changes fresh positions of $`R_i`$. No position used from this reserve is used again in that block. If the proof must handle the adverse common system above, fewer than $J$ moves can have $`t\le T`$ because an ordered pair of supports cannot recur within the block. Every other move uses $`2t-1\ge2T+1`$ fresh reserve positions. Thus the number of moves is at most

```math
J+\left\lfloor\frac{Jr}{2T+1}\right\rfloor
=O(m/T)=o(m).
```

This rules out the guarantee of linearly many fresh exchanges for every supplied system, even if the blocks may be selected after seeing the entire list. Two partitions in the very same cell range allow linearly many by the alternating-cycle argument. The obstruction holds even on the easy score $`s(X)=|X|`$, whose top cut every system certifies at every input. That score has linear span. A proof might select a favorable certificate, reuse reserve positions, obtain a greater rise per move, or work on larger live sets. The estimate gives no upper bound on score span and no change to the unrestricted negation budget.

## Checks

[Lean with Std](ThirdPartition.lean) proves the per-move reserve cost and the total bound from the short count and freshness hypotheses. It passed at trust zero with warnings fatal, using `propext` and `Quot.sound`. The probabilistic existence argument remains a hand proof. Run `python3 -B third_partition.py` here. [Finite controls](third_partition.py) compare 78 balanced sampling laws to exact multiplicity counts. On six positions with cells of size two, all 225 ordered pairs of partitions admit some nonempty exchange. Of the 3,375 ordered triples, 1,440 admit none even on the full six positions. These small cases test the distinction directly, outside the asymptotic parameter argument. No independent review or priority claim.
