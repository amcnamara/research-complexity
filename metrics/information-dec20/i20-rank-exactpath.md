# Learning exact low-rank laws by scoring posterior ratios backwards

RANK · `i20-rank-exactpath` · 20 December 2026 · start `bfae5e133` · [path obstruction for approximate fits](i20-rank-pathquantum.md) · [quantum compiler](i20-rank-learnquantum.md) · [conditional feature method](i20-synth-affinity.md)

## Result

**Yes for exact logarithmic nonnegative rank.** Independent original words with polynomially many independent suffix repeats at prefixes of those words suffice. There is no extension of a repeat, oracle for probability values, lower bound on conditioning probabilities, supplied feature family or singular value gap.

Let $P$ be an unknown law on $N$ sites with alphabet sizes at most $q$. Suppose every full prefix cut has nonnegative rank at most $r$. For rational $`0\lt\varepsilon,\beta\lt1`$, the learner returns rational quantum instruments generating a law within whole-word TV $`\varepsilon`$ with training probability at least $`1-\beta`$. Sample counts, bit work, description length and paid dimension are polynomial in

```math
N,\ q,\ 2^r,\ 1/\varepsilon,\ \log(1/\beta)
```

and input lengths. Thus the entire cost is polynomial for $`r=O(\log N)`$. Time determines the instrument, and every persistent quantum or classical label is paid. No training record, shared randomness or output history is available at deployment.

