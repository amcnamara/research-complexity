# Learning with one sibling and a public predictor

RANK · `j20-rank` · 20 December 2026 · [paired decision](../information-dec20/i20-rank-oneshot-flow.md) · [compact rules](j20-rank-domains.md)

## A sufficient condition using whole words

Let $P$ be a law on $N$ letters with alphabet sizes at most $q$. One trajectory supplies an iid original word and at most **one** fresh independent suffix conditional on its actual prefix at a predetermined cut. No repeats of a chosen address, probability oracle or further branching are available. Assume exact ordinary rank at most $r$ at every full prefix cut.

A public context is a deterministic function of the observed history, updated by the next letter with at most $D$ values at each time. Supply the initial value and the possibly time-dependent update tables. Define $Q$ by using the population conditional frequencies of the next letter under $P$ given just time and context. Its rows are **unknown**. Fill never visited contexts arbitrarily. Assume

```math
\mathbb E_Q(P/Q)^3\le C,\qquad C\ge1 .
\qquad (1)
```

The ratio is for the entire word. Every positive word under $P$ is positive under $Q$. For example one can take contexts to be the last several symbols. A single context gives the product of the one-site marginals. Rare histories can have huge likelihood ratios and there is no conditioning requirement on the nonzero singular values.

**Result.** Given the bounds above, for rational $`0\lt\eta,\beta\lt1/2`$ one can learn a signed matrix product $M$ with

```math
\|P-M\|_1\le\eta
\qquad (2)
```

with probability at least $`1-\beta`$, in sample count, bit work and description length polynomial in $`N,q,r,D,C,1/\eta,\log(1/\beta)`$ and input lengths. The internal widths are at most $`Dr`$. If the full cuts have **nonnegative** ranks at most $r$, one can learn rational quantum instruments generating a law within whole-word TV $`\varepsilon`$ with confidence $`1-\beta`$. The total work is then polynomial in $`N,q,2^r,D,C,1/\varepsilon,\log(1/\beta)`$ and input lengths. All persistent controls are charged. A polynomial list of possible context updates can also be searched with no information about which one satisfies (1).

The input supplies neither transition probabilities nor a latent state decomposition. Unlike [the gap hypothesis](../information-dec20/i20-rank-oneshot.md), (1) admits smooth sequences of signal scales extending down to zero. Unlike [recursive lists](../information-dec20/i20-rank-oneshot-lists.md) and the [uniform policy test](j20-rank-domains.md), the procedure below uses orthogonal projections in a *single known measure on words* after one estimation step. An example below shows why a public context with a good moment bound cannot simply be inferred from logarithmic nonnegative rank.

## Estimating the measure and dropping rare visits

Write $`p_s,p_{sa}`$ for the visitation and joint letter probabilities at a fixed time under $P$, with the time index suppressed. Estimate all these numbers on original words within

```math
\tau=\frac{\nu}{100Nq},\qquad \nu=\frac{\eta}{16ND}.
```

Mark a context at its time as good if its estimated visitation is at least $`2\nu`$. Each good context has mass at least $`\nu`$ and every other one has mass at most $`3\nu`$. Let $G$ be the event of visiting only good contexts before every output. The sublaw $`T=P\mathbf1_G`$ loses at most $`3ND\nu\lt\eta/4`$. At each row use probabilities proportional to $`\widehat p_{sa}+\tau`$, computed from the same sample as the visits. At good contexts these probabilities are at least

```math
\frac{p_{sa}}{p_s+2q\tau}
\ge (1-1/(50N))\,Q(a\mid s).
```

Choose positive rational square roots of probabilities for the fitted law $H$, with squares summing to one and each probability at least $`1-1/(50N)`$ times its value before rounding. To do this for a positive unit vector $v$ of row square roots, approximate each coordinate of $`z=v_{1:q-1}/(1+v_q)`$ downwards by positive dyadics. Return

```math
\left(\frac{2z}{1+\|z\|^2},\frac{1-\|z\|^2}{1+\|z\|^2}\right)
```

using the rounded $z$. The last entry can only increase and the others lose at most the relative coordinate rounding. A relative error $`1/(200N)`$ suffices, obtainable by interval bisection since the preliminary probabilities are at least $`\tau/(1+q\tau)`$. Use actual row sizes and handle a singleton by one.

Consequently $H$ dominates $`Q/2`$ on every prefix whose contexts **before its letters** were good. Use $u$ for a prefix of length $t$, $w$ for its suffix and $`\pi_t`$ for the true prefix law. Let

```math
d_t(u)=\frac{\pi_t(u)}{H(u)}\mathbf1_{\{\mathrm{past\ visits\ good}\}},
\qquad L=T/H,\qquad A=4C .
```

