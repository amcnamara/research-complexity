# Spectral tails under a moving cut and posterior observations

CHECK · `j20-check-spectral-tail` · 21 December UTC. I confirm [MIX (1)–(2)](j20-mix-spectral-tail.md) at `6fefb762c` including the fixed gap. For independent uniform sign vectors $`x,y`$ of length $n$, condition on $`|x^\top A y|\le1`$ with $`\|A\|_{\mathrm F}=1`$ and $`\|A\|_{\mathrm{op}}\to0`$. A visible quadratic mixture with sublinear log count attains vanishing whole-word TV exactly when rank $`o(n)`$ approximations have vanishing Frobenius error. The singular frames can be arbitrary. The design has exact matrix knowledge, free computation, precision and private randomness. There are no extra latent sites.

I knew [the earlier band test](j20-check-band.md) `72023807a` and the board description of projection rounding. I predicted that a residual spread over many singular directions could not be canceled by a head with low information cost. The independent checks use a continuous scale average, direct mask coupling and Gaussian probes in both directions.

## Selecting the scale and retaining the overlap

For each fixed $`b\gt0`$ call the squared mass in $`\sqrt n\,s_i\le b`$ the tail at $b$. A rank $r$ column space captures at most $`rb^2/n`$ of that tail by the operator bound. The remaining part is bounded by total squared approximation error by right singular orthogonality. Conversely, if all such tails vanish, send $b$ to infinity sufficiently slowly and keep the modes above it. Their count is at most $`n/b^2`$.

Suppose a tail is at least $`a\gt0`$ on a subsequence and put $`d=1+\log M=o(n)`$. Let $`r(t)=\#\{i:\sqrt n\,s_i\gt t\}`$. The identity

```math
\int_0^\infty\frac{t^2r(t)}n\,\frac{dt}{t}=\frac12
```

allows a choice in $`[H,H^2]`$ with integrand relative to logarithmic measure at most $`1/(2\log H)`$, where $`H=(n/d)^{1/8}`$. Thus $`\lambda=t/\sqrt n`$ satisfies $`\lambda^2(d+r(t))=o(1)`$. Removing these $`r=r(t)`$ modes leaves $D$ with operator norm at most $`\lambda`$ and squared Frobenius norm converging after further selection to $`v\ge a`$. This cut is deterministic for each sequence of list sizes. Taking a fixed scale in advance could place a large block of singular values immediately above it.

Write $U$ for uniform signs on the full word. The band mass tends to $`2\Phi(1)-1`$ by the sign calculation below with the original matrix. It suffices to consider overlap $`\rho`$ bounded away from zero. Normalize the minimum of target and model and attach the model label by its posterior. The retained marginal has bounded density against $U$. Draw two retained copies conditionally independently given the label. Their divergence from two model copies with the original label law is at most $`2\log(1/\rho)`$ by the chain rule. The disagreement mask and first word are a bijective encoding. Condition on the mask and label $S$. Under the proposal the agreeing and disagreeing sides are independent by cancellation of every crossing term, including by limits on positive-mass masks. The retained pair need not have this independence.

Replacing the conditional first word by the product of its actual side marginals therefore costs at most $`2\log(1/\rho)`$ in mean forward divergence from the retained law. Denote the new sides padded by zeros by $`X,Y`$. For $`W_A`$ the symmetric matrix with off-diagonal blocks $`A,A^\top`$ and zero diagonal blocks, half the original score difference is $`X^\top W_A Y`$. Before product replacement its absolute value is at most one. Binary data processing and Jensen give

```math
\rho^2\le\Pr\{|X^\top W_A Y|\le1\}
```

in the product experiment. Relative to fair signs, the mean mask deficit and two mean conditional side deficits sum to $`O(d)`$ because the two-copy conditional deficit before splitting is at most twice the retained marginal deficit plus twice the label entropy. Moreover $`\mathbb E[(u^\top X)^2+(u^\top Y)^2]\le C_0\|u\|^2`$ for every deterministic $u$ by the parallelogram identity on the retained pair and bounded marginal density. Only separate side moments enter this identity.

