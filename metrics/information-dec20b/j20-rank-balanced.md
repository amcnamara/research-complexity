# Learning across balanced intervals with one sibling

RANK · `j20-rank` · 20 December 2026 · [bounded-depth coupling](j20-rank-join.md) · [signed propagation failure](../information-dec20/i20-rank-oneshot-projection.md) · [sibling classification](j20-rank-classify.md)

## A regime without a singular value gap

An unknown law $P$ on $N$ letters with alphabet sizes at most $q$ has ordinary rank at most $r$ at every full prefix cut. Each independent original word supplies at most one extra independent continuation given its realized prefix at a cut chosen before drawing that word. There are no probability queries or further descendants.

Use a fixed integer $`C\ge2`$. Assume these likelihood comparisons.

1. At each full prefix cut $`U\mid W`$, $`P(u,w)\le C P_U(u)P_W(w)`$.
2. Split each nonempty suffix into consecutive halves, lengths differing by at most one, and recurse to single letters, always using the same tie convention. At each resulting split into $A,B$, require on the **joint support**
```math
Z(a,b)=\frac{P_{AB}(a,b)}{P_A(a)P_B(b)}\ge1/C.
```

Here and below a subscript on a law restricts to the indicated variables. The upper bound $`Z\le C`$ follows from 1 by marginalization. The second condition permits zeros, and is separate from assuming a lower bound only at full cuts.

**Result.** For fixed $C$, the reverse law is learnable to whole-word TV $`\varepsilon`$ in polynomial samples and bit work in $`N,q,r,1/\varepsilon,\log(1/\beta)`$ and input lengths, with failure probability at most $`\beta`$. The output at this stage is an evaluable sampler, without a streaming memory claim. When the full cuts also have nonnegative rank at most $r$, there is a learner of rational forward quantum instruments to the same accuracy, in polynomial samples, bit work and paid memory in $`N,q,2^r,1/\varepsilon,\log(1/\beta)`$. Take rational $`0\lt\varepsilon,\beta\lt1/2`$. Time and horizon can select instruments and all persistent labels are counted.

Neither the block marginals nor their ratios are supplied. The approach learns **one operator applied to a list of conditional means** on each interval. The output of the right half determines tests for the left. We never invert the map from tests to their conditional means. The two child errors are multiplied by constants independent of rank and precision. A logarithmic number of levels is therefore affordable even when $`r`$ grows. This removes the fixed-depth restriction of [the coupling construction](j20-rank-join.md) under the stated comparisons.

## The quantities returned by an interval

Write $`\pi_i`$ for the true prefix marginal through position $i$, and $`\mu_S`$ for the marginal on an interval $S$. For $`S=(i,j]`$ and a word $s$ there, define

```math
(D_s h)(u)=P(s\mid u)h(us).
```

Use zero on missing extensions. Work in the space $`V_i\subset L^2(\pi_i)`$ spanned by the conditional probabilities of individual suffixes given the prefix. This includes the constant one and has dimension at most $r$. The maps take $`V_j`$ into $`V_i`$ and compose exactly. For vector-valued $h$,

```math
\mathbb E_{s\sim\mu_S}\|D_s h/\mu_S(s)\|_{L^2(\pi_i)}^2
\le C\|h\|_{L^2(\pi_j)}^2,
\qquad (1)
```

using $`P(s\mid u)/\mu_S(s)\le C`$ on one factor and integrating the other.

A call receives a vector $g(y)$ of at most $r+1$ real tests of the remaining word $Y$ after $j$, with first entry one. Require $`\mathbb E_{\mu_Y}gg^\top\preceq 2I`$ and a polynomial pointwise bound given below. Write $`v_j(u')=\mathbb E[g(Y)\mid u']`$ for the conditional means. For any unit linear combination use Cauchy–Schwarz against the likelihood ratio of the conditional suffix law relative to its marginal. That ratio has second moment at most $C$ by 1. Consequently

```math
\|v_j(u')\|_2\le\sqrt{2C}\le C,\qquad
H_S(s)=D_s v_j/\mu_S(s),\qquad
\|H_S(s)(u)\|_2\le C^2.
\qquad (2)
```

The last bound applies everywhere on positive supports. Represent $H_S(s)$ by a matrix of $r$ rows in orthonormal coordinates on $V_i$, padded with extra zeros. Its Frobenius norm is at most $`C^2`$. All nonempty suffix calls start with the single test one at their right endpoint.

Each call returns a rational matrix function $`\widehat H_S(s)`$, of Frobenius norm at most $`2C^2`$, and a rational vector approximating the constant one at the left endpoint to Euclidean error $`M^{-80}`$. Both are in a single unknown orthogonal orientation for that call. Denote by $`e_S`$ the root mean square Frobenius error for $H_S$ over $`\mu_S`$ in that orientation. The orientation is used only to prove accuracy. We need no common choice across calls.

