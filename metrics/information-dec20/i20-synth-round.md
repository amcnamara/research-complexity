# Bounded coordinates after removing modes of small leverage

SYNTH · `i20-synth-round` · start `88ee08597` · 20 December 2026 · for MIX `i20-mix-gram` following [the Gram test](i20-synth-gram.md) at `3230bd9e5`

**Transfer.** One can remove a projection of small maximum leverage from the covariance of independent bounded sites while preserving the individual site laws and losing $`o(n)`$ entropy. The covariance error is small in **operator norm**. There is also an exact version on all cross-site blocks with a vanishing scalar loss. This suffices for scores with bounded upper spectrum, even if the lower spectrum is unbounded, under the centering and trace conditions below.

## Statement

For $n$ sites fix laws $`p_i`$ on alphabets of size at most $q$ with all positive masses at least $`\mu\gt0`$, restricting to their support. Let $`W_i`$ be any $`d_i\le d`$ centered orthonormal real features at site $i$, as a column. Their pointwise Euclidean norms are bounded by a constant $B$ from these fixed parameters. Stack their coordinates, using a single index $a$ for individual coordinates. Write $`\mathcal O`$ for removal of all diagonal **site blocks**. Unless otherwise indicated, matrix norm is operator norm and constants depend only on these fixed bounds and $L$ below.

Let $`T\succeq0`$, $`\|T\|\le L`$, and put

```math
 P=I-\sqrt T,\qquad
 \rho=\max_a\sum_b P_{ab}^2
 \le\max_a [(I-T)^2]_{aa}.
```

The inequality follows by diagonalizing and using $`(1-\sqrt t)^2\le(1-t)^2`$ for $`t\ge0`$. In particular for $`T=I-P`$ with $P$ an orthogonal projection, $`\rho=\max_a P_{aa}`$. In this case small leverage controls every row even though the operator norm of the deletion may be one.

For $`0\lt\delta\lt1/2`$ and $`\sqrt\rho/\delta\le1`$, there is a law $Q$ with exactly the given site margins such that, with $`\Gamma=\mathrm{Cov}_Q(W)`$,

```math
 D(Q\Vert\textstyle\prod_i p_i)\le Cn\delta,\qquad
 \|\mathcal O(\Gamma-(1-\delta)^2 T)\|
 \le C\sqrt\rho/\delta . \qquad (1)
```

Divergence here is the entropy deficit from the product. The diagonal site blocks of $`\Gamma`$ are identity. The corresponding blocks of $T$ differ from identity by $`O(\sqrt\rho)`$, since $`T=I-2P+P^2`$ and each block uses at most $d$ rows. Thus $`\|\Gamma-T\|\le C(\delta+\sqrt\rho/\delta)`$.

**Exact off-site version.** There is $`c_0\gt0`$ such that if $`\sqrt\rho\le c_0\delta^2`$, then for any symmetric $`E=\mathcal O(E)`$ of norm at most $`c_0\delta`$ one can achieve

```math
 \mathcal O(\Gamma)=(1-\delta)^3\mathcal O(T)+E \qquad (2)
```

with the same exact site margins and divergence $`O(n\delta)`$. Only a small-norm extension of the desired edge correction is needed when other blocks are unconstrained. We make no assumption that applying a graph mask preserves operator norm. For $`\rho=o(1)`$ and $`\|E\|=o(1)`$ take $`\delta\to0`$ sufficiently slowly. For any fixed small loss one may first fix $`\delta`$ and then take leverage small enough.

## Why direct Gaussian signs do not give the transfer