Then $`\mathbb E_H L^3\le A`$ and $`\mathbb E_H d_t^3\le A`$. For the latter bound use Jensen for the conditional expectation of the whole-word ratio under $Q$ given the prefix, then the prefix domination. These bounds require no likelihood computation for $P$.

## Right spaces measured by pairs

For a context $s$ at cut $t$ denote the suffix law of $H$ from that context by $`H_{t,s}`$. At the end take the empty-word basis one. Work backwards. At each internal cut and context expand the right space using the following orthonormal list in $`L^2(H_{t,s})`$

```math
g_{a,j}(bw)=\frac{\mathbf1_{\{b=a\}}}{\sqrt{H(a\mid s)}}\,v^{s(a)}_j(w),
\qquad (3)
```

where $`s(a)`$ is the updated context and $v$ denotes the already selected orthonormal basis at the next site. There are at most $`k=qr`$ entries. The evaluation follows a single word even if a branch has tiny reference mass. Select at most $r$ orthonormal linear combinations as follows.

Use $g$ for the vector of (3), and $`g^B`$ for its coordinatewise clipping to $`[-B,B]`$. Write $`G_t(s,w)`$ for the indicator that all remaining visits, starting with the current context, are good along $w$. Analyze the conditional column vector

```math
f(u)=\mathbb E_P[G_t(s,W) g^B(W)\mid u]
```

on histories ending at $s$. Its span has dimension at most $r$. Indeed the tests are fixed given the context, and these conditional rows are restrictions and rescalings of the same full-cut matrix. Take zero on null histories. Estimate

```math
J_s=\sum_{u:\,s(u)=s}\pi_t(u) f(u) f(u)^\top
```

by original and sibling products with the context indicator, symmetrizing. The expectation uses their conditional independence. Importantly, there is **no division by visitation probability**. If the two remaining trajectories have different good-visit outcomes, apply their own indicators to each.

Choose a projector $`\Pi_s`$ onto the leading $`\min(r,\dim g)`$ directions of a symmetric estimate within operator error $`\zeta`$ of $`J_s`$, including any diagonalization error in this allowance. Keep the corresponding combinations of $g$ itself, without clipping them in the stored basis. As $`J_s`$ has rank at most $r$, comparison with its range gives

```math
\sum_{u:\,s(u)=s}\pi_t(u)\|(I-\Pi_s)f(u)\|^2
\le 2k\zeta .
\qquad (4)
```

There is no small-eigenvalue inversion. At the initial cut expand by (3) and keep all coordinates. Estimate the coefficients of $L$ there by the averages of $`\mathbf1_G g^B`$ on independent originals.

## Why the losses add

In $`L^2(H)`$ consider the global subspace of functions whose suffix section for each prefix belongs to its selected context space. The coefficients may depend on the **entire prefix**. Equation (3) gives exactly the next global space before truncation. The final global space is the whole space, and the internal spaces decrease as we work backwards. Thus the squared errors in projecting $L$ onto the successive discarded directions add by orthogonality.

At an internal cut the coefficients of the projection onto (3) for a given prefix are $`c(u)=\mathbb E_H[Lg\mid u]`$. Replace $g$ by $`g^B`$ to get $`d_t(u) f(u)`$. For each coordinate, conditional Hölder gives

```math
|c_j(u)-d_t(u)f_j(u)|
\le (\mathbb E_H[L^3\mid u])^{1/3}
\left(\mathbb E_H[|g_j|^{3/2}\mathbf1_{\{|g_j|\gt B\}}\mid u]\right)^{2/3}
\le (\mathbb E_H[L^3\mid u])^{1/3} B^{-1/3}.
```

The last step uses unit second moment in the conditional reference. Hence

```math
\mathbb E_H\|c-d_t f\|^2\le k A^{2/3}B^{-2/3}.
\qquad (5)
```

Put $`e(u)=(I-\Pi_{s(u)}) f(u)`$. By Cauchy–Schwarz, $`\|e\|^2\le k B^2`$ and (4),

```math
\mathbb E_H d_t^2\|e\|^2
\le\sqrt{\mathbb E_H d_t^3\,\mathbb E_H[d_t\|e\|^4]}
\le\sqrt{2 A D k^2 B^2\zeta}.
\qquad (6)
```

This transfers a residual measured under actual prefixes into the orthogonal error budget. No ratio estimate at an individual history is needed.

Take

```math
b=\frac{\eta^2}{100N},\qquad
B=\left\lceil A(k/b)^{3/2}\right\rceil,\qquad
\zeta=\frac{b^2}{2 A D k^2 B^2}.
```

