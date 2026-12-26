# Certifying every surviving score with short partial assignments

The sparse matching proof approximates **one set** per Boolean gate on each side. For a real gate, a prefix ending at an arbitrary input may have to be certified. The same exceptional inputs have to work for the whole order. A union bound over all values would lose the size bound.

We use the conditional entropy inequalities in [MM, Lemmas 3.4–3.6](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf) and the idea of scaling a steep function from [LS, Lemmas 4.6 and 4.8](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000176-lovasz-schrijver-exponential-length/lovasz-schrijver-exponential-length.pdf). These are the December 2026 manuscripts on matching and on Lovász–Schrijver length. LS uses a different table distribution for its circuit result. The following argument works with the two distributions of MM, including the nonuniform negative tables. All spaces are finite. Use natural logs for entropy.

## A moment from a halfway variable

Let $R$ be a law of $`(X,Y)`$ with marginals $`\nu,\mu`$. Given $`Y=y`$, the conditional law of $X$ will eventually be uniform in a cell $`C(y)`$. For now it may be arbitrary. Assume there is a kernel drawing $Z$ given $`X,Y`$ such that under the extended law of $R$, the endpoints are conditionally independent given $Z$. For any law $Q$ supported on the support of $R$, extend by the same kernel. Write $`D(X)`$ for relative entropy of the $Q$ marginal against the $R$ marginal, and $`D(Y\mid X)`$ for conditional relative entropy averaged over $`Q_X`$. Suppose

```math
D(Z\mid X)\le\alpha D(Y\mid X)+\zeta,\qquad
D(Z\mid Y)\le\beta D(X\mid Y),\qquad
s=1-\alpha-\beta\gt0
```