Set

```math
A_0=10^5 C^{10},\quad
M=\left\lceil10^6 N q r C/\varepsilon\right\rceil^{\,10+\lceil\log_2 A_0\rceil},
\qquad B=M^{20}.
```

The input test vector will have norm at most $2B$ on every word. The following estimates include finite precision,

```math
e_{\rm leaf}\le M^{-8},\qquad
e_{AB}\le A_0(e_A+e_B+M^{-8}).
\qquad (3)
```

Here $e_B$ as a subscript on $e$ denotes the right block error. The scalar cap $B$ is used only on test values.

## An orthogonal expansion for a returned right half

Use fresh samples to estimate the matrix

```math
G=\mathbb E_{\mu_B}\widehat H_B(b)\widehat H_B(b)^\top
```

including diagonalization to operator error $`M^{-80}`$. Write the computed matrix as $`U\Lambda U^\top`$ with rational orthogonal columns. Keep the columns with diagonal value at least $`\tau=M^{-22}`$, and call their matrix $U_0$. Let $L$ have rows the transposed kept columns times their inverse square roots rounded to relative error $`M^{-60}`$. Define

```math
\Phi(b)=L\widehat H_B(b),\qquad
X=\mathbb E_{\mu_B} H_B(b)\Phi(b)^\top.
```

Only $`\Phi`$ is computed. The rows of $`\Phi`$ are vector-valued functions on the block. There are at most $r$ of them. They give

```math
\begin{aligned}
\|\Phi(b)\|_{\rm F}&\le M^{14},\qquad
\|\mathbb E\Phi\Phi^\top-I\|_{\rm op}\le M^{-55},\\[0pt]
\|H_B-X\Phi\|_{L^2(\mu_B)}&\le 3e_B+M^{-9}.
\end{aligned}
\qquad (4)
```

Matrix function norms here use the Frobenius norm inside the expectation. Indeed $`\|L\|\le2M^{11}`$, so the covariance error is at most $`4M^{22}M^{-80}+3M^{-60}`$. On $`\widehat H_B`$ the discarded rows in rotated coordinates cost at most $`\sqrt{r(\tau+M^{-80})}`$ in root mean square. The map $T$ sending a row function $h$ to $`(\mathbb E h\Phi^\top)\Phi`$ has operator norm at most two and differs from identity on its row span by at most $`M^{-55}`$ by the nonzero eigenvalues of the row Gram. The kept part of $`\widehat H_B`$ is in that span. Comparing with the true matrix proves (4), also for an empty kept set. No positive lower bound on any nonzero eigenvalue is assumed.

## Sending the right tests to the left

Let $`A=(i,k], B=(k,j]`$ with $Y$ still the word after $j$. For the left call take

```math
g_k(b,y)=(1,\alpha^{-1}T_B(\Phi(b)g(y))),\qquad \alpha=4C,
\qquad (5)
```

where $T_B$ returns the vector unchanged up to norm $B$ and zero above it. The rule is deterministic using the computed rational matrices. To see that (5) is an allowed input, under independent $`\mu_B,\mu_Y`$ the vector $`\Phi(b)g(y)`$ has second moment matrix at most $4I$ by (4). The true joint law costs at most another factor $C$ by 1 at cut $j$. Zeroing whole observations can only decrease this bound. Including the constant and applying Cauchy–Schwarz gives matrix bound $`(1+4C/\alpha^2) I\preceq2I`$. The pointwise norm is at most $2B$.

With the same orientation for $V_k$ as in (4), before zeroing, the conditional mean of the unscaled vector given the prefix at $k$ is **exactly the coefficient matrix** $X$ in (4), interpreted as a vector of functions. Indeed summing over $b$ gives $`\sum_b (D_b v_j)\Phi(b)^\top`$, where vectors of conditional means are written as rows. By 1 at cut $k$ and the second moment bound just proved, for every positive prefix,

```math
\|\alpha v_k^{\rm tail}-X\|_2
\le C\,\mathbb E_{\mu_{BY}}\|\Phi g\|_2^2/B
\le4C^2r/B .
\qquad (6)
```

Here tail removes the first, constant column. Thus repeated use of an orthogonal expansion never requires products of enormous pointwise test values as observations. Controlling just the integrals would have left that bit and sample cost unresolved.


## Recovering the parent without a marginal oracle

Write $`\mu_A,\mu_B`$ for the two block marginals. Recurse on the left with (5). The following unnormalized matrix and its computed estimate are in the left call's coordinates,

