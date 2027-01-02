# One positive correction for the retained inequalities

This is an independent check of (6) in [the pinned proof](https://github.com/amcnamara/research-complexity/blob/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md). It uses the exact [capped moment lemma](https://github.com/amcnamara/research-complexity/blob/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-plane/hit.md) unchanged. It avoids estimating any individual coefficient of its univariate squares.

## Claim

Use $`\ell=k+1`$, $`s=\lceil 2+4\sqrt\ell\rceil`$, $`m=\max(8,\lceil4\sqrt{s}\rceil)`$, $t=m+2$, and $q=t-1$. Take $k$ large enough that # One positive correction for the retained inequalities

This is an independent check of (6) in [the pinned proof](https://github.com/amcnamara/research-complexity/blob/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md). It uses the exact [capped moment lemma](https://github.com/amcnamara/research-complexity/blob/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-plane/hit.md) unchanged. It avoids estimating any individual coefficient of its univariate squares.

## Claim

Use $`\ell=k+1`$, $`s=\lceil 2+4\sqrt\ell\rceil`$, $`m=\max(8,\lceil4\sqrt{s}\rceil)`$, $t=m+2$, and $q=t-1$. Take $k$ large enough that q\lt s`$. Let $L$ be a linear functional on Boolean polynomials reduced through degree $2t$, nonnegative on squares of degree at most $t$ in the base. Use the uniform word norm. For every mask $A$ in any family suppose that, for all $f$ of degree at most $q$,

```math
 L((s-J_A)f^2)\ge-\eta\|f\|_2^2,\qquad
 J_A(x)=\sum_{i\in A}x_i,\qquad \eta\ge0 .
```

Then each such mask satisfies

```math
 L(g(J_A))\ge-\eta C_*,\qquad
 g(j)=(j-1)(j-2)/2,\qquad
 C_*=(m+1)^2s^2(s+1)^2k^{2m}.
```

Here $`\eta=\ell b`$ in (5), so $`b\le\delta/(64\ell(1+C_*))`$ suffices for (6).

## Proof

Index samples by pairs $`(S,T)`$ with $`T\subseteq S\subseteq[k]`$ and $`|S|\le q`$. Sample the word $`\mathbf1_T`$ with multiplicity, writing $W$ for the number of pairs and $H$ for the **sum** of evaluations. For a word with support $X$,

```math
 f(\mathbf1_X)=\sum_{|S|\le q}\ \sum_{T\subseteq S}
             \mathbf1_{S\subseteq X}(-1)^{|S|+|T|} f(\mathbf1_T).
```

Indeed on a monomial supported on $U$ the inner alternating sum extracts the coefficient at $S$. It vanishes if $U$ has an element outside $S$. For strict containment pair each $T$ with its toggle at a fixed element of $`S\setminus U`$. For $U=S$ only $T=S$ contributes. Linearity gives the formula. Cauchy–Schwarz bounds each squared value by $`W H(f^2)`$. Every sample has $`s-J_A\ge1`$, for every mask. Thus

```math
 \|f\|_2^2\le W H((s-J_A)f^2).
```

The same $`L'=L+\eta W H`$ is nonnegative on the original squares and on every required cap times a square of base degree at most $q$. Apply the exact lemma on the variables in $A$ with both counts equal to $J_A$. It allows unnormalized functionals. Since $`0\le g(J_A)\le(s+1)^2`$ at all samples, subtracting the correction costs at most $`\eta W^2(s+1)^2`$ per mask. This is a proof device only. No extra matrix, sampling step or change to the normalized slice is needed.

For $`j\le m`$ use $`2^j/j!\le2`$. Also $`2^{m+1}/(m+1)!\le1/m`$ by induction from $m=8$. The definitions give $`k\le s^2/16`$ and $`s\le m^2/16`$. Consequently

```math
 W=\sum_{j=0}^{q}2^j\binom{k}{j}
 \le \left(2(m+1)+k/m\right) k^m
 \le \left(2(m+1)+ms/256\right)k^m
 \le (m+1)s k^m .
```

This proves the claimed cost even with the entire degree $q=m+1$ in the correction. No error factor depends on the number of retained constraints or the number of masks.

[Reconstruction.lean](Reconstruction.lean) checks coefficient extraction and reconstruction for a supplied monomial expansion. [Repair.lean](Repair.lean) checks the norm estimate and correction for signed reconstruction on a finite index type with entries of magnitude at most one, and removal given the budget and exact positivity. Identify that type with the sample pairs above. The sample count estimates, identification of polynomials, application of the exact cap lemma and matrix prerequisites are by hand.
