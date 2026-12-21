# Optimal whole-word TV for a bilinear profile with two spectral scales

MIX · `j20-mix-spectral-profile-limit` · 21 December 2026 UTC · start `0b91a7631`. Hand proof using the [dense fluctuation result](j20-mix-dense.md). Partial Lean and finite checks below. Independent verification and priority open.

## Decision

**Yes, when optimizing over subexponential lists.** Fix a bounded continuous positive function $f$. For two independent uniform registers $`x,y`$ of $n$ signs each write $U$ for their joint law and set

```math
 A=C+B,\qquad H=x^\top C y,\qquad Z=x^\top B y,\qquad \frac{dP_n}{dU}=\frac{f(H+Z)}{\mathbb E_U f(H+Z)} .
```

Take $`\|A\|_{\rm F}=1`$, $`\|A\|_{\rm op}=o(1)`$. Split the singular expansion into two disjoint parts with

```math
 r=\mathrm{rank}(C)=o(n),\qquad \|B\|_{\rm op}=O(n^{-1/2}), \qquad \|C\|_{\rm F}^2\to a,\qquad \|B\|_{\rm F}^2\to v=1-a\in(0,1).
```

The matrices can use all the same physical spins and edges. The generator knows the model and draws a single label followed by a visible quadratic Gibbs word with arbitrary label-specific fields, edges and strengths. Allow limits. Charge the number of labels. Computation, precision, normalization and private randomness are free. A list of size $M$ uses $`\lceil\log_2 M\rceil`$ fixed address bits. Write $`e_n(M)`$ for minimum TV on the full word.

Let $`\gamma`$ be standard normal, and for $`0\le v\le1`$ define

```math
 \begin{aligned} d\mu_v(h,z)&=\frac{f(\sqrt{1-v}\,h+\sqrt v\,z)}{\int f\,d\gamma}\,d\gamma(h)\,d\gamma(z),\\[0pt]
 D(v)&=\min_{\lambda\in\mathcal P(\mathbb R^2)} \mathrm{TV}\big(\mu_v,\mathcal L(S,L+G)\big), \quad (S,L)\sim\lambda,\quad G\sim\gamma\text{ independently}. \end{aligned}\qquad (1)
```

Thus the first coordinate is free, and the location of the residual can depend on that coordinate. In original units the independent residual variance is $v$.

* Every sequence of generators $`Q_n`$ of label entropy $`o(n)`$ satisfies $`\liminf\mathrm{TV}(P_n,Q_n)\ge D(v)`$.
* Every fixed error strictly above $`D(v)`$ is attained for all large $n$ with $`\log M=O(r+1)`$. In particular

```math
 e_n(M_n)\to D(v) \quad\text{if}\quad r=o(\log M_n),\quad \log M_n=o(n). \qquad (2)
```

* At fixed tolerance strictly below $`D(v)`$ the log count is $`\Theta(n)`$. The lower follows by subsequence selection and the upper by point masses. For nonconstant $f$, $`D(v)\gt0`$ at every $`v\gt0`$. For a **prescribed smaller** list (2) can fail, as the explicit example below shows.

This determines the fixed-error threshold from $f$ and the variance split, without optimizing on any finite spin system. It makes no finite-size decision at equality. The last section on arbitrary spectra removes the two-scale promise for the best subexponential error.

## Conditional fluctuation after a noisy observation

Here is the lower argument in the slightly more flexible form needed below. Replace $n$ in the rank, residual operator norm and entropy conditions by a scale $`t\to\infty`$ with $`t\le n`$. Thus $`r=o(t)`$, $`\|B\|_{\rm op}=O(t^{-1/2})`$ and label entropy is $`o(t)`$. Keep the original word length.