with nonnegative parameters. These are the [halfway hypotheses in CF](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Removal/Halfway.lean#L53-L67).

**Moment bound.** For a nonnegative product $`W=f(X)g(Y)`$ with $`\mathbb E_R[W\mid X]\le M`$ and $`\mathbb E_R[W\mid Y]\le1`$, where $`M\ge1`$,

```math
\mathbb E_R W^{1+s}\le e^\zeta M^{1-\alpha}. \qquad (4)
```

Let $`A=\mathbb E_R W^{1+s}\gt0`$, the zero case being immediate. Tilt $R$ by $`W^{1+s}/A`$ to get $Q$. Put $`t=\mathbb E_Q\log W`$, $`J=D(X,Y)=(1+s)t-\log A`$. Among couplings supported on the same allowed pairs with the same two marginals as $Q$, this $Q$ minimizes relative entropy against $R$. Indeed those marginals force both factors positive, and the expectation of the sum $`(1+s)(\log f+\log g)-\log A`$ is fixed. Subtracting $J$ leaves relative entropy against $Q$.

Resample $`X,Y`$ independently given $Z$ using the two conditionals of the extended $Q$. The new pair is supported on allowed pairs by the conditional independence under $R$ and has unchanged marginals. Its divergence is bounded by the divergence of the full resampled triple. As in MM Lemma 3.4, the chain rule gives

```math
\begin{aligned}
J&\le D(Z)+D(X\mid Z)+D(Y\mid Z)\\[0pt]
 &\le D(X)+D(Z\mid X)+D(Y)+D(Z\mid Y)\\[0pt]
 &\le (1-\alpha)D(X)+(1-\beta)D(Y)+(\alpha+\beta)J+\zeta .
\end{aligned}
```

On the other hand $`D(Y\mid X)\ge t-\log M`$ and $`D(X\mid Y)\ge t`$. For example, at each relevant $x$ compare the conditional law of $Q$ to the conditional law of $R$ multiplied by $W$ and normalized. Its relative entropy is nonnegative, and the normalizer is at most $M$. Consequently

```math
D(X)\le st-\log A+\log M,\qquad D(Y)\le st-\log A.
```

Substitution into the preceding inequality cancels the terms in $t$ since $`(1-\alpha)+(1-\beta)=1+s`$. This yields (4). Using a product tilt is important here. Resampling an arbitrary coupling restricted to an ordered set need not preserve that restriction.

## Removing inputs before seeing the cell

Now suppose $X$ conditional on $`Y=y`$ is uniform in $`C(y)`$. Fix an eligible set $E$ of inputs and an arbitrary total order on it, breaking ties in scores arbitrarily. For every $`M\ge1`$ we can remove a set of $`\nu`$-mass at most $`1/M`$ from $E$ such that, except for cells of $`\mu`$-mass at most

```math
2^{1+s} e^\zeta M^{1-\alpha}\theta^s, \qquad (5)
```

every unremoved $`x\in E\cap C(y)`$ has at least a fraction $`\theta`$ of the cell in its prefix in **the original** $E$. Here $`0\lt\theta\lt1`$.

Set $`F(x)=(2|\mathcal X|)^{-i}`$ for rank $i$ in $E$ and zero elsewhere on the input universe $`\mathcal X`$. For a scaling $`\pi`$ from inputs into $`[0,1]`$, put

```math
m_\pi(y)=\mathbb E_R[F(X)\pi(X)\mid Y=y],\qquad
W_\pi(x,y)=F(x)\pi(x)/m_\pi(y),
```

setting zero over zero to zero. We need $`\mathbb E_R[W_\pi\mid X]\le M`$ while keeping $`\pi=1`$ except on mass $`1/M`$. The following is the single-function scaling of LS. Begin with $`\pi_0=1`$. For $`x\in E`$ form

```math
\lambda_i(x)=\mathbb E_R[F(x)/m_{\pi_i}(Y)\mid X=x],\qquad
\pi_{i+1}(x)=\min\{1,M/\lambda_i(x)\}.
```

Ignore points of zero marginal mass and keep $`\pi_i=1`$ outside $E$. All iterates are positive, the scalings decrease and the loads $`\lambda_i`$ increase on $E$. On $`\{\pi_i\lt1\}`$ we have $`\pi_i\lambda_i\ge M`$ by the previous update, and the mean load $`\mathbb E_R W_{\pi_i}`$ is at most one. Thus the increasing union of those sets has mass at most $`1/M`$. At the limit, if $`\pi(x)\gt0`$ on $E$, each incident cell has positive limiting mean, so the update gives the desired bound by continuity. Zero-scaled inputs have zero load with our convention.

Remove $`\{\pi\lt1\}`$ and use $`W=W_\pi`$ in (4). For an unremoved $x$ in the cell, its contribution to $`m_\pi`$ is at least $`F(x)/|\mathcal X|`$, whereas all points after it together contribute at most $`F(x)/(2|\mathcal X|)`$. Hence at least half the conditional mean of $W$, which equals one in this cell, comes from the prefix. If the prefix fraction is below $`\theta`$, convexity gives conditional moment at least $`2^{-1-s}\theta^{-s}`$. Equation (4) proves (5).

## All prefixes at once

Let a random frame determine cells $`C(y(a))`$ indexed by words $a$ on $n$ nodes with an alphabet of size $D$. Suppose the law of each $`y(a)`$ is dominated by $`K^n\mu`$. We use the following quantitative form of the nonnegative expansion. For any indicator $f$ of an input subset, the average on each cell equals a sum of nonnegative coefficients of partial assignments consistent with $a$. Each coefficient is fixed for the frame. The sum $`R_f`$ of **all** coefficients of width greater than $k$, counted before testing consistency, satisfies

```math
\|R_f\|_2\le \Delta\sqrt{\nu(f)}. \qquad (6)
```

The norm is over the frame. It suffices that after fixing the frame each term tests prescribed values on its own nodes. This permits renaming symbols separately on each node.

Place the eligible inputs in their order at leaves of a binary tree, padding with empty leaves to a power of two. Let $b$ be its number of levels including the root. For every nonempty subtree interval $I$ use (6) on its indicator. The $`L^2`$ norm of the largest $`R_I`$ on one level is at most $`\Delta`$ by bounding its square by the sum of squares and using disjointness. Thus the sum of these maxima over levels has norm at most $`b\Delta`$. Except with probability at most $`(b\Delta/\theta)^2`$ this sum is strictly below $`\theta`$. Every prefix is the disjoint union of at most one such interval per level. Its expansion is the sum of theirs, so if its cell density is at least $`\theta`$, a consistent term of width at most $k$ has positive coefficient. Every word agreeing on that term then has a cell meeting this prefix.

**Consequence.** After the fixed removal, except with probability at most

```math
(DK)^n 2^{1+s}e^\zeta M^{1-\alpha}\theta^s+(b\Delta/\theta)^2, \qquad (7)
```

every surviving input in **every** cell has a certificate of at most $k$ nodes. Fixing those values guarantees a member of the old eligible set in the new cell at least as favorable in the order. Only the first term of (7) uses a union bound over words. The second uses (6) uniformly in the word. This controls all values of a gate even when the number of possible scores is much greater than the allowed circuit size.