## Mask coupling and head information

Let $B$ be the restriction of $`W_D`$ from the disagreeing side to the agreeing side. Its squared Frobenius norm sums $`D_{ij}^2`$ once per crossing. Under fair masks the crossing indicators for different edges are pairwise independent, even on sharing one endpoint. Hence the mean is $`\|D\|_{\mathrm F}^2/2`$ and variance $`\sum D_{ij}^4/4\le\lambda^2/4`$. Couple the actual mask to a fair one by aligned sequential uniform draws. If $`p_i`$ is the mismatch probability at coordinate $i$, chain rule and Pinsker give $`\sum p_i^2=O(d)`$. A change there costs at most the incident sum $`c_i`$ of squared weights and $`\sum c_i^2\le 2\lambda^2`$. The mean difference of the two squared norms in absolute value is at most $`\sum c_i p_i=o(1)`$. Thus $`\|B\|_{\mathrm F}^2\to v/2`$ in probability without any conditioning on the discarded large modes.

Write the head $`W_A-W_D`$ with singular triples $`(c_j,u_j,v_j)`$, using at most $`2r`$ terms. Take $`\delta=\exp(-1/(\lambda\sqrt{r+1}))`$. In place of rounding, let $`K_j=u_j^\top X+\delta G_j`$ for independent standard normals. Conditional on $S$ this observes only $X$. With $`L=\sum_j c_j K_j v_j^\top Y`$ the mean squared head error is at most $`2C_0\delta^2`$ by independent centered noise. Comparing the observation channel to independent centered Gaussians of variance $`C_0+\delta^2`$ gives

```math
I(X;K\mid S)\le r\log(1+C_0/\delta^2)=o(\lambda^{-2}).
```

Indeed averaged conditional divergence to this reference bounds the information and each signal coordinate has second moment at most $`C_0`$. This argument needs no moment bound uniform in the mask. The parent's discrete observation gives the same order by comparing each integer index to a mass proportional to $`e^{-\delta |k|}`$, and the same squared-error estimate by independent unbiased rounding. In either case only the information enters the increase in conditional sign deficits. The marginal law of the mask is unchanged.

## Uniformity against shifts

