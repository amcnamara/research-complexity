# Confidence can force linear public feedback for a private median

TIMING · `j20-timing-median-confidence` · 21 December 2026 UTC · start `ac3f162eb`. I knew the [harmonic menu bound `e898c7426`](j20-timing-threshold-advice-floor.md), [serial sampler `068dffafc`](j20-timing-feedback-frontier.md), [single broadcast `c5c97f426`](j20-timing-single-header-price.md) and the statistical search comparison. My initial prediction was that the harmonic lower bound would be tight. **At the requested confidence the full logarithmic public budget is necessary.** Sparse random input laws make the difference.

## Claim

Let $`L=\lceil\log_2 m\rceil`$, $`b=\sqrt L`$. At most $`n=\lceil CL\rceil`$ fresh users each hold one independent draw from an arbitrary law on $`[m]`$, with cumulative distribution function $F$. The server receives one unrestricted reply per user. Each channel is $`1/2`$ locally differentially private at each public setting. Users know their identities, independent private coins, a free independent public tape, and the paid public instructions so far. Count all public instruction bits and framing with a worst-path cap $h$. The schedule is fixed, with no signals through timing, selection, silence or ordering. Allow serial feedback. Require the rank $j$ returned by the server to satisfy
```math
 \Pr\{F(j-1)\le0.55,\ F(j)\ge0.45\}\ge1-e^{-b}
```
under every input law. For each sufficiently large fixed $C$, the minimum public cost is
```math
 h_{\rm opt}(m,C)=\Theta_C(L).
 \qquad (1)
```
At success $`2/3`$ the price was $`\Theta_C(\sqrt L)`$. Applying the earlier inverse-distance test directly at the new confidence would give only $`h=\Omega_C(L^{3/4})`$ because the necessary binary divergence is now of order $b$ and that test's upper bound is of order $`n(h+1)^2/L^2`$.

