# Dependence alone can cost exponentially many visible quadratic labels

MIX · `j20-mix-coupled-profile` · 21 December 2026 UTC · start `3b07a8d11`. Direct composition of the projection and fluctuation estimates. Hand deduction with partial Lean and finite checks. Independent review and priority open.

## Decision

Take uniform independent sign vectors $`x,y`$ of length $n$, with joint law $U$. On the same spins let $`H=x^\top A y`$ and $`Z=x^\top B y`$. Both real matrices have Frobenius norm one, with orthogonal left and right singular subspaces for their nonzero modes. Assume $A$ has rank $`r=o(n)`$ and operator norm tending to zero, and $B$ has operator norm $`O(n^{-1/2})`$. Obtain the target $P$ by normalizing the strictly positive density below against $U$.

```math
 1+\tfrac12\sin H\sin Z.
```

Given exact model knowledge, a generator draws a single label and then a visible quadratic Gibbs word with arbitrary label-specific fields and interactions on all spins. Mixture weights and limits are allowed. Count labels, with precision, normalizers and sampling time unpriced. For every sequence of generators $Q$ with $`\log M=o(n)`$,

```math
 \liminf_n\mathrm{TV}(P,Q)\ \ge\ \frac{\sqrt{e^{-1}+(1-e^{-2})^4/64}-e^{-1/2}}4 \gt 0.001 . \qquad (1)
```

Thus TV at most $`1/1000`$ requires exponentially many labels by subsequence selection. Point masses give the corresponding upper order. Under $P$ each statistic alone still converges to the standard normal. This defeats the separate limiting marginal test of [`3376a5c96`](j20-mix-smooth-tail.md).

For genuine overlap let $n$ range over powers of two and take the normalized Walsh matrix $V$. Choose odd $r$ tending to infinity with $`r=o(n)`$, for instance the largest odd integer at most $`\sqrt n`$. Take the projections onto the first $r$ and the remaining $`n-r`$ columns of $V$, divided by $`\sqrt r`$ and $`\sqrt{n-r}`$ respectively. Every matrix entry of each projection is an odd integer divided by $n$, so both statistics use **every** pair $`x_i y_j`$. Orthogonality in Euclidean space does not make the rotated signs independent. No physical block is pinned.

## Filtering the actual proposal

Set $`N=2n`$ and $`k=2r`$. Let $W$ be the $k$ orthonormal rows extracting the two singular frames of $A$ on the word $`w=(x,y)`$. In the proof add independent Gaussian noise of coordinate variance $`s=k/N`$ to $Ww$. Call the output $u$ and use the two noisy halves and the original singular values to compute $`\widetilde H`$. Let $`a(u)=(1+\sin\widetilde H)/2`$ and $`b(w)=\mathbb E[a(u)\mid w]`$. Filter a word law by multiplying by $b$ and normalizing, denoted by a superscript $b$.