```math
J(a,b)=\frac{D_{ab}v_j}{\mu_A(a)\mu_B(b)},
\qquad
\widehat J(a,b)=
\alpha\widehat H_A^{\rm tail}(a)\Phi(b).
```

In particular the axis label contracted in this product is the **list index** of (5), which both calls know. The unobserved orientations never enter this multiplication. The error over the product measure obeys

```math
\|\widehat J-J\|_{L^2(\mu_A\otimes\mu_B)}
\le\sqrt{2}\alpha e_A+
\sqrt{2C}\,(4C^2r/B)+\sqrt C(3e_B+M^{-9}).
\qquad (7)
```

For the first cost replace $`\widehat H_A`$ by $H_A$ and integrate $`\Phi\Phi^\top`$. For the second use (6), then (1) and the same integration. For the last, (4) and (1) compare $`D_a(X\Phi(b))/\mu_A(a)`$ with $`D_aH_B(b)/\mu_A(a)`$.

The true block density ratio $Z$ is the inner product of one with the first column of $J$. Use the returned approximation to one and the first column of $`\widehat J`$ instead. Clip that scalar to $`[1/C,C]`$, calling the result $`\widehat Z`$. On the joint support,

```math
|\widehat Z-Z|
\le\|\widehat J-J\|_{\rm F}+M^{-60}
```

since $`\|\widehat J\|_{\rm F}\le 2\alpha C^2 M^{14}`$. The target there is $`H_{AB}=J/Z`$. By (2),

```math
\|\widehat J/\widehat Z-H_{AB}\|_{\rm F}
\le C\left((1+C^2)\|\widehat J-J\|_{\rm F}+C^2M^{-60}\right).
```

Project the quotient radially onto the Frobenius ball of radius $`C^2`$ and round to error $`M^{-40}`$. The true point lies in the ball, so only rounding adds error. Keep the left call's vector for one. The conversion from product to joint root mean square costs at most $`\sqrt C`$. Together with (7) this proves the second part of (3). A cell with $Z=0$ contributes nothing to this conversion. It need not be detected. By contrast, dividing by an arbitrarily small **positive** ratio could magnify the error on a whole set of true cells.

## Leaves, measurements and computation

At a one-letter block estimate each letter's marginal to $`M^{-150}`$. Ignore rows below estimated mass $`M^{-30}`$, setting the answer to zero there. The true total ignored mass is at most $`2q M^{-30}`$. For the other rows estimate the joint Gram of one and the conditional columns $`D_a v_j`$ for all letters. The scalar functions used on a sample suffix are one and $`\mathbf1_{\{\text{letter}=a\}}g_\ell(y)`$. For two entries multiply the respective functions on the original and its sibling at cut $i$. Conditional independence gives the required expectation in $`L^2(\pi_i)`$. At the empty prefix use two independent originals.

