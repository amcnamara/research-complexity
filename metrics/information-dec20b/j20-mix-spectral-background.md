# Spectral tails for a band under a joint Ising background

MIX · `j20-mix-spectral-background` · 21 December 2026 UTC · start `667cca008`. Hand proof with exact controls and partial Lean. Independent verification and priority open.

## Result

**Yes.** Write $`z=(x,y)`$ for two registers of $n$ signs each. Let $`\Pi(z)`$ be proportional to $`\exp(z^\top Jz/2)`$, with $`0\preceq J\preceq \kappa I`$ after diagonal adjustment, for any fixed $`0\le\kappa\lt1`$. This includes the requested $`1/64`$. Allow arbitrary signed couplings within and between the registers. There is no external field. For real $n$ by $n$ matrices with $`\|A\|_{\rm F}=1`$ and $`\|A\|_{\rm op}=o(1)`$, put

```math
 T_A=x^\top Ay,\qquad m_A=\mathbb E_\Pi T_A,\qquad E=\{|T_A-m_A|\le1\},\qquad P=\Pi(\cdot\mid E).
```

The event probability stays separated from zero and one automatically for all sufficiently large $n$. The following are equivalent.

1. Mixtures of $M$ quadratic visible Gibbs laws satisfy $`\log M=o(n)`$ and whole-word $`\mathrm{TV}(P,Q)\to0`$.
2. Rank $`o(n)`$ approximations to $A$ exist with vanishing Frobenius error.
3. For every fixed $`b\gt0`$, the singular values $`s_i`$ satisfy

```math
 a_n(b)=\sum_{i:\sqrt n\,s_i\le b}s_i^2\longrightarrow0 . \qquad (1)
```

As in the [uniform result `6fefb762c`](j20-mix-spectral-tail.md), [checked at `d4127228f`](j20-check-spectral-tail.md), a positive residual gives a fixed error gap. Write $`L_\kappa=2/\sqrt{1-\kappa}`$ and $`c_\kappa=e^{-4L_\kappa}/8`$. Along any subsequence where $`a_n(b)\ge a\gt0`$ at fixed $b$, every sequence of mixtures with $`\log M=o(n)`$ satisfies

```math
 \liminf\mathrm{TV}(P,Q)\ge 1-\sqrt{2\Phi(2/\sqrt{c_\kappa a})-1}\gt0 . \qquad (2)
```

Here $`\Phi`$ is the standard normal CDF. At a fixed tolerance strictly below this gap, the count must grow exponentially on the subsequence, by further subsequence selection. The address length is then linear in bits, as attained by point masses in closure.

The designer has the exact background and $A$ before choosing the model. A single hidden label selects one law on all visible signs. Every label can redesign all fields, edges and strengths. Limits are allowed. Charge the count, leaving computation, precision, sampling and private randomness free. Equal weights suffice in the positive direction. No field realization or other extra input is available to the generator. The criterion only uses the spectrum of the measured interaction, given the background promise. The construction can evaluate means by enumeration. It does not supply a learning algorithm.

## A mixture of uniform subcubes

