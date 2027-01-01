# Price of the simultaneous count disagreements

Take the same fixed number $d$ of equal blocks, length $m$, total length $N=dm$ and grid size $`M=(m+1)^d`$ as in [the word test](prices.md). On the accepting and rejecting count cells define

```math
 E(x,y)=\sum_{i=1}^d[x_i\ne y_i],\qquad
 B_p(F)=\inf_{0\lt e\le1} r\big((E-eJ)^{\otimes p}\big)^{1/p}.
```

Here $r$ is exact nonnegative rank. Duplicating a row or column for each word in its cell, or restricting to one representative per cell, preserves these ranks in both directions, including after grouping. This calculation isolates the payment for the counts themselves. It changes the tested entries, so [the word proof](prices.md) separately accounts for all bit mismatches.

For $`d\ge2`$ we obtain the following worst prices, with the lower bounds also holding outside a fraction $`2^{-\Omega_d(M)}`$ of the Boolean tables.

```math
\begin{aligned}
 \max_F B_1(F)&=\Theta_d(N+M^{1/3}),\\[0pt]
 \Omega_d(N+M^{1/6})\ \le\ \max_F B_2(F)
 &\le O_d(N+M^{1/6}\sqrt{\log(m+1)}). \qquad (9)
\end{aligned}
```

For $d=1$ the count disagreement is exactly $J$ across any nonconstant cut and both infima vanish at $e=1$.

## Upper bounds

Use the [three digit positions](packing.md#balanced-grouping-of-block-counts), $`K=\lceil(m+1)^{1/3}\rceil^d`$ and $`\eta=4^{-K}`$. In (2) replace $T$ by $E$ and each squared difference by its disagreement indicator. The first parentheses are still nonnegative since one changed count pays for at most three changed digits with weight $`1/3`$ each. Thus $`r(E-(\eta/3)J)\le d(m+1)+10K`$. For three blocks directly (1) gives $`7(m+1)`$ at $`e=4^{-(m+1)}`$.

For the square apply [identity (6)](prices.md#sharing-the-expensive-factor-through-the-count-differences) with input $E$, upper bound $d$ in place of $N$, and

```math
 S=T/m^2,\qquad A=E-S,\qquad \delta=\eta/(3m^2),\qquad e=\delta^2/(2d).
```

Both $E$ and $A$ cost at most $`d(m+1)`$ by row counts separately in each block, since each squared difference is at most $`m^2`$ times its indicator. Also $`dJ-E`$ counts equalities and costs at most $`d(m+1)`$. By (3) the shifted $`S-\delta J`$ costs at most $`d(m+1)+10K`$. The unshifted $S$ costs $`O_d(\log(m+1))`$ by folding. Consequently the square uses $`O_d(N^2+K\log(m+1))`$ products, with one shift in both copies.

## Lower bounds

On any cut and for each $`0\lt e\le1`$, pull the count tables back to words. Then

```math
 mL-eJ=(mL-T)+(T-E)+(E-eJ).
```

The first term costs $`4N`$, and the second at most $`d(m+1)`$ by row counts. Thus $`B_1(F)\ge C_1(F)-4N-d(m+1)`$. For $`d\gt3`$ this transfers the $`\Omega_d(M^{1/3})`$ obstruction in [(5)](prices.md#the-obstruction-on-individual-cuts), and fixing one positive entry transfers its square root even with arbitrary grouped products.

For the linear term pair disjoint lines parallel to the first coordinate. Match consecutive values of the second coordinate and fix the remaining ones in all ways. Write $`l=m+1`$. There are $`\lfloor l/2\rfloor l^{d-2}`$ disjoint pairs. On one pair let $Z$ count first coordinates where the first line accepts and the second rejects. Under independent fair labels, $`\mathbb E[2^{-Z}]=(7/8)^l`$. Hence $`\Pr[Z\lt l/8]\le (2^{1/8}7/8)^l`$, exponentially small in $l$. Independence between pairs makes failure on every pair exponentially small in $M$.

On a successful pair restrict both lines to these same $Z$ coordinates. The shifted submatrix is $`(2-e)J-I`$, with ordinary rank at least $`Z-1`$ for every shift. Its tensor square has ordinary rank at least $`(Z-1)^2`$. This proves the linear contribution in (9) for every fixed $`d\ge2`$, including two and three blocks.
