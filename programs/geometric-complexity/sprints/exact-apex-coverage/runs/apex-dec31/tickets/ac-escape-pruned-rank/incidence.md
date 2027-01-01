# Sparse groups and exceptional alignments

The choice below is made once at each sufficiently large size. It does two jobs in the [exact apex model](../../../../SPRINT.md). A large family of representatives must meet both sides of nearly every group. Yet within a group we can separate the projected directions of the representatives. We also control unintended contacts of other signed rows, **even on leaves slack at the center**.

Write $`N=2^k`$, $`d_l=1+l(l+1)/2`$ and $`H_z=(1,-p(z))`$ in the dimension of the word $z$. Use all sizes $`k-\lceil\sqrt{k}\rceil\le n\le k`$ at once. Let $A$ be any real linear map from $`\mathbb R^{d_k}`$ to $`\mathbb R^{d_n}`$ and set $`v_z=A H_z`$. In the application $`A=T^\top`$. In particular the bounds also hold for rational pullbacks. No precision restriction is imposed on $A$.

## Small supports

Any at most seven distinct normals of a given size are independent. In a dependence with all coefficients nonzero, split at a bit taking both values. On the side with bit one, the coefficient sum and every singleton moment vanish by the singleton and pair rows. The same holds on the other side by subtraction. A nontrivial affine dependence on either side needs at least four points since three distinct cube points cannot be collinear. A single term cannot be a dependence.

When $`v_z\ne0`$ lies in the span of at most three smaller normals, let $`I_z`$ consist of the labels with nonzero coefficients in such an expression. This is unique by independence on a union of at most six labels. In all other cases put $`I_z=\varnothing`$. In particular we treat zero images separately. Call a smaller label $x$ **light** when

```math
             |\{z:x\in I_z\}|\le N^{1/20}.
```

At most $`3N^{19/20}`$ labels are not light. Signs are immaterial to this count.

For each $n$ there are at most $`2^{O(k^5)}`$ patterns of the supports and zero images. Check membership in each span of at most three smaller normals and the zero space by linear equations on the $`d_nd_k=O(k^4)`$ parameters of $A$. There are $`2^{O(k)}`$ equations in the list. The vanishing equations are determined by any basis drawn from them, since every equation in their span vanishes. This bounds the number of possible patterns.

