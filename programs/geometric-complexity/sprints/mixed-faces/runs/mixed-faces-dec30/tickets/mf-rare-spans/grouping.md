# A signed grouping for overlapping spans

**Author result for [faces](../../../../../../OBLIGATIONS.md).** We construct the signed combinations requested in [the grouping test (24)](../mf-one-product/groups.md) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0`. This is an upper bound for grouping cost under a condition on linear relations, even if the groups have unrelated sizes and overlap everywhere. It does not assume a decoder. Applied to the [local identity (1)](projection.md) at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c` it excludes additional cases at the sampled order.

## 1. The condition

Write each left factor as a sum of functions from a finite collection of spaces $`E_g`$ on the left cube, with one chosen summand from each participating space. Let $`I_g`$ be the nonempty set of slots using group $g$, $`n_g=|I_g|`$, $`\sigma_g=\sum_{i\in I_g}\beta_i`$. Write $`\rho_g`$ for the density of words where evaluation on $`E_g`$ is nonzero. Set

```math
 E=\bigoplus_g E_g,\qquad
 R=\ker\!\left(E\xrightarrow{\ {\rm sum}\ }\mathbb R^{\{0,1\}^m}\right),
 \qquad k=\dim R,\qquad C=\sum_g(\rho_g n_g+\sigma_g).                 \qquad (17)
```

Here $E$ is the **external** direct sum. We impose no direct sum condition on the actual functions. For a partition of the factors take the span of the members of each part. The parameter $k$ measures the collective relations between the spaces. It omits internal relations. Pairwise intersection dimensions alone do not determine it.

We construct groups of signed word functionals of cost at most

```math
                  (1+14k)\sum_g\rho_g n_g+(3+2k)\sum_g\sigma_g.         \qquad (18)
```

Recall that a group of functionals activated with probability $p$ and touching a set $J$ of slots costs $`p|J|+\sum_{i\in J}\beta_i`$. Touching means that some functional in the group is nonzero on that factor. Our active combinations sum exactly to point evaluation on every left function, so the covering requirement holds for the genuine translated word map, even before taking a quotient. The construction applies separately with left and right exchanged.

In particular if each factor participates in at most $L$ groups with $`\rho_g\le K\alpha_i`$ on every incidence, where $`K\ge1`$, then $`C\le KLs`$. At $`s=O(m^{3/2})`$, the condition $`(k+1)KL=o(\sqrt m)`$ gives grouping cost $`o(m^2)`$. This contradicts the [necessary lower bound (22)](../mf-one-product/groups.md) for (1) with its single allowed loss $`\dim H\le d/8`$. One can also apply the construction separately in components whenever $R$ is the direct sum of relation spaces on disjoint sets of groups. Then the largest component dimension suffices in (18), even for arbitrarily many components. To see this, perform all cancellations within each component before extending to word functionals.

## 2. Descending to genuine functionals

Identify $`E^*`$ with the external sum of the duals. Let $`D:E^*\to R^*`$ restrict to $R$. A vector in $`\ker D`$ induces a functional on the space of sums, which extends linearly to all functions on the cube. Use a fixed linear extension map for all such vectors. A vector supported on a set of groups can touch only the union of their $`I_g`$. Let $`v_g(x)`$ be point evaluation on $`E_g`$, embedded in $`E^*`$. Then

```math
                          \sum_g D v_g(x)=0 .                          \qquad (19)
```

We decompose $`\sum_g v_g(x)`$ into vectors in $`\ker D`$. For each type of vector below use the finite group of all its values as $x$ varies, extended as above. Activate this group whenever the corresponding vector is needed. After extension, the difference between actual point evaluation and the sum annihilates every slot. Include all such differences as one always active group of cost zero.

For each $g$ fix candidate vectors in $`E_g^*`$ whose restrictions give a basis for $`D(E_g^*)`$. A list of selected candidates with independent restrictions defines a lifting map on their span in $`R^*`$ by taking the corresponding linear combination of candidates.

## 3. Corrections within a size range

Put in level $l$ all groups with $`2^l\le n_g\lt2^{l+1}`$, for $`0\le l\le b`$ with $b$ the last level. Process that level's candidates in order of increasing $`\sigma_g`$, retaining independent restrictions greedily. Denote the lift by $`C_l`$. For $g$ at level $l$ use the vector

```math
                         v_g(x)-C_l Dv_g(x).
```

It annihilates $R$ and is needed only where $g$ is active. The restriction space of $g$ is spanned by selected restrictions up through its own turn. Thus all possible coordinates of its correction come from at most $k$ groups of price at most $`\sigma_g`$ and size at most $`2n_g`$. This step costs at most

```math
                   (1+2k)\sum_g\rho_g n_g+(1+k)\sum_g\sigma_g.          \qquad (20)
```

## 4. Corrections across size ranges

Let $`d_l(x)`$ be the sum of $`D v_g(x)`$ at level $l$ and $`s_l(x)=\sum_{j\le l}d_j(x)`$. In this section $`s_l`$ denotes a functional, distinct from the support sum $s$. Set $`s_{-1}=0`$. For each $l$, choose a lifting map $`B_l`$ from all levels at most $l$ by processing the candidates in **decreasing** level order, keeping independent restrictions. Use one fixed order within each level at every step. Set $`B_{-1}=0`$.

At level $l$ add one more group, formed by the vectors

```math
                  C_l d_l(x)+B_{l-1}s_{l-1}(x)-B_l s_l(x).             \qquad (21)
```

Each annihilates $R$. These vectors supply precisely the missing corrections on summing over $l$, because $`s_b=0`$ by (19). Only levels with some active original group at level $l$ or above can require (21), again by (19). Each (21) touches at most $`6k\,2^l`$ slots, since each map uses at most $k$ candidates, all from levels at most $l$. The activation part of the cost is therefore at most

```math
        \sum_l 6k\,2^l\sum_{g:\ {\rm level}(g)\ge l}\rho_g
                     \le12k\sum_g n_g\rho_g.                            \qquad (22)
```

For the partner cost, each $g$ can occur through the term with $`C_l`$ at most once. We show that each $g$ occurs through the **difference** of the two other terms at most $k+1$ times. Fix the level $j$ of $g$. It cannot occur before $j$. Allow a charge at $j$ itself. For $`l\gt j`$ put

```math
                   T_l=\sum_{h:\ j\lt{\rm level}(h)\le l}D(E_h^*).
```

If $`T_l=T_{l-1}`$, the selections at levels at most $j$ for $`B_l`$ and $`B_{l-1}`$ coincide. Indeed the prior span when their common ordered scan begins is identical. Moreover the coefficients at those levels depend only on the argument modulo that prior span, by uniqueness of coordinates in the quotient. Since $`s_l-s_{l-1}=d_l\in T_l`$, these coefficients are identical. They cancel in (21) for **every** word. Thus a further charge requires a strict increase of $`T_l`$, which happens at most $k$ times. This proves a partner cost of at most $`(k+2)\sum_g\sigma_g`$ for this step. Adding (20) and (22) proves (18).

An unchanged pivot could have been counted at every level if the two terms were activated separately. Cancellation inside the signed group avoids any factor depending on the number of levels, which need not be small compared to $m$.
