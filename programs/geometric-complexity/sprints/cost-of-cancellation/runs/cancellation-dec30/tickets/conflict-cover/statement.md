# Two statements for separate review

Each question is independent. Use real polytopes, nonempty, and ordinary linear lifts with arbitrary real coefficients, affine maps, free equations, unbounded fibers allowed and only inequalities counted. Write $`h_B(w)=\max_{z\in B} w\cdot z`$ and $`F_B(w)`$ for its entire maximizing face. Write $`C_n`$ for the convex hull of all vectors of the $n$ bits and their pairwise products, in dimension $`D=n(n+1)/2`$.

## A. Covers

Let $H$ be any simple graph on $`r\ge1`$ labels. Choose positive integers $`g,t`$ with $`gr+t\le n`$. Use $g$ disjoint labeled copies of $H$ and $t$ additional selector labels. The price $u$ is minus one on edges of the copies, pairs from different copies, and selector pairs, and zero elsewhere. Let $`\pi`$ retain the $d=gtr$ products between copies and selectors. Set $N=gt$. Let $`\mathcal W`$ be any nonempty family of distinct subsets of the $r$ labels. Suppose $`B\ge0`$ bounds $`|W\cap S|`$ for all $`W\in\mathcal W`$ and all independent sets $S$ of $H$. For $`E\ge0`$ take

```math
 \rho=\mathrm{rank}_+\left[B+E-|W\cap S|\right]_{W,S}\gt0 ,
```

using all such rows and all independent sets, including the empty set.

For every $k$-dimensional subspace $U$ of $`\mathbb R^d`$, does there exist a finitely supported law of prices $w$ with $`\lVert w\rVert_\infty\le 2dr`$ satisfying the following assertion? For $k=0$ require the law to be supported on concatenations of $N$ indicators from $`\mathcal W`$.

Take any $`C_n+Q=R`$ with a lift of $R$ of size $b$ and put $`A=\pi F_Q(u)`$. Take any $`J\ge1`$ nonempty compact subsets of $A$. Within each subset suppose the distance in the sum norm of every pairwise difference to $U$ is at most $`\eta`$. Let $`e,\eta\ge0`$ with $`e+dr\eta\le E`$. If with probability at least $`\delta\gt0`$ some point $q$ in the union has $`h_A(w)-w\cdot q\le e`$, must

```math
 2^kJ\ \ge\ \delta\left(\frac{\rho}{2rb}\right)^N
```

hold? The law may depend on the listed local data and $U$ only. The sets and the pair may depend on that law. There is no cost restriction on $Q$.

## B. Numerical scale

Assume Proposition 3.5 and Lemma 5.2 of Pelleriti and Pokutta, arXiv 2612.35578v1, 21 December 2026. For every sufficiently large $n$, can one choose a price $u$ in $`\{0,-1\}^D`$, a coordinate projection $`\pi`$ to $d$ entries, and a mean-zero law $`\mu`$ on $`\{-1,0,1\}^d`$, all independent of the pair, with the following property?

For every fixed polynomial budget, consider all $`C_n+Q=R`$ with lifts of both terms $`Q,R`$ within budget. For each $B$ among $`A=\pi F_Q(u)`$ and $`T=\pi F_R(u)`$, and **each** $`z\in B`$, require

```math
 \mathbb E_{w\sim\mu}[h_B(w)-w\cdot z]
  =\Omega\!\left(\frac{D^{4/3}}{(\log D)^{2/3}}\right).
```

Also require $`\Omega(D)`$ distinct coordinates in both $A$ and $T$ to have width $`\Omega((n/\log n)^{2/3})`$. Constants and the asymptotic threshold may depend on the budget.

As a separate restricted conclusion, keep the polynomial negative budget only. On a positive lift of $T$ of size $b$ suppose there is one lifted maximizer for each sampled price, reused on duplicate columns. Write $`Y_j(w)`$ for its inequality slacks. Suppose a fixed affine readout from slacks to the projected output with coefficient vectors $`v_j`$ satisfies $`\lVert v_j\rVert_2\sqrt{\mathrm{Var}_\mu(Y_j)}\le C`$ for every $j$, with $`C\ge1`$. Must $`b=\Omega(D^{4/3}/(C(\log D)^{2/3}))`$ hold? There is no bound assumed on $C$ in the first question about numerical scale.