Equations (5) and (6) are each at most $b$. Thus the squared loss per internal cut is at most $`4b`$. At the root estimate each clipped coefficient to accuracy $`\sqrt{b/k}`$, giving the same squared bound by (5) and the triangle inequality. The reconstructed signed density $`\widehat L`$ satisfies $`\|L-\widehat L\|_{L^2(H)}\le\eta/5`$. Multiplying by $H$ gives (2) since $`\|T-H\widehat L\|_1\le\eta/5`$ and the dropped mass is below $`\eta/4`$.

The stored matrix product for $`M=H\widehat L`$ follows the context deterministically and multiplies the corresponding letter block of each basis change by the reference square root of that letter probability. Indeed multiplication by the probability cancels the inverse square root in (3) up to this factor. Its first row uses the estimated expansion coefficients. Consequently the width for each internal cut is at most $`Dr`$, even when many prefix histories share a context.

## Bit work, selection and deployment

One can use independent batches at the successive cuts. For each Gram entry use error at most $`\zeta/(2k)`$ and for the additional diagonalization perturbation Frobenius norm at most $`\zeta/2`$. Apply the [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) at `d014c20d4`, with the empirical matrix rescaled by $`kB^2`$. This gives exactly orthogonal rational basis changes for a nearby symmetric matrix without deciding near ties. Use the largest algebraic diagonal entries of the nearby diagonalization even if some are negative. Suppose there are at most $`J=10(N+1)(D+1)(q+k+1)^2`$ estimated scalars. For a variable of modulus at most $V$ estimated to accuracy $`a`$, take at least

```math
2 V^2 a^{-2}\log(2J/\beta)
```

independent observations with an integer ceiling. The visitation estimates use $`V=1`$, the Gram estimates use $`V=B^2`$, and the root estimates use $`V=B`$. Conditional Hoeffding at each fresh batch and a union bound suffice. Integer upper bounds on logarithms and rational lower bounds on required accuracies within a factor two also work.

For a bit-length detail, round each bounded observation to a dyadic within half its entry tolerance before averaging and halve the sampling tolerance as well. Use truncation towards zero so the magnitude bound remains valid. All empirical averages therefore have polynomial bit lengths independent of preceding basis evaluations. The reference row square roots, rational Jacobi matrices and root entries have polynomial bit lengths, using a common denominator per layer. Evaluating (3) on a single suffix multiplies one succession of rational matrices, adding polynomially many bits per step even for exceptionally small reference probabilities. No sampling under $H$ was needed in the fit.

**Selection.** For a finite list of $m$ context systems, run all fits to tolerance $`\eta/10`$, splitting the failure budget between fits and validation and applying the union bound over candidates. Each learned candidate $`M_i=H_i\widehat L_i`$ satisfies $`\|\widehat L_i\|_{L^2(H_i)}^2\le k B^2`$ by the root coefficient bound and orthonormality, even on a failed promise. For every pair include the events $`\{M_i\gt M_j\}`$ and their complements. Estimate $P$ on all these events using fresh originals and each $`M_i`$ by sampling $`H_i`$ and averaging $`\widehat L_i`$ times the event indicator. Accuracy $`\eta/20`$ is enough. Chebyshev with batch size $`\lceil 3200 k B^2/\eta^2\rceil`$ gives failure at most $`1/8`$ per estimate. Independent medians of logarithmically many batches give joint confidence by Hoeffding and the union bound. Rational sampling uses uniform integers by rejection with acceptance at least one half, aborting after a logarithmic cap chosen by the union bound. This adds only polynomial work. Select the candidate with smallest maximum absolute discrepancy on this list. If a good candidate exists, its true maximum discrepancy is at most $`\eta/10`$, so the selected candidate has true maximum discrepancy at most $`3\eta/10`$. Summing the two discrepancies of their difference on the comparison event and its complement gives distance at most $`8\eta/10`$ between these signed tables. Thus (2) holds without a positivity assumption on candidate entries.