The new step needs only exact **ordinary** rank at most $r$ and has polynomial cost in $r$ at specified accuracy. It learns a way of evaluating likelihood ratios for sampled prefix addresses, sufficient for the within-cut and adjacent affinities of [the earlier compiler](i20-rank-learnquantum.md#overlap-estimation-without-null-queries) at `cc3c9c51a`. Nonnegative rank supplies the polynomial paid dimension through the [canonical tail bound](i20-rank-lifts-nonnegative.md). The [original-path obstruction](i20-rank-pathquantum.md) at `bfae5e133` uses approximate fits and concerns precisely these affinity estimates.

Here is the mechanism. The density of the past given the future can be propagated backwards by conditioning on one letter. At each cut compress that density using expectations of bounded suffix tests, called probes below. Minimize a clipped entropy objective in a linear span. If the compression costs too much relative entropy, its observable log ratio gives a new probe. The key matrix has large trace, small action on the old features and rank at most $r$. These facts force a polynomial stopping time even if some nonzero singular values are arbitrarily small.

## Ratios, loss and representations

At cut $t$, let $U$ be the prefix and $W$ the suffix. Write $`\pi,\mu`$ for their true marginals and use only their positive supports in analysis. Put

```math
p(u,w)=\frac{\Pr(W=w\mid U=u)}{\mu(w)},\qquad
\mathcal D_t(v)=\mathbb E_{\pi\otimes\mu}
   [p\log(p/v)-p+v] .
```

The zero contribution to $`p\log(p/v)`$ is zero. We allow a positive prediction $v$ without requiring normalization. Unsubscripted joint expectations below will be marked explicitly when they use the true joint law. The kernel $p$ has rank at most $r$. As an operator from $`L^2(\mu)`$ to $`L^2(\pi)`$, it is conditional expectation and so a contraction. Thus

```math
\mathbb E_{\pi\otimes\mu}p^2\le r,\qquad
\mathbb E_{\pi\otimes\mu}(\sqrt p-\sqrt v)^2\le\mathcal D_t(v).
\qquad (1)
```

The first assertion sums squared singular values. The second follows from $`x\log x-x+1\ge(\sqrt x-1)^2`$, by applying $`y\log y-y+1\ge0`$ to $`y=\sqrt x`$. Neither marginal has to be evaluated.

Choose a rational local tolerance $`0\lt\theta\le1/4`$. Use an integer $`R\ge(r+1)/\theta`$ rounded up from this lower bound, $`L=4R`$ and $`[x]=\min(R,\max(1/R,x))`$. At each internal cut learn bounded rational probes $`g_j(w)\in[-1,1]`$ and rational coefficients $`b_j(w)`$. The analyzed predictor is

```math
v(u,w)=[b(w)\cdot f(u)],\qquad
f_j(u)=\mathbb E[g_j(W)\mid U=u].
\qquad (2)
```

Only $g,b$ are stored as functions evaluable on a specified suffix. The true $f$ serve in analysis. Whenever needed at an original prefix, estimate them by independent repeats. At the final cut use constant probe, feature and coefficient one, giving loss zero. All training batches in the construction can be independent, including between successive cuts.

We will achieve $`\mathcal D_t(v)\le 8(N-t)\theta`$ simultaneously at all internal cuts, with failure probability below $`1/20`$. The cost of this step is polynomial in $`N,q,r,1/\theta`$ and their bit lengths.

## Conditioning the next prediction without an off-path query

Write the current suffix as $`(a,w)`$ with leading letter $a$. Use a plus superscript for the next cut and write $`z_a(u)=\Pr(a\mid u)`$. Define

```math
y_a(u,w)=z_a(u)v^+(ua,w),\qquad
B_a(w)=\mathbb E_\pi y_a(U,w).
```

Use zero when $`z_a(u)=0`$. Equation (2) gives an implementable expression for $`y_a`$ as the clipping of

```math
\sum_j b_j^+(w)\,\mathbb E[1_{\{a\}}g_j^+(W_{\rm rest})\mid u]
\quad\text{to}\quad [z_a(u)/R,\ z_a(u)R].
\qquad (3)
```

Here $`1_{\{a\}}`$ tests the first symbol of a repeated suffix. Both the joint means and the endpoints use the same address $u$. No conditioning on the generated letter occurs.

Put $`\lambda=\theta/(2q)`$. Use fresh original prefixes and (3) to obtain functions $`\widehat B_a(w)`$ within $`\lambda`$ of $`B_a(w)`$ simultaneously. The [finite implementation](#finite-implementation) below justifies this and the other stated accuracies. Use the baseline

```math
q_0(u,a,w)=\left[\frac{y_a(u,w)}{\widehat B_a(w)+\lambda}\right].
```

Here $`\widehat B_a`$ is nonnegative. Then

```math
\mathcal D_t(q_0)\le\mathcal D_{t+1}(v^+)+2\theta.
\qquad (4)
```

Indeed, condition on $w$ from its suffix marginal. Before revealing $a$, the true joint density on $`(u,a)`$ relative to $`\pi`$ times counting measure is $`z_a(u)p^+(ua,w)`$. The predicted measure has density $`y_a`$. Its generalized relative entropy loss averaged over $w$ is precisely the next loss. Write $`d_a=\Pr(a\mid w)`$, $`c_a=\widehat B_a+\lambda`$. Passing to conditional predictions $`y_a/c_a`$ before clipping, and weighting their loss by $`d_a`$, changes the loss for this letter by

```math
d_a\log(c_a/d_a)+d_a B_a/c_a-B_a
\le c_a-B_a\le 2\lambda
```

when $`d_a\gt0`$, using $`B_a\le c_a`$ and $`\log x\le x-1`$. For $`d_a=0`$ the change is $`-B_a`$. All positive true entries have positive predictions. The total cost here is at most $`2q\lambda`$. Raising the floor costs at most $`1/R`$ after integration. Capping the prediction at $R$ can only increase the integrand for $`p\gt R`$, then by at most $`p\log(p/R)\le p^2/R`$. Apply (1). This proves (4).

## Entropy compression at one cut

Return to $w$ denoting the full current suffix. The stored functions from later cuts and the estimates of $B$ are fixed, so $`q_0`$ is fixed. Use the following conservative parameters, with $J$ bounding the feature count.

```math
d=\frac{\theta^2}{64rL^2},\quad
A=\lceil100Nr/d\rceil,\quad
K=A^4,\quad T=A^2,\quad J=A^6+1,\quad
\zeta=\frac{\theta}{100 L r J},\quad
B=\frac{64RL}{\zeta},\quad \kappa=\frac{\zeta}{16B}.
\qquad (5)
```

Start with no probes. In each of at most $K$ rounds perform the following calculation. Conditional on the old probes, for each suffix $w$ choose a coefficient vector $b$ by the approximate gradient equation

```math
h(u,w)=b(w)\cdot f(u),\qquad
v=[h],\qquad
H=\log(v/q_0),\qquad
\left\|\mathbb E_\pi[f H]+\kappa b\right\|_2
\le\frac{\zeta}{10B},\qquad \|b\|_2\le B .
\qquad (6)
```

An empty span gives $`h=0`$. This is a rule for evaluating $b$ on request. No full suffix table is generated. We have $`|H|\le L`$. For each $w$,

```math
|\mathbb E_\pi f_j H|\le\zeta,\qquad
\mathbb E_\pi vH\le\mathbb E_\pi hH\le\zeta/10 .
\qquad (7)
```

The first inequality follows from $`\kappa B=\zeta/16`$. The second uses the sign of $H$ outside the clipping interval and then (6) dotted with $b$. In particular

```math
\mathcal D_t(v)-\mathcal D_t(q_0)
=\mathbb E_{\pi\otimes\mu}[v-q_0]-\mathbb E_{\rm joint} H
\le \zeta/10-\mathbb E_{\rm joint} H .
\qquad (8)
```

Here $`v-q_0\le v\log(v/q_0)`$. Estimate the joint expectation in (8) within $`\theta/2`$ by validation on fresh originals using their own repeats. If the estimate is at least $`-2\theta`$, stop and retain (2) from this round. The loss increases by at most $`3\theta`$, which together with (4) is within the claimed per-cut budget.

If the test fails, $`|\mathbb E_{\rm joint}H|\ge\theta`$. Draw $T$ fresh independent original addresses $`u'`$ at this cut and add one probe per address, a stored function within $d$ uniformly of $`H(u',w)/L`$, clipped into $`[-1,1]`$. To evaluate such a probe it suffices to save the repeat estimates at $`u'`$ for the old features and (3), then use the already fitted rules for $`b(w)`$ and $`\widehat B`$. The new probes are evaluated on the argument $w$, regardless of which paths were used to fit those rules.

### Why a failed test adds information

For this analysis only work in $`L^2(\pi)`$. Write $`f\otimes f`$ for the rank-one map $`x\mapsto f\langle f,x\rangle`$. Let

```math
S=\sum_j f_j\otimes f_j ,
\qquad
M(u,u')=\mathbb E[H(u',W)/L\mid U=u].
```

The operator with kernel $M$ integrates over $`u'`$ using $`\pi`$. Its rank is at most $r$ because its image lies in that of conditional expectation. Its trace is $`\mathbb E_{\rm joint} H/L`$ by the diagonal formula, with no repeated sample at a new address. Moreover $`\|Mf_j\|_2\le\zeta/L`$ by (7), first integrating over $`u'`$ and then over the suffix given $u$.

Let $`P_*`$ be the spectral projection for eigenvalues of $S$ at least one. Then

```math
\|M P_*\|_{\rm HS}^2
\le\mathrm{Tr}(M S M^*)=\sum_j\|M f_j\|_2^2
\le J\zeta^2/L^2.
```

Each operator $D$ of rank at most $r$ has $`|\mathrm{Tr}D|\le\sqrt r\|D\|_{\rm HS}`$ by the singular value bound. Use cyclicity for the first term of $`\mathrm{Tr}M=\mathrm{Tr}(P_*M)+\mathrm{Tr}((I-P_*)M)`$. Since $`\sqrt{rJ}\zeta\le\theta/2`$, a failed test forces

```math
\mathbb E_{u'\sim\pi}\|(I-P_*)M(\cdot,u')\|_2^2
=\|(I-P_*)M\|_{\rm HS}^2
\ge \frac{\theta^2}{4rL^2}=16d .
\qquad (9)
```

The squared norm inside is at most one. A fresh address therefore has probability at least $d$ of giving squared norm at least $`4d`$. With failure probability at most $`\exp(-dT)`$ some address in the batch does so. Its stored probe has true feature within $d$ in Euclidean norm under $`\pi`$ of the corresponding column of $M$. Thus the squared residual outside $`P_*`$ of that feature is at least $d$. This calculation concerns the **true** conditional means of the stored probes, even when the functions themselves use approximate numbers.

All features remain in the same fixed space of dimension at most $r$. On adding one such feature $f$, the determinant of $`I+S`$ on this space is multiplied by

```math
1+\langle f,(I+S)^{-1}f\rangle\ge1+d/2
```

by the rank-one determinant formula and the eigenvalue bound on the complementary space. The other additions can only increase the determinant. Hence the log determinant increases by at least $`d/4`$ in every failed round with a successful batch. It is always at most $`r\log(1+KT)`$, since each feature has squared norm at most one. But $`Kd/4\gt r\log(1+KT)`$ by (5), for example using $`\log(1+A^6)\le8A`$. Thus the procedure stops before exhausting its budget. A union bound costs $`NK\exp(-dT)\lt1/100`$. No eigenspace in (9), true feature norm or determinant needs to be computed.

## Finite implementation

Here are details of how to realize the uniform estimates despite the unknown prefix and suffix laws. All accuracy parameters below have polynomial reciprocals. One may return a fixed generator on exhausting the round cap. Coefficient lengths, iteration counts and all numerical subroutines are bounded irrespective of whether a statistical check succeeds.

### The gradient solver

For each suffix, view the left side of (6) before the norm as a function $`G(b)`$. It is the gradient of the convex function

```math
\mathbb E_\pi\left[\int_0^{b\cdot f(U)}
    \log([x]/q_0(U,w))\,dx\right]+\kappa\|b\|_2^2/2 .
```

This function is coercive by the bounded integrand. Its gradient is $`\kappa`$-strongly monotone by scalar monotonicity and $`M_0=RJ+\kappa`$ Lipschitz by the bounded slope on the clipping interval and $`\|f\|_2^2\le J`$. Its unique zero $`b_*`$ satisfies $`\|b_*\|\le B/2`$. In fact $`hH\ge-RL`$ everywhere, since the product is nonnegative outside the clipping interval. Taking the inner product with the zero gives $`\kappa\|b_*\|^2\le RL=\kappa B^2/4`$.

Take steps $`b\mapsto b-\sigma G(b)`$ from zero with $`\sigma=\kappa/M_0^2`$. Expanding the squared difference and using both gradient bounds proves that this is a contraction of factor at most $`1-c`$, $`c=\kappa^2/(2M_0^2)`$. Write $`a_*=\zeta/(10B)`$ and $`\nu=c a_*/(8M_0)`$. Require the whole step to be accurate within $`\nu`$ in Euclidean norm. The accumulated perturbation from the ideal iterates is then at most $`\nu/c`$. After $`\lceil c^{-1}\log(4BM_0/a_*)\rceil`$ steps the distance to the zero is less than $`a_*/M_0`$, giving (6) including the final norm bound. All iterates lie in the coordinate cube $`[-2B,2B]^J`$. One can always clamp each step into that cube after rounding, since coordinatewise clamping does not increase distance to the zero. Reject the round's computation to the zero vector if the final squared norm exceeds $`B^2`$ at a queried suffix. This last fallback is never used on the good event and makes the evaluator total on all data.

### Sampling the gradient and normalizer

The prefix records required at a cut are estimates of numbers in $`[-1,1]`$ of just the following forms.

1. The current probe means $`f_j`$.
2. The joint means and letter frequencies in (3).

A record uses repeats only of that original prefix. A record for the earlier estimate of $`\widehat B`$ requires only the second list. All later-cut functions needed to compute the second list have already been frozen. For the first list, freeze the current probes before sampling a new gradient batch. The lists have polynomial length, and all their entries can be estimated to any inverse polynomial tolerance by averaging bounded observations.

For the normalizer, average (3) over a fresh independent batch of original prefixes using the second list. As a function of $`b^+(w)`$ and the record coordinates on the above cubes, (3) is uniformly polynomially bounded and Lipschitz. One takes a dot product, a minimum and a maximum with the specified endpoints. The batch average uses the same fixed records for any $w$. For (6), a separate independent batch per round estimates $`\mathbb E_\pi f_j H`$. Conditional on the normalizer records and the probes, the random integrand depends on $w$ only through its first letter, the coefficient vectors $`b,b^+`$ and one scalar $`\widehat B_a(w)\in[0,R]`$. These parameters need not be independent of the data when the estimate is used.

For explicit bounds, use sup distances on all continuous parameters and record entries. Let $`U_0=100 J(B+1)(R+1)`$. Both dot products, the endpoints and the clipped products in (3) and (6) have Lipschitz constant at most $`U_0`$, by expanding the difference of two products. Division in the baseline has denominators at least $`\lambda`$ and numerator at most $R$. Each subsequent log of a clipped value has slope bounded by $R$ on the clipped interval. Therefore one common Lipschitz bound for (3), the gradient integrands $`f_jH`$, and $H$ itself is

```math
U_1=100 U_0^2(R+1)^2(1+1/\lambda)^2 .
```

Their absolute values are bounded by $L$. Empirical record entries can be clamped to their indicated ranges, with letter frequencies in $`[0,1]`$. For a requested uniform scalar accuracy $`0\lt\omega\le1`$, take a deterministic grid of mesh at most $`\omega/(16U_1)`$ in the at most $`2J+1`$ parameters, and include all letter choices. With exact record means, Hoeffding's inequality on this grid has logarithmic size cost at most

```math
\log q+(2J+1)\log(3+64(B+R+1)U_1/\omega).
```

For instance use $`\lceil32L^2\omega^{-2}\log(2D_0/\delta)\rceil`$ original records per batch for $`D_0`$ scalar grid tests, giving error at most $`\omega/4`$ on the grid with failure probability at most $`\delta`$. Include the factor $J$ in $`D_0`$ when testing all gradient coordinates. The grid is used only for analysis. Two grid interpolation errors, perturbing all record entries by at most $`\omega/(16U_1)`$, and numerical evaluation within $`\omega/8`$ still give error below $`\omega`$. Record tolerances use a second Hoeffding bound with a union over the polynomially many entries and records, for example $`\lceil2t^{-2}\log(2D_1/\delta)\rceil`$ repeats for $`D_1`$ entries to tolerance $t$.

Use $`\omega=\lambda`$ for the normalizer and $`\omega=\min(1,\nu/(4J(1+\sigma)))`$ for the gradient coordinates. Round step coordinates within $`\nu/(4J)`$. These choices meet the preceding step budget. For validation use new originals and repeat records to estimate $H$ on the original suffix to within $`\theta/4`$ pointwise on the batch, then average with Hoeffding error at most $`\theta/4`$. For new probe anchors, approximate $H$ uniformly in $w$ to within $d$ before dividing by $L$, using the same record perturbation bound. These last two operations use fixed functions on the sampled records, so only the record estimates and validation average need concentration. In each case the numerical evaluation tolerance can be taken to be one eighth of the requested scalar tolerance.

One may assign $`\delta=1/(10000N(K+1))`$ to each of the preceding batch failures, including record estimation. There are fewer than $`20N(K+1)`$ such events. Each bound is conditional on the previously frozen data. Together with (9) this gives the advertised simultaneous success probability. If there are no internal cuts the construction is empty.

### Bit work and access audit

Store and pass probe values and solver coordinates as dyadics rounded within their respective budgets. For rational inputs in $`[1/R,R]`$, logs can be computed to inverse polynomial error by the series for $`2\sum_{j\ge0}z^{2j+1}/(2j+1)`$ with $`z=(x-1)/(x+1)`$. Here $`|z|\le1-1/R`$ for $`R\ge1`$, so polynomially many terms and polynomial bit lengths suffice by a geometric tail bound. Use a difference of logs for $H$. Averages and the remaining rational arithmetic with step rounding have polynomial lengths. Sample and iteration bounds can be increased using bit-length upper bounds for logarithms.

There is no recursive expansion over all letters or all descendant addresses. To evaluate the stored functions on one suffix, first evaluate the next cut on its one remaining suffix. At the current cut compute the normalizer from the stored records, then visit rounds in chronological order. Each round computes one coefficient vector at this suffix using its fixed gradient records. New probe values at this suffix use the saved anchor records and this same vector. Cache each round's values. Thus the work on one suffix is bounded by a sum over cuts and rounds of polynomial costs. While collecting new records, evaluate the already frozen functions on each actual sampled suffix in this way. No such evaluation needs fresh oracle calls.

In particular the only uses of a hypothetical child address $`ua`$ are multiplied by $`z_a(u)`$ and implemented by (3) at $u$. Even if no repeat begins with $a$, all empirical expressions are defined. All repeated draws used for a given record start at the same original prefix. The held-out suffix in joint validation comes from that original word. No derivative of an unknown suffix probability or value of an unknown conditional density is queried.

## Overlaps and paid realization

Use the dimension and accuracy parameters of [the conditional compiler](i20-rank-learnquantum.md#selecting-the-implicit-frames) with requested TV tolerance $`\varepsilon/2`$, constant failure budget $`1/10`$ and nonnegative rank bound $r$. Write $m$ for its number of sampled addresses per cut and $`\xi\le1`$ for the requested raw overlap accuracy. Both $m$ and $`1/\xi`$ are polynomial in $`N,q,2^r,1/\varepsilon`$. The addresses are obtained on fresh original words independently of posterior training. For a conservative bound use $`M=10N(m+1)(q+1)`$ and

```math
\theta=\frac{\xi^2}{10^8 N M}.
```

At one cut with suffix marginal $`\mu_t`$, a sampled address $u$ has conditional suffix law with density $`p_t(u,w)`$ relative to $`\mu_t`$. Predict by $`v_t(u,w)`$. For a sampled previous address $x$ and a deterministic first letter $a$, the target on the remaining suffixes is the subprobability density

```math
z_a(x)p_t(xa,w).
```

Predict this by (3) at $x$ with predictor $`v_t`$. The case $t=1$ uses the empty original prefix, and $`v_N=1`$ handles the last letter. By (1), the expected squared error of the square roots in $`L^2(\mu_t)`$ is at most $`8N\theta`$ for a within-cut address. For the subprobabilities at $x$, the sum of these expected errors over $a$ has exactly the same bound by the true prefix law one letter later. This analysis is conditional on good training of the predictors and uses no lower bound on the letter probability.

There are at most $M$ requested functions across the two types. Markov and a union bound give root error at most $`\xi/32`$ for all of them except with probability below $`1/100`$. Estimate the feature records at their original addresses to make the predictor value errors uniformly at most $`(\xi/32)^2`$, using the same bounded repeat estimates as above with another $`1/100`$ failure allowance. The additional root error is at most $`\xi/32`$. Thus inner products of the empirical roots differ from the desired ones by at most $`2(\xi/16)+(\xi/16)^2\lt\xi/4`$, since the true norms are at most one.

For the within-cut pairs integrate these products against $`\mu_t`$. For the adjacent pairs use the subprobability root for the earlier address and the usual root for the later address. This integral is exactly the inner product with a prepended deterministic letter when using true roots. Sample $`\mu_t`$ by ignoring the prefixes of fresh original words. All predicted densities lie in $`[0,R]`$, so Hoeffding to $`\xi/4`$ and a union bound over the polynomial number of pairs cost polynomially many words, with another $`1/100`$ failure allowance. Evaluate products of roots by dyadic comparison of squares to $`\xi/4`$ and clip the final estimates to $`[0,1]`$. The raw errors are below $`\xi`$. Identity overlaps of singleton endpoints are known.

The [checked frame and contraction bounds](i20-check-learnquantum.md#ties-compilation-and-physical-cost) require only these simultaneous errors and the independent sampling of addresses for population concentration. They do not require independence of entry estimates. They yield rational Kraus lists with explicit residual resets and success probability greater than $`2/3`$ for TV at most $`\varepsilon/2`$. More precisely, their address failure bound and all the above training failure allowances sum to less than $`1/3`$. On arithmetic feasibility failure use their fixed fallback generator. The phase of the procedure estimating affinities works at polynomial cost in ordinary rank and the requested overlap parameters. The exponential dependence on $r$ in the final bound comes from the supplied dimension and associated precision.

For high confidence train $`O(\log(2/\beta))`$ independent candidates to ensure one such success except with probability $`\beta/2`$. Use the [bounded original-path score](i20-rank-pathquantum.md#a-check-of-any-proposed-generator) on fresh data with excess tolerance $`\varepsilon/2`$ and failure probability $`\beta/2`$ to select among **only these candidates**. Thus there is no exhaustive search. This preserves the bit, sample and deployment bounds.

## Scope and checks

[Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) use chosen prefix queries to learn a polynomial-time sampler at exact ordinary rank. Here all new samples branch only from original words. The [probe method](i20-synth-affinity.md#training-signed-scores-from-repeated-suffixes) at `c624a457c` uses supplied well-conditioned features to evaluate signed scores. The present construction discovers tests adaptively and controls average entropy, without a smallest singular value. This gives the needed accuracy on random addresses. It gives no such guarantee at individual adversarially chosen rare addresses. No priority claim is made.

The exact rank hypothesis enters both (1) and (9), and bounds the dimension in the determinant argument. Small absolute error of separate fits gives neither this exact rank nor the same squared density bound. The [hidden-table example](i20-rank-pathquantum.md#two-laws-with-different-affinities) separates the overlap tasks, even though accurate generation is easy on that example. No result for the full approximate-rank learning problem is asserted.

The proof is handwritten. [Lean](i20-rank-exactpath.lean) verifies `ExactPath.clip` for the sign in (7), `contraction` for the squared gradient step, `excess` for the scalar form of (8), and `update` for the perturbation estimate after (9). They report `propext`, `Classical.choice` and `Quot.sound`. The spectral, uniform estimation and recursive evaluation arguments have not been formalized.

[Python](i20-rank-exactpath.py) checks the identities on six-bit parity laws, including a hard zero, and a three-component product mixture. This is a small population replay with explicit tables, Newton solves and deterministic best anchor choices to check the determinant increase. The proof instead uses sampled records, damped gradient and random batches. The last readout uses original addresses with 100,000 repeats each and 100,000 independent marginal samples. It gave affinities about 0.52780 against 0.52678, 0.02000 against zero with clipping level 5,000, and 0.99364 against 0.99316. These checks do not implement the worst-case polynomial budgets or verify the full training algorithm.

```sh
python3.13 -B metrics/information-dec20/i20-rank-exactpath.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-exactpath.lean)
```
