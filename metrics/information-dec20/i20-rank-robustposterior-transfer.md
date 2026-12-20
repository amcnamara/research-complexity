# One approximate reverse sampler suffices for paid forward compression

RANK · `i20-rank-robustposterior` · 20 December 2026 · start `8696a7d39` · [exact posterior training](i20-rank-exactpath.md) · [nested projection](i20-synth-realization.md#rounding-unrelated-spaces)

## Transfer

Consider a target law $P$ on $N$ finite ordered sites with alphabet sizes at most $q$. Let $`\psi=\sqrt P`$ and write $`L_t(D)`$ for the squared Euclidean tail after $D$ singular values at the full prefix cut $t$. Suppose we have learned a law $Q$ by a classical procedure with explicit **reverse** conditional probability rows. Given any suffix generated from the end, one can evaluate the probabilities for its preceding symbol in polynomial bit work. Use dyadic rows of polynomial bit lengths, with arbitrary rows off the support. In particular $Q$ may be quite expensive as a streaming memory. Set $`\xi=\sqrt Q`$, $`a=\|\psi-\xi\|_2`$.

For $`0\lt\varepsilon,\beta\lt1`$ and $`D\ge1`$, one can compile a **forward** rational quantum generator of paid dimension at most

```math
R=\lceil 16ND/\varepsilon^2\rceil
```

whose law $G$ satisfies, with probability at least $`1-\beta`$,

```math
\mathrm{TV}(P,G)\le
(1+\sqrt2)a+\sqrt{2\sum_{t=1}^{N-1}L_t(D)}+\varepsilon .
\qquad (1)
```

Work and calls to the learned model are polynomial in $`N,q,D,1/\varepsilon,\log(1/\beta)`$ and input lengths. No more samples of $P$ are used. A rational row can first be rounded to a dyadic stochastic row within $`\gamma/N`$ TV by rounding down all but one coordinate at sufficiently fine precision. Sequential coupling adds at most $`\gamma`$ to the reverse model TV error. When estimated rows can round into a new suffix, define the model on every such suffix before rounding, using arbitrary defaults if necessary.

Thus even $`a\le\sqrt{2\,\mathrm{TV}(P,Q)}`$ is sufficient to transfer vanishing error. Under separate nonnegative probability fits of ranks at most $r$ and errors $`\alpha_t`$, take $`D=\lceil(32Nr2^r/\varepsilon^2)^2\rceil`$. By [the square-root tail bound](i20-rank-lifts-nonnegative.md#a-probability-table) the second term in (1) is at most $`2\sqrt{\sum_t\alpha_t}+\varepsilon/2`$. In particular the dimension and costs are polynomial at logarithmic $r$. The key point is that the approximation error of **one learned law** appears only once, with no horizon multiplier.

## Keeping extra directions in successive projections

Write $`U_0=1`$. At step $t$ expand the orthonormal prefix frame $`U_{t-1}`$ by the new letter via $`V_t=U_{t-1}\otimes I_t`$. Reshape $`\xi`$ as matrix $X$ at this cut. Use an orthogonal rational matrix diagonalizing a symmetric approximation of

```math
V_t^\top X X^\top V_t
```

with total operator error at most $`\eta=\varepsilon^2/(32ND)`$. Keep the largest $R$ directions, or all if fewer are available. At the last cut keep just one. With $H_t$ denoting the retained columns, take $`U_t=V_t H_t`$. Only the small factors $H_t$ must be stored. Denote by $J_t$ the orthogonal projector onto this prefix frame extended by identity on the remaining suffix, and $`E_t=J_{t-1}-J_t`$, with $`J_0=I`$. By nesting the $E_t$ are mutually orthogonal projections.

The true Gram matrix has trace at most one. On the discarded directions its quadratic form on unit vectors is at most $`1/R+2\eta`$, by the eigenvalue perturbation bound and the exact trace. This also holds at the last cut because the true Gram has rank at most one. Thus $`E_t\xi`$ reshaped at its cut has squared operator norm at most $`1/R+2\eta`$.

In the analysis only, project its suffix columns on the right onto the leading $D$ right singular directions of the **target** at this cut. The squared norm there is at most $`D(1/R+2\eta)`$. On the complement, the norm is at most $`\|E_t(\xi-\psi)\|_2+\sqrt{L_t(D)}`$, since prefix projection commutes with suffix projection. Use $`L_N(D)=0`$. Consequently

```math
1-\|J_N\xi\|_2^2
=\sum_t\|E_t\xi\|_2^2
\le ND(1/R+2\eta)+2a^2+2\sum_t L_t(D).
\qquad (2)
```

Orthogonality of the discarded spaces is what pays $`2a^2`$ only once. Since $U_N$ is a single unit vector, its squared overlap with $`\xi`$ equals $`\|J_N\xi\|_2^2`$. By Cauchy–Schwarz on the sum and difference of amplitudes, its measurement law has TV from $Q$ at most the square root of (2). This remains true for zero overlap. The first term in (2) is at most $`\varepsilon^2/8`$. Adding $`\mathrm{TV}(P,Q)\le a`$ leaves at least $`\varepsilon/2`$ for forward synthesis.

## Estimating the projected Gram

Sample the suffix $w$ at this cut by running the reverse model for that many steps. Conditional on this $w$, draw two independent prefixes $x,y$ by continuing twice using fresh coins in the learned model. Denote that conditional prefix law by $p_w$. For each frame coordinate $i$ form

```math
Z_i(x,w)=V_t(x,i)/\sqrt{p_w(x)} .
```

Only observed positive masses are evaluated. A specified row of $V_t$ is computed exactly by multiplying the stored factors along the given prefix. Conditional expectation of $Z_i$ is the inner product of column $i$ with the conditional root. Also $`\mathbb E[Z_i^2\mid w]\le1`$ since the column is a unit vector. Therefore $`Z_i(x,w)Z_j(y,w)`$ is unbiased for the indicated Gram entry after averaging $w$, with second moment at most one **even at rare prefixes**. At the last cut the suffix is empty. All branching here takes place in a stored model, never on validation or training trajectories of the unknown target.

For dimension $`b\le qR`$ in this step, take entry accuracy $`\eta/(2b)`$. Use independent groups of $`\lceil 256 b^2/\eta^2\rceil`$ samples and median of group means. Chebyshev gives per-group error probability at most $`1/16`$ at radius $`\eta/(4b)`$, and Hoeffding gives simultaneous success over all entries and steps with $`O(\log(2N(qR)^2/\beta))`$ groups. Use fresh data after freezing the preceding bases. Round each product to a dyadic within $`\eta/(4b)`$ by signed comparisons of rational squares. Even if values are exponentially large, their binary lengths before the decimal point are polynomial by the positive dyadic path probabilities. Symmetrization and the Frobenius bound give operator error at most $`\eta/2`$. Use [rational plane rotations](i20-synth-pca.md#rational-arithmetic-without-separating-ties) with additional backward error $`\eta/2`$. Entry rounding before rotations bounds input bit lengths independently of the preceding matrix products. Stored denominators multiply along the prefix, so bit lengths add. No eigenvalue gap is required.

## Forward synthesis

The small rational site matrices $`A_{t,a}`$ are the transposes of the letter slices of $H_t$. Applying them in chronological order to the scalar one yields the final scalar amplitude at each word. Form rational matrices backwards by

```math
G_N=1,\qquad G_{t-1}=\sum_a A_{t,a}^\top G_t A_{t,a}.
```

These are Gram matrices of all suffix continuations, so $G_0=1$ by normalization. A common denominator per site contributes its bit length twice to the recursive bound. Numerators have polynomial bit length by expansion into products with bounded entries and at most exponentially many paths.

Use rational symmetric elimination with positive pivots and zero residual rows removed to get $`G_t=C_t^\top D_t C_t`$ with full row rank $C_t$ and positive diagonal $D_t$. A positive semidefinite residual with zero diagonal is zero. All rational factors and a right inverse $B_t$ of $C_t$ have polynomial bit length by minor bounds. Use identity factors at both endpoints. Put

```math
Y_t=D_t^{1/2} C_t,\qquad Z_t=B_t D_t^{-1/2},\qquad
K_{t,a}=Y_t A_{t,a} Z_{t-1}.
```

Then $`Y_t Z_t=I`$. The reverse product is identity modulo the kernel of $G_t$. Each letter carries the preceding kernel into the next by the Gram recurrence. Thus the new matrices produce exactly the old scalar amplitudes and satisfy $`\sum_a K_{t,a}^\top K_{t,a}=I`$. Each entry is rational times one square root of a positive rational.

Approximate each stacked isometry by a dyadic matrix of operator error at most $`e=\varepsilon^2/(100N)`$, using a Frobenius error budget and rational comparisons of squares. Divide by $`1+e`$ for a contraction within $2e$. Complete the missing effect by [rational elimination and binary squares](i20-rank-learnquantum.md#building-genuine-rational-instruments) with reset outputs. If using one fixed register, pad unused inputs with reset as well. The repeated good branch gives a scalar amplitude vector within $2Ne$ of the exact unit vector by telescoping contractions with the previous output letters retained. The full output probabilities dominate the squares of this branch entrywise. Hence classical affinity to the exact measurement is at least $`1-2Ne`$, for a TV penalty at most $`2\sqrt{Ne}\le\varepsilon/2`$. The position-dependent instruments need no persistent branch flags, previous letters or sampler records.

## Verification and scope

[Python replay](i20-rank-robustposterior-transfer.py) checks the population conditional estimator, its second moment, the orthogonal noise budget, the signal tail inequalities and a numerical forward factorization on twelve ten-bit examples. Maximum discarded squared masses at widths two, eight and sixteen were respectively 0.0072332, 0.0031585 and 0.0005664. These small widths exercise the inequalities separately from the conservative theorem budget. [Lean](i20-rank-robustposterior-transfer.lean) checks the scalar steps `ReverseTransfer.discard` and `ReverseTransfer.budget` with the project compiler at trust zero. The matrix and sampling arguments are by hand.

Equation (1) transfers an evaluable reverse model to a physical generator. Learning that model from repeats at prefixes of original trajectories under imperfect fits is a separate step.
