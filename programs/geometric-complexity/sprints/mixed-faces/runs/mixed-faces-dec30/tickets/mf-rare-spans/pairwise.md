# What pairwise overlaps alone imply for the values

Continue [the projection test](projection.md) at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c`. Use its original $`s,d,a=16s/d`$, the retained index set $I$ and $`n=|I|\ge13d/16`$, since the output spans the final quotient. Assume $`a\le1/48`$ and the right coincidence bound (2). We now drop the four-wise hypothesis. The following bound permits arbitrarily many repeated or nearly dependent directions in either bank.

## A rank bound and a test of amplitude concentration

For any subset $`J\subseteq I`$, consider signed combinations of left words annihilating affine functions for which the combined factor vector is zero **outside** $J$. Their vectors span a space of dimension at most

```math
                    2Ka\sum_{i\in J}\frac{\beta_i}{h_i}.                  \qquad (11)
```

Indeed the rescaling in §3 of the projection test is diagonal and invertible. A subspace of $U$ supported on $J$ has orthogonal projector dominated by $P$ and diagonal zero off $J$. Sum (6). In particular

```math
            R=\dim\mathrm{span}\{f_i:i\in I\}
               \le m+1+2Ka\sum_{i\in I}\frac{\beta_i}{h_i}.              \qquad (12)
```

This follows by adding the evaluations at zero and the units. It is important in (11) to **shorten** the space to $J$. Simply forgetting coordinates outside $J$ could raise this dimension bound.

Let $`\mu`$ be any one probability distribution on the left cube. Write $`t_i=\mathbb E_\mu X_i`$ and restrict attention to indices $`0\lt t_i\lt1`$. Let $B$ be the operator norm of the covariance matrix of the standardized indicators

```math
                      Z_i=\frac{X_i-t_i}{\sqrt{t_i(1-t_i)}} .
```

Define the conditional squared mean divided by the conditional mean square

```math
           \theta_i=\frac{(\mathbb E_\mu f_i)^2}{t_i\,\mathbb E_\mu f_i^2}.
```

Take the summand below to be zero for omitted indices. Then

```math
 \sum_{i\in I}(1-t_i)\theta_i
       \le B\left(m+1+2Ka\sum_{i\in I}\frac{\beta_i}{h_i}\right).         \qquad (13)
```

Indeed let $Q$ project onto the span of the factors in $`L^2(\mu)`$. Pair $`Z_i`$ with the unit vector along $`f_i`$, using $`X_i f_i=f_i`$. The square of the pairing is $`(1-t_i)\theta_i`$, at most $`\|QZ_i\|^2`$. For every orthonormal basis vector $e$ of this span the sum of squared pairings against all $`Z_i`$ is at most $B$, since their Gram matrix is the specified covariance. Sum over $e$ and use (12). The measure changes only this rank test. The physical cost and all projections in (1)–(12) retain their original meaning.

With uniform measure write $`\bar\theta=n^{-1}\sum_i\theta_i`$. If the left events are pairwise independent then $B=1$. Even $`\mathbb E X_iX_j\le\alpha_i\alpha_j`$ for all distinct pairs gives $`B\le2`$. In fact the Gram matrix is then identity minus a symmetric entrywise nonnegative matrix $A$. Positive semidefiniteness gives $`v^\top A v\le\|v\|^2`$ and replacing $v$ by its coordinatewise absolute values gives the lower bound $`-\|v\|^2`$ as well.

Consequently for $`m\ge 2`$,

```math
        (1-a)\bar\theta\le B\left(3/m+2Ka\right).                       \qquad (14)
```

For bounded $B,K$ a positive lower bound on the mean forces $`s=\Omega(m^2)`$. This includes indicator factors on the left, and factors of constant sign with bounded ratio between largest and smallest nonzero absolute values on a positive fraction of the list. For example a ratio at most $L$ implies $`\theta_i\ge1/L`$ by bounding the second moment by the maximum times the mean absolute value. The case $`a\gt1/48`$ already costs $`s\gt d/768`$.

At $`s\le C m^{3/2}`$ with bounded $B,K$, (14) requires $`\bar\theta=O_C(m^{-1/2})`$. For nonnegative factors this is a concentration requirement. At each slot at least half the conditional second moment is on values at least half the conditional second moment divided by the conditional mean. Markov's inequality bounds their conditional probability by $`2\theta_i`$. Thus one can select, within each left support, a subset carrying half its second moment with **average relative size** $`O_C(m^{-1/2})`$. The same can be required in the other bank when its assumptions hold. For signed factors (13) still holds but a small mean can come from cancellation.

## Why the moment and rank tests differ

If both banks have pairwise independent masks, the rank test still permits factors with large amplitude variation, while the [fourth moment test](projection.md#4-the-fourth-moment-obstruction) pays no amplitude loss. Conversely (14) can force cubic cost with strong higher correlations. A bounded ratio in (2) by itself does not bound $B$ for the other bank. The Gram matrix in (13) must be checked, even if the other bank has its own bounded ratio above one.

For pure indicators and pairwise independence the left functions themselves are independent by centering. That special case already follows from [the sparse basis bound](../mf-one-product/basis.md) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0`. The added content of (13) is a comparison to the indicator covariance when the actual amplitudes can differ on every support and their own bases need not be sparse.
