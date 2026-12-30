# A cost of supplying actual records on arbitrary layouts

RED · Limit on the [slice construction](rows.md#the-slice-lifts) · [Checks](permutations.py)

Our allocation of the physical paths matters. At $`n=\Theta(\log m)`$ a polynomial-size menu inside the mixed hull cannot supply even **one integral winning record per layout** if the adversary can permute all physical labels in the paths. This failure already holds at the printed prices. The weaker requirement of aligned directions is different.

## Test and result

Use [the supervisor's copies](../../reports/2026-12-30-015116-rows.md#independently-changing-the-embedding-of-every-monomial) with $n$ free bits, $a=2(n-1)$ physical labels per logical path and $2q=n(n+1)$ external rows. Use all switches on, fixed legal fallback labels and any permitted allocation of the remaining ports. Fix the physical labels available to the root and to the nonroot paths. Choose the external rows outside every port triple, possible since $`3m/2\ge2q`$ at the given label threshold. Make two independent uniform assignments.

1. Permute the $na$ physical nonroot labels among their path positions. Within each such path join consecutive positions in disjoint pairs $`(1,2),(3,4),\ldots,(a-1,a)`$ using the first port at both ends. These links are part of the path. The links between successive pairs use other ports. There are still $2n$ free ports per path for the other roles.
2. Permute the $2q$ external rows among the ordered slots of the logical edges.

Let $`T_j`$ be any finite menu of polytopes supplied before those choices, each with an ordinary lift of $`f_j`$ inequalities, free equations, arbitrary real coefficients. Require only that the row-pair projection of each lies in the hull of genuine partial matchings. Count a hit if some member contains a point whose row-pair coordinates equal those of some winning configuration on that layout. Taking $`T_j\subseteq P`$ with an integral winner is sufficient. Neither the member nor the winner has to be fixed across layouts.

If the hit probability is $`\delta\gt0`$, then for some even $`N\ge n^2/4`$ with $`N=O(n^2)`$,

```math
\mathrm{xc}(\mathrm{PM}_N) \le \left(1+\left\lfloor 2^n\log((N-1)!!)/\delta\right\rfloor\right)\sum_j(f_j+1).
```

Here the logarithm is natural and $`\mathrm{PM}_N`$ is the complete perfect matching polytope. By [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369#page=3), [published version](https://doi.org/10.1145/3127497), the total must be at least $`\delta\,2^{\Omega(n^2)}`$. In particular a polynomial budget at the indicated scale hits at most an exponentially small fraction in $`n^2`$. A single polytope with arbitrary reuse of inequalities counts as a one-member menu.

## Proof

Pick any witnessing bit word on each successful layout. One fixed word accounts for at least $`\delta/2^n`$ of all layouts. Write $t$ for its number of true free bits. Two lists of disjoint slot pairs are now forced.

* On zero paths the disjoint first-port links are used, covering $a(n-t)$ slots.
* On the edges between true logical vertices, including the root, the external pairs are used, covering $t(t+1)$ slots.

Take the larger number $N$. If $`t\ge n/2`$ the second suffices, and otherwise the first suffices. Freeze the permutation on the other side. Also freeze the assignments outside the chosen slots on the selected side. By averaging one such conditioning retains at least the original density $`\delta/2^n`$ of the fixed word. This conditioning is essential. It fixes a physical set of $N$ rows. In the first case these are the first ports of the remaining physical labels. In the second case these are the remaining external rows.

The residual permutation is uniform on these $N$ positions. The induced matching is uniform because every perfect matching has $`2^{N/2}(N/2)!`$ orders of its edges and endpoints. Thus at least a $`\delta/2^n`$ fraction of all perfect matchings occur in hits of the fixed word on this fixed row set.

In each $`T_j`$ set the sum of pair coordinates internal to that set to $N/2$. This is a valid maximizing equality when attained, since the projected vectors are mixtures of partial matchings. Drop empty intersections and project to those internal pairs. The result lies inside $`\mathrm{PM}_N`$ and the menu retains the counted fraction of its vertices.

Take $r$ independent random permutations of the physical row set and apply them to this restricted menu. Any fixed perfect matching is missed with probability at most $`(1-\delta/2^n)^r`$. With $r$ equal to the displayed integer factor, the expected number missed is less than one. Some choice covers all vertices. The convex hull of those copies is exactly $`\mathrm{PM}_N`$. Give each member a nonnegative mass, sum the masses to one, scale its constraint constants by its mass and add its scaled outputs. At zero mass a recession direction projects to zero since the image is bounded. This gives the asserted count, even for unbounded lifts.

## Scope

The external exponential lower bound concerns ordinary linear extensions. The density estimate and its application to the two sets of slots are the deductions here. A cheap matching primitive could itself meet the row condition at a different cost. Arbitrary additions need not sit inside a matching hull or hit individual records. Even a smaller face parallel to the required one might omit all its vertices. A dimension test alone cannot activate this obstruction.

Run `python3 -B permutations.py` here. It checks the slot counts on 16,376 words, all endpoint permutations on up to eight rows, and 120 choices where success and the winning color depend on the permutations. These are finite author checks. The proof of the general implication has no independent review.
