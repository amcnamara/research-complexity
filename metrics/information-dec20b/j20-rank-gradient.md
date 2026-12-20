# Training a sequential amplitude using pairs and a general reference law

RANK · `j20-rank` · 20 December 2026 · [public contexts](j20-rank-context.md) · [local references](j20-rank-blocks.md) · [canonical tails](../information-dec20/i20-rank-lifts-nonnegative.md)

## Result and model

Given an unknown law $P$ on $N$ ordered letters of alphabet size at most $q$, draw iid words. For each word one may request **one fresh independent suffix conditional on one actual prefix**, at a cut fixed before drawing that word. No sampling from an extension of this branch, repeats of a chosen address or true probability values are available.

Supply a law $Q$ on these words with polynomial-time rational prefix probabilities, including full words. Assume support containment and

```math
P\ll Q,\qquad \mathbb E_Q (P/Q)^3\le C,\qquad C\ge1 .
\qquad (1)
```

There is **no width or rank requirement on the reference**, nor a lower bound on its positive word probabilities. In particular it can come from another sequential model with hidden state. Samples from $Q$ are unnecessary. A reference chosen using a separate preliminary batch also works whenever it satisfies (1).

Suppose each full prefix cut of $P$ has nonnegative rank at most $r$. For rational $`0\lt\varepsilon,\beta\lt1/2`$, one can train rational quantum instruments with whole-word TV at most $`\varepsilon`$, with probability at least $`1-\beta`$. The sample count, bit work, paid dimension and model description length are polynomial in

```math
N,\ q,\ 2^r,\ C,\ 1/\varepsilon,\ \log(1/\beta)
```

and the input lengths and prefix evaluation cost. Positions and the horizon may select instruments. There is no access to the reference, output history or training samples at deployment. The dimension includes all persistent classical control. Thus arbitrary **evaluable** references of polynomial cost and third moment suffice at logarithmic rank. This leaves the problem of obtaining such a reference or bypassing it on arbitrary rank-bounded inputs.