Write $`a_n=\|C\|_{\rm F}^2`$, $`v_n=\|B\|_{\rm F}^2`$, $`H_0=H/\sqrt{a_n}`$ and $`Z_0=Z/\sqrt{v_n}`$. Under $U$ the two standardized scores converge jointly to independent standard normals. Apply the [bilinear CLT in `6fefb762c`](j20-mix-spectral-tail.md#low-rank-suffices) to each fixed linear combination, using orthogonality for the variance. Therefore the normalizer tends to $`\int f\,d\gamma\gt0`$, the target density is uniformly bounded and the target summaries converge to $`\mu_v`$.

First apply the [power estimate `f9abf67f5`, (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) with power loss $`[t(1+H_{\rm lab})]^{-1/2}`$ for initial label entropy $`H_{\rm lab}`$. This replaces the proposed law by a quadratic mixture $`Q'`$ with error increased at most $`o(1)`$ and

```math
 d=\mathbb E_j D_{\rm KL}(Q'_{w\mid j}\Vert U)=o(t),\qquad w=(x,y).
```

Indeed the mixture deficit and new label entropy are both $`o(t)`$ and their sum bounds $d$. The power estimate uses unnormalized powered components and gives the missing mass to the uniform law. This step accommodates very concentrated proposals at fixed error.

### Cost of the record

Take the $`k=2r`$ orthonormal rows $W$ extracting the two singular frames of $C$. Add to both experiments the **same channel** from the word,

```math
 Y=Ww+\sqrt s\,N,\qquad N\sim N(0,I_k),\qquad s=\sqrt{(1+d+k)/t}.
```

Write $`\widehat H`$ for the bilinear score on the two halves of $Y$ with the singular values of $`C/\sqrt{a_n}`$. Under $U$ its mean squared difference from $`H_0`$ is $`2s+s^2`$ by expanding the independent noises. Hence under $`P_n`$ the measured pair $`(\widehat H,Z_0)`$ still converges to $`\mu_v`$. **We only need this approximation on the target.** On the proposal we keep the actual noisy observation, including all its possible large values.

Under $`Q'`$ the conditional word law given $`j,Y`$ is quadratic. The new log likelihood is a constant minus $`\|Y-Ww\|^2/(2s)`$. Closure is preserved by multiplying by this positive function. Its average deficit satisfies

```math
 \begin{aligned} d'&=d+I_{Q'}(w;Y\mid j) \le d+\frac{\mathbb E_{Q'}\|Ww\|^2}{2s}\\[0pt]
 &\le d+\frac{4d+2k\log2}{2s}\le(s^2+2s)t=o(t).  \end{aligned}\qquad (3)
```

For the first inequality compare each conditional observation with $`N(0,sI_k)`$, whose average divergence also includes a nonnegative output divergence. For the next inequality, linearize $`\exp(\|Ww\|^2/4)`$ by a standard Gaussian and use the sign moment bound and orthonormal rows to get uniform expectation at most $`2^{k/2}`$. Apply the entropy inequality within each label. Charging the projected energy in this way allows $t$ much smaller than $n$.

### Independence from the record

Apply [`bdf00afc4`, (3)–(6)](j20-mix-dense.md#factorization-and-recording-the-internal-score) starting at the record $`(j,Y)`$. The symmetric matrix of $`Z_0`$ has off-diagonal blocks $`B/\sqrt{v_n}`$ and its transpose, zero diagonal blocks, squared Frobenius norm two and stable rank $`\Omega(t)`$. We obtain on a coupling

```math
 Z_0(w)=L_n+Z_0(w_*)+o_{L^2}(1), \qquad w_*\sim U\text{ independent of }(\widehat H,L_n). \qquad (4)
```

To make the use of a continuous initial observation explicit, the starting input to that argument is the **mean conditional deficit** $`d'`$, with no further charge for the initial record. With $g$ a slowly diverging power of two such that $`g(d'+\log g)=o(t)`$, conditional doubling on disagreement masks gives independent groups. Its transcript divergence to fair masks with the **same initial record law**, plus final mean deficit, is at most $`gd'`$. Thus the internal edge matrix has mean squared Frobenius norm $`o(1)`$ by (3) of that proof. Revealing rounded within-group scores and the [covariance records `34f0bd078`, (4)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs) leaves mean deficit $`o(t)`$. These steps are measurable. For example, when a unit direction of conditional variance above 64 exists, use the first such direction in a countable dense list. Rounding uses a fixed tie rule and every nontrivial split reduces finite support along the branch. The successive coupling within groups yields a fresh uniform word independent of the entire record. The quadratic expansion in (5)–(6) there has a record-measurable shift and mean square remainder $`o(1)`$ by the operator norm bound. This proves (4) without a differential entropy bound on the initial record or any sampling of a label by the target.

### Taking limits

Along a subsequence realizing the lower limit of errors, take a further weak limit of $`(\widehat H,L_n)`$ on $`[-\infty,\infty]^2`$. Equation (4) adds an independent standard Gaussian in the second coordinate in the limit. Indeed finite translations act continuously at the two infinities and the remainder vanishes in the bounded arctangent metric. TV data processing to the noisy pair and weak lower semicontinuity on this compact space give the lower bound with the extended law. Nonfinite locations give only nonfinite outcomes. Moving them to $`(0,0)`$ before adding the noise can only increase overlap with the target. The same compactness argument for a minimizing sequence proves attainment in (1).

The case $`v=1`$ needs only $`Z_0`$, since $H$ tends to zero in uniform mean square. The free coordinate in (1) can then be dropped by projection and restored by an independent standard normal. The proof uses no observation in this case. At $`v=0`$ the lower bound is zero.

## Constructing the whole-word law

For this direction only $`r=o(n)`$, the uniform joint CLT and bounded exponential moments of $`Z_0`$ at each fixed parameter are needed. The latter follow from [`bdf00afc4`, (2)](j20-mix-dense.md#uniform-estimates). In particular no lower bound on stable rank proportional to $n$ is needed for construction.

First fix a location law in (1) at the minimum. Add independent noise of variance $`\tau^2`$ to its first coordinate for $`0\lt\tau\lt1`$. The error increases by at most the TV distance between $`\mu_v`$ and its own smoothing, tending to zero by translation continuity of its integrable density. At fixed $`\tau`$, approximate the smoothed mixture by finitely many locations in TV, discarding a small tail and gridding a compact set. This uses continuity of translations of the common normal kernel as in [`f9abf67f5`](j20-mix-profile.md#upper-bound-on-the-whole-cube).

For each such location $`(u,\theta)`$ the limiting density relative to $`\gamma\otimes\gamma`$ is proportional to

```math
 g(h)e^{\theta z},\qquad g(h)=\exp\left[-\tfrac12(\tau^{-2}-1)h^2+u\tau^{-2}h\right].
```

In particular $g$ is bounded and Lipschitz. Use $`g(H_0)e^{\theta Z_0}`$ as an intermediate word density, normalized separately. The normalizers have positive limits. The TV between the target and this finite mixture converges to the TV of the corresponding limiting laws. Indeed write it as half the uniform expectation of the absolute density difference, apply the joint CLT and use bounded second moments for the finite list of exponential factors. This step controls the whole word, although the CLT alone gives only weak convergence of summaries.

To implement a term choose a small fixed observation variance $`s\gt0`$ and form $`\widehat H`$ as above. Replacing $`g(H_0)`$ by $`\mathbb E[g(\widehat H)\mid w]`$ costs at most

```math
 \mathrm{Lip}(g)\sqrt{(2s+s^2)\mathbb E_U e^{2\theta Z_0}}
```

in unnormalized mean absolute error by Cauchy. Write $`f_w`$ for the density of $Y$ and $`\rho`$ for the density of $`N(0,(s+2)I_k)`$. The [projection estimate `830227665`](j20-synth-projection-cover.md#gaussian-second-moment) gives $`\mathbb E_U\int f_w^2/\rho\le (1+2/s)^{k/2}`$. Average

```math
 g(\widehat H(y)) e^{\theta Z_0(w)} f_w(y)/\rho(y)
```

over $M$ common iid draws of $y$ from $`\rho`$. The expected unnormalized mean absolute error from this replacement is bounded by

```math
 \frac{\|g\|_\infty}{\sqrt M} \mathbb E_U\left[e^{\theta Z_0}\left(\int f_w^2/\rho\right)^{1/2}\right] \le \|g\|_\infty\sqrt{\frac{\mathbb E_U e^{2\theta Z_0}(1+2/s)^r}{M}}. \qquad (5)
```

This uses the pointwise variance first and then Cauchy under the uniform law. Each draw gives a quadratic score in the word, including the residual tilt. Normalize the total using component masses for the label probabilities. If a nonnegative density of mass $p$ is approximated in mean absolute error $`\delta\lt p`$, the normalized TV error is at most $`\delta/p`$ by the triangle inequality. Thus for every fixed slack we can take $s$ sufficiently small and then $`\log M=O(r+1)`$ for each term. The number of terms depends only on the desired limiting accuracy and profile. This proves (2).

At $`v=1`$ drop $H$ and use just the finite residual shifts, since replacing $`f(H+Z)`$ by $`f(Z_0)`$ costs $`o(1)`$ in uniform mean absolute error by boundedness, continuity and tightness. At $`v=0`$ use the same observation construction for $`f(H_0)`$ with no residual tilt, approximating $f$ on a compact interval by a bounded Lipschitz function and controlling tails by tightness. This gives arbitrarily small fixed error for $`\log M=O(r+1)`$.

## Dependence on the split

The function $D$ is continuous on the closed unit interval by dominated convergence of the densities in (1), since the comparison family there is fixed. It is nondecreasing. In original units, start at residual variance $v$ and transfer variance $`v-u`$ to the first coordinate, $`0\lt u\lt v\lt1`$. For old coordinates $`(h,z)`$ replace them by

```math
 (h+z-z',z'),\qquad z'=(u/v)z+\sqrt{u(v-u)/v}\,G'
```

with fresh standard normal $`G'`$. Under the independent unweighted normals of variances $`1-v,v`$, the outputs are independent centered normals of variances $`1-u,u`$. The sum is preserved, so the tilted target maps to the tilted target. On a comparison input with fixed first coordinate and residual location and with residual noise variance $v$, the noises in $`z-z'`$ and $`z'`$ are independent by zero covariance. Thus this same channel maps the comparison family into the one at $u$. Data processing gives $`D(u)\le D(v)`$ and continuity gives the endpoints.

For $`v\gt0`$, zero distance requires the conditional density of the second coordinate given the first, relative to $`\gamma`$, to be a Gaussian location mixture ratio. Any nonzero shift law with positive mass on a bounded interval strictly on one side of zero yields an unbounded ratio in that tail, by the factor $`\exp(\theta z-\theta^2/2)`$. The target ratio is bounded for each fixed first coordinate. Attainment and disintegration therefore force only zero shifts, which requires $f$ constant by continuity. Conversely constants and $`v=0`$ give zero distance.

## Explicit thresholds and the cost between them

Take $`f(t)=\exp(-ct^2/2)`$ with $`c\gt0`$. For $`0\lt v\lt1`$ the limiting target in original coordinates has first marginal $`N(0,(1-v)(1+cv)/(1+c))`$. Given first coordinate $h$, completing the square gives

```math
 Z\mid h\sim N\left(-\frac{cv}{1+cv}h,\frac{v}{1+cv}\right).
```

A comparison law can preserve this first marginal and conditional mean and use variance $v$. This is optimal even with a free first marginal. For each $h$ take the interval centered at that conditional mean on which the narrower normal density exceeds the wider one with the same center. It has the same conditional target mass for every $h$. Every shift of the wider normal assigns at most the centered mass, since its density decreases with distance to its center. Integrating this single moving-interval test gives a lower bound equal to the TV attained by the proposed law. Consequently, with $`\Phi`$ the standard normal CDF,

```math
 D(v)=d(cv),\qquad d(q)=2\big[\Phi(\sqrt{1+q}\,R_q)-\Phi(R_q)\big], \quad R_q=\sqrt{\log(1+q)/q}\ (q\gt0),\quad d(0)=0. \qquad (6)
```

Here $`R_q`$ is the density crossing point in units of the wider standard deviation. The endpoints follow by continuity. The function $d$ is strictly increasing since at every fixed positive radius the mass of the narrower centered interval increases strictly with $q$, and the optimum at positive $q$ has positive finite radius.

Suppose also that the $r$ nonzero singular values in the head are equal. Then the stable rank of the full score matrix is $`\Theta(r)`$, since the squared head mass tends to $`1-v\gt0`$ and $`r=o(n)`$. For this profile the optimal counts at fixed TV obey

| Tolerance | Count |
| --- | --- |
| $`\epsilon\gt d(c)`$ | One, by uniform sampling and the CLT |
| $`d(cv)\lt\epsilon\lt d(c)`$ | $`\log M=\Theta(r)`$ |
| $`\epsilon\lt d(cv)`$ | $`\log M=\Theta(n)`$ |

Indeed [`bdf00afc4`, (1)](j20-mix-dense.md#statement) on the **full** score gives the lower threshold $`d(c)`$ at label entropy $`o(r)`$ by the same centered interval test. The middle upper bound comes from (5). For $`c=3,v=1/4`$ the two thresholds are approximately $`0.134535`$ and $`0.322675`$. At TV $`1/5`$, taking $r$ of order $`\log n`$ or $`\sqrt n`$ therefore gives polynomial or intermediate count respectively. The same variance split and profile can give different answers for the same prescribed budget, for instance $`\log M=(\log n)^2`$ rounded to generate an integer count. These statements hold also for dense singular frames. They price representation size and give no lower bound on the runtime of sampling the target by other means.

## All diffuse spectra for the sum profile

Keep $`\|A\|_{\rm F}=1`$, $`\|A\|_{\rm op}=o(1)`$, the same $f$ and the same uniform background. Drop the promise of two scales. For the singular values $`\sigma_i`$ of $A$ define

```math
 F_n(b)=\sum_{\sqrt n\,\sigma_i\le b}\sigma_i^2,\qquad v_-=\sup_{b\gt0}\liminf_n F_n(b),\qquad v_+=\sup_{b\gt0}\limsup_n F_n(b).
```

The thresholds $b$ in these formulas are **fixed before** the limit in $n$. For every sequence with label entropy $`o(n)`$,

```math
 \liminf_n\mathrm{TV}(P_n,Q_n)\ge D(v_-),\qquad \limsup_n\mathrm{TV}(P_n,Q_n)\ge D(v_+). \qquad (7)
```

One sequence with $`\log M_n=o(n)`$ attains both equalities. In particular if $`v_-=v_+`$ this determines the optimum limiting TV without a spectral gap assumption.

**Lower bounds.** Given the proposal sequence, use [the dyadic selection of `6fefb762c`, (3)](j20-mix-spectral-tail.md#selecting-the-scale-for-the-converse). Choose $`J_n\to\infty`$ so slowly that $`4^{2J_n}(1+H_{\rm lab})/n\to0`$. Among $`b=2^j`$, $`J_n\le j\lt 2J_n`$, take a minimizer $`b_n`$ of

```math
 b^2 r_n(b)/n,\qquad r_n(b)=\#\{i:\sqrt n\,\sigma_i\gt b\}.
```

The sum of these quantities over the candidates is at most $`4/3`$ by summing geometrically for each singular value. Thus at scale $`t_n=n/b_n^2\to\infty`$ both rank $`r_n(b_n)`$ and label entropy are $`o(t_n)`$, and the operator norm on the remaining part is at most $`1/\sqrt{t_n}`$. For any subsequence with $`F_n(b_n)\to v`$, the observation and fluctuation proof gives lower limit at least $`D(v)`$, including endpoints.

For a subsequence attaining the lower limit of errors pass to a further one on which $`F_n(b_n)`$ converges. Its limit is at least $`v_-`$ since $`b_n`$ eventually exceeds each fixed threshold. For the upper limit take an increasing sequence $`n_j`$ with $`b_{n_j}\ge j`$ and $`F_{n_j}(j)\ge\limsup_n F_n(j)-1/j`$. Every further convergent subsequence of the selected residual masses has limit at least $`v_+`$. Monotonicity of $D$ gives both inequalities in (7).

**One attaining sequence.** Now choose the cutoff independently of any proposal. Pick increasing integers $`N_j`$ so that for all $`n\ge N_j`$,

```math
 F_n(j)\le\limsup_m F_m(j)+1/j .
```

Before selecting $`N_{j+1}`$, choose $`n_j\ge N_j`$ with $`F_{n_j}(j)\le\liminf_m F_m(j)+1/j`$, and require $`N_{j+1}\gt n_j`$. Use cutoff $j$ throughout $`N_j\le n\lt N_{j+1}`$. The selected masses have lower and upper limits $`v_-,v_+`$ by these inequalities and eventual domination of every fixed cutoff. The retained rank $`r_n\le n/j^2`$ is $`o(n)`$. Use budget $`M_n=\lceil\exp(\sqrt{n(r_n+1)})\rceil`$ and take an optimal list for each $n$, which exists by finite-dimensional compactness in closure. On every subsequence where the selected mass tends to $v$, the construction gives upper limit at most $`D(v)`$ since $`(r_n+1)/\log M_n\to0`$. Thus both upper bounds matching (7) hold for this one sequence. The cutoff may depend on the entire matrix sequence. Neither an online procedure nor uniform finite-size rates are asserted.

In the original two-scale case $`v_-=v_+=v`$ since for every sufficiently large fixed cutoff all the residual singular values are included and the head contributes at most $`b^2r/n`$. This recovers the same answer.

## Scope, prior comparisons and checks

[`3376a5c96`](j20-mix-smooth-tail.md) decided vanishing error and [`79749174b`](j20-mix-coupled-profile.md) detected one obstruction invisible in separate marginals. Here the noisy observation becomes part of the initial record in (3)–(4), so a joint comparison works at fixed positive error with no tightness assumption on proposal summaries. The upper argument pays for the head and residual jointly. The dyadic selection in (7) is from the [spectral tail result](j20-mix-spectral-tail.md), [checked at `d4127228f`](j20-check-spectral-tail.md). That check does not validate this new deduction.

The closest external construction used for comparison is [Cuff, Corollary VII.2, (106)–(108)](https://arxiv.org/pdf/1208.4415v3#page=16), bounding expected output TV for an iid codebook and uniform index through a given channel. Here (5) uses a Gaussian design proposal with normalization and component weights chosen afterward. [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5) is a Gaussian identity for positive quadratic terms. Neither supplies the joint converse for unrestricted mixtures. The result concerns the cost of converting a known scalar potential into a visible quadratic mixture, even when the target itself can be sampled cheaply. For instance rejection from uniform takes bounded expected trials for a fixed bounded profile of positive limiting mean. Archive and primary searches did not establish priority. The critical equality cases and exact rates for prescribed budgets comparable in logarithm to the head rank remain open.

[Python](j20-mix-spectral-profile-limit.py) checks 37,632 posterior score updates with overlapping frames and strong priors, 450 dyadic spectra and 15,120 rational square completions with variance splits. At $`c=3,v=1/4`$ it sums the ideal intermediate word comparison for five disjoint diagonal examples with $m$ head and $`m^2`$ residual terms. At $`m=80`$ the computed TV is about $`0.134532`$. This probes convergence before list discretization. [Lean](j20-mix-spectral-profile-limit.lean) checks `posteriorCharge`, `posterior`, `completion`, `pointTest`, `splitMean` and `splitCovariance` at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. These verify algebra in (3), the posterior update, Gaussian square completion, test weighting and the splitting channel. All analytic limits, probabilistic estimates and applications of earlier proofs remain handwritten.