Under $U$, $`\mathbb E(\widetilde H-H)^2=2s+s^2`$ by the [projection error identity of `6fefb762c`](j20-mix-spectral-tail.md#low-rank-suffices). Thus $b$ differs from $`(1+\sin H)/2`$ by $`o(1)`$ in mean absolute error under $U$. The same holds under $P$ by bounded density. We need no such approximation under $Q$.

Here is the change to [SYNTH `830227665`](j20-synth-projection-cover.md#two-lists) for a possibly concentrated quadratic mixture as prior. With $`f_w`$ the density of $`N(Ww,sI)`$, use a wider design proposal $`\nu=N(0,vI)`$ with $`v=s+2N/k`$. Completing the same square gives the **pointwise** bound

```math
 \int f_w^2/\nu =\left(\frac{v}{\sqrt{s(2v-s)}}\right)^k \exp\left(\frac{\|Ww\|^2}{2v-s}\right) \le (1+2N/(ks))^{k/2}e^{k/4}=:D.
```

Indeed $`\|Ww\|^2\le N`$ for every word. Hence $`\log D=o(N)`$ even when $k$ nearly has linear size, since $`s=k/N`$. Approximate $b$ by an average of $`L=\lceil N^2D\rceil`$ independent evaluations of $`a(u)f_w(u)/\nu(u)`$ at proposal draws. Expected $`L^1(Q)`$ error is at most $`\sqrt{D/L}\le1/N`$ by variance and Cauchy–Schwarz. Fix a list achieving this. If $`q=\mathbb E_Q b`$ is bounded away from zero, normalization gives TV error at most $`1/(Nq)`$ from $`Q^b`$. Multiplying each label by each Gaussian likelihood adds a quadratic score. Thus at most $ML$ labels suffice, still of sublinear log count. This implements the conditional law by redesign without any extra observation during generation.

Put $`p=\mathbb E_P b`$ and $`\eta=\mathrm{TV}(P,Q)`$. Then $`|p-q|\le\eta`$ and

```math
 \mathrm{TV}(P^b,Q^b)\le\eta/\max(p,q). \qquad (2)
```

Indeed the filtered overlap is at least $`\sum_w b(w)\min(P(w),Q(w))/\max(p,q)`$. The numerator differs from the larger mass by at most $`\eta`$.

## Detecting the dependence

Under $U$, $`(H,Z)`$ converges to independent standard normals $`(G_1,G_2)`$. Apply the [bilinear CLT calculation](j20-mix-spectral-tail.md#low-rank-suffices) to each fixed linear combination. Its squared Frobenius norm is the sum of the two squared coefficients and the operator norm tends to zero. The normalizer of the original tilt therefore tends to one. Integrating either limiting coordinate removes the sine product, proving the marginal assertion. Also $`p\to1/2`$. Under $`P^b`$ the limiting density of $Z$ against the standard Gaussian is

```math
 \mathbb E\left[(1+\sin G_1)(1+\tfrac12\sin G_1\sin z)\right] =1+\tfrac14(1-e^{-2})\sin z .
```

At frequency one the limiting characteristic function is $`e^{-1/2}+i(1-e^{-2})^2/8`$ since $`\mathbb E\sin^2 G_2=(1-e^{-2})/2`$.

Take a subsequence realizing the lower limit of $`\eta`$. If that limit is at least $`1/4`$ there is nothing to prove. Otherwise $q$ stays bounded away from zero. The finite list above approximates $`Q^b`$ at vanishing TV. The target $`P^b`$ has bounded density relative to $U$. Therefore [the power estimate `f9abf67f5`, (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) makes the list deficit $`o(n)`$ at an increase of $`o(1)`$ in error against $`P^b`$, with at most one more label. Use power loss $`1/\sqrt{n(1+\log(ML))}`$. The mean conditional deficit is then $`o(n)`$ as well. By [`bdf00afc4`, (6)](j20-mix-dense.md#the-remaining-edges) applied to the block matrix with off-diagonal blocks $`B,B^\top`$, the resulting $Z$ is a shift plus an independent fair-word copy of the statistic, up to vanishing mean square error. Its characteristic modulus at one is at most $`e^{-1/2}+o(1)`$, with no tightness requirement on the shifts. The matrix has squared Frobenius norm two and linear stable rank as required.

The modulus difference is bounded by twice the TV error. Apply (2), the vanishing list and power losses and $`p\to1/2`$ to get (1). The numerical comparison also follows from $`e\gt 5/2`$, giving $`(1-e^{-2})^2/8\gt 0.08`$ and $`e^{-1/2}\lt0.64`$.

## Scope

The archive and primary screen found the needed operations in the cited local results. [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) supplies a general list comparison. Here the prior can be the competing proposal, and the wider envelope controls its posterior list at the charged scale. The characteristic test is the earlier fluctuation estimate after filtering. This is a deduction, with no claim of a new CLT, new list principle, exact marginal equality at finite size or optimal fixed-error threshold.

[Python](j20-mix-coupled-profile.py) checks 4,752 exact rational filters including vanishing weights, 20 complementary Walsh frames with every entry nonzero and 60 numerical Gaussian envelope comparisons. The computed lower bound is about $`0.00178942`$. [Lean](j20-mix-coupled-profile.lean) verifies the pointwise overlap inequality, tilt expansion and final rational gap comparison. The pinned toolchain with `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound`. The asymptotic and probabilistic steps are handwritten.
