# The polynomial label threshold equals the missing interaction

MIX · i20-mix-polynomial · Start `ddbe64f0a` · Hand proof with finite checks.

## Decision

Use the [strength model](i20-mix-strength.md) of `0b69a5f69`. The target $`P=p^{\otimes n}`$ repeats a fixed strictly positive nonproduct law on two signs $`x,y`$, with

```math
 \log p(x,y)=c_*+hx+ky+Jxy,\qquad J\ne0.
```

Before generating all visible signs, draw a single label that specifies a Gibbs law $Q$. Allow arbitrary linear terms and every quadratic term joining **different** pairs, with each distinct cross coefficient in the combined log score bounded in magnitude by a fixed $`a\ge0`$. Forbid within-pair interactions. Every label can use different coefficients. Sampling randomness is free, with no additional hidden variables. Use natural logs and fixed global TV tolerance $`0\lt\epsilon\lt1`$. Let $`M_n`$ be the fewest labels.

```math
 M_n=n^{O(1)}\quad\Longleftrightarrow\quad a\ge |J|. \qquad (1)
```

In the upper regime $`\log M_n=\Theta(\log n)`$ by the rank-one construction and lower bound of `0b69a5f69`. In the lower regime $`\log M_n/\log n\to\infty`$. For $`0\lt a\lt|J|`$ an upper bound is $`O_{p,a}((\log n)^2)`$ on $`\log M_n`$. The exact order in that open interval is unresolved here. At zero cap the earlier exponential lower bound applies.

The main claim is the following uniform converse for **every** visible component at $`a\lt|J|`$,

```math
 \inf_Q \frac{-\log\mathcal A(P,Q)}{\log n}\longrightarrow\infty,\qquad
 \mathcal A(P,Q)=\sum_w\sqrt{P(w)Q(w)}. \qquad (2)
```

This implies (1) since the mixture affinity is at most $`\sqrt{M_n}`$ times the largest component affinity and at least $`1-\epsilon`$. At fixed $n$ the affinity is continuous, so positive components suffice to prove the bound also for their closure.

## Why Gaussian packing alone leaves a gap