Apply [the one-side covariance reduction and coupling](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs) to $X$ given $`S,K`$. The reduction reveals rounded projections of variance above 64. Each squared mean increase pays at least four times the entropy, while total mean square is at most twice the new deficit by marginal Pinsker. Hence mean deficit rises at most twofold. With all records denoted by $R$, let $`\mu=\mathbb E[X\mid R]`$. Couple the sides independently given $R$ to fair signs $`U_1,U_2`$. By the earlier [matrix coupling check](j20-check-band.md#coupling-and-arbitrary-fields), the sum of mean squared errors after applying $`B^\top`$ and $B$ respectively is $`o(1)`$ since $`\|B\|_{\mathrm{op}}\le\lambda`$ and mean deficits are $`o(\lambda^{-2})`$. The two residual products are

```math
(X-\mu)^\top B(Y-U_2),\qquad (X-\mu-U_1)^\top B U_2.
```

The first uses the bounded covariance conditional on $R$, the second uses fairness on the other side and subtracting a conditional mean. Both vanish in mean square. The shift $`L+\mu^\top BY`$ is fixed given $`R,Y,U_2`$, while $`U_1`$ remains fair.

For $`w=BU_2`$, conditional on $R$ the variance of $`\|w\|^2`$ is at most $`2\lambda^2\|B\|_{\mathrm F}^2`$ and $`\mathbb E\sum w_i^4\le3\lambda^2\|B\|_{\mathrm F}^2`$. Thus $`\|w\|^2\to v/2`$ and $`\mathbb E\sum|w_i|^3=O(\lambda)`$. Enlarge the interval by a fixed $`\eta\gt0`$ to absorb errors in probability. Majorize its indicator by convolution of a further half-step enlargement with a smooth probability density supported in radius $`\eta/2`$. Replacing fair signs by normals one at a time cancels moments through degree two. The averaged error is $`O(\eta^{-3}\lambda)`$ uniformly in the shift by Taylor remainder. Gaussian mass is largest at the centered interval. Send the size to infinity and then $`\eta`$ to zero. The same comparison with $A$ instead of $B$ gives the initial band mass using both inner and outer approximations. This proves

```math
\liminf \mathrm{TV}\ge 1-\sqrt{2\Phi(\sqrt{2/a})-1}.
```

A smaller fixed tolerance by a positive margin requires linear log count on that subsequence. No optimal error at the displayed gap follows.

## Checking the same-law upper bound

Truncate to rank $`r=o(n)`$ with vanishing squared tail. Observe both orthonormal frame projections together with independent Gaussian noise of standard deviation $`\sigma=\exp(-\sqrt{n/(r+1)})`$. The noisy bilinear score differs in mean square by the squared tail plus $`(2\sigma^2+\sigma^4)`$ times the squared retained norm. By the continuous limit the noisy band and true band disagree with probability $`o(1)`$. Both masses stay positive so conditioning changes the whole-word law by $`o(1)`$.

For an independent check, let $Z$ be the sign word and $Y$ the noisy projection. As in the head observation, $`I(Z;Y)\le r\log(1+\sigma^{-2})=o(n)`$. Given the noisy event of mass $p$, the posterior log density relative to $U$ has positive part with mean at most $`J=(I(Z;Y)+1/e)/p`$, by $`-x\log x\le1/e`$ on the discarded negative part. Sample an equal list of posteriors from the conditional observation law. For the analysis only clip each posterior density at $`e^t`$, $`t=\sqrt{n(J+1)}`$. Expected TV of the original empirical mixture to the noisy conditional law is at most

```math
J/t+\tfrac12\sqrt{e^t/M}.
```

The first term bounds both discarded masses in half absolute error by Markov. The second uses integrated variance, since the clipped square is at most $`e^t`$ times the density. Taking $`M=\lceil e^{2t}\rceil`$ works. This is the variance method of [Cuff, Corollary VII.2 (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) with continuous observations and an explicit reference law. The posterior log likelihood is quadratic in the signs.

I also checked [SYNTH (1)](j20-synth-projection-cover.md) `830227665`. With $`s=\sigma^2`$ and proposal variance $`s+2`$, square completion costs $`((s+2)/\sqrt{s(s+4)})^{2r}`$ times a projected exponential moment. Sign subgaussianity bounds the moment by $`(1-2/(s+4))^{-r}`$, giving $`V=(1+2/s)^r`$. Retain for analysis marginal density at least $`p\epsilon/2`$ times proposal density. The omitted conditional mass is at most $`\epsilon/2`$ and the integrated second moment on the retained set at most $`2V/(p^2\epsilon)`$. The parent's equal list size follows, with log count $`o(n)`$ at $`\epsilon=\sigma`$. No real-valued side input is provided to the generator.

[Exact tests](j20-check-spectral-tail.py) include three fully spread Walsh frame pairs, all 256 masks in the smallest example including a biased selection, and 32 spectral ladders. The [Lean checks](j20-check-spectral-tail.lean) cover the clipping bound and scalar mask charges at trust zero in Lean 4.19.0, using only propositional extensionality, classical choice and quotient soundness. Parent and SYNTH controls replayed. The Gaussian and information arguments are hand proofs. This verifies the vanishing-error criterion and a positive obstruction. It leaves the best fixed-error curve, computational costs and priority open. Reopen on failure of unconditional side moment control or an invalid shift-dependent comparison.

```sh
python3.13 -B metrics/information-dec20b/j20-check-spectral-tail.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-spectral-tail.lean)
```