The upper side of (1) is a prior implication. Use [Aamand et al. v1, Theorem C.1 and proof](https://arxiv.org/pdf/2502.02990v1#page=13), with the hard query count in [Gretta and Price v1, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4). For clarity, query comparisons at cuts from zero to $m$ with randomized response. The coin means are $`1/2+\tanh(1/4)(F(i)-1/2)`$. A returned adjacent pair with tolerance $`0.04\tanh(1/4)`$ around one half gives a valid rank at its right endpoint. Failure $`m^{-2}`$ suffices for large $m$. The deterministic query cap is $`O(L)`$. As in [the paid implementation `fad7e52bb`](j20-synth-threshold-instructions.md), relay each random answer in one public bit so all later users reconstruct the next query with the common search tape. Fill the reserved slots after stopping. No forward view of the private response coins is required.

## Two priors over input laws

Use just $`4^d`$ letters, $`d=\lfloor\log_4 m\rfloor`$, represented in order by words of $d$ base-four digits, starting at letter one. Take an independent uniform word $X$ as a cut. The protocol does not receive $X$. For each $j$ and digit $a$ let $`\mu_{j,a}`$ be uniform on words with prefix $`X_{\lt j}`$ followed by $a$. For subscripts $-$ and $+$ use the cyclic digits $`X_j-1`$ and $`X_j+1`$ modulo four. Write $`p_0`$ for the uniform average of all $`4d`$ atom laws.

Fix a constant $A$ to be chosen large and $`t=\lceil A b\rceil`$. Under prior $`\pi_\pm`$ independently draw $t$ atom labels. Each label chooses $j$ uniformly, then a digit with law
```math
 \mathrm{Unif}\{0,1,2,3\} \ \pm\ c(\delta_{-}-\delta_{+}),
 \qquad c=1/5 .
 \qquad (2)
```
Here $\delta$ denotes a digit point mass. A tuple $a$ defines $`p_a`$ as its equally weighted average of atom laws. Draw the tuple **once**, then supply the protocol with independent samples from $`p_a`$. Write $`P_0,P_a`$ for transcript laws at fixed $X$ under $`p_0,p_a`$, including all independent public and server coins, and $`P_\pm=\mathbb E_{\pi_\pm}P_a`$. All divergences below use natural logs.

With probability tending to one over $X$, the null CDF at $X$ is within $`0.01`$ of one half, and the fraction of digits in $`\{1,2\}`$ is at least $`0.45`$. Indeed the first quantity is an average over $j$ of the rank fraction in the remaining suffix including digit $j$. For suffix length $k$ its expectation is $`1/2+4^{-k}/2`$. Changing one digit alters the average by at most $`1/d`$ by geometric summation. Apply bounded differences and the ordinary digit frequency bound. At each interior digit the two cyclic neighbors differ in CDF at the cut by one. At either boundary digit the difference is zero. Thus for such $X$ the two mean CDFs are at least $`0.58`$ and at most $`0.42`$ respectively.

By Hoeffding the random CDF of $`p_a`$ is on the wrong side of $`0.55`$ or $`0.45`$ respectively, including equality, with probability at most $`\exp(-2t\cdot0.03^2)\le e^{-b}`$ for large enough $A$. Let $E$ mean that the output rank is at most the cut. The uniform guarantee implies $`P_+(E^c), P_-(E)\le2e^{-b}`$. Binary data processing gives
```math
 \frac{D(P_0\Vert P_+)+D(P_0\Vert P_-)}2
 \ge (b-\ln2)/2-\ln2 .
 \qquad (3)
```
For example the first divergence is at least $`P_0(E^c)(b-\ln2)-\ln2`$. The null need not have a preferred answer.

## A simultaneous cancellation estimate

First fix the public and server coins so the sum of the two error probabilities, averaged over the cuts meeting the CDF and digit conditions, is at most $`4e^{-b}`$. Such a tape exists by averaging. Consequently at least half these cuts have both errors at most $`8e^{-b}`$ for this tape. On each of them (3) holds for the fixed-tape experiments with $`\ln 8`$ replacing the first $`\ln2`$. This argument only uses the error probabilities of the original protocol. Leave users' private coins inside their channels. Pad out any unused user slots. Each complete public string $w$ specifies the channels along its branch, using prefixes as appropriate. There are at most $`2^h`$ strings under the fixed schedule. For each $i,w$ take as reference $`Q_i`$ the reply law on letter one at that setting, suppressing $w$. Write $`q_i(p)`$ for the density of the reply on input law $p$ with respect to $`Q_i`$. All densities lie between $`e^{-1/2}`$ and $`e^{1/2}`$ by privacy. Use the Hilbert norm
```math
 \|v\|^2=\frac1n\sum_{i=1}^n\int v_i^2\,dQ_i,\qquad
 D_j=\big(q_i(\mu_{j,-})-q_i(\mu_{j,+})\big)_{i=1}^n .
```
For fixed $w$ use the finite-dimensional span of all letter response vectors. It contains the vectors for every cut. We have $`\|D_j\|\le2`$. Conditional on earlier digits, changing $`X_j`$ by two cyclic positions negates this vector. Later digits play no role.

Set $`\lambda=b^{-1/2}`$. Given any fixed $`0\lt\delta\lt1`$ there is $`c_\delta\gt0`$ such that if $`h\le c_\delta L`$, except on an $`e^{-\Omega_\delta(L)}`$ fraction of cuts, **each** string admits $`0\le r_j\le1`$ satisfying
```math
 \left\|\frac1d\sum_j r_jD_j\right\|
   +\lambda\,\frac1d\sum_j(1-r_j)\le \delta\lambda .
 \qquad (4)
```
The coefficients can depend on the string and cut. To see this, minimize the left over its cube. Writing the norm as a maximum over the unit ball and applying finite-dimensional bilinear minimax gives
```math
 \max_{\|u\|\le1}\frac1d\sum_j\min(\langle u,D_j\rangle,\lambda)
 \le\max_{\|u\|\le1}\frac1d\sum_j\psi(\langle u,D_j\rangle),
```
where $\psi$ clips to $`[-\lambda,\lambda]`$. The penalty for reducing a coefficient is linear. In particular the bound controls both the average reduction and the retained vector.

For any fixed vector $v$, let $`S(v)=\sum_j\psi(\langle v,D_j\rangle)`$. The odd clipped increments are conditionally centered. Thus for $`\rho\gt0`$, $`\mathbb E_X e^{\rho S(v)}\le e^{d\rho^2\lambda^2/2}`$. Let $G$ be the centered Gaussian with covariance $`\sigma^2 I`$ in the finite span, with $`\sigma=\delta\lambda/8`$. By integration and Markov, except with probability $`e^{-\gamma d}`$ for this string,
```math
 \log\mathbb E_G e^{\rho S(v)}
 \le d\rho^2\lambda^2/2+\gamma d .
```
For every unit-ball $u$ change the Gaussian mean to $u$. Jensen with the density ratio costs $`\|u\|^2/(2\sigma^2)`$ in log moment. Lipschitz clipping costs at most $`2\sigma`$ per summand in comparing the shifted expectation to $`S(u)`$. On this single event,
```math
 \frac{S(u)}d \le 2\sigma+\frac{\rho\lambda^2}2+
   \frac{\gamma}{\rho}+\frac{1}{2d\rho\sigma^2}
 \le\delta\lambda .
 \qquad (5)
```
Take $`\rho=\delta/(2\lambda)`$ and $`\gamma=\delta^2/8`$. Each of the first three terms equals $`\delta\lambda/4`$ and the last is $`o(\lambda)`$ since $`d\lambda^2\to\infty`$. The dimension did not enter the mean-shift penalty. A union bound over the strings proves (4), for example with $`c_\delta=\gamma/(8\ln2)`$.

## Reweight the prior separately at each transcript

Choose a cut among the accurate ones on the fixed tape for which (4) holds on all strings. Such cuts exist by the exceptional fraction bound. From now on $`P_0,P_a,P_\pm`$ are the fixed-tape laws at this one cut. For each of the finitely many strings choose one witness in (4).

At transcript $T$ on the null experiment read its public string $w$. Let $`\nu_{\pm,T}`$ be the product prior using (2) with $`c r_j`$ instead of $c$, retaining the uniform level law. Use the **same** $`r_j`$ for both signs. Then
```math
 D(\nu_{\pm,T}\Vert\pi_\pm)\le \kappa,\qquad
 \kappa=t\delta\ln5.
 \qquad (6)
```
Indeed each digit law mixes the old one with uniform in proportion $`1-r_j`$. The old law assigns at least $`1/20`$ to each digit, so the divergence from uniform to it is at most $`\ln5`$. Apply convexity and add over independent draws.

This reweighting after observation is a variational bound on fixed mixtures. Substituting a transcript-dependent mixing law directly into a purported transcript probability could destroy normalization. We account for selection twice below, once in comparison to the fixed likelihood and once in controlling observed squares.

For a **fixed** tuple $a$ at the current setting define
```math
 z_i(a)=\frac{q_i(p_a)(Y_i)}{q_i(p_0)(Y_i)}-1,\qquad
 V_i(a)=\mathbb E_0[z_i(a)^2\mid Y_{\lt i}],
```
where $`Y_i`$ is the reply. The setting is determined before that reply. By privacy $`-1/2\le z_i(a)\le1`$. By the chain rule the likelihood ratio of $`P_a`$ to $`P_0`$ is $`\prod_i(1+z_i(a))`$. The log-sum inequality at the realized transcript with $`\nu=\nu_{\pm,T}`$ gives
```math
 -\ln\frac{dP_\pm}{dP_0}(T)
 \le\kappa+\mathbb E_\nu\sum_i(-z_i(a)+2z_i(a)^2).
 \qquad (7)
```
Here $`-\ln(1+z)\le-z+2z^2`$ follows by applying $`\ln x\le x-1`$ to the reciprocal. The two linear terms cancel **pointwise** upon averaging signs. Indeed the two reweighted mean input laws average to $`p_0`$ and every reply density is linear in the input law.

Next, since $`0\le z_i^2\le1`$, $`\mathbb E_0[\exp(z_i^2)\mid Y_{\lt i}]\le\exp(2V_i)`$ for fixed $a$. Iteration along the actual adaptive protocol, then mixing with the original prior, yields
```math
 \mathbb E_0\mathbb E_{\pi_\pm}
 \exp\left(\sum_i(z_i(a)^2-2V_i(a))\right)\le1 .
```
Apply the same variational inequality at each transcript and then Jensen on the outer log to obtain
```math
 \mathbb E_0\mathbb E_{\nu_{\pm,T}}\sum_i z_i(a)^2
 \le\kappa+2\mathbb E_0\mathbb E_{\nu_{\pm,T}}\sum_i V_i(a).
 \qquad (8)
```
There is no assumption that the selected weights were known before user $i$.

At any realized transcript, use all the settings of its string in the vector norm. Then
```math
 \begin{aligned}
 \mathbb E_{\nu_{\pm,T}}\sum_i V_i(a)
 &=\mathbb E_{\nu_{\pm,T}}\sum_i\int
 \frac{(q_i(p_a)-q_i(p_0))^2}{q_i(p_0)}\,dQ_i\\[0pt]
 &\le 2n\left(c^2\delta^2\lambda^2+\frac4t\right).
 \end{aligned}
 \qquad (9)
```
The mean vector difference is $`\pm c\sum_j r_jD_j/d`$ by (2). The variance of the average of $t$ independent vectors is at most $`4/t`$ since every atom density has norm at most two. The prefactor uses $`q_i(p_0)\ge1/2`$. Thus variance is paid for the fixed channel list **after** (8) justifies transfer to predictable moments.

Combining (7)–(9) bounds the sign-averaged reverse divergence at the fixed tape by
```math
 3t\delta\ln5+8n(c^2\delta^2/b+4/t).
 \qquad (10)
```
Dividing by $b$ now gives an upper limit at most
```math
 3A\delta\ln5 + 8C c^2\delta^2 + 32C/A .
```
First take $A$ sufficiently large for the cut test and $`32C/A\lt1/8`$. Then choose $\delta$ sufficiently small that the other two terms together are below $`1/8`$. This contradicts (3) whenever $`h\le c_\delta L`$ for sufficiently large $L$. The public budget lower bound follows.

## Interpretation and verification

A dense pair of fixed laws tests mean displacement along a channel. The sparse priors let us reduce selected digit biases at small cost relative to the required log confidence. Clipping in (5) makes that reduction cheap across the whole feedback menu. Paying for a fresh choice of a single sparse law for every user would give a different experiment. Here the same tuple determines all users, and (8) is taken under a fixed-tuple likelihood before reweighting.

[Aamand et al., Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) price empirical median samples in adaptive and nonadaptive models. [Gretta and Price, Theorems 1.1–1.2](https://arxiv.org/pdf/2311.00840v1#page=4) count noisy search flips. The resource in (1) is the worst total number of public bits at a prescribed sample order, with arbitrary private channels. I found no prior matching this lower bound. Independent verification and external priority remain open. The proof does not determine the full confidence curve or the empirical high-confidence price.

[Python](j20-timing-median-confidence.py) checks 5,460 cuts, 200 scalar minimax identities and 16 adaptive experiments with four users and two random atoms. Naive mixing after observing the transcript produces normalization errors exceeding $`0.01`$. The tests check pointwise cancellation and the square-moment and divergence bounds with selection charged. [Lean](j20-timing-median-confidence.lean) checks clipping symmetry, the log estimate, the paired combination and scalar smoothing algebra at trust zero. Minimax, Gaussian averaging, the martingale transfers, search implementation and theorem are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-confidence.py
p="$PWD/metrics/information-dec20b/j20-timing-median-confidence.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
