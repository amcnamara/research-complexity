# A window with many distinct graph increments

Use missing edges throughout. On $w$ vertices let $`Q=\binom w2`$, $`k=\lceil w/2\rceil`$ and let $`W_s`$ be the independence number of a uniform graph of exactly $s$ missing edges. This is the clique number on the original edges. Put $`p_s=\Pr(W_s\lt k)`$. The following estimates have constants independent of any tree table.

**Claim.** For $`w/8\le s\le 9w`$,
```math
0\le p_{s+1}-p_s\le O(1/\sqrt w).
```
There is $`w/4\le s_0\le 8w`$ such that for every fixed $`A\gt0`$, uniformly for $`|s-s_0|\le A\sqrt w`$,
```math
p_{s+1}-p_s\ge c_A/\sqrt w,\qquad c_A\gt0 . \qquad (1)
```
We take $`s_0`$ to be the first index with $`\mathbb E W_s\le k`$. The conclusions are for sufficiently large $w$.

## A binomial variable at a fixed edge count

Draw the missing edges as the first $s$ entries of a uniform random permutation. Adding a single edge decreases the independence number by at most one. Thus $`W_s\ge w-s`$. At $`s=8w`$ the probability of an independent set of size $`u=\lceil .4w\rceil`$ is at most
```math
2^w\left(1-\binom u2/Q\right)^{8w}\le\exp(-\Omega(w)).
```
This gives both bounds on the first index and $`|\mathbb E W_s-k|\le 1+|s-s_0|`$.

Write $M$ for the number of components that are trees on exactly four vertices and $I$ for the number of isolated vertices. Uniformly in the stated linear range,
```math
\mathbb E M=\Theta(w),\qquad \mathbb E I=\Theta(w),\qquad
\mathrm{Var}(M)+\mathrm{Var}(I)+\mathrm{Var}(W_s)=O(w).
```
Indeed the probability of seeing a specified labeled four-vertex tree as a component is
```math
\frac{s(s-1)(s-2)}{Q(Q-1)(Q-2)}\,
\frac{\binom{Q-3-(4(w-4)+3)}{s-3}}{\binom{Q-3}{s-3}}
=\Theta(w^{-3}).
```
There are $`16\binom w4`$ choices. The second factor is bounded below because each of $`O(w)`$ draws avoids the remaining forbidden edges with conditional probability $`1-O(1/w)`$. This argument with just the incident edges forbidden gives the bound on isolates. For the variances, reveal the $s$ draws successively. Different choices at one step can be coupled by transposing the two proposed edges in the remaining permutation. The final sets differ by at most a swap. Each statistic changes by a bounded amount, since deletion and addition each touch only a bounded number of components and affect the independence number by at most one. The martingales of conditional expectations therefore have bounded increments, and the sum of the expected squared increments bounds the variances as claimed.

Reveal the vertex sets of all the four-vertex tree components and the entire graph off those sets. Conditionally their shapes are independent, each uniform on sixteen labeled trees. All choices give the same number of missing edges and precisely the revealed components of that type. Four are stars of independence number three, twelve are paths of independence number two. Thus conditionally
```math
W_s=W_*+\mathrm{Bin}(M,1/4),
```
where $`W_*`$ includes the deterministic $`2M`$. Except with probability $`O(1/w)`$ we have $`M\ge c w`$ and $`I\ge c w`$ for some $`c\gt0`$, by Chebyshev. On this event the maximum conditional point mass is $`O(1/\sqrt w)`$ by Stirling. This proves the uniform upper bound on $`\Pr(W_s=k)`$.

The conditional mean has variance at most $`\mathrm{Var}(W_s)`$. With probability at least $`1/2`$ the two count lower bounds hold and that mean differs from the unconditional mean by at most a fixed multiple of $`\sqrt w`$. For $`|s-s_0|\le A\sqrt w`$ it is then within $`O_A(\sqrt w)`$ of $k$. Every such conditional binomial has mass at least $`c'_A/\sqrt w`$ at the required point after the shift. Indeed its mean is linearly far from either end and summing the log adjacent ratios out to this distance costs $`O_A(1)`$. Hence $`\Pr(W_s=k,\ I\ge cw)=\Omega_A(1/\sqrt w)`$.

For rejection to change at step $`s+1`$ we must have $`W_s=k`$. If also $`I\ge cw`$, with conditional probability at least $`\binom{\lceil cw\rceil}2/(Q-s)`$ the next edge joins two isolates. This forces a drop by one, since every maximum independent set contains both isolates. This proves (1).

The use of a remaining binomial variation after partial revelation is a smoothing argument. Compare [Bollobás and Riordan, `3](https://arxiv.org/pdf/1404.5887#page=10) for a different statistic. No central limit theorem for the independence number is used here.
