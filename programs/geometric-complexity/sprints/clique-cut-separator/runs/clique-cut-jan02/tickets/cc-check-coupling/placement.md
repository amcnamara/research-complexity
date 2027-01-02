# A simultaneous placement using all pairs of copies

This is a separate improvement to [the pinned placement](../cc-marginal-coupling/coupling.md#placing-the-trades). It also tests dense bipartite omissions, where one cannot insist on a triangle. Keep the same assumptions on the shared vector, private blocks and direct rows. For fixed $`0\lt\epsilon\le1`$ the following argument gives the stronger candidate bound

```math
              s\ge \exp\!\left(\Omega_\epsilon
                   \left(\frac r{\sqrt{\log r}}\right)\right).
```

The change is to allow **every** pair of copy indices between two variables. Each block can choose different copies for every product, after seeing the common placement. I give a limit of this method at the end. Neither the strengthening nor the limit is part of the independent verdict on the pinned claims.

## A graph of ordered pairs

For each block let $G$ be the graph on $`k=3r`$ labels whose edges are the omitted raw fields. Thus $`|E(G)|\ge\epsilon\binom k2`$. Write $U$ for all $`k(k-1)`$ ordered pairs of distinct labels. Declare $`(u,f)`$ and $`(v,t)`$ adjacent when the four labels are distinct and **all four** cross edges are in $G$. This is the exact condition for the trade

```math
              e_{uv}+e_{ft}-e_{ut}-e_{vf}
```

to be hidden. Its row sums vanish. Its loss on a cut with indicators $b$ equals $`(b_u-b_f)(b_v-b_t)`$. The second label in each ordered pair will be a filler.

Take $`p=\epsilon^4/8`$. For sufficiently large $k$ the number of ordered adjacencies is at least $`p|U|^2`$. Indeed if $`c_{uf}`$ counts common neighbors, then

```math
 \sum_{u,f} c_{uf}^2
 \ge k^{-2}\left(\sum_v\deg_G(v)^2\right)^2
 \ge \epsilon^4(k-1)^4.
```

At most $`6k^3`$ choices repeat labels. This proves the estimate. For a complete bipartite graph with parts of sizes $a,b$, one gets exactly $`2a(a-1)b(b-1)`$ ordered adjacencies, using both orientations of the parts.

Let $W$ consist of those members of $U$ with at least $`p|U|/2`$ neighbors. Summing degrees gives $`|W|\ge p|U|/2`$. Put $`\delta=p/32`$, $`\alpha=p/4`$. Even after exposing any $`\delta k`$ individual labels, at most $`3\delta|U|`$ ordered pairs meet an exposed label. A fresh uniform ordered pair from the remaining labels therefore

* belongs to $W$ with conditional probability at least $`\alpha`$,
* lies in the neighborhood of any fixed member of $W$ with conditional probability at least $`\alpha`$, and
* belongs to any specified subset $A$ of $U$ with conditional probability at most $`2|A|/|U|`$.

The neighborhood guarantee concerns the original graph on $U$, even for a member of $W$ whose labels have already been used. A fresh quadruple supports its prescribed trade with conditional probability at least $`\alpha^2`$, by first exposing one pair in $W$ and then a neighbor. No independence across these choices is assumed.

## One placement for all blocks

Use natural logarithms and put

```math
 L=\lceil(6/\alpha)\sqrt{\log k}\rceil,\qquad
 m=\left\lfloor\frac{\delta k}{2L+12}\right\rfloor .
```

Assign the following roles for each variable, all distinct, by one uniform sample **without replacement** over the $k$ labels.

* For each polarity use a literal of that sign, a marker and two fillers for the prescribed orientation trade. Designate the first positive literal as the data label.
* Use two more markers and two fillers for a constant trade. Put these two fillers per variable into the common pool of $`r-m`$ fillers for the column masks.
* Use $L$ ordered pairs, each consisting of another positive copy and a filler.

This uses at most $`\delta k`$ labels. The remaining labels are fillers. There are at least $`r+2`$ fillers and the pool fits because $`2m\le r-m`$. All later choices leave these roles unchanged.

Fix just one block. Process the variables in order. Accept a variable for this block if its two orientation trades and constant trade are hidden and its list $A$ of $L$ pairs meets three conditions.

1. At least $`\alpha L/2`$ of the pairs belong to $W$.
2. At most $`e^{-\alpha L/2}|U|`$ members of $W$ have no neighbor in $A$.
3. The list has an adjacency to every previously accepted list, possibly using a different pair of indices for each.

These choices are made separately for each block using that block's graph. I claim acceptance probability at least $`q=\alpha^6/2`$ conditional on **every** history.

First expose the three trades, which succeed together with probability at least $`\alpha^6`$. Conditional on that exposure, let $Z$ count hits in $W$ from the list. The conditional bounds above give $`\mathbb E 2^{-Z}\le(1-\alpha/2)^L`$ by successive conditioning. Thus condition 1 fails with probability at most $`\exp(-(1-\ln 2)\alpha L/2)`$. Each fixed member of $W$ misses the entire list with probability at most $`(1-\alpha)^L`$. By linearity and Markov's inequality, condition 2 fails with probability at most $`e^{-\alpha L/2}`$.

For a previously accepted list, the set of missed members of $W$ has size at most $`e^{-\alpha L/2}|U|`$. If condition 1 holds but this earlier list conflicts with the current one, at least $`\lceil\alpha L/2\rceil`$ positions lie in that missed set. For any specified positions the conditional probabilities multiply as upper bounds, since the estimate holds for every intervening history. The probability of this joint event is at most

```math
 2^L\left(2e^{-\alpha L/2}\right)^{\lceil\alpha L/2\rceil}
       \le e^{-\alpha^2 L^2/8}
```

for sufficiently large $k$. Here the factor $`2^L`$ pays for selecting the positions. Sum over at most $m$ earlier lists. Since $`m\le k`$ and $`\alpha^2 L^2/8\ge(9/2)\ln k`$, this and both previous error terms sum to less than one half. This proves the conditional acceptance claim.

If $Z'$ counts accepted variables then $`\mathbb E 2^{-Z'}\le(1-q/2)^m`$, again by conditioning. Put $`h=\lfloor qm/2\rfloor`$. The probability this block gets fewer than $h$ variables is at most $`e^{-(1-\ln2)qm/2}`$. Either there are at least $`e^{(1-\ln2)qm/4}`$ blocks, already sufficient by the price per block, or a union bound gives one placement satisfying all blocks.

For the set $J$ of variables accepted by a block, the two hidden changes reading the two polarities are available for every variable. Any accepted constant trade supplies a hidden value one. Each pair has a hidden trade reading $`x_i x_j`$, by condition 3. The same label can participate in different changes because the proof adds edge vectors. The four labels of each individual change are distinct. These are exactly the hypotheses of [the column construction](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift).

Now use the [one-repair implication](private.md) or the pinned two-repair argument and the [order count](../cc-marginal-coupling/order.md#an-order-count). Either some cost exceeds the preliminary limits $`s_0\lt 2^r`$, $`s_j+1\le B^3`$ of the pinned argument, or $`3s\ge(3/2^{3/2})^h`$. Since $`h=\Omega_\epsilon(k/\sqrt{\log k})`$, this proves the stated candidate estimate. Sampling is only an existence argument against a fixed system.

The small missed set and subsequent avoidance are related to [Alon, Krivelevich and Sudakov, v2, 28 November 2022, Lemma 2, pp. 1–2](https://arxiv.org/pdf/2202.08530v2#page=2), [published in 2023](https://doi.org/10.1002/jgt.22937). Their lemma samples vertices in a graph of high minimum degree to construct a minor. Here vertices encode ordered pairs with no label reuse, and a single placement has to work simultaneously for many different graphs. The conditional estimates establish those properties directly.

## Finite controls

Run `python3 -B placement.py` in this ticket directory. [The script](placement.py) counts oriented trades and repeated-label walks in all 32,768 graphs on six labels. It checks 25 complete bipartite graphs with two copy lists whose matching indices all fail and whose crossed indices work. It tests 4,706 observing sets at $r=16,32$ whose union includes every label, checking the disjoint five-label construction of [the anchor proof](../cc-marginal-coupling/coupling.md#placing-the-trades). A separate recurrence over column prefixes checks all strict score orders through four variables. These checks do not verify the large-size probability estimates, which are hand proofs.

## Why single-literal labels can lose a square root of a logarithm

For every fixed $`0\lt\epsilon\lt1`$, there exist omitted graphs of density at least $`\epsilon`$ in which the following scheme has at most $`O_\epsilon(k/\sqrt{\log k})`$ free variables. Each cut indicator is constant or a literal of one free variable. Every product $`x_i x_j`$ must be representable by a signed edge vector supported on omitted edges, through its loss on **all** assignments, even modulo affine terms in $x$.

Indeed the mixed coefficient requires an omitted edge between the two corresponding groups of variable labels. The mass and singleton terms are affine in $x$ and each internal-edge term uses only its endpoint variables. Thus we need disjoint groups with an edge between every pair.

Here is the direct first moment argument, related to [Fountoulakis, Kühn and Osthus, v1, 2 May 2007, section 2, p. 4](https://arxiv.org/pdf/0705.0325v1#page=4). We allow disconnected groups. Choose each edge independently with probability $`\theta=(1+\epsilon)/2`$. With probability tending to one the density exceeds $`\epsilon`$, by the variance bound for a binomial count. Put $`a=\lceil Ck/\sqrt{\ln k}\rceil`$. For fixed disjoint groups of this number, at least half have size at most $`2k/a`$. Each pair of these small groups independently lacks an edge with probability at least

```math
        (1-\theta)^{4k^2/a^2}\ge k^{-1/2}
```

if $`C^2\ge8\ln(1/(1-\theta))`$. Thus the probability of all required adjacencies is at most $`\exp(-\Omega(a^2/\sqrt k))`$. Summing over at most $`(a+1)^k`$ groupings, including unused labels, gives a probability tending to zero. More groups would give $a$ groups by discarding some. This proves the limitation. It concerns this placement requirement alone, leaving open a stronger lower bound on the actual separator cost.
