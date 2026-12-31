# Arbitrary higher-order interference in one exact scalar

**RESTRICT · author control for the [combination rule](merge.md)**

Fix any nonempty hypergraph on $n$ labels with edges $E$ of cardinality at least two. Use sufficiently many retained labels that $`n\le(m+1)^p`$ with $`p=\lfloor(m-k)/2\rfloor`$ and $`k=\lceil2\log_2(m+1)\rceil`$. Given **any** exact graph of cost $M$ there is an all-price exact graph of cost $`M+O(m^2+n+|\mathcal E|)`$ with the following behavior. On the same child, each of $n$ separate strict choices can be adopted correctly. A specified simultaneous fixing of those slots gives the correct scalar for every child price **if and only if** the selected set contains no edge. Every edge receiver switches on genuine inputs and changing it alone to a slot globally breaks the parent. One shared comparison nevertheless repairs all the child failures.

This tests the rule that combines the individual substitutions without repairing nonlinear interactions. It gives no lower bound on redesign. In particular the whole construction can be removed from the parent.

## 1. An exact parent

Choose two retained singles $`L=w_{y_1}, s=w_{y_2}`$ and the lowest register bit $`z_0`$. Use the nonmixed readings

```math
 \beta=-w_{z_0},\qquad
 \alpha=\frac12\sum_{i=1}^{p}(m+1)^{i-1}w_{x_i z_0}.
```

Index labels from zero and use

```math
 H=[-L-|s|]_+,\quad
 \mu_j=\min(\alpha-(j-1/2)\beta,(j+1/2)\beta-\alpha),\quad
 d_j=H-[H-[\mu_j]_+]_+ .
```

These terms lie between zero and $H$. At most one is positive, since the open intervals for $`\beta\gt0`$ are disjoint and there is no positive $`\mu_j`$ otherwise. For distinct positive constants $`a_E`$ use a physical receiver

```math
 X_E=\left[L-a_E[-\beta]_+
       +\frac{\sum_{j\in E} d_j}{|E|-1/2}\right]_+ .
```

If $`L\ge0`$ then $`H=0`$. Otherwise $`H\le-L`$ and the denominator exceeds one. Thus $`X_E=[L-a_E[-\beta]_+]_+\le[L]_+`$ for all prices.

Let $`S(w)=h_m(w)`$ be the supplied graph. Define

```math
 T=\left[-\max_{i\ne y_1}\left(w_i+\sum_{l\ne i}[w_{il}]_+\right)\right]_+ .
```

Return the maximum of $`S(w)-T`$ and the average of all $`X_E`$. If $`T=0`$ this works because zero and the singleton $`y_1`$ are available words. When $`T\gt0`$ every other label is dominated by zero by the [one-label field argument](guard.md#3-correctness-on-all-prices), including $`z_0`$. Hence $`\beta\gt0`$ and every $`X_E=[L]_+=S(w)`$. The result is exact everywhere. The fields cost $`O(m^2)`$ maxima, all other additional operations cost $`O(n+|\mathcal E|)`$ since each $d_j$ is computed once and fan-out and linear combinations are free.

Fixing one receiver to zero fails at $`T\gt0,L\gt0`$. Fixing it to the other slot fails at $`T\gt0,L\lt0`$ because then the preactivation is strictly negative. Either test is realized by all pair prices zero and all other singles strictly negative. In each case the average drops strictly and the competing slot is already below optimum. Also the receiver functions are linearly independent among themselves, as seen by varying $L$ with $`\beta=-1`$ and using their distinct slope changes.

## 2. Exhibiting the actual simultaneous child

At each weighted square price $`q_j`$ whose base-$`(m+1)`$ digit word represents $j$, $`\alpha=j,\ \beta=1`$. It exposes the full coordinate child since every retained word has a completion. All $`L,s,H,d_i`$ vanish at the center. Only the $j$th interval is on. On the retained input lift the readings $`\alpha,\beta`$ have zero derivative and $`H`$ becomes $`[-L-|s|]_+`$ in the child variables. At the last comparison in $d_j$ the positive part is strictly off, so $`d_j`$ becomes $H$. At every other such comparison the derivative is $`H-[H]_+=0`$. Every receiver is tied and $`[-\beta]_+`$ has derivative zero.

Here are the common replacements used to put the derivative executions on the same wiring. Replace the supplied portion by the original $M$ gates on the ordinary retained input with zeros elsewhere. That portion returns exactly the same $`h_{m-k}`$ as the directional computation would. At the probes $`T=0`$ since other labels can win with value one. Its directional derivative is nonnegative. It can be replaced by zero because the supplied portion now yields the target and the receiver average is at most that target on every individual alternative. This also works for the all-tied base at zero with the same input lift. The interval controls have zero derivative on that lift and can be removed. These replacements are common to all choices. In particular the reference copy is fully charged even if a different derivative of it would have been cheaper.

The resulting base graph uses the supplied $M$ gates plus two for $H$, one last comparison for each $d_j$, one per edge, and the final maximum. In the base $`d_j=H-[H]_+`$ everywhere. Selecting $J$ fixes precisely the indicated last comparisons to zero, so

```math
 d_j=\mathbf1_{\{j\in J\}}H,\qquad
 X_E=\left[L+\frac{|E\cap J|}{|E|-1/2}H\right]_+ .
```

This is the **same** child graph for every price, costing $`M+3+n+|\mathcal E|-|J|`$ before further pruning. If no edge is contained, all receivers equal $`[L]_+`$ by the sign check in Section 1. If an edge is contained, take $`L=-1,s=0`$ with every other price zero. The smaller target is zero and that receiver is strictly positive. Thus failure remains visible at the scalar even after averaging and maximizing with the supplied output. With one edge of size $n$ every proper subset works. The no-owner test [merge (6)](merge.md#3-which-probes-can-coexist) fails first at exactly that edge.

## 3. Actual repair cost and limitation

The receivers of every individual child and the base have identical outputs $`[L]_+`$. In (1) of the combination rule their aggregate is this same function. Supply it by one shared comparison, substitute it for all receivers and charge one. The whole added child can also be dropped once the supplied copy is recognized. Thus this example forces the higher-order check for the **unrepaired** substitutions and illustrates why charging one fresh payment per edge can substantially overestimate the real cost. It is an example on a supplied graph and its designated common wiring. It does not exclude finding alternatives in a minimum graph or recovering the whole scalar after the substitutions by different means.

[merge.py](merge.py) checks disjoint real interval controls on a small integer grid and the scalar failure criterion in 32,768 family and subset combinations on four vertices, including the empty family for the combinatorial test. The general construction and cost comparison are by hand.