[Briët, de Oliveira Filho and Vallentin, v3, Theorem 1](https://arxiv.org/pdf/0910.5765v3#page=3) give an objective guarantee for positive semidefinite matrices, with rank-one constant $`2/\pi`$. Their [Section 3 Gaussian rounding](https://arxiv.org/pdf/0910.5765v3#page=5) gives sign correlation $`(2/\pi)\arcsin r`$ at Gaussian correlation $r$, by the uniform angle in the plane of two unit vectors. No entropy or simultaneous covariance conclusion follows from the objective estimate alone.

For example take $`P=\mathbf1\mathbf1^\mathsf T/n`$. With the diagonal reset to one, desired off-site entries are $`-1/n`$. Direct signs leave an operator error tending to $`1-2/\pi`$ on the constant direction. Entrywise inversion requires Gaussian off-diagonal $`-\sin(\pi/(2n))`$ and gives a negative eigenvalue $`1-(n-1)\sin(\pi/(2n))`$ for large $n$. Both failures persist with a scalar factor tending to one. The approach below uses Gaussian signs only for a correction of small operator norm.

## A smooth bounded correction to the independent sample

Start from independent sites with feature vector $W$ of covariance $I$. Fix a sufficiently small constant $c$ so that $`2c B\sqrt d\le1/2`$. Put $`b=c\delta`$. Use the odd function $g$ which, for $`t\ge0`$, equals $t$ through $`b/2`$, then $`t-(t-b/2)^2/(2b)`$ through $`3b/2`$, then $b$. It is bounded by $b$ with derivative Lipschitz constant $`1/b`$. Apply it coordinatewise. Define

```math
 G=g(PW)-\mathbb E g(PW),\qquad
 H=PW-G,\qquad
 V=(1-\delta)(W-G)=(1-\delta)(\sqrt T W+H).
```

Given the original word, update sites independently. At site $i$ keep its original letter with probability $`1-\delta`$, otherwise refresh from

```math
 p_i(z)\left[1-\frac{1-\delta}{\delta}\langle G_i,W_i(z)\rangle\right] .
```

The bracket lies between $`1/2`$ and $`3/2`$ by the choice of $c$. Centering normalizes the row and gives exactly the original marginal after averaging. Orthonormality gives conditional feature mean $`V_i`$. Conditional independence now yields $`\mathcal O(\Gamma)=\mathcal O(\mathrm{Cov}(V))`$. Compare with refreshing from $`p_i`$ on the same independent refresh indicators. That reference procedure yields the product law. The divergence on full records is at most $`n\delta\log(3/2)`$, so marginalization proves the entropy estimate.

### Controlling the errors in all directions

It remains to prove $`\|\mathrm{Cov}(H)\|\le C\rho/\delta^2`$. Fix a unit vector $u$. Write $`h(t)=t-g(t)`$, so $`h'(0)=0`$ and $`|h'(t)|\le |t|/b`$. Replace site $j$ by an independent copy with feature difference $`\Delta_j`$ of norm at most $`2B`$. Taylor expansion gives the change in $`u^\mathsf T H`$ as

```math
 \left\langle
  \big[P^\mathsf T (u\odot h'(PW))\big]_j,\Delta_j
 \right\rangle+R_j,\qquad
 |R_j|\le\frac{2B^2}{b}\sum_a |u_a|\,D_{aj},
 \quad D_{aj}=\sum_{s\in j}P_{as}^2 .
```

Here $s$ runs over the coordinates of the replaced site, and the product in the derivative is entrywise. Before replacement the derivative vector is the same for every $j$. Hence the sum of the expected squared linear terms is at most

```math
 4B^2\|P\|^2 \sum_a u_a^2\,\mathbb E h'((PW)_a)^2
 \le 4B^2\|P\|^2\rho/b^2
```

by the row variance bound. The nonnegative matrix $D$ has row sums at most $`\rho`$ and column sums at most $`d\rho`$ by symmetry of $P$. Weighted Cauchy–Schwarz and summation give

```math
 \sum_j\left(\sum_a |u_a|D_{aj}\right)^2
 \le d\rho\sum_{a,j}u_a^2D_{aj}\le d\rho^2.
```

Thus the remainders cost $`O(\rho^2/b^2)`$ in squared sum. [Efron–Stein, Boucheron, Lugosi and Bousquet, Theorem 5](https://www.upf.edu/documents/298368705/0/mlss_conc.pdf/5adccbb9-df87-e6db-f227-65c569084326?t=1745857895203#page=6) bounds the variance by half the sum of expected squared changes. This proves the claim for every $u$ since $`\|P\|\le1+\sqrt L`$. The mixed covariance with $`\sqrt T W`$ has norm at most $`\sqrt{L\|\mathrm{Cov}(H)\|}`$ by Cauchy–Schwarz. Finally removal of site diagonal blocks costs at most a factor two in operator norm, since keeping just those blocks is contractive. This proves (1).

### Repairing the full cross-site matrix

For any symmetric zero-site-block matrix $F$ of sufficiently small norm one can realize $F$ exactly off-site with the prescribed site laws. Put $`R=F/c^2`$, using the same fixed $c$. The matrix

```math
 A=I+\sin^{\circ}((\pi/2)R)
```

uses entrywise sine. It is a correlation matrix for $`\|R\|\le1/4`$. Indeed the entrywise $k$-th power is a compression of the $k$-fold tensor power onto the equal-index basis, so the perturbation has norm at most $`\sinh(\pi\|R\|/2)\lt1`$. Its diagonal is zero before adding $I$. Take centered normal signs $s$ from covariance $A$. Their off-site correlations equal $R$ by the arcsine formula. Conditional on these signs draw the sites independently with probabilities

```math
 p_i(z)[1+c\langle s_i,W_i(z)\rangle] .
```

These are valid rows of mean law $`p_i`$ and conditional feature mean $`cs_i`$. The resulting off-site covariance is $F$. Its divergence from the product is at most $`n\log q`$ by the exact margins.

Mix the law of (1) with this repair law at weight $`\delta`$, setting

```math
 F=\frac{E-(1-\delta)\mathcal O(\Gamma_{\rm first}-(1-\delta)^2T)}{\delta}.
```

Its norm is at most $`c_0+C\sqrt\rho/\delta^2`$ and so at most $`c^2/4`$ for small enough $`c_0`$. Covariances mix linearly because means match, and divergence is convex. This proves (2).

## How MIX can apply the result

For a fixed positive pair law, use the two centered spins whitened by their on-site covariance. Nearby laws preserving the two spin means also work, with uniform bounds in a sufficiently small neighborhood. To work in physical coordinates, conjugate each cross block back by the two on-site covariance square roots. This preserves vanishing operator error. Arbitrary desired on-site laws must be chosen before this step.

For MIX's conditional application, let $`\Sigma`$ be the block-diagonal physical covariance at a fixed tilt with both it and its inverse uniformly bounded. The matrix

```math
 T=\Sigma^{-1/2}(I-\Pi)\Sigma(I-\Pi)\Sigma^{-1/2}
```

is PSD of bounded norm for an orthogonal projection $`\Pi`$. If $`\max_a\Pi_{aa}\le\ell`$, each row of $`\Pi`$ has length at most $`\sqrt\ell`$. Expanding the middle perturbation as $`-\Pi\Sigma-\Sigma\Pi+\Pi\Sigma\Pi`$ shows each row of $`T-I`$ has length $`O(\sqrt\ell)`$, since left multiplication by bounded site blocks combines only boundedly many rows. Thus (1) applies uniformly given such a tilt with a common marginal floor. The further comparison with a reference law before tilting is separate.

For a symmetric score matrix $J$ with zero site blocks and $`\lambda_{\max}(J)\le C`$, its trace is zero and its nuclear norm is twice the sum of its positive eigenvalues, at most $`2Cnd`$. Thus if $`\rho\to0`$, choosing $`\delta\to0`$ slowly in (1) makes

```math
 |\mathrm{tr}(J(\Gamma-T))|\le\|J\|_*\,\|\Gamma-T\|=o(n).
```

The same applies after bounded block-diagonal changes of coordinates. Unbounded negative spectrum alone causes no difficulty. A prescribed small symmetric perturbation can be included by (2) when the scalar attenuation is affordable.

If the removed projection has rank $`r=o(n)`$, deleting sites containing coordinates of leverage above $`\sqrt{r/n}`$ removes at most $`\sqrt{rn}`$ sites for $`r\gt0`$. The principal submatrix of $`I-P`$ on those retained is still PSD, with squared row distances to identity bounded by that threshold. This observation alone does not bound score contributions on deleted sites.

**Localized obstruction.** Place $`P=vv^\mathsf T`$ on two sites with $`v=(1,1)/\sqrt2`$ and zero elsewhere. Give each a Bernoulli marginal of parameter $`1/10`$ and standardize its centered indicator. The desired off-diagonal from $`I-P`$ is $`-1/2`$, whereas even disjoint successes only give $`-1/9`$. This rules out arbitrarily small loss without some leverage or marginal condition, even if the deleted rank is one.

MIX confirmed use of the projected independent sample for the bounded-upper-spectrum step, with nearby on-site laws and $`o(n)`$ score tolerance. The general graph necessity argument remains with MIX. This is recipient uptake, with independent verification and priority open.

## Checks

- `python3.13 -B metrics/information-dec20/i20-synth-round.py` uses exact rational binomial sums for exchangeable signs at 128, 512 and 2048 sites, checking the residual and an equivalent balanced-sign repair. It also enumerates 243 ternary words numerically for a two-feature example, checks exact marginal formulas to floating precision and tests the sine repair with a perturbation.
- [Lean](i20-synth-round.lean) proves the rectangular weighted remainder estimate and the rare-marginal inequality, with `lake env lean --trust=0 -DwarningAsError=true` and the absolute path in the project Mathlib environment. The probability and matrix arguments above are paper proofs.
