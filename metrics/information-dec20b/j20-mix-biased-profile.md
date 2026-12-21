# Recovering the full Gaussian fluctuation on a biased product cube

MIX · `j20-mix-biased-profile` · 21 December 2026 UTC · start `c5c97f426`. Hand proof with a Lean proof of the finite-measure deconvolution and finite checks. Independent verification and priority open.

## Decision on the specified model

**Yes.** Start with two registers each containing $n$ iid Bernoulli bits of mean $`1/3`$, with law $`\Pi`$. Center and standardize each bit, calling the resulting word $`X=(x,y)`$. For real matrices with $`\|A\|_{\rm F}=1`$ and $`\|A\|_{\rm op}=O(n^{-1/2})`$, put

```math
 T(X)=x^\top Ay=\tfrac12 X^\top W X,\qquad W=\begin{pmatrix}0&A\\[0pt]
 A^\top&0\end{pmatrix},\qquad \frac{dP}{d\Pi}=\frac{f(T)}{\mathbb E_\Pi f(T)} .
```

The profile $f$ is fixed, bounded, continuous and strictly positive. The designer knows the exact model. A generator chooses a single hidden label then draws a visible word by a quadratic Gibbs law on all bits. Fields, edges and strengths can vary arbitrarily with the label. Limits are allowed. Standardizing is an invertible coordinatewise affine change, preserving this family. Work, sampling randomness, precision and normalization are unpriced.

Write $`\gamma_v=N(0,v)`$, $`\gamma=\gamma_1`$, and $`\gamma_f=f\gamma/\int f\,d\gamma`$. For every $`M_n\to\infty`$ with $`\log M_n=o(n)`$, the minimum whole-word TV with at most $`M_n`$ labels satisfies

```math
 \lim_n e_n(M_n)=D(1)= \min_{\lambda\in\mathcal P(\mathbb R)}\mathrm{TV}(\gamma_f,\lambda*\gamma). \qquad (1)
```

This is the **same** threshold as for fair signs at [`66fd442aa`, (1)](j20-mix-spectral-profile-limit.md). It holds for the diagonal $`I/\sqrt n`$ and dense frames alike. The converse requires only sublinear label entropy. At fixed TV strictly below $`D(1)`$, entropy is $`\Omega(n)`$ and the label count is exponential, with a matching upper order by point masses. Strictly above, a bounded count suffices. Counts at equality are left open. The log count prices the address length up to choice of log base and integer rounding.