**Paid instruments.** Take $`\eta=\varepsilon^2/10^4`$ for $`0\lt\varepsilon\lt1/2`$. Apply [reverse positive normalization](../information-dec20/i20-rank-oneshot.md#complexity-normalization-and-verification-on-data). Its law is pointwise at most $`M_+/(1-\eta)`$ by telescoping, hence within $`2\eta/(1-\eta)`$ in TV. Reverse rows can be computed in polynomial bit work by summing unrestricted matrix factors and rounded with another $`\eta`$ total TV. Under nonnegative rank at most $r$, use the [sampled reverse transfer](../information-dec20/i20-rank-robustposterior-transfer.md) at `84d24f4d7` with [direct projection](../information-dec20/i20-check-reverse.md) at `cf212a380`. At $`D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$, the [squared canonical tails](../information-dec20/i20-rank-lifts-nonnegative.md) sum to at most $`4Nr2^r/\sqrt{D_0}`$. The squared root distance to the learned reverse law is at most twice its TV error. Transfer tolerance $`\varepsilon/2`$ therefore suffices at width $`\lceil64ND_0/\varepsilon^2\rceil`$. Split the failure probability equally between learning and transfer. All subsequent resampling uses the fitted law alone. The instrument may vary by time and horizon and retains no unpaid labels, context or sample records.

## Tests of the premise

* The [rotation list obstruction](../information-dec20/i20-rank-oneshot-lists.md) at `ceed0d1a7` has independent symbols through its last readout and a uniform last marginal. Its ratio against the product law is at most two. The [four-state adjacent sign](j20-rank-domains.md) has the same bound. In the eight-state flip example keep just the public index. All but the terminal step then agree with the context law and the terminal sign costs a ratio of two.
* In the [rank-nine amplification example](../information-dec20/i20-rank-oneshot-projection.md) at `45a644c4a` remember the initial group and whether stopping has occurred. This takes constant width. Every slot probability is exact under this update, and the final sign adds a factor at most two. This handles both trigger schedules. In each of these examples $`C=4`$ suffices.
* For the independent full-parity blocks of sizes $`i+2`$ with coefficients $`2^{-i}`$, the [variation gap fails](../information-dec20/i20-rank-oneshot.md#what-this-does-not-certify) uniformly over polynomial scales. Yet the likelihood ratio against the product law is at most $`\prod_{i\ge1}(1+2^{-i})\le\exp(1)`$.

**A cheap process with no such public predictor.** For positive integers $d$ tending to infinity take $`2^d`$ independent blocks. A block starts with $d$ independent numbers $`X_i`$ uniform on the grid $`\{0,\ldots,2^d-1\}/2^d`$, emitted in binary with $d$ bits per number. It ends with a uniform independent index $`I\in\{1,\ldots,d\}`$ and a bit $Y$ with conditional mean $`X_I`$. The index can also be emitted as a fixed-length binary code. The resulting length $N$ has $`\log_2 N=d+O(\log d)`$.

An exact classical generator chooses the index first. To produce the terminal bit it takes the weighted sum of the bits of the selected number by secretly sampling a position $j$ with probability $`2^{-j}`$, $`1\le j\le d`$, and using zero with the remaining probability. Only a constant number of states per index are needed. Indeed, at each bit while still waiting, select that bit with conditional probability $`2^{-j}/(1-\sum_{i\lt j}2^{-i})`$ and store its value if selected. Position determines these probabilities. This proves nonnegative rank at most $`3d`$ at every cut by the paid label factorization.

For **any** deterministic context update on at most $`N^a`$ states for fixed $a$, the predictor's output probabilities for $Y$ as a function of the newly revealed index form a vector from a list of at most $`N^a`$ points in the unit cube. This is true separately in each block even if the predictor also processes all previous blocks. For fixed $`h\in(0,1/4)`$ the probability that some list vector has at least half its coordinates within $h$ of the independent grid vector is at most

```math
N^a 2^d(2h+2^{-d})^{d/2}.
```

Choose $h$ small enough in terms of $a$ so this tends to zero. The true fresh index is independent of the predictive state and the numbers. Thus the expected squared error of the predicted terminal probability is at least $`h^2/4`$ per block for large $d$. By the chain rule and binary Pinsker in nats, $`\mathrm{KL}(P\Vert Q)\ge2^d h^2/2`$ for every such public predictor, even one choosing arbitrary probability tables. Jensen gives

```math
\log\mathbb E_Q(P/Q)^3=\log\mathbb E_P(P/Q)^2
\ge 2\,\mathrm{KL}(P\Vert Q).
```

A missing positive word gives infinite divergence directly. This rules out deriving a polynomial global (1) from even logarithmic classical generation width. The blocks here are independent and can themselves be learned separately with a small reference cost. This separates the condition from an impossibility result for siblings.

## Comparison and verification

[Generative modeling via tensor train sketching, v1](https://arxiv.org/pdf/2202.11788v1#page=9) gives exact recovery under sketch rank conditions in Theorem 3 and addresses Markov models in Theorems 6–7. Here a public context supplies a reference measure for projection. The output law can differ from that measure and need not be Markov of the specified order. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) grant conditioning on chosen histories. Their access does not follow from the one-sibling premise. The [signed gap learner](../information-dec20/i20-rank-oneshot.md) and [quasipolynomial rule](../information-dec20/i20-rank-oneshot-flow.md) use different hypotheses or time. These comparisons make no priority claim.

[Python](j20-rank-context.py) tests the changing context spaces, paired conditioning, clipping, pruning, loss additivity, finite public prediction and readout controls. [Lean](j20-rank-context.lean) checks the scalar error budgets and transfer inequalities at trust zero. Matrix rank, Hölder, conditional concentration and resource bounds are by hand. The rank-only learner for general dependent laws remains open. A way to replace the public likelihood bound by a sequence of compatible local references would change that conclusion.