When $A$ is onto, at most $`2^{o(k)}`$ full labels have zero image, uniformly. The normals of those labels lie in a space of dimension $`d_k-d_n=O(k^{3/2})`$. If the labels realize all words on $t$ positions, restriction to those positions gives a span of dimension $`d_t`$. Indeed the empty word, singletons and pairs give a basis by differences. Thus $`t=O(k^{3/4})`$. By [Sauer, 1972, Theorem 1](https://www.sciencedirect.com/science/article/pii/0097316572900192) the number of labels is at most $`\sum_{j\le O(k^{3/4})}\binom{k}{j}=2^{o(k)}`$. To see the bound directly, split a family at the last bit. On the other bits the union of its slices has shattering dimension at most that of the family, and the intersection at most one less since it permits both last bits. Their sizes sum to the original size. Induct with Pascal's identity, starting with the empty family and the zero-bit cube.

## Simultaneous incidence bounds

Use the following parameters, with ceilings on the two upper bounds $b$ and $`\Delta`$ understood.

```math
 \begin{aligned}
 m&=\lceil N^{4/5}\rceil, & \pi&=N^{-3/4},&
 h&=\lceil mN^{-1/100}\rceil,\\[0pt]
 b&=4N\pi, & \Delta&=4m\pi,&
 J&=2^{k-\lceil\sqrt k\rceil-1}.
 \end{aligned}
```

There exist $m$ groups $`G_i=A_i\sqcup B_i`$ of full labels, with overlaps permitted **between** groups, satisfying the following properties.

1. Both sides are nonempty. Each group has size at most $b$ and each label belongs to at most $`\Delta`$ groups.
2. For **every** set of at least $J$ full labels, fewer than $h$ groups miss it on the first side, and fewer than $h$ miss it on the second.
3. For every map and size above, fewer than $h$ groups have two distinct members whose supports share a light label.
4. For every such map and size, at most $`2\lceil\log_2 m\rceil h`$ groups contain a repeated pair in the following sense. There are distinct light labels $u,v$ such that the group has members with supports $`\{u\}`$ and $`\{v\}`$, and another group has both these singleton supports too. The full labels at the two groups need not be the same.

**Proof.** Independently for each group and full label give it first side, second side or neither with probabilities $`\pi,\pi,1-2\pi`$. The size and incidence limits are twice the respective means. Their joint failure probability tends to zero by exponential tails and a union bound. For a Bernoulli sum $X$ of mean $`\mu`$, use $`\mathbb E[2^X]\le\exp(\mu)`$ for the upper tail at $`2\mu`$. Empty sides have total probability at most $`2m\exp(-N\pi)`$.

For (2) the probability of any violation is at most

```math
                   2\cdot2^N 2^m \exp(-\pi J h)=o(1)
```

by choosing the set, side and $h$ groups. Here $`\pi Jh\ge N^{26/25-o(1)}`$. In particular the set may be chosen after all group memberships are known.

For (3) fix a support pattern. There are at most $`3N\cdot N^{1/20}`$ relevant ordered pairs by first picking a label, then one of its support entries, then a second label sharing that light entry. The probability for one group is at most $`12N^{1+1/20}\pi^2=12N^{-9/20}`$. Groups are independent, so the probability of $h$ or more failures is at most

```math
                 \binom mh(12N^{-9/20})^h
                     \le (12\exp(1)mN^{-9/20}/h)^h .
```

This beats the union over all sizes and patterns.

For (4) partition the group indices by one bit of their distinct binary names. Designate one side of the partition as the reference side and reveal its groups. If their sizes are at most $b$, they exhibit at most $`mb^2`$ ordered pairs of distinct light singleton supports. A group on the unrevealed side contains any of those pairs with probability at most

```math
                  mb^2 N^{2/20}(2\pi)^2=O(N^{-1/10}),
```

since each singleton support has at most $`N^{1/20}`$ possible members. Conditional on the reveal these events are independent on the unrevealed side. The probability of at least $h$ hits and bounded reference sizes is at most $`\binom mh O(N^{-1/10})^h`$. Union over all patterns, sizes, bit positions and the two orientations. This is still negligible. The size failure has already been counted in (1). Every pair of different groups is separated by some bit, proving (4).

Fix a successful choice. In particular $`b=O(N^{1/4})`$ and $`\Delta=O(N^{1/20})`$. The use of many overlapping groups in (2) is compatible with the scarcity of **shared pairs** in (4).

## Independent weights against adversarial maps

For each occurrence $`z\in G_i`$ we will choose a positive integer $`w_{iz}\le 2^{k^6}`$. Before choosing the weights, prescribe in each group a list of at most $`N^{O(1)}`$ rows

```math
                     \sum_{z\in G_i} a_z w_{iz} H_z ,
```

with fixed coefficients $`a_z`$, each row supported on two to four distinct members. The lists may include all formal branches under arbitrary pruning. There is a choice of the weights with the following guarantee for every $A,n$.

In at most $`d_kd_n`$ groups can even one listed row have image in the line of a smaller $`H_x`$ with some participating $`v_z`$ **outside** that line. This bound includes zero row images. It does not bound the number of rows in an exceptional group.

**Proof.** Choose all weights independently and uniformly in the stated range. For a violation in $`d_kd_n+1`$ distinct groups, specify a row, label $x$ and participating $z$ outside the line in each. Since the first coordinate of $`H_x`$ is one, some form $`\ell(v)=v_j-(H_x)_j v_0`$ vanishes on the line but not on $`v_z`$. Specify such a coordinate in each group. For each specified group the functional on the space of maps

```math
              F_i(A)=\sum_{y\in G_i} a_y w_{iy}\ell_i(AH_y)
```

vanishes at the common map. The particular functional $`L_i(A)=a_z\ell_i(AH_z)`$ does not vanish there.

The $`F_i`$ are dependent by dimension. For some $i$, the vector $`F_i`$ is in the span $U$ of the others. At the same time $`L_i\notin U`$, by evaluation at the map. Fix this index and condition on every weight except $`w_{iz}`$. Then $U$ is fixed since weights are indexed by **occurrence**. At most one value of the remaining weight can place $`F_i`$ in $U$ while $`L_i\notin U`$. Subtracting two such memberships would put a nonzero multiple of $`L_i`$ in $U$. This argument allows a different map for every outcome of the weights.

Including the dependent index, the number of specifications is $`2^{O(k^5)}`$, while each event has probability at most $`2^{-k^6}`$. This proves the guarantee with probability tending to one.

We may simultaneously require that two rows of support exactly the same pair in **different** groups are never proportional before projection. The two full normals are independent. Proportionality fixes at most one value of a single occurrence weight after fixing the others, since every participating coefficient and weight is nonzero. There are only $`N^{O(1)}`$ pairs of rows. This proves simultaneous existence.

The weight argument concerns off-line summands. If every participating image is on the line, including possible zeros, a separate incidence argument is needed. Also a single exceptional group could have many contacts. In the application a bounded list of **two-dimensional spans**, independent of the number of ratios per group, controls that case.

## Sources and scope

Compare the [sparse disjoint sets](../ac-charge-rank/survival.md#a-fixed-assignment-of-sparse-sets) at `c884a727c16f60abc1847e5d6f18caa3695ab425`. That argument counts zero images by shattering and maps by linear vanishing patterns. Its disjoint colors leave an uncolored option in each ordinary fiber. Here we require simultaneous hits against every large subset and control shared pairs, also when members map to non-extreme directions. The weight test handles an arbitrary common map chosen after the graph. These are existence proofs about a fixed presentation. There is no randomness at a price and no claim about the cost of a minimum.