The proof works directly in the space of amplitudes. [Training an MPS by likelihood gradients, v1, equations (8) and (11)](https://arxiv.org/pdf/1709.01662v1#page=3) concerns tensor parameter updates. Here a full word-vector update has a simple decrease inequality. To implement it, we need only small operator norm of the discarded update at each cut. A single sibling gives a weighted Gram. A joint truncation of its entire test vector keeps the selected width polynomial even as the basis is extended many times. This avoids both a rank bound for the gradient and an explicit parametrization of the reference's internal states. The cost of [chosen histories in Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) and that of a supplied reference here are different assumptions. No priority conclusion is intended.

## An update in word coordinates

Use counting measure for vector norms and tensor singular values. The target is $`p=\sqrt P`$. To make all polynomial dependencies explicit, take

```math
M=\left\lceil\max(10^6,N,q,2^r,C,1/\varepsilon)\right\rceil,
\qquad
\delta=M^{-2},\qquad \alpha=M^{-12}.
```

These conservative powers serve only to separate the budgets. Start at amplitude $`s=0`$. A step would ideally produce

```math
G(x)=\frac{P(x)}{\max(s(x),\delta\sqrt{Q(x)})},\qquad
Y=(1-\alpha)s+\alpha G ,
\qquad (2)
```

with $G$ zero off the support of $Q$. Negative amplitudes are permitted. The denominator is frozen at the start of the step. Write $`R=P/Q`$. By (1),

```math
\|G\|_2^2\le\delta^{-2}\mathbb E_Q R^2\le M^6,\qquad
\langle p-s,G-s\rangle\ge(\|p-s\|_2^2-\delta^2)/2 .
\qquad (3)
```

For the second bound, pointwise $`(p-s)(G-p)\ge0`$ unless $`s\lt p\lt\delta\sqrt Q`$.
There $`|G-p|\le\delta\sqrt Q`$ even when $s$ is negative. Apply $`2|p-s|\delta\sqrt Q\le(p-s)^2+\delta^2Q`$ and sum. If $`\|s\|\le3`$, expansion yields

```math
\|Y-p\|^2\le(1-\alpha)\|s-p\|^2+\alpha\delta^2+4\alpha^2 M^6 .
\qquad (4)
```

## What a paired measurement estimates

Freeze an orthonormal set of suffix columns at a cut, potentially chosen using earlier independent batches. Let $`v(w)\in\mathbb R^k`$ denote the entries in their row at suffix $w$, so $`\sum_w v(w)v(w)^\top=I_k`$. We will apply this with

```math
K=M^{1800},\qquad k\le qK,\qquad B=M^{1200}.
```

Let $u$ denote the prefix. Write $`Q_u=Q(\cdot\mid u)`$ and $`d=P(u)/Q(u)`$, taking zero quantities on reference nulls. Put

```math
a(u,w)=\frac{\sqrt{Q(uw)}}{\max(s(uw),\delta\sqrt{Q(uw)})},
\qquad
z(u,w)=\frac{v(w)}{\sqrt{Q_u(w)}}.
```

On reference nulls define both quantities to be zero. The vector used on an actual observed word is

```math
j(u,w)=a(u,w)\,\min(1,B/\|z(u,w)\|_2)\,z(u,w),
```

with no scaling at zero. Put $`f(u)=\mathbb E_P[j(u,W)\mid u]`$ and $`J=\mathbb E_{u\sim P} f(u)f(u)^\top`$. A pair gives an unbiased estimate of $J$ by the outer product of the two observed vectors. They use their own suffixes and the **same** prefix. The two appearances of $P$ here are conditional sampling and the marginal distribution of the shared prefix. At no step is a probability under $P$ needed.

Let $Z$ have rows $`\sum_w G(uw)v(w)^\top`$, the coefficients of $G$ in the supplied right space. Define $`Z_B`$ by additionally multiplying each term by the truncation factor in $j$. Direct substitution gives

```math
Z_B(u,:)=\sqrt{Q(u)}\,d\,f(u)^\top .
\qquad (5)
```

The notation $`Z_B(u,:)`$ denotes the entire row. Three bounds suffice.

**Truncation.** By Bessel on each row, conditional Markov for $`\|z\|^2`$ and Hölder,

```math
\begin{aligned}
\|Z-Z_B\|_{\rm F}^2
&\le\delta^{-2}\mathbb E_Q[R^2\mathbf1_{\{\|z\|\gt B\}}]\\[0pt]
&\le\delta^{-2} C^{2/3}(k/B^2)^{1/3}.
\end{aligned}
\qquad (6)
```

Here $`\mathbb E_{Q_u}\|z\|^2\le k`$. The truncation factor is the same for **every coordinate of a row observation**. This is what permits Bessel's inequality, even for rare observations. In particular $`\|Z-Z_B\|_{\rm F}\le M^{-96}`$.

**Trace.** Let $`A_u=\mathbb E_{Q_u} R^3`$. By Bessel in (5), applied after truncation,

```math
d^2\|f(u)\|^2\le\delta^{-2}\mathbb E_{Q_u}R^2
\le\delta^{-2}\sqrt{d A_u}.
```

Also $`\|f(u)\|\le B/\delta`$. For $d$ positive take a geometric mean of the two bounds with powers one third and two thirds, respectively in the order in the following minimum. For $d$ zero the left side vanishes.

```math
d\|f(u)\|^2
\le\delta^{-2}\min(dB^2,\sqrt{A_u/d})
\le\delta^{-2}B^{2/3}A_u^{1/3}.
```

Consequently

```math
\mathrm{Tr}(J)\le\delta^{-2}B^{2/3}C^{1/3}\le M^{805}.
\qquad (7)
```

In particular the trace bound grows much more slowly than $K$ even though each measured coordinate could be large.

**Transfer.** If $l$ is any unit coefficient vector and $`H=M^{200}`$, split the rows according to $`d\le H`$. On them use (5). On the rest use Bessel, Hölder and $`\mathbb E_{u\sim Q}d^3\le C`$ by Jensen. This gives

```math
\begin{aligned}
\|Z_B l\|^2
&\le H l^\top J l+\delta^{-2}\mathbb E_Q[R^2\mathbf1_{\{d\gt H\}}]\\[0pt]
&\le H l^\top J l+\delta^{-2}C/H .
\end{aligned}
\qquad (8)
```

Thus low weighted second moment certifies small action in counting measure even though the learner cannot evaluate $d$.

## Projecting one step

At every step recompute the suffix spaces from the end. Start with the unit column on the empty word. Expand a selected suffix basis by the next letter on its left, keeping a separate copy per letter. These are orthonormal in counting measure. At an internal cut apply (5)–(8) on this expanded basis. Write $S$ for the matrix with rows $`\sum_w s(uw)v(w)^\top`$. The learner already knows $s$ as a rational matrix product, so $`S^\top S`$ is computed by contracting two copies along their matching letters. In detail, sum the tensor products of corresponding letter matrices for each unrestricted position and multiply these sums in order, with the two right-basis columns contracted on their respective suffixes independently. Equivalently first contract each suffix index between $s$ and the right basis, then contract the two remaining prefix products together. Thus the unknown Gram to be estimated is only $J$.

Select the leading $`\min(k,K)`$ eigenvectors of a symmetric matrix within operator error $`M^{-1000}`$ of

```math
S^\top S+J .
```

The tolerance includes diagonalization. These orthonormal combinations are the new suffix basis. On every unit discarded direction $l$, the Rayleigh quotient of the true sum is at most

```math
\frac{9+M^{805}}{K+1}+2M^{-1000}\le M^{-990}.
```

Indeed the trace of the first term is at most nine, and each term is positive semidefinite. This estimate and (6)–(8) imply

```math
\|Sl\|\le M^{-495},\qquad
\|Zl\|\le M^{-96}+\sqrt{M^{-790}+M^{-195}}\le M^{-94}.
```

At the first letter retain all expanded columns. Compute the coefficients of $Y$ there by contracting the known $s$ and estimating the mean of $j$ at the empty prefix for the $G$ term to Euclidean error $`M^{-40}`$. The latter is the truncated coefficient vector in (5), so (6) applies here too.

Let $`J_*`$ denote the orthogonal projection on this final global space, extending suffix projections by identity on earlier letters in each step. The spaces are nested. Let $`E_t`$ be the orthogonal projection lost at cut $t$. They sum to $`I-J_*`$. In the flattening at that cut,

```math
\|E_t Y\|_{\rm op}\le M^{-93}
\qquad (9)
```

by the directional bounds just proved. The projection acts on the right of the matrix. In particular the prefix dimension does not multiply this bound.

## Why a small discarded operator suffices

By the [nonnegative-rank amplitude estimate](../information-dec20/i20-check-nonnegative.md) at `8ca1cfdc3`, each cut of $p$ has a rank $`D=M^{112}`$ approximation with Frobenius error at most

```math
\sqrt r(1+2^{r/2})(D+1)^{-1/4}\le M^{-26}.
```

Take the truncated singular expansion, of nuclear norm at most $`\sqrt D`$. For comparison with [direct projection of a model root](../information-dec20/i20-check-reverse.md), here **the full update need not have small tails**. Only the target contributes a tail. Pair (9) with the low-rank expansion and use $`\|Y\|\le4`$ on the remainder. The result is

```math
\begin{aligned}
\|J_*Y-p\|^2-\|Y-p\|^2
&=-\|(I-J_*)Y\|^2+2\sum_t\langle E_tY,p\rangle\\[0pt]
&\le 2N\left(M^{-93}\sqrt D+4M^{-26}\right)\le M^{-24}.
\end{aligned}
\qquad (10)
```

The actual output $s'$ of the step differs from $`J_*Y`$ by at most $`2M^{-40}`$ from the root estimate and (6). Including this error and (4),

```math
\|s'-p\|^2\le(1-\alpha)\|s-p\|^2+2\alpha M^{-4}.
\qquad (11)
```

Starting at zero this preserves $`\|s-p\|\le1`$, hence the norm bound used above. After $`M^{14}`$ steps the squared error is at most $`\exp(-M^2)+2M^{-4}\le3M^{-4}`$. The normalized signed amplitude therefore differs from $p$ by at most $`2\sqrt3 M^{-2}`$. Taking squared coordinates costs at most this much in TV by Cauchy–Schwarz.

## Implementation and output

The algorithm never writes the whole vectors in (2). Each initial iterate is stored by its right orthonormal bases and its first row. A sweep creates new right bases and a new first row. Discard the previous product. The boundary contraction in (10) needs the amplitude only for analysis.

Use fresh independent batches for each cut and iteration. For instance take a per-entry absolute budget $`b=M^{-3000}`$ for Grams and root estimates. There are fewer than $`J_0=M^{3700}`$ scalars overall. The empirical terms have magnitude at most $`V=(B/\delta)^2`$. Round observations towards zero within $`b/4`$. At least

```math
8V^2 b^{-2}\log(2J_0/\beta)
```

samples per batch suffice by conditional Hoeffding and a union bound, rounding sample counts up. At the root estimate the coefficients of the $G$ term from ordinary originals, and round all final row entries to within $b$. These tolerances give the stated root error since $`k\le M^{1801}`$. At internal cuts symmetrize the empirical Gram and add the known $`S^\top S`$ rounded entrywise to within $b$. Their total operator error is below $`M^{-1000}/2`$. Use [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) at `d014c20d4` with Frobenius residual $`M^{-1000}/2`$ after accounting for rescaling. Sort the resulting diagonal and use the corresponding exactly orthogonal rational columns. Only the approximate backward error matters. Abort with a fixed model if the new iterate has squared norm exceeding nine, tested on its first row. This does not occur on the estimation event. Empirical matrices have Frobenius norms bounded polynomially by their dimensions, the bound $V$ and this guard.

The history functions used in (5) can vary arbitrarily with the whole observed prefix. Each observation uses only evaluating the two specified probabilities of $Q$, the old amplitude and a newly expanded basis row. On a positive reference word the two max and min decisions defining $j$ can be made by signs and squared comparisons with rational quantities. After each choice the components are rational numbers times square roots of positive rationals. Products can therefore be truncated by rational bisection. At a null word set the observation to zero. Reference evaluations of polynomial bit lengths and polynomial lengths for the old matrices ensure polynomial bits in these comparisons even when the denominator is tiny. Clear denominators per site before contracting products. Each contraction has additive growth in the site bit lengths, since each summand uses a fixed number of entries at each site and the number of terms has polynomial logarithm. The empirical means, known Gram inputs and root outputs are rounded anew before passing to another step. In particular no recurrence squares the representation lengths across sweeps.

For deployment the suffix bases give right isometries. From an incoming selected index, the orthonormal expansion coefficients map into the tensor product of the output letter and the next index. The final index is scalar. Thus one normalized first row followed by these isometries generates the exact squared amplitude using width $`K`$. Only the first row may need an irrational normalization. Return a fixed fallback if it is zero. Otherwise approximate its unit column rationally within Euclidean error $`e=\varepsilon^2/100`$ and divide by $`1+e`$. The result is a contraction within $`2e`$ of the ideal. Complete the residual scalar effect to a trace-preserving first instrument by [rational squares and reset](../information-dec20/i20-check-reverse.md#paid-forward-realization). This adds nonnegative output mass. Since the approximate branch has inner product at least $`1-2e`$ with the normalized exact amplitude, the measured affinity is at least this large. Its TV cost is at most $`2\sqrt e`$. Padding and resetting unused input dimensions completes every instrument on all states. The total error is below $`\varepsilon`$.

## Strength and limitation of the hypothesis

For a concrete separation from public contexts, concatenate the repeated [precision and index experiment](j20-rank-context.md#tests-of-the-premise) with one last fair bit for the reference. The reference has polynomial-bit rational prefix probabilities. To form the target change just the final bit to have mean sign one half times a parity sign of an unknown subset of earlier bits. The full likelihood ratio is between one half and three halves. Maintaining one extra parity bit in the earlier classical construction shows nonnegative ranks $`O(\log N)`$. Every polynomial-width deterministic public predictor still has superpolynomial third moment by the independent grids before the terminal perturbation. The argument here works without learning or identifying the hidden state of the reference.

This is a different hypothesis from having a close reference in TV. For example on a binary word of length $N$, let $Q$ be uniform, and replace a fraction $`1/N`$ of its mass by a point mass at the all-zero word to get $P$. These laws have TV at most $`1/N`$ and the target has nonnegative ranks at most two, yet the third moment is at least $`2^{2N}/N^3`$. Iteratively extending an accurate TV approximation by one more letter does not by itself maintain (1). Reopening the unrestricted question by that route needs a way to handle the missing likelihood tail without repeatedly paying for its contamination in earlier estimates.

[Python](j20-rank-gradient.py) checks the signed update including negative amplitudes, weighted sibling Grams and truncation on small words, discarded directions of compressed updates and the distinction from TV. [Lean](j20-rank-gradient.lean) verifies scalar descent and the discarded-energy accounting at trust zero. The conditional measurement, matrix approximation and bit complexity arguments are by hand. The polynomial exponents are deliberately large and the diagnostic runs use smaller parameters.
