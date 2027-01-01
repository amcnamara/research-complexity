# How accurate must one change be?

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author proof.** For one family of factors, entrywise error small compared to the shift and the rank suffices. In particular the first-order approximation with error $o(e)$ retains the whole growth question. This concerns a single table at each scale, with new factors and arbitrarily different refits allowed.

## One sample already suffices

Use the [same notation](supports.md#price-at-a-prescribed-lift). For a given width $r$ take a nonnegative product $Y$ of that width at any $`e\gt0`$. Require unchanged unmarked rows and put $`E=A-eJ-Y_{\rm marked}`$. Let $`t=\mathrm{rank}(E)`$. Since the shift just changes facet offsets in a slack table on $d$ coordinates,

```math
 t\le r+d+1,\qquad
 \|E\|_{\max}\le \frac{e}{4t}
 \quad\Longrightarrow\quad
 \rho(P)\le r+t+1 .                                              \qquad (1)
```

With $t=0$ no correction is needed. With $`t\gt0`$ append a nonnegative decomposition of $`3eJ/4+E`$, extended by zero off the marked rows. The output is exactly $`S-(e/4)K`$. In particular the bound does not depend on a rate of stabilization of factors or of their supports.

**Correction.** Use coordinates in the column space of $E$. Choose $t$ columns maximizing absolute determinant. Every column is a linear combination of these with coefficients in $[-1,1]$ by replacing one column in the determinant. Put $`\delta=e/(4t)`$. In any cell let $`u_i`$ be the selected entries in that row, $`c_i`$ the coefficients in that column. Set $`h=(3t-\sum_i c_i)/(2t)\ge1`$. The following identity is a simultaneous factorization into $t+1$ nonnegative terms, since $`|u_i|\le\delta`$ and $`|c_i|\le1`$.

```math
 \sum_{i=1}^t (\delta+u_i)(c_i+h)
       +\left(t\delta-\sum_{i=1}^t u_i\right)h
 =3t\delta+\sum_{i=1}^t u_ic_i .                                  \qquad (2)
```

[Hrubeš, Lemma 3.9](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15) gives the rank-plus-one construction at a sufficiently large addition. Here the bounded basis gives an explicit uniform addition. At larger width the prior [signed correction, first row](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/transfer.md#upper-bounds) at `b694f3d802ce72928ccc1ec1c5a136698529d043` gives $`r+4t`$ in (1) whenever $`\|E\|_{\max}\sqrt{2t}\lt e`$. It applies to arbitrary signed arrays even though its original application used a different family of matrices. The constant offset of that construction leaves a strictly positive shift here.

**Optional exact observations.** If full rows and columns of $Y$ agree with the shifted table on a nonsingular pivot of order $`k=\mathrm{rank}(S-eK)`$, then $`t\le r-k`$. After permuting the pivot to the top left, block elimination gives the same pivot and off-pivot blocks in the two matrices. The target Schur complement vanishes. The other Schur complement is the difference on the remaining block and has rank at most $r-k$. Thus the error tolerance can depend just on the spare rank when these probes are required. These probes may be selected afresh at each shift. For a full interval near zero use a single pivot since all finitely many minors are polynomials in $e$, each identically zero or eventually nonvanishing. These rows and columns number at most $2(d+1)$ vector probes and can also be matched in the [convex relaxation](probes.md).

## The first-order condition

Let $`\kappa(P)`$ be the least $r$ admitting any sequence $`e_j\downarrow0`$ with $`e_j\gt0`$ and products $`Y_j`$ of width at most $r$, exact on unmarked rows and satisfying

```math
           \|Y_j-(S-e_j K)\|_{\max}=o(e_j).
```

The format is fixed while taking this limit. No assumption on the speeds or directions of the individual factors is made. Even wildly cancelling signed variations are permitted. The condition is necessary up to **one** term. From one exact payment at $`e_0`$ append $`(e_0-e_j)K`$ at all smaller shifts. Conversely apply (1) to a sufficiently late member, using the common upper bound on $t$. Hence

```math
 \kappa\le\rho+1,\qquad \rho\le2\kappa+d+2,\qquad
 \min_P(p+\kappa)\le B+3,\qquad B\le2\min_P(p+\kappa)+1 .           \qquad (3)
```

The last step uses $`p\ge d+1`$. Indeed a full-dimensional bounded polytope has facet slack on all its vertices of rank $d+1$ by affine spanning of the vertices and full column rank of the augmented facet matrix. A null vector of that matrix would give a lineality direction or a common point on all facet hyperplanes, both impossible. The full slack factors through the $p$ lift slacks. We use [facet shrink, (2)](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#definitions) in both directions. If treating only the marked list, arbitrary errors on unmarked rows can simply be discarded and the actual unmarked rows restored at extra cost at most $p$.

Thus it is legitimate to search for a lower bound against a single change at the output level. Replacing an actual family by the average of many cheap families without charging their combined width loses exactly the simultaneous requirement used here.

## Vanishing error even with divergent signed terms

Define $`\bar\lambda`$ by [the support price](supports.md#price-at-a-prescribed-lift), allowing a sequence of descriptions of uniformly bounded total cost $L$ whose aggregate signed output $`\sum_i D_i-W`$ converges entrywise to $J$. Take the least such $L$. No individual convergence, norm bound or sign coherence among the $`D_i`$ is required. Then

```math
                  \bar\lambda\le\lambda\le2\bar\lambda+2 .             \qquad (4)
```

Indeed $`E=\sum_i D_i-W-J`$ has ordinary rank $`t\le L+1`$. At one sufficiently late sample, (2) with $e=1$ pays for $`E+3J/4`$ with at most $t+1$ new nonnegative products. Use a single constant in the zero rank case. Add this correction to $W$, leaving net $J/4$, and multiply all pieces by four. The cost is at most $`L+t+1`$. This proves (4) without compactness of the signed pieces.

For a direct check on motions, take an arbitrary sequence witnessing $`\kappa`$. Restrict to marked rows and take limits of the **atom matrices** along one subsequence. Each is bounded between zero and the product, and the vanishing minors pass to the limit. The limits sum to $A$. If one limit is $U$ with support $R$ and current atom $V$, take $`(U-V|_R)/e_j`$ as a signed decrease there, with zero extension. Its rank is at most two. The remaining part of $`V/e_j`$ is an increase on the complement, paid by at most two nonnegative products by splitting first off the rows of $R$ and then the columns. A zero limit contributes just one unrestricted increase. The aggregate signed change converges to $J$ by hypothesis. Thus even on the **actual limiting supports** this gives a description for (4) of cost at most $`4\kappa`$, with no derivative extracted term by term. The chosen affordable lift in [the main comparison](supports.md) need not have any of those supports.

[Change.lean](Change.lean) verifies (2) with the coordinate bounds as hypotheses, restoration of the quarter shift, and the finite-sum identities used for displacements and clipping. Rank selection, geometric duality and the limits here are hand arguments. These are comparisons of prices. They do not prove a new lower bound for their minimum.
