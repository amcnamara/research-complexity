# The price of fixing a large exterior

**HOST · family · limit of the conditioning step.** Use [the planted winner law, parameters and promises](exterior.md#winner-and-reserve). Suppose an independent collection of regions occupies a set $U$ of at most $`m/64`$ positions. This permits a constant positive fraction. Fixing its complement $E$ turns every incident clause into a local condition. The remaining probability calculation cannot just replace that exterior by independent backgrounds at small likelihood cost.

This obstruction is on the **actual seed**. It holds for any fixed such $U$ regardless of the graph, even after restricting the winner law to an event of probability at least $`n^{-A}`$. In particular one can use acceptance by a dense term. The two results concern different ranges. The [small exterior proof](exterior.md#reweighting-a-visible-part-of-the-word) works with a sufficiently small fraction of the pivots on the exposed side. Here the exposed side occupies at least $`63m/64`$ positions.

## Event seen from the exterior alone

Write $`\pi`$ for the law after success and any indicated further conditioning. There is an event $D$ on the exterior with $`\pi(D)=1-o(1)`$, namely that **some** valid witness $W$ has

```math
 |W\cap E|\ge k/5,\qquad W\cap E\subseteq X\cap E .
 \qquad (1)
```

Indeed $`|S\cap U|\lt k/32`$ except with probability $`2^{-\Omega(c)}`$ before conditioning. Count $c$-sets by [interpolation](exterior.md#winner-and-reserve), using

```math
 \Pr[|S\cap U|\ge k/32]\le
 \binom{\lfloor m/64\rfloor}{c}(k/m)^c\big/\binom{\lceil k/32\rceil}{c}
 \le (2/3)^c
```

eventually since $`c=o(k)`$. If the selected witness $W$ of size $s$ had fewer than $`k/5`$ exterior points, more than $`s-(1/5+1/32)k`$ of its points would belong to the pool $P$, because its points outside $P$ belong to $S$.

The pool has size at most $`(1/16+o(1))m`$ except with probability $`\exp(-\Omega(m^{3/4}))`$ by binomial tails, using an allowance of a sufficiently large constant times $`m^{7/8}`$ above $`m/16`$. It is uniform given its size by the draw. For each **fixed** witness, a union bound over subsets gives at most $`2^s(1/16+o(1))^{s-(1/5+1/32)k}`$. Even counting $`2^{k/2}`$ witnesses the log probability is at most

```math
 k/2-3s+4(1/5+1/32)k+o(k)\le -3k/40+o(k).
```

Use the maximum over $`s\ge k/2`$ in this calculation. Both errors remain vanishing after conditioning at cost $`2^{O(L)}`$ since $`L=o(c)`$. The selected witness is in $X$ on success, proving (1).

Now take the exterior of an independent uniform weight $p$ word, or of independent bits of bias at most $`1/16+o(1)`$. The probability of (1) is at most

```math
 2^{k/2}(1/16+o(1))^{k/5}=2^{-(3/10-o(1))k}.
 \qquad (2)
```

For the slice use sampling without replacement. The same estimate holds with the random ordered padding $C$ and background $B$ of the draw, using any subset of $C$ as padding and no plant. Indeed for $j$ specified ones, sum over which are in $C$, bounding inclusion there by $`(k/m)`$ per position and using independent background for the rest, for a total at most $`(\beta+k/m)^j`$.

## Even replacing the exterior by a mixture of arbitrary products

Let $Q$ be any mixture of $`N=2^{o(c)}`$ product laws on $E$. Each component can choose a different partition of $E$ and arbitrary distributions within the parts. Each part may have up to $`\lfloor mc/(4096k)\rfloor`$ positions. Thus independence across the term's individual regions suffices. **There exists an exterior event** $`D_Q\subseteq D`$ **with**

```math
 \pi(D_Q)=1-o(1),\qquad Q(D_Q)\le 2^{-(3/10-o(1))k}.
 \qquad (3)
```

In each component merge parts greedily to total size at least half the cap, starting a new block each time. This gives $`O(k/c)=O(\lambda)`$ blocks per component, each of size at most $`2mc/(4096k)`$. Require fewer than $c$ points of $S$ in each block in the entire collection. For one block (1) of [the exterior proof](exterior.md#winner-and-reserve) gives error at most $`(2\mathrm e/4096)^c`$ by the binomial estimate. The union and the conditioning still leave vanishing error. Write $`\pi'`$ for $`\pi`$ with this event imposed. Returning to $`\pi`$ at the end costs only $`o(1)`$ in its own probability.

Let $J$ be a block, $`T\subseteq J`$ any fixed set, and $`P_J`$ the marginal of $`\pi'`$ there. Then

```math
 P_J[T\subseteq X]\le 2^{O(L)}(\beta+2k/m)^{|T|}.
 \qquad (4)
```

Before conditioning assign each position of $T$ to $`S,C`$ or $B$ to witness membership. At most $c$ need be assigned to $S$, so interpolation applies. Independence of $C$ from $S$, and conditional independence of the bits of $B$ off $C$, bound the other factors by $`k/m`$ and $`\beta`$ per point. Sum the bounds and pay once for conditioning. There is no assertion of independence in $`\pi'`$.

For each component, take the product of these $`P_J`$. For a witness in (1), (4) across the blocks now costs $`2^{O(\lambda L)}=2^{o(k)}`$ in addition to the bias bound. Thus (2) still holds under each of these products of marginals, at the given leading order.

For a component's actual law $`Q_J`$ on a block, require

```math
 Q_J(x_J)\le 2^{h} P_J(x_J),\qquad
 h=\lceil\log_2 N+3\lambda\rceil .
```

The mass of exceptions under $`\pi'`$ is at most $`2^{-h}`$ per comparison by summing the point probabilities. Impose this for every block of every component, losing $`o(1)`$ by a union bound. Intersect with $D$ to get $`D_Q`$. On this event each component costs at most $`2^{O(\lambda h)}=2^{o(k)}`$ times the corresponding product of marginals. Average using the mixture weights. This proves (3), including when the components give zero probability to some words.

## What fails and what remains possible

The relative entropy in bits of the exterior marginal of $`\pi`$ from any such $Q$ is at least $`(3/10-o(1))k`$, by grouping outcomes inside and outside $`D_Q`$ and using binary entropy at most one. In particular this lower bounds the total correlation for the original region partition of $E$. More directly, no pointwise comparison on a set of $`\pi`$-probability bounded below by a positive constant can use a smaller exponential rate. Intersect that set with $`D_Q`$.

Even without paying for the reserve, (1) of [the exterior proof](exterior.md#winner-and-reserve) for $c$ hidden points saves only

```math
 c\log_2(m/k)=(1/2+o(1))c\lambda\le(1/4+o(1))k
```

bits in that calculation. Hence the blanket exterior likelihood comparison would spend more than that entire saving. This does **not** show that the exterior reveals the hidden column. A comparison conditioned specifically on the column, cancellations in a signed estimate, or joint use of the incident pairs might behave differently. Nor does (3) give a lower bound against arbitrary pair constraints, which can produce distributions with large total correlation.

[The finite check](conditioning.py) tests the block comparison with zeros in the marginals and overlapping partitions, and the two numerical margins in rational arithmetic. The estimates on the seed are hand arguments. No independent review or priority claim.