Use the [Gaussian field representation](j20-mix-background.md#background-estimates) from [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5). Write $`g=J^{1/2}w`$ with $w$ of density proportional to

```math
 e^{-\|w\|^2/2}\prod_i\cosh g_i .
```

Given $w$, the signs are independent with means $`u_i=\tanh g_i`$. The negative log density has Hessian at least $`(1-\kappa)I`$, also with a fixed external field added to $g$ inside the cosh. By [Brascamp–Lieb, Carlen, Cordero-Erausquin and Lieb v2, (1.3)](https://arxiv.org/pdf/1106.0709v2#page=2) the variance of a function of $w$ is at most $`K=1/(1-\kappa)`$ times its expected squared gradient norm. Thus at zero field $`\mathbb E g_i^2\le\kappa K`$. For the signs, conditional variance plus the gradient bound for $`v^\top u`$ gives covariance at most $`(1+\kappa K)I=K I`$ at every field. Symmetry at zero and integration of the second derivative give

```math
 \mathbb E_\Pi e^{v^\top z}\le e^{K\|v\|^2/2},\qquad \mathrm{Var}_\Pi(T_D)\le C_\kappa\|D\|_{\rm F}^2 \qquad (3)
```

for any deterministic matrix $D$ of the appropriate size. For the variance, use the [calculation for joint interactions `j20-mix-background-drift`, (2)](j20-mix-background-drift.md). Explicitly put $`W_D=\left(\begin{smallmatrix}0&D\\D^\top&0\end{smallmatrix}\right)`$. Given $w$, independent centering bounds the conditional variance by $`\|D\|_{\rm F}^2+\|W_Du\|^2`$. The conditional mean has gradient of norm at most $`\sqrt\kappa\|W_Du\|`$, and $`\mathbb E\|W_Du\|^2\le 2K\|D\|_{\rm F}^2`$. This proves (3).

Independently given $w$ mark site $i$ free with probability $`p_i=(1-u_i^2)/2\le1-|u_i|`$. Give it a fair sign if free, otherwise draw its sign with mean $`u_i/(1-p_i)`$. Retain the free set $H$ and frozen signs $f$, padding $f$ by zeros on $H$. Write $`R=(H,f)`$, with the field discarded. Given $R$ the free coordinates are exactly independent and fair. For $D$ with bounded Frobenius norm and vanishing operator norm write

```math
 G_D=\sum_{i,j}D_{ij}^2 1_{\{i,n+j\in H\}} .
```

Then

```math
 \mathbb E G_D\ge c_\kappa\|D\|_{\rm F}^2,\qquad G_D-\mathbb E G_D=o_{\Pr}(1). \qquad (4)
```

Indeed, each pair of fields has both absolute values at most $`L_\kappa`$ with probability at least $`1/2`$ by the second moments. On this event both free probabilities are at least $`e^{-2L_\kappa}/2`$. If $`r_i`$ are the incident squared-weight sums on the $2n$ sites then $`\sum r_i^2\le 2\|D\|_{\rm op}^2\|D\|_{\rm F}^2=o(1)`$. Given the field, changing one indicator costs at most $`r_i`$, so the conditional variance is bounded by $`\sum r_i^2`$ by successive independent exposure. The conditional mean as a function of $g$ has derivatives bounded by $`r_i`$ since $`|p'_i|\le1`$. Thus its variance is at most $`\kappa K\sum r_i^2`$.

## Why the centered boundary is regular

Condition on $R$ and all of $y$. The remaining random part of $`T_A`$ is a fair sign sum with coefficients $`(Ay)_i`$ on free first-register sites. Their maximum absolute value tends to zero in probability, since (3) gives $`\sum_i\mathbb E(Ay)_i^4\le C_\kappa\|A\|_{\rm op}^2`$. Their squared sum is tight by (3) and at least $`c_\kappa/2`$ with probability tending to one. Indeed given only $R$ the coefficient vector is $`h+Dv`$, with $v$ the free second-register signs, $D$ the free-by-free submatrix and $h$ the contribution from frozen second-register signs. Its expected squared norm is $`\|h\|^2+G_A`$, with conditional variance at most

```math
 4\|D\|_{\rm op}^2\|h\|^2+2\|D\|_{\rm op}^2\|D\|_{\rm F}^2 .
```

This follows by expanding the centered linear and distinct-pair terms. The mean of $`\|h\|^2`$ is bounded by $`\mathbb E\|Ay\|^2\le K`$. Apply (4).

After normalization the conditional CDF is therefore uniformly within $`o_{\Pr}(1)`$ of the standard normal CDF. For any sequence of unit coefficient vectors with vanishing maximum, the characteristic functions converge by expanding log cosine. Subsequence selection yields the random-coefficient statement. The conditional shift $`\mathbb E[T_A\mid R,y]-m_A`$ is tight by (3). On a set of probability bounded below the shift and standard deviation are bounded and the latter is bounded below, so the conditional normal assigns uniformly positive mass inside and outside the band. Moreover every interval of length $`o(1)`$ has probability $`o(1)`$ uniformly in its center by the lower variance bound. No unconditional normal limit is needed.

## Construction

The equivalence of 2 and 3 is [the singular projection argument](j20-mix-spectral-tail.md#low-rank-suffices). Projecting onto an approximant's column span of dimension $r$ captures at most $`rb^2/n`$ of (1). Conversely take $`b\to\infty`$ slowly enough that (1) still tends to zero and retain only larger values.

For this truncation $`C=L\Sigma V^\top`$ of rank $`r=o(n)`$ use independent standard normal vectors $`G,G'`$ and the noisy statistic

```math
 \widetilde T=(L^\top x+\sigma G)^\top\Sigma(V^\top y+\sigma G')-m_C .
```

Crucially the retained statistic uses **its own mean**. By (3),

```math
 \mathbb E|\widetilde T-(T_A-m_A)|^2\le C_\kappa\|A-C\|_{\rm F}^2+(2K\sigma^2+\sigma^4)\|C\|_{\rm F}^2 .
```

Independence of the noises removes cross terms even for dependent $`x,y`$. Taking $`\sigma\to0`$, the event $`|\widetilde T|\le1`$ differs from $E$ with probability $`o(1)`$ by boundary regularity. Conditioning the joint experiment on either event gives TV difference $`o(1)`$.

Apply [SYNTH `830227665`, (1)](j20-synth-projection-cover.md) to the two frames jointly. Replace its input vector by $`z/\sqrt K`$ and noise by $`\sigma/\sqrt K`$, scaling the observation and measured set accordingly. Its only input moment bound is the unit subgaussian inequality, supplied here by (3). The posterior score is the original quadratic plus the negative squared observation discrepancy divided by $`2\sigma^2`$. For noisy event mass $p$ this gives whole-word error at most $`\varepsilon`$ from the noisy conditional with at most

```math
 \left\lceil 2(1+2K/\sigma^2)^r/(p^2\varepsilon^3)\right\rceil
```

equal-weight labels. Taking $`\sigma=\varepsilon=\exp(-\sqrt{n/(r+1)})`$ proves the upper implication.

An explicit stress test uses independent matched pairs with correlation $`q=1/256`$ and zero means. Their shifted interaction norm is $`2\tanh^{-1}(q)\lt1/64`$. For $`n=k^4`$ use diagonal $A$ with $`k^2`$ identical head entries of total squared mass $`1-1/k^2`$ and $`n-k^2`$ identical positive tail entries of total squared mass $`1/k^2`$. The discarded term has variance $`(1-q^2)/k^2`$ yet its mean is $`q\sqrt{k^2-1}`$, diverging. Centering the truncated statistic at $`m_A`$ would miss the event. On a flat spectrum $`A=I/\sqrt n`$ the same background gives mean $`q\sqrt n`$, but (2) still applies at the true center.

## Converse with a shared record

Work on a subsequence in (2), writing $`\rho=1-\mathrm{TV}(P,Q)`$ bounded below, which suffices. Choose the [dyadic cutoff of `6fefb762c`, (3)](j20-mix-spectral-tail.md#selecting-the-scale-for-the-converse). Put $`d=1+\log M=o(n)`$ and choose $`t\to\infty`$ with $`t^2(d+r)/n=o(1)`$ for $`r=\#\{i:\sqrt n s_i\gt t\}`$. Indeed one can minimize $`t^2 r/n`$ over $`t=2^j`$, $`h\le j\lt 2h`$, with $`h\to\infty`$ and $`4^{2h}d/n\to0`$, since the sum over candidates is at most $`4/3`$. Write $`A=C+D`$ for this head and tail. Thus $`\|D\|_{\rm F}^2\ge a`$ eventually, $`\|D\|_{\rm op}\le\lambda=t/\sqrt n`$.

### A proof record costs no extra labels

Normalize $`\min(P,Q)`$ by $`\rho`$ to obtain $`\nu`$. Append the posterior label $j$ under $Q$ and independently, given the word, append $R$ through its conditional distribution **under the background**. Append the same channels to $Q$. The joint divergence to the proposal is at most $`\log(1/\rho)`$. For a record of positive conditional mass, the resulting component conditional on $`j,R`$ has density on its free cube proportional to

```math
 q_j(z)/\Pi(z)
```

against uniform signs there. Indeed the channel likelihood is $`\Pr_\Pi(R)2^{-|H|}/\Pi(z)`$ on compatible words and zero elsewhere. The log ratio is quadratic. This property would need a new argument for a general correlated reference. Positive approximations suffice for components in closure.

The retained record and word, ignoring the label, have density at most $`1/(\rho\Pi(E))=O(1)`$ against the background joint law. Consequently (4) transfers in probability and

```math
 \mathbb E_{j,R}D_{\rm KL}(\nu_{Z\mid j,R}\Vert U_H) \le\log(1/(\rho\Pi(E)))+\log M=O(d), \qquad (5)
```

where $`U_H`$ is uniform on the record's compatible words. This uses first the chain rule given $R$ and then conditional label information. The entropy of $R$ itself has no charge.

Draw two retained words independently given **the same** $`j,R`$. Expose their disagreement mask on $H$. Put $I$ for the free unchanged set and $`J'`$ for the changed set, and $`X,Y`$ for the first word on $`I,J'`$ respectively, zero elsewhere. Call all records so far $S$. Replace the conditional law of $`X,Y`$ by the product of its two actual marginals. As in [the uniform proof, (4)](j20-mix-spectral-tail.md#a-product-test-retaining-the-marginal-second-moments), this gives

```math
 \mathbb E_S\Pr\{|(X+f)^\top W_A Y|\le1\mid S\}\ge\rho^2 . \qquad (6)
```

Indeed the original statistic is half the difference of the two $`T_A`$ values, so the center cancels. The proposal conditional on the mask factors across the free sides by cancellation of cross terms in the two scores. Its mean conditional divergence from the retained law, in retained-to-proposal order, costs at most $`2\log(1/\rho)`$ by the chain rule for doubling. The product of retained marginals minimizes this divergence among products. Apply data processing on the certain event and Jensen. Doubling (5) instead against the free uniform reference pays $`O(d)`$ for the mask deficit plus the two marginal deficits, since for two free uniform words the mask and first word are independent uniform. A deficit here is divergence to independent fair signs on the indicated coordinates.

Separate second moments survive replacement. For every deterministic $v$,

```math
 \mathbb E(v^\top(X+f))^2+\mathbb E(v^\top Y)^2\le C_0\|v\|^2,\qquad C_0=K/(\rho\Pi(E)).
```

Before replacement these are the half sum and half difference of the words. Use domination and (3). In particular this estimate includes the frozen coordinates.

### Tail across the free mask

Let $`B=(W_D)_{I,J'}`$. At a fair mask given $`j,R`$, its squared Frobenius norm has mean $`G_D/2`$. Each free site changes this squared norm by at most its incident squared-weight sum. For the actual mask coupled sequentially to fair bits, conditional mismatch probabilities $`e_i`$ averaged at fixed $`j,R`$ satisfy $`\mathbb E\sum e_i^2=O(d)`$ by Pinsker and the chain rule. Their weighted sum has expectation $`O(\lambda\sqrt d)=o(1)`$ by Cauchy–Schwarz. Fair-mask fluctuations vanish by the same squared-weight bound as in (4). Hence

```math
 \Pr\{\|B\|_{\rm F}^2\ge c_\kappa a/4\}\to1,\qquad \|B\|_{\rm op}\le\lambda . \qquad (7)
```

Here (4) ensures $`G_D\ge3c_\kappa a/4`$ with high probability before cutting. This argument follows [CHECK's moving-cut proof](j20-check-spectral-tail.md), with the additional free-set restriction.

### Head and frozen contributions are shifts

For completeness use [CHECK's Gaussian head record](j20-check-spectral-tail.md), writing $`W_C=\sum_{i=1}^{2r} c_i u_i v_i^\top`$ in singular frames. Given $S$ observe $`K_i=u_i^\top(X+f)+\delta G_i`$ with independent standard normals and $`\delta=\exp(-1/(\lambda\sqrt{r+1}))`$. This costs conditional mutual information at most $`r\log(1+C_0/\delta^2)=o(\lambda^{-2})`$ by comparing the observation law given the input to centered normals of variance $`C_0+\delta^2`$. The mean squared error of replacing the head by $`L=\sum_i c_i K_i v_i^\top Y`$ is at most $`2C_0\delta^2`$. The two free sides remain conditionally independent.

Apply the [one-side covariance reduction and coupling, `34f0bd078`, (4)–(5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs), [checked at `72023807a`](j20-check-band.md). The new observation increases the mean free-side deficits only by its information. A further record on $X$ alone at most doubles the $X$ deficit in expectation, giving conditional covariance at most $64I$ and conditional mean $`\mu`$. Given all records, couple each side independently to fair signs $`U_1,U_2`$ on its own free coordinates. The mean squared norms of $`B^\top(X-U_1)`$ and $`B(Y-U_2)`$ tend to zero by the matrix coupling bound $`8\lambda\sqrt{d'}+4\lambda^2 d'`$ at conditional deficit $`d'`$ and Jensen. Thus (6)'s statistic equals

```math
 L+f^\top W_D Y+\mu^\top BY+U_1^\top B U_2+o_{\Pr}(1).
```

In detail the two tail errors are $`(X-\mu)^\top B(Y-U_2)`$ and $`(X-\mu-U_1)^\top B U_2`$. Conditional independence with the covariance bound controls the first, and fairness with centering controls the second.

Given the records and $`Y,U_2`$, all three shifts are fixed. By the fair sign second and fourth moments, $`\|BU_2\|^2-\|B\|_{\rm F}^2=o_{\Pr}(1)`$ and $`\|BU_2\|_\infty=o_{\Pr}(1)`$, since the variance and sum of fourth moments are bounded by constants times $`\lambda^2`$. By (7) the remaining independent fair sum has asymptotic normal interval probabilities after normalization. Enlarge the interval by an arbitrary fixed positive amount to pay for the error, use the normal interval bound uniformly in the shifts, then shrink the enlargement. This bounds (6) above by $`2\Phi(2/\sqrt{c_\kappa a})-1+o(1)`$ and proves (2).

## Scope and checks

The closest direct criterion [`6fefb762c`](j20-mix-spectral-tail.md) treats fair inputs. The [grouped result](j20-mix-background-drift.md) deals with shrinking widths and possible displacement under a joint Ising law. The Gaussian field and variance inequalities cited above give a product decomposition and concentration. Here the posterior channel preserves the rival family on random subcubes, and the tail crosses enough free coordinates even after posterior selection. This proves the same label criterion for a specified correlated background family. No claim is made for arbitrary interactions, nonzero external fields, rare displaced bands or an exact fixed-error optimum. Archive and primary searches on spectral tails, Ising quadratic concentration and mixture approximation did not locate a direct prior statement. Priority remains open.

[Python](j20-mix-spectral-background.py) tests a discrete latent-field decomposition of two weakly interacting signed pairs with exact rational weights. It checks 324 subcube records including frozen sites, 1,024 masks, 5,184 difference identities and 40,000 product minors after the posterior transfer. It also evaluates five centering examples. [Lean](j20-mix-spectral-background.lean) checks the activation, posterior identity, frozen shift, perturbation expansion and retained variance arithmetic using `--trust=0` with only `propext`, `Classical.choice` and `Quot.sound`. The general probability, information and limiting arguments are handwritten.