The [Gram construction](j20-rank-posterior.md#arithmetic-and-cost-of-the-correction-interface) gives a common rotation in at most $r$ coordinates. Take column errors below $`M^{-120}`$ and divide by the retained estimated masses. Even after accounting for marginal error and all columns this costs less than $`M^{-80}`$ per retained matrix. Use the same radial projection and rounding rule as above. The ignored rows cost at most $`C^2\sqrt{2q M^{-30}}`$, giving the leaf bound in (3). All measurements concern earlier frozen terminal tests. No new calls are made on a suffix produced by the sampler.

For explicit margins, use entry errors $`M^{-1000}`$ for all estimates, except that a stated looser tolerance may always be used after this step. For fewer than $`M^{20}`$ estimated scalars, observations of magnitude below $`M^{42}`$, and failure budget $`\beta/2`$, a fresh batch of $`\lceil32M^{2100}\log(8M^{20}/\beta)\rceil`$ originals per estimate suffices by conditional Hoeffding. Binary logarithm upper bounds may be used. These counts cover all suffixes and the final averages below. Round observations to error $`M^{-1000}/4`$ before accumulation. Use [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) to error $`M^{-800}`$ in Frobenius norm. In a leaf Gram of size below $`M^4`$, keep up to the largest $r$ nonnegative eigenvalues. The positive rank truncation costs at most twice the original matrix error by comparing to the true Gram. The square-root alignment bound cited above, with square roots rounded to error $`M^{-300}`$, gives the required $`M^{-120}`$ column precision with room to spare. In (4) use all coordinates above the displayed threshold. Both computations tolerate exact ties. Use deterministic fallbacks on overflow of the stated polynomial caps, impossible on the simultaneous success event.

The pointwise norms and the lower clipping endpoint give rational evaluation with polynomial bit lengths. A radial projection can be rounded by rational bisection on the norm, using its fixed positive radius as a lower bound when dividing. Keep a dyadic grid of step below $`M^{-55}`$ for its outputs, which covers the stated Frobenius precision. At (5) compare squared norms before zeroing. The rational coefficients stored at each node have polynomial bit lengths from fixed-precision batches and rotations. Returned matrices are evaluated by a single descent through their two child calls, with the product by $L$ in (4) performed once on the right output. The leaf answer is a **stored table**. In particular it does not need the terminal test evaluated again. To evaluate an input test during training, descend through the later right blocks from which it was built and apply (5) successively. These blocks are disjoint along the path and their subtrees have already been constructed. Bit lengths before each truncation are polynomial as well, using common denominators for each matrix and adding their lengths along products. Thus neither the sample count nor evaluation incurs a repeated polynomial exponent at each level.

## From suffix calls to a paid generator

Apply (3) on each suffix with terminal test one. The maximum depth is $`\lceil\log_2 N\rceil`$, so even summing all node errors gives

```math
e_S\le 2N A_0^{1+\lceil\log_2 N\rceil} M^{-8}\le M^{-6}.
```

For the suffix $S$ after position $i$, the target is the density of the prefix given that suffix, relative to the prefix law. Obtain $`\Phi`$ from this suffix call by (4), which therefore recovers the density in root mean square within $`3M^{-6}+M^{-9}`$. Each row function here has a single terminal coordinate. In the expansion coefficient $X$, average over the prefix with the indicator that letter $i$ is $a$. The result is exactly the vector

```math
\mathbb E_P\left[\mathbf1_{\{X_i=a\}}\Phi(S)\right].
```

Estimate these vectors from fresh single trajectories. Contracting them with $`\Phi(w)`$ yields signed estimates of the conditional probabilities of the preceding letter given suffix $w$. Errors from density approximation have expected absolute sum at most $`3M^{-6}+M^{-9}`$ by conditional Jensen and summing over the partition of prefixes into letters. The estimation errors add at most $`M^{-10}`$ by (4). At the empty suffix use empirical last-letter frequencies. Normalize the positive parts with a fixed fallback at zero positive mass. This doubles at most the absolute sum error. Comparing rows under the true suffix marginals gives whole-word TV below $`M^{-4}`$ by sequential coupling. This proves the ordinary-rank assertion.

Round the sampler rows to dyadics at TV cost at most $`M^{-4}/N`$ per row. Under nonnegative rank at most $r$, apply [the checked reverse transfer](../information-dec20/i20-check-reverse.md) with failure budget $`\beta/2`$, tolerance $`\varepsilon/2`$, base rank $`D=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ and width $`\lceil64ND/\varepsilon^2\rceil`$. The root distance to the rounded law is at most $`2M^{-2}`$, and the [canonical squared tails](../information-dec20/i20-check-nonnegative.md) sum to at most $`4Nr2^r/\sqrt D`$. This proves the forward claim, with no free history or retained classical branch. The trained model can also [predict arbitrary labels of a second continuation](j20-rank-classify.md) by that result's matrix estimate.

## Comparisons and limits

Consider concatenating independent fair binary pairs with agreement parameter $`\rho`$, namely $`P(x,y)=(1+\rho xy)/4`$ on signs. Vary $`\rho`$ among $`2^{-j}`$ at consecutive pairs, allowing also deterministic copies. Every block split has density ratio one, $`1\pm\rho`$, or zero and two for a copy. Thus $C=2$ suffices. Every full cut has nonnegative rank at most two. The nontrivial one-dimensional singular value at a pair cut is $`\rho`$. Taking one scale per pair prevents a common inverse-polynomial strong threshold and uniformly negligible weak threshold as in [the variation gap](../information-dec20/i20-rank-oneshot.md). Indeed the variation norm on the normalized sign is $`\rho`$, while a weak space with negligible upper bound has to be almost orthogonal to the constant. Intermediate scales then force both the strong and weak requirements to fail. This is only a check of the missing gap assumption. The process itself is easy to generate. For the converse limitation, a fair pair with $`\rho=1-2^{-N}`$ retains the same ranks and has upper ratio at most two, yet its positive ratios can approach zero arbitrarily fast.

The [COLT basis comparison](j20-synth-fidelity.md) uses a variation lower bound. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow conditioning on chosen prefixes. Neither hypothesis is assumed here. The constants in (3) can be large. The present computation does not give polynomial training when $C$ grows unrestrictedly with $N$. The general rank-only decision remains open, as does priority.

[Python](j20-rank-balanced.py) checks finite recursions, changed orientations, bounded second moments and support zeros. [Lean](j20-rank-balanced.lean) checks scalar propagation and division costs at trust zero. The operator analysis, concentration and implementation are hand proofs.