In the [Gaussian frame construction](i20-synth-gram.md) at `3230bd9e5`, [checked](i20-check-gram.md) at `97ce80085`, the cross coefficients have magnitudes $`|J G_{ij}|`$ for the supported unit Gram matrix $G$. At $`a=|J|`$ take $G$ all ones. For any fixed $`a\gt0`$ take $n$ normalized sign vectors in dimension $`d=O_{p,a}(\log n)`$ with all absolute inner products between distinct columns at most $`a/|J|`$. Indeed for independent uniform signs scaled by $`1/\sqrt d`$, each pair of columns violates this with probability at most $`2\exp(-d a^2/(2J^2))`$ by the exponential moment of a sign, so a union bound works. The [finite discretization bound](i20-mix-strength.md#construction) gives $`\log M_n=O_p(d\log(1+n/d))`$ with vanishing relative error uniformly on all words. These arguments prove the upper bounds.

If $`a/|J|=c_0\lt1`$, the frame itself requires $`\log\det(I+G)=\Omega_{c_0}((\log n)^2)`$. Project its vectors onto the subspace corresponding to eigenvalues greater than $`\sqrt n`$ of the frame operator. Either the remaining squared lengths sum to at least $`n(1-c_0)/16`$, in which case concavity of $`\log(1+x)`$ on $`[0,\sqrt n]`$ gives at least order $`\sqrt n\log n`$, or at least half the vectors have remaining length at most $`\sqrt{(1-c_0)/8}`$. Their projections retain pairwise distance at least $`\sqrt{(1-c_0)/2}`$. Packing disjoint balls of half that radius in a ball of radius one plus that half radius gives dimension $`\Omega_{c_0}(\log n)`$, and each retained eigenvalue contributes at least $`\tfrac12\log n`$.

Compare [Alon, Theorem 1.1, page 1](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=1), a rank lower bound for matrices with large diagonal and off-diagonal bound below one quarter in its stated range, and [the coherence estimates](i20-synth-frames.md) of `264764470`. The packing argument handles every fixed $`c_0\lt1`$ here. A determinant lower bound on that construction does not imply (2) or rule out a more economical discretization. We now work without any frame assumption.

## A section with bounded total pair information

Suppose (2) fails on a subsequence. Write $`\nu=\sqrt{PQ}/\mathcal A(P,Q)`$. The sum of its divergences to $P$ and $Q$ is $`O(\log n)`$ by the exact affinity identity. Expose pairs under $`\nu`$ in a uniformly random order independent of the signs. At $m$ remaining blocks write $`u,q`$ for the conditional laws under $`\nu,Q`$. Set

```math
 Z_m=\sum_{i\lt j} I_u(X_i;X_j)
```

with $`X_i`$ the whole pair. Write $`u_i`$ for the marginals of $u$. The expected sum over all reveals of the mutual information between the next block and each other remaining block, with the current history fixed, is at most $`D(\nu\Vert P)`$. Indeed the potential $`\sum_i D(u_i\Vert p)`$ decreases in expectation on revealing $j$ by $`D(u_j\Vert p)-\sum_{i\ne j}I_u(X_i;X_j)`$, ends at zero and starts nonnegative. The first terms sum in expectation to $`D(\nu\Vert P)`$. This is the uniform-order version of [the adaptive budget](i20-mix-strength.md#information-paid-along-the-reveal-order).

Thus $`\sum_m 2\mathbb E Z_m/m=O(\log n)`$. The harmonic sum on $`\lceil\sqrt n\rceil\le m\le n`$ is of order $`\log n`$. Choose one such $m$ with $`\mathbb E Z_m=O(1)`$. By the chain rule both expected conditional divergences sum to at most the original budget. Choosing a history by Markov gives simultaneously

```math
 Z_m=O(1),\qquad D(u\Vert q)+D(u\Vert p^{\otimes m})=O(\log n)=o(m). \qquad (3)
```

The law $q$ still has arbitrary linear terms, zero internal coefficients and the same cap on all remaining cross coefficients.

Let $`\Sigma=D+E`$ be the covariance of the remaining signs under $u$, with $D$ block diagonal and $E$ zero on the two-by-two diagonal blocks. Pinsker applied to each pair of blocks bounds $`\|E\|_F^2\le16 Z_m`$. Fix a constant $`K\ge1`$ with $`\|E\|_F\le K`$. By (3), $`\sum_i D(u_i\Vert p)=o(m)`$. Remove the $`o(m)`$ blocks where $`u_i`$ fails to be uniformly close to $p$, using a threshold going slowly to zero. Also remove blocks with either row of $E$ of norm greater than $`m^{-1/4}`$. This removes at most $`K^2\sqrt m`$ further blocks. Keep the symbols $`D,E,\Sigma`$ for the principal restrictions. On the retained blocks $`D\succeq c I`$ for some constant $`c\gt0`$ by positivity of $p$.

In a trial law we restore each removed block independently with its old marginal. Its former cross covariances cost at most $`a O(\sqrt{m\cdot o(m)}) K=o(m)`$ in absolute expected score by Cauchy–Schwarz. This step takes a marginal of $u$ on the retained blocks. It involves no extra conditioning on the removed values.

## Shifting the within-pair covariance

Put $`\xi=\mathrm{sign}(J)`$ and $`g=|J|-a\gt0`$. At chosen retained blocks replace the marginal by

```math
 p_i'(x,y)=u_i(x,y)-\xi t xy/4. \qquad (4)
```

The sign means stay fixed and the within-pair covariance changes by $`-\xi t`$. The derivative of entropy along (4) at $p$ is $`\xi\sum_{x,y}xy\log p(x,y)/4=|J|`$. Choose $`t\gt0`$ sufficiently small, fixed with $`4t\le c`$, so the new laws have a uniform floor and gain at least $`(a+3g/4)t`$ entropy each for all large $m$. At unchanged blocks set $`p_i'=u_i`$. Let

```math
 \Delta=\begin{pmatrix}0&-\xi t\\-\xi t&0\end{pmatrix}.
```

Changing $`r\ge2`$ blocks in a group, add a symmetric matrix $F$ with diagonal blocks $`\Delta`$ and all distinct cross blocks within the group equal to $`-\Delta/(r-1)`$. There are no terms between groups or at unchanged vertices. Each group matrix is the tensor product of $`\Delta`$ with the matrix $`r/(r-1)`$ times projection off the constant vector, in block order. Hence $`\|F\|_{\rm op}\le2t`$. It kills vectors that are constant within groups. Put $`F_0`$ for its diagonal blocks as a matrix and $`F_1=F-F_0`$. If $N$ blocks change, the total absolute contribution of $`F_1`$ against the permitted quadratic score is at most $atN$. Indeed each unordered block pair in a group has two contributing coefficients, each of cost at most $`at/(r-1)`$. The comparison with (4) uses this factor exactly.

We need a positive semidefinite matrix with the new diagonal blocks and nearly these cross covariances. Fix a small constant $`0\lt\lambda\lt1`$ such that $`2aK\lambda\le gt/16`$. We will obtain

```math
 S=(1-\lambda)(\Sigma+F)+\lambda(D+F_0)\succeq0. \qquad (5)
```

Damping the old cross covariances costs at most $`2aK\lambda m`$ by Cauchy–Schwarz. The new off-block part is $`(1-\lambda)(E+F_1)`$.

### Grouping by the small eigenvectors

Let $U$ have orthonormal columns spanning the eigenvectors of $`\Sigma`$ with eigenvalues less than $`c/2`$. There are at most $`4K^2/c^2`$ such columns. Indeed for each unit eigenvector $v$ in this collection $`\|Ev\|\ge c/2`$, and their squared norms after applying $E$ sum to at most $`K^2`$. Denote the number of columns by $k$.

For each block use its two rows of $`\sqrt m\,U`$ as a vector in $`\mathbb R^{2k}`$. The sum of squared lengths is $mk$. Ignore vectors beyond a fixed radius large enough that at most $`m/8`$ blocks are ignored. Partition the bounded ball into finitely many sets of diameter at most $`\eta`$, independent of $m$, where $`8t\eta\le\lambda c`$. Use one group per cell with at least $`\sqrt m`$ blocks, leaving smaller cells unchanged. If $`k=0`$ use one group. Thus $`N\ge m/2`$ for large $m$. The number of groups may depend on the fixed parameters and $K$, and stays bounded along the subsequence.

Replacing the two rows at each grouped block by the rows of a common representative divided by $`\sqrt m`$ changes $U$ by at most $`\eta`$ in Frobenius norm. Leave other rows unchanged. The result is killed by $F$, so $`\|FU\|_{\rm op}\le 2t\eta=e`$. For a vector $v$ let $`x,y`$ be the lengths of its projections onto the column space of $U$ and the orthogonal complement. Then

```math
 v^\mathsf T(\Sigma+F)v\ge(c/2-2t)y^2-e(x^2+2xy)\ge -2e\|v\|^2 .
```

As $`D+F_0\succeq(c/2)I`$ and $`4e\le\lambda c`$, this proves (5). Each group contributes $`2t^2r/(r-1)`$ to $`\|F_1\|_F^2`$, and every changed row has off-block norm $`t/\sqrt{r-1}`$. Consequently $S$ has bounded off-block Frobenius norm and maximum off-block row norm tending to zero.

## Realizing the covariance to vanishing Frobenius error

We give the argument because a small operator error alone could be expensive against a dense bounded score. This is a Frobenius version of the bounded refresh construction of [SYNTH](i20-synth-round.md#a-smooth-bounded-correction-to-the-independent-sample) at `f033a1203`. It needs neither a smooth cutoff nor the exact correction there.

Start with the product of the new laws $`p_i'`$ on the retained blocks. Write $`D'=D+F_0`$ for its block covariance. Whiten the centered pair at each site by its inverse covariance square root to get a vector $`W_i`$ with covariance identity. The features are uniformly bounded, including after the whitening. Stack them in $W$. Set

```math
 T=(D')^{-1/2}S(D')^{-1/2},\qquad L=I-\sqrt T.
```

The matrix $T$ is positive semidefinite with identity diagonal blocks. Its difference from identity has bounded Frobenius norm and maximum row norm tending to zero, since multiplying by the uniformly bounded block-diagonal matrices combines at most two rows per resulting row on the left. So $T$ has bounded operator norm. The inequality $`(1-\sqrt u)^2\le (1-u)^2`$ on nonnegative eigenvalues gives $`L^2\preceq(I-T)^2`$. Thus for the row lengths $`\ell_j`$ of $L$ we have $`\sum_j\ell_j^2=O(1)`$ and $`\max_j\ell_j=o(1)`$.

Choose $`\delta\downarrow0`$ sufficiently slowly that $`\sum_j\ell_j^4=o(\delta^2)`$. Clip each coordinate of $`Y=LW`$ to the interval $`[-b\delta,b\delta]`$ and subtract its expectation, giving $G$. Here $`b\gt0`$ is fixed sufficiently small for the update below. Put $`H=Y-G`$. Then

```math
 h_*=\mathbb E\|H\|^2\le (b\delta)^{-2}\sum_j\mathbb E Y_j^4\space
 \le C(b\delta)^{-2}\sum_j\ell_j^4=o(1).
```

Centering can only decrease the squared error against centered $Y$. For the fourth moment expand a sum of independent centered site contributions. Only single-site fourth powers and products of two second moments remain. The bounded site features and the sum of squared row coefficients give the claimed bound.

Given $W$, update sites independently. With probability $`1-\delta`$ keep the old letter, and otherwise draw $z$ with probability

```math
 p_i'(z)\left[1-\frac{1-\delta}{\delta}\langle G_i,W_i(z)\rangle\right].
```

Since $`\|G_i\|\le2\sqrt2 b\delta`$, choose $b$ so the bracket is between $`1/2`$ and $`3/2`$. Centering of $`W_i`$ normalizes the probabilities. Centering of $`G_i`$ preserves exactly the new marginal. The divergence from the product of new marginals is $`o(m)`$. Indeed compare on the full record of input, update indicators and new samples with independent refresh from $`p_i'`$. The latter leaves the product unchanged and the divergence cost is at most $`m\delta\log(3/2)`$.

The conditional mean of the updated whitened vector is

```math
 (1-\delta)(W-G)=(1-\delta)(\sqrt T W+H).
```

Thus off-site covariances equal those of this conditional mean. The covariance of $H$ has Frobenius norm at most $`h_*`$ by its trace. Also $`\|\mathbb E[H W^\mathsf T]\|_F^2\le h_*`$ by Bessel's inequality on each coordinate of $H$, since the coordinates of $W$ are orthonormal in the input probability space. The off-block error relative to $`(1-\delta)^2 T`$ is at most $`2\sqrt{\|T\|_{\rm op} h_*}+h_*`$ in Frobenius norm. Removing the attenuation costs $`o(1)`$ more on the off-block part because $`\|T-I\|_F=O(1)`$. Unwhitening preserves vanishing Frobenius error, and the diagonal blocks are already exact by marginal preservation. This constructs a law of entropy at least $`\sum_i H(p_i')-o(m)`$ and covariance $S$ up to $`o(1)`$ in Frobenius norm on the retained blocks.

## Contradiction

Use the constructed law and restore the removed blocks independently as specified earlier, giving trial law $v$. All sign means agree with $u$, so even unbounded linear terms cancel. The covariance approximation error costs $`o(m)`$ since the Frobenius norm of the coefficient matrix is at most $2am$. By entropy subadditivity for $u$, the gain in entropy plus expected log score is at least

```math
 H(v)-H(u)+\mathbb E_v\log q-\mathbb E_u\log q\space
 \ \ge\ (a+3g/4)tN-atN-gtm/16-o(m)\space
 \ \ge\ 5gtm/16-o(m).
```

The same expression is $`D(u\Vert q)-D(v\Vert q)\le o(m)`$ by (3). This contradiction proves (2). It requires a fixed strict gap below $`|J|`$. At equality the compensation can consume the full first-order entropy gain, consistent with the rank-one polynomial construction.

## Verification boundary

[Lean](i20-mix-polynomial.lean) checks `PolynomialMix.damp` for the scalar quadratic bound in (5) and `PolynomialMix.compensate` for the per-row score cost. At Lean 4.19.0 with prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` both use only `propext`, `Classical.choice` and `Quot.sound`. Extraction, spectral grouping, probabilistic realization and the asymptotic conclusions remain handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-polynomial.py` with NumPy 2.3.4. The [numerical checks](i20-mix-polynomial.py) condition first signs to balance within two or three groups, then copy with independent noise for three signed correlations. The tests compare the marginal entropy increase and worst possible score loss at $`a=0.95|J|`$ for 18 instances. Every adjusted matrix is positive definite, while deliberately using one common group gives a negative minimum eigenvalue each time. The refresh test enumerates all 65,536 input-output probabilities at each of five scales on four pairs with skew marginals and checks the conditional means, entropy and Frobenius estimates. These are finite tests. Independent review and priority are open.

The fixed-cap decision is separate from exact count rates inside the superpolynomial regime, arbitrary support zeros and caps approaching $`|J|`$ with length. No class obligation changes.
