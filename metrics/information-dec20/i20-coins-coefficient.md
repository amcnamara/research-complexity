# Sharp coefficient of the private overlap exponent

**COINS · i20-coins-coefficient · seat 2 · 20 December 2026.** This resolves the leading coefficient left by the [quadratic bounds](i20-coins-exponent.md) at `5fe40b3db`. It uses the [entropy certificate](i20-coins-private-sharp.md) at `2cb7811c8` and its [independent review](i20-check-private.md) at `5855c47fb`.

## Result

Alice sees the entire four-letter word. Bob alone sees independent reveals at rate $`r=1/3`$ or erasures at rate $`q=2/3`$. There is one fixed-length message and private randomness only. The target is uniform over words differing everywhere from the input. Average over masks and coins, then take report TV for the worst input.

Use $`d=\log_2(4/3)`$, $`\ell=\log_2 3`$ and $`R_*=qd+1/3`$. For each fixed $`g\gt0`$ sufficiently small, let $`S_n`$ be the largest minimum report overlap at $`\lfloor n(R_*-g)\rfloor`$ bits. Then

```math
\boxed{\lim_{g\downarrow0}\lim_{n\to\infty} \frac{-\log_2 S_n}{ng^2} =\frac{1}{2\ln(2)\,rq(2+d)^2} =0.556556552\ldots}.
```