For example, at $`f(t)=\exp(-3t^2/2)`$ the threshold is about $`0.322675`$ by [`66fd442aa`, (6)](j20-mix-spectral-profile-limit.md#explicit-thresholds-and-the-cost-between-them). Here the comparison normal is narrower, of variance $`1/4`$. The interval between the two density crossings has maximal probability under the centered unit normal among all unit-variance shifts. This proves the lower bound and the original product law attains the limit.

## Transfer lemma

We prove the actual fluctuation statement at a more general scale. Let the independent bits have possibly distinct probabilities $`p_i\in[\delta,1-\delta]`$ for some fixed $`\delta\gt0`$. Retain the same standardization, using each site's parameters. Let $`t\to\infty`$ and $`\|A\|_{\rm op}=O(t^{-1/2})`$ with $`\|A\|_{\rm F}=1`$. For a single quadratic law $q$, including limits, suppose

```math
 d=D_{\rm KL}(q\Vert\Pi)=o(t).
```

Write $`\overline{\mathbb R}=[-\infty,\infty]`$ with its order topology. **Every subsequential weak limit on this compact space of the law of $`T(X)`$ under $q$ is a mixture of translates of $`\gamma`$, allowing mass at either infinity.** A shift at infinity stays there when adding finite noise.

The symmetry we need comes from a second word with the **product reference law**. Comparing two biased proposal words by agreement alone discloses information about their means. The [free cube method `0b91a7631`](j20-mix-weighted-band.md) guarantees only part of the variance. Here we will evaluate the same difference in two ways to recover all of it.

### First evaluation using the disagreements

For $`X\sim q`$ draw $`Y\sim\Pi`$ independently. Write $`b_i,c_i`$ for the raw bits of $`X,Y`$. Set

```math
 D=(X-Y)/\sqrt2,\qquad R_i=b_i+c_i,\qquad I_i=\mathbf1_{\{R_i=1\}},\qquad \alpha_i=2p_i(1-p_i).
```

Under $`\Pi\otimes\Pi`$, the $`I_i`$ are independent Bernoulli variables with means $`\alpha_i`$. Given $R$, $`D_i=0`$ on agreements and on disagreements $`D_i=\pm1/\sqrt{\alpha_i}`$ with independent fair signs. Under $`q\otimes\Pi`$ the conditional law of these signs has density proportional to $`q(X)/\Pi(X)`$ against the fair law. This is still quadratic because $X$ is affine in the remaining signs. Multiplication and conditioning on a positive-mass record preserve the property for limits. By the divergence chain rule the expected conditional deficit from the fair law is at most $d$.

The matrix acting on the remaining signs is

```math
 A_R(i,j)=\frac{I_i I_{n+j}}{\sqrt{\alpha_i\alpha_{n+j}}}A(i,j).
```

It has operator norm $`O_\delta(t^{-1/2})`$. Its squared Frobenius norm has expectation one under the reference. Changing one raw sum changes this square by at most a constant times the corresponding squared row or column norm of $A$. The sum of those squared changes is $`O_\delta(1/t)`$ by the operator and Frobenius bounds. Thus deviations by any fixed positive amount have reference probability $`\exp(-\Omega_\delta(t))`$ or smaller by bounded differences, with constants also depending on the amount and operator bound. Binary data processing at deficit $`d=o(t)`$ transfers convergence in probability to the actual record.

It follows that every limit of $`T(D)`$ on $`\overline{\mathbb R}`$ is a Gaussian location mixture of variance one with possible escaped mass. Here are details of the quantifiers. With probability tending to one, the conditional deficits are uniformly $`o(t)`$ by Markov and $`\|A_R\|_{\rm F}=1+o(1)`$ uniformly by slow choice of tolerances. Along **any** deterministic sequence of such records apply [`bdf00afc4`, (3)–(6)](j20-mix-dense.md#factorization-and-recording-the-internal-score) to the normalized matrix on the disagreement cube. Its symmetric block matrix has squared Frobenius norm two and stable rank $`\Omega_\delta(t)`$. That proof starts with a quadratic law of small deficit. It supplies an independent fair-word fluctuation plus a random shift up to vanishing mean square error, without requiring tight shifts. The independent fluctuation converges to $`\gamma`$. Returning the factor $`\|A_R\|_{\rm F}`$ to the shift leaves the fluctuation limit unchanged.

The set $`\mathcal G`$ of these extended mixtures is compact and convex in the weak topology. Indeed it is the continuous image of the probabilities on $`\overline{\mathbb R}`$ obtained by adding a fresh finite normal. For each continuous test on the compact line, its conditional expectation is therefore bounded above by its supremum over $`\mathcal G`$ plus a uniform $`o(1)`$ on the good records, by subsequence selection. Average and use separation of a compact convex set of measures by continuous tests. This proves the assertion for the unconditioned $`T(D)`$.

### Second evaluation using an independent product fluctuation

Expand directly,

```math
 2T(D)=T(X)+N_X,\qquad N_X=T(Y)-(WX)^\top Y . \qquad (2)
```

We claim that given $X$, $`N_X`$ tends in distribution to $`\gamma_3`$ in probability under $q$. The independence of the reference word is essential here.

First we show

```math
 \|WX\|^2\longrightarrow2,\qquad \|WX\|_\infty\longrightarrow0 \quad\text{in probability under }q. \qquad (3)
```

For $`U\sim\Pi`$ this follows by expanding the variance of $`U^\top W^2 U`$, bounded by a constant times $`\|W^2\|_{\rm F}^2=O(1/t)`$ using bounded fourth moments and independence. Its mean is $`\mathrm{tr}(W^2)=2`$. Also $`\mathbb E\sum_i(WU)_i^4\le C_\delta\sum_i\|W_{i,*}\|^4=O_\delta(1/t)`$.

Use the successive coupling of [`34f0bd078`, (5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs) with the reference probabilities $`p_i`$. More explicitly, condition on the coupled past and align a Bernoulli draw of conditional probability $`p_i'`$ for the proposal with one of probability $`p_i`$ for the reference. Standardized differences equal a predictable mean $`a_i`$ plus a martingale difference $`\zeta_i`$. Then

```math
 \mathbb E\|a\|^2\le C_\delta d,\qquad \mathbb E[\zeta_i^2\mid\text{past}]\le C_\delta |p_i'-p_i|.
```

Use the divergence chain rule and Pinsker for the first inequality and mismatch probability $`|p_i'-p_i|`$ for the second. By orthogonality and Cauchy,

```math
 \mathbb E\|W(X-U)\|^2 \le C_\delta\left(\|W\|_{\rm op}^2d+ \sqrt{d\sum_i\|We_i\|^4}\right)=o(1).
```

This proves (3). The coupled $U$ here is used only to compare norms and is distinct from $Y$.

Fix any deterministic sequence of vectors $`w=WX`$ satisfying (3). Replace the entries of $Y$ by independent standard normals in the characteristic function of $`T(Y)-w^\top Y`$ at fixed frequency. Terms through order two match since the polynomial is affine in each entry. The sum of third-order errors is bounded by a frequency-dependent constant times

```math
 \sum_i(\|W_{i,*}\|+|w_i|)^3=o(1).
```

Indeed the slope is a linear form in independent centered coordinates minus $`w_i`$, with its third absolute moment controlled by its fourth moment. The sum of squared bounds is bounded and their maximum vanishes. This is the degree-two case of the independent-input comparison in [Mossel, O'Donnell and Oleszkiewicz, H2 and Theorem 3.19](https://arxiv.org/pdf/math/0503503#page=18), after variance normalization. H2 requires independent centered variance-one inputs with uniformly bounded third absolute moments. Here the maximum coordinate influence vanishes by (3). The comparison applies to the fresh product sample.

For the resulting Gaussian vector $G$, the quadratic $`T(G)`$ converges to $`\gamma`$ by diagonalization, trace zero, variance one and vanishing operator norm. Indeed it is a sum of independent centered Gaussian squares with total third absolute moment $`O(\|W\|_{\rm op})`$. Project $G$ orthogonally away from $w$. The resulting change in the quadratic tends to zero in mean square because the difference matrix has rank at most two and operator norm $`O(\|W\|_{\rm op})`$, controlling both its trace and Frobenius norm. The projected quadratic is independent of $`w^\top G`$, whose variance tends to two. This proves the stated conditional limit by deterministic subsequence selection. Taking $`w=0`$ throughout the replacement and omitting the linear term gives the reference CLT for $T$.

### Recovering the missing variance

Pass to a subsequence on which $`T(X)`$ converges on the compact line, then a further one on which $`T(D)`$ also converges. The joint limit of $`T(X),N_X`$ is the first limit times $`\gamma_3`$. Indeed the conditional convergence of every bounded continuous test of $`N_X`$ holds in mean by boundedness. Thus it can be tested against any bounded continuous function of $`T(X)`$. Addition of a finite real is continuous at both infinities.

Write $`\mu`$ for the finite interior part of the limit of $`T(X)`$. By the first evaluation the finite interior part of the limit of $`2T(D)`$ is $`\nu*\gamma_4`$, where $`\nu`$ is the finite location submeasure after doubling the shifts. Equation (2) and the second evaluation give

```math
 \mu*\gamma_3=\nu*\gamma_4 \quad\Longrightarrow\quad \mu=\nu*\gamma . \qquad (4)
```

Cancel the nowhere-zero characteristic function of $`\gamma_3`$ and use uniqueness for finite measures. Escaped mass stays at its own infinity and may be assigned the corresponding infinite location. This proves the transfer lemma. The equation uses **finite submeasures**, so it does not require that the original shifts, or the original statistic, be tight.

### An initial observation can be retained

Suppose now there is a record $J$ with quadratic conditional law for $X$ and mean conditional deficit $`o(t)`$, and let $V$ be a measurable function of $J$ with values in a fixed compact metric space. Every joint limit of $`(V,T(X))`$ is a law of $`(S,L+G)`$ where $`(S,L)`$ is arbitrary on that compact space times $`\overline{\mathbb R}`$ and $`G\sim\gamma`$ is independent. To see this, discard records with excessive deficit at vanishing probability, then apply the preceding deterministic-sequence argument to the individual conditional laws. Along a further subsequence of any proposed violating records their $V$ values also converge. Compactness, convexity and the same continuous-test argument then give the asserted joint conclusion. No entropy of $J$ beyond the stated deficit condition is charged in this lemma.

In this application draw the auxiliary product word **after** the record, using $`\mathcal L(Y\mid J,X)=\Pi`$. Reusing noise or coordinates that influenced the record would invalidate the independence in (2) and could change the reference for the disagreement calculation.

## From the transfer lemma to the optimum

Under $`\Pi`$ the score converges to $`\gamma`$, hence the positive normalizer of the target converges to $`\int f\,d\gamma`$. In particular $`D_{\rm KL}(P\Vert\Pi)=O(1)`$. Apply [the power estimate `f9abf67f5`, (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) relative to $`\Pi`$, with power loss $`[n(1+H_{\rm lab})]^{-1/2}`$ for initial label entropy $`H_{\rm lab}=o(n)`$. This is valid because a product reference has affine log score, so geometric interpolation preserves quadraticity. The new mixture increases TV error by at most $`o(1)`$ and has both deficit and label entropy $`o(n)`$. By the chain rule its mean conditional deficit given the label is $`o(n)`$.

Apply the transfer lemma with scale $`t=n`$ and retain only the statistic. Take a weak limit on the compact line along a subsequence attaining the lower limit of the original TV errors. The new score law has limit in $`\mathcal G`$, and the target score law tends to $`\gamma_f`$. TV data processing and weak lower semicontinuity give the asserted lower bound since moving infinite locations to zero can only improve overlap with a finite target. The identical compactness and replacement give existence of the minimizer in (1).

For the upper bound, a fixed finite mixture of translates approximates any such candidate to arbitrary fixed TV accuracy by tightness and translation continuity. For shift $a$ multiply the original product law by $`e^{aT}`$ and normalize. This is a single quadratic component. To justify normalizer convergence let $`K=K_\delta`$ bound the subgaussian variance proxy of the standardized bits, which exists by boundedness and centering. For fixed $u$, linearizing an exponential square with a standard Gaussian gives

```math
 \mathbb E_\Pi e^{u x^\top A y} \le\mathbb E_\Pi e^{Ku^2\|Ay\|^2/2} \le\det(I-K^2u^2AA^\top)^{-1/2}=O_{\delta,u}(1).
```

The last estimate holds for large $n$ by the operator and Frobenius bounds. Use $`u=2a`$ to get uniform integrability. For a fixed finite list the whole-word TV is half the product expectation of the absolute density difference. The CLT and these moment bounds give convergence of this expectation to its Gaussian counterpart after the normalizers converge. This proves (1).

## Direct corollary for diffuse spectra

For the same standardized independent bits with probabilities bounded away from zero and one, all the conclusions [`66fd442aa`, (1)–(7)](j20-mix-spectral-profile-limit.md) for the optimal costs continue to hold. The same bounded positive continuous profile is applied to the **centered, standardized** bilinear statistic. Here is the full translation of hypotheses.

* Take the two singular parts $`A=C+B`$ with limiting squared masses $`1-v,v`$, unit total Frobenius norm and vanishing operator norm. As before, the standardized scores converge jointly to independent normals at positive masses by the reference CLT on each linear combination. Zero masses use second moments. The limiting target in (1) there is unchanged.
* For the lower bound at scale $t$, suppose $`\mathrm{rank}(C)=r=o(t)`$, $`\|B\|_{\rm op}=O(t^{-1/2})`$ and label entropy $`o(t)`$. The power step above uses $t$ instead of $n$. As in (3) there, after tempering take a noisy observation of $`k=2r`$ orthonormal projection rows $`P_0`$ for the two frames of $C$, with coordinate noise variance $`s=\sqrt{(1+d+k)/t}`$ for initial mean label-conditional deficit $`d=o(t)`$. The projected norm charge follows from

```math
 \mathbb E_\Pi e^{\|P_0 X\|^2/(4K)}\le 2^{k/2},\qquad \mathbb E_{Q'}\|P_0 X\|^2\le 4K(d+(k/2)\log 2).
```

The first estimate follows by Gaussian linearization and the second by the entropy inequality for the tempered mixture $`Q'`$. Its posterior given label and observation is quadratic and has mean conditional deficit at most $`d+\mathbb E_{Q'}\|P_0X\|^2/(2s)=o(t)`$, by comparing the observation with independent noise. Under the product reference, the noisy head divided by $`\|C\|_{\rm F}`$ has mean square error $`2s+s^2`$ because the two centered registers are independent and isotropic. The same approximation holds in probability under the target by bounded density when the head mass stays positive. At zero head mass omit that observation. Apply the initial-record version above to the normalized residual $`B/\|B\|_{\rm F}`$ when $`v\gt0`$, retaining the noisy head compactified. This replaces (4) there at the level of **joint limits**, which is all the subsequent lower bound uses.

* For the upper bound the exponential estimate above controls each fixed residual tilt. In [`66fd442aa`, (5)](j20-mix-spectral-profile-limit.md#constructing-the-whole-word-law) use Gaussian design variance $`s+2K`$ in place of $`s+2`$. The second moment becomes at most $`(1+2K/s)^r`$ by applying the [projection square calculation `830227665`](j20-synth-projection-cover.md#gaussian-second-moment) to $`X/\sqrt K`$ with noise variance $`s/K`$. Only the subgaussian bound enters that calculation. Posterior scores include the affine product log density. The log count for any fixed slack remains $`O(r+1)`$.
* The comparison, moving intervals and dyadic selection are unchanged. In particular for arbitrary vanishing operator norm and unit Frobenius norm, $`v_-,v_+`$ of (7) there still determine the best lower and upper limits of TV with subexponential count. The middle-cost lower bound in the equal-head example follows directly by the biased lemma on the full matrix with $`t=r`$.

This requires independence under the reference. We make no extension to dependent backgrounds, vanishing one-site probabilities or an uncentered statistic with extra linear drift.

## Evidence and comparisons

The closest independent-input principle used for comparison is [Mossel, O'Donnell and Oleszkiewicz, H2 p. 14 and Theorem 3.19 p. 18](https://arxiv.org/pdf/math/0503503#page=14). It compares distributions of low-influence polynomials on independent ensembles with matching moments. Here the proposed word within a label can be strongly dependent. [`bdf00afc4`](j20-mix-dense.md) supplies the fair conditional fluctuation after the disagreement reduction. The gain over the free-site estimate in `0b91a7631` is the independent product sample and the exact recovery (4). For fixed nonconstant profiles the known target is easy to sample by bounded rejection from the product law when evaluation and private randomness are free. The exponential obstruction concerns converting it into one label followed by a visible quadratic sampler. Archive and primary searches did not establish priority.

[Python](j20-mix-biased-profile.py) enumerates 6,561 sum records, 65,536 posterior pairs, 131,072 score expansions and 512 masked norm cases. It probes the auxiliary characteristic function and the TV to the original product at diagonal and dense Walsh matrices with $`n=16,128,1024`$. The two final TV estimates were 0.322872 and 0.320718 against 0.322675. These are simulations. [Lean](j20-mix-biased-profile.lean) verifies `noise_char` and `recover` for finite measures in (4), as well as the scalar `difference` expansion, with `--trust=0` and only `propext`, `Classical.choice` and `Quot.sound`. The reduction to the finite-measure identity, earlier fluctuation proof and all asymptotics are handwritten.