The length limit exists by subadditivity as shown in the [earlier argument](i20-coins-exponent.md#statement-and-order-of-limits). Its upper estimate uses the [paid table protocol at a higher design reveal probability](i20-coins-exponent.md#achievability-at-a-tilted-reveal-density). Here we prove the matching converse. The reveal perturbation in the entropy argument has a first-order effect. Discarding it by continuity alone would lose the coefficient.

## Tilted protocol and two masks

Take any sequence with message rates $`R\to R_*`$ and uniform-input mean overlap $`2^{-n\kappa}`$ where $`\kappa\to0`$ through positive values. All little-oh estimates below concern such sequences, with no restriction on growth of the block length. Write $`\rho=\sqrt\kappa`$. Use the [normalized common mass](i20-coins-strong.md#condition-on-the-common-mass) of the actual and ideal input-report laws, preserving other conditional distributions. Inputs $X$, message $J$, mask $A$ and report $Z$ below are under this tilted law. In particular every report is valid. Define

```math
p_i=\Pr(A_i=1\mid X,J,A_{\lt i}),\qquad \mu=n^{-1}\mathbb E|A|-r,\qquad j=H(J\mid X)/n.
```

The divergence chain rule and binary Pinsker give, with $i$ uniform and $D_2$ in bits,

```math
D_2(r+\mu\|r)\le\mathbb E D_2(p_i\|r)\le\kappa,\qquad \mathbb E(p_i-r)^2\le\kappa.
```

Use the [coupled mask construction](i20-coins-exponent.md#a-coupled-pair-of-masks) with $`b=r+1/10000`$. Form $A$ sequentially at thresholds $`p_i`$ and $B$ with the same uniforms at threshold $b$, then draw $Z$ given $`X,J,A`$. Extend $B$ independently to density $`t\in[b,1]`$ to get $T$. Let $`P_i`$ be the input letter law given the message, the other extended sites and their input letters. Write $`\Delta(t)=\ell-\mathbb E H(P_i)`$.

The input estimate (3) of that proof, keeping the mean shift explicitly, is

```math
R\ge qd+j+\int_b^1\Delta(t)\,dt-d\mu-o(\rho). \qquad (1)
```

Indeed $`H(X\mid J,A,X_A)/n`$ is at least $`2q-R+j-2\mu-O(\kappa)`$ by the tilted entropy and information bounds. Its upper bound is $`\int_b^1(\ell-\Delta(t))\,dt+(b-r-\mu)\ell+O(K)`$, where $`K=\kappa\log_2(1/\kappa)=o(\rho)`$. To see the coefficient, $`\mathbb E|B\setminus A|/n=b-r-\mu+O(\kappa)`$ by the bound on original reveals absent from $B$. Subtracting gives (1).

## What equality forces

Use the same [response kernels](i20-coins-exponent.md#response-kernels-at-the-original-density) as in the quadratic proof. At each $t$ condition on the **full** input and message and on the other extended bits. Call this data $F$. Write $V,W$ for the conditional report letter laws with $`B_i=0,1`$, and $`L=(bW-(b-r)V)/r`$. This last vector may be signed. The mixture inside $T$ is $`(1-r/t)V+(r/t)L`$.

Use the certificate's functions $`M,A_{\rm wt},B_{\rm wt}`$ and $`m(V)=1-\|V\|_2^2`$, $`b_{\rm sq}(L)=\|L\|_2^2-1/2`$. Integrals below are over $`[b,1]`$ unless specified otherwise. The [shifted moment test](i20-coins-exponent.md#the-shifted-moment-test) actually has a strictly positive uniform margin for the constant and **all** positive degrees. If $`c_S`$ are the vector coefficients of the erased kernel at fixed input, message and site, then

```math
\mathbb E m(V)= \mathbb E\left[1-\sum_S\|c_S\|^2+ \sum_{S\ne\varnothing}\|c_S\|^2(1-z_b(t)^{|S|})\right].
```

Consequently the nonnegative correction $`\int(2\lambda-A_{\rm wt})\mathbb E m(V)`$, with $`\lambda=\ell-1`$, dominates a positive constant times $`\int\mathbb E m(V)`$. The other correction $`\int B_{\rm wt}\mathbb E b_{\rm sq}(L)`$ is nonnegative by the same proof.

For clarity, all these slacks vanish along our sequence. Put $`m_0=\int M\gt1`$. Equations (5) and (6) of the quadratic proof give

```math
m_0(1/3-j)\le\int\Delta+O(\rho), \qquad\int\Delta\ge-O(\rho).
```

The two nonnegative corrections and the integral of the positive part of local slack can be added to the left of the first inequality. Indeed the integrated negative part is $`O(\rho)`$ by the [stability estimate](i20-coins-exponent.md#stability-of-the-local-inequality). By (1), $`\int\Delta\le1/3-j+o(1)`$. This forces $`j\to1/3`$, $`\int\Delta\to0`$, and all the stated slacks tend to zero.

It follows that $V$ approaches a point mass in probability over the site, conditioning data and density. On the support of the weight table, $L$ approaches the uniform distribution on the other two valid letters. To justify the second assertion, the mean negative mass of $L$ tends to zero, the mean collision $`P_i\cdot V`$ tends to zero by (4) of the quadratic proof, and the local inequality tends to equality in mean absolute slack. Any limiting tight profile with deterministic $V$ must have $`H(P_i)=\ell`$, by applying the same inequality with the uniform law avoiding that point. In the [three-input-letter test](i20-coins-private-sharp.md#pointwise-entropy-tests), the curvature bound for equalizing the remaining two reveal probabilities is strict at every endpoint. The right derivative for reveal mass on the erased point is strictly negative and the second derivative is nonpositive. Thus the only tight reveal law splits equally on the other two valid letters. Convexity in $t$ transfers this strictness throughout each closed interval. Compactness on finitely many intervals proves the assertion in probability. All active intervals lie in $`[2/5,1]`$.

## Recover the first-order change

At fixed $F$ set $`\eta=\Pr(A_i=1\mid F)-r`$ and let $D$ be the output letter law given $F$ and an original reveal. On a null branch choose any law avoiding the true letter. Write $U$ for the probability vector of the decoder kernel given $`X,J,A`$ under the tilted law. It too avoids the input letter. Define

```math
\theta=\Pr(B_i=1\mid X,J,A),\qquad \theta_0=(b-r)/(1-r),\qquad \xi=(\theta-\theta_0)/(1-\theta_0)-A_i.
```

The [conditional interval calculation](i20-coins-exponent.md#response-kernels-at-the-original-density) gives $`\mathbb E\xi^2=O(\kappa)`$. On $`|p_i-r|\le(b-r)/2`$ it vanishes on reveals, and is $`O(|p_i-r|)`$ otherwise. The exceptional sites have probability $`O(\kappa)`$. The bound is uniform in $t$. Given $`X,J,A`$ the mask bits of $B$ are independent and the report is independent of them. Thus conditioning further on other extended bits does not change $`\theta`$ or $U$. Since $`B_i`$ has mean $b$ given $F$, one gets

```math
\mathbb E[\xi\mid F]=-\eta,\qquad r(L-D)=\eta(D-V)+\mathbb E[\xi(U-V)\mid F]. \qquad (2)
```

Indeed $`rL=\mathbb E[(A_i+\xi)U\mid F]`$. In particular $`\mathbb E\eta=\mu`$, $`\mathbb E\eta^2=O(\kappa)`$ and $`\mathbb E\|L-D\|^2=O(\kappa)`$.

The last term of (2) has integrated mean norm $`o(\rho)`$. The original reveal branch contributes only $`O(\kappa)`$ by the exceptional-site bound. On $`A_i=0`$ the conditional probability of $`B_i=0`$ is at least $`1-b`$, since $`\theta\le b`$ there. Conditional variance then gives

```math
\mathbb E[\mathbf1_{\{A_i=0\}}\|U-V\|^2] \le \frac{\mathbb E[\mathbf1_{\{B_i=0\}}\|U-V\|^2]}{1-b} \le\mathbb E m(V).
```

Integrate and use Cauchy–Schwarz with $`\mathbb E\xi^2=O(\kappa)`$.

For the square correction, (2) yields

```math
b_{\rm sq}(L)-b_{\rm sq}(D)=\eta/r+o_{L^1}(\rho)
```

on active intervals. Here the remainder has integrated mean absolute value $`o(\rho)`$. Expand the squared norm at $D$. The factor $`2\langle D,D-V\rangle`$ tends to 1 in probability and is bounded, so replacing it by 1 costs $`o(\rho)`$ by Cauchy–Schwarz. Since $`\int B_{\rm wt}=0`$ and $`\mathbb E\eta=\mu`$ for every density, the linear term integrates to zero. In particular $`\int B_{\rm wt}\mathbb E b_{\rm sq}(D)\ge-o(\rho)`$.

## The two entropy derivatives

Write

```math
O=(1-r/t)V+(r/t)L,\qquad O_0=(1-r/t)V+(r/t)D.
```

On active intervals,

```math
t(H(O)-H(O_0)) =\eta\log_2\!\left(\frac{2(t-r)}r\right)+o_{L^1}(\rho). \qquad (3)
```

At the limiting profile, $`O_0`$ has masses $`1-r/t,r/(2t),r/(2t)`$ on the valid letters. These stay bounded away from zero. On a fixed small neighborhood of this profile, Taylor expansion with bounded second derivatives and (2) gives (3). Indeed $`t(O-O_0)=\eta(D-V)+o_{L^1}(\rho)`$ and the entropy derivative in direction $`D-V`$ converges to the displayed logarithm. Multiplication by $`\eta`$ justifies replacement in mean by its bounded second moment estimate. The mean quadratic error is $`O(\kappa)`$.

**Control away from the limiting profile.** To discard exceptional neighborhoods without a logarithmic continuity loss, we show that the mean squared entropy change is $`O(\kappa)`$. On $`|\eta|\le r/2`$, both laws are mixtures of $U$ given $F$, with respective weights

```math
w=\frac{\theta+(1-\theta)(t-b)/(1-b)}{t}, \qquad w_0=(1-r/t)\frac{1-\theta}{1-b} +\frac rt\frac{A_i}{r+\eta}.
```

The second weight is at least $`1/6`$ since $`t\ge2/5`$ and $`\theta\le b`$ on erasures. Also $`t(w-w_0)=\xi+A_i\eta/(r+\eta)`$. By Cauchy–Schwarz applied to each component of the mixture,

```math
\sum_{a:O_0(a)\gt0}\frac{(O(a)-O_0(a))^2}{O_0(a)} \le\mathbb E[(w-w_0)^2/w_0\mid F].
```

Zero components agree. The entropy is Lipschitz in the vector of square roots on a fixed alphabet because $`-x^2\log_2(x^2)`$ has bounded derivative on $`[0,1]`$. Squared root differences are bounded by the terms on the left. The mean bound follows from the second moments of $`\xi,\eta`$, using bounded entropy on the $`O(\kappa)`$ probability branch $`|\eta|\gt r/2`$. By Cauchy–Schwarz the exceptional neighborhoods of probability tending to zero therefore cost $`o(\rho)`$ in (3).

For the information in the extended mask, the [original estimate](i20-coins-exponent.md#response-kernels-at-the-original-density) can retain its linear term. On the good range of $`p_i`$ each contribution to $`H(T\mid A,X,J)`$ after averaging the bit is $`(1-p_i)h((t-p_i)/(1-p_i))`$. Its derivative at $r$ is $`\log_2((t-r)/q)`$, with uniformly bounded second derivative on this range for active $t$. Exceptional sites cost $`O(\kappa)`$ per site on average. Consequently

```math
I(Z;T\mid X,J)/n \le h(r)-t h(r/t)+\mu\log_2(q/(t-r))+O(\kappa).
```

The two logarithms add to $`\log_2(2q/r)=2`$. Since $`H(Z\mid X,J)/n\ge\ell-j-\kappa`$, subadditivity as in (5) of the quadratic argument now yields

```math
\int M\mathbb E G_t(V,D)\ge m_0(1/3-j-2\mu)-o(\rho).
```

## Matching the paid-table tilt

Apply [local stability](i20-coins-exponent.md#stability-of-the-local-inequality) with the genuine reveal law $D$. The integrated collision error is $`O(K^{3/4})=o(\rho)`$ for $`K=\kappa\log_2(1/\kappa)`$. There is no negative mass to repair. The shifted erased moments and the corrected square term give

```math
m_0(1/3-j-2\mu)\le\int\Delta+o(\rho),\qquad \int\Delta\ge-o(\rho).
```

Taking the first when the parenthesis is nonnegative and the second otherwise gives $`j+\int\Delta\ge1/3-2\mu-o(\rho)`$. By (1),

```math
R_*-R\le (2+d)\mu+o(\rho) \le (2+d)\sqrt{2\ln(2)\,rq\,\kappa}+o(\sqrt\kappa).
```

The last inequality uses the Taylor expansion of binary divergence. It allows arbitrary nonuniform, input-dependent changes of mask law in the tilted ensemble.

To pass to the stated order of limits, along any $`g\downarrow0`$ choose lengths so large that the optimal normalized negative log of minimum overlap differs from its fixed-gap limit by at most $`g^3`$ and $`1/n\le g^3`$. Use optimal codes, which exist by finite-dimensional compactness. Their mean-overlap exponent is bounded above by the minimum-overlap exponent, hence is $`O(g^2)`$ by the earlier construction. It is positive by the exact private converse. Squaring the preceding estimate now gives the lower coefficient. The paid-table tilt attains its upper counterpart with every list bit charged. This argument makes no assertion about the order of finite-length corrections at fixed error.

## Verification

[Lean](i20-coins-coefficient.lean) checks `SharpCoefficient.logSlope`, `SharpCoefficient.weightDiff` and `SharpCoefficient.combine` using `propext`, `Classical.choice` and `Quot.sound`. The [Python replay](i20-coins-coefficient.py) checks all 80 strict endpoint tests with rational enclosures and 24 conditional kernel pairs. The coefficient printed by Python is numerical. Profile convergence, change of measure and the entropy expansions are handwritten. Independent checks of the earlier rate do not cover these new arguments. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-coefficient.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-coefficient.lean)
```
