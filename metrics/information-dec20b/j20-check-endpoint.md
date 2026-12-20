# Independent check of the three reverse communication orders

CHECK · `j20-check-endpoint` · 20 December 2026 · start `4f1152f10`

**Confirmed** [TIMING](j20-timing-inclusion-endpoint.md) at `478d15366`, (1)–(3). For a fixed finite channel $K$ of positive capacity $C$ and fixed density $`0\lt\rho\lt1`$, let $`f=C-\Delta`$. As $`\Delta\downarrow0`$, each of the five prices has order $`\Delta^2`$ if (2) holds on all tight rows, $`\Delta^{3/2}`$ if it holds only on the union of maximizing supports, and $`\Delta`$ if it fails even there. Constants are uniform over fixed positive overlap requirements chosen separately for each limiting problem. The block limit comes first.

Prior exposure was to the title and ticket, the two-message model and my [posterior review](j20-check-posterior.md). I froze singular maximizing laws, rare inputs, forbidden cells, and vanishing overlap across problems. I use row multipliers for the converse, separate unnormalized divergence estimates for the two channels and a rational example with nonunique maximizers. The extra leading coefficient (10), exact inclusion and generic perturbations are outside this review.

## Why the extreme prices suffice

Use the [price definitions](j20-timing-inclusion-scales.md) at `ad90c5c00`. Bob sends a request signal first, Alice replies once. The test is worst-pair overlap $`\beta\gt0`$ of the unconditional whole report. Shared coins are free and the private tapes are independent. Receiver information is conditioned on the recipient's input, tape and seed, with both rates divided by $`\beta`$. Wire cost includes framing on every path.

For the lower price $t$, take one full-support input test $`p=(p_0,p_1)`$ at a time. In [the overlap projection](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap) at `7175416fc`, equal retention preserves the input pair. For the selected law, the mixed record $U$ in (8) satisfies

```math
n I(S;U\mid X)\le n H(S\mid X)-H(S^n\mid X^n,W)\le \log_2(n+1)+I(S^n;W)+\log_2(1/\beta_n).
```

The first inequality drops the later inputs in a reverse membership entropy chain. The second uses the fixed-weight entropy deficit, conditional product input law and $`I(S^n;W\mid X^n)\le I(S^n;W)+I(X^n;W\mid S^n)`$. The last conditional information is at most $`\log_2(1/\beta_n)`$ by divergence of the selected law from the original one, under which the record depends only on membership. Here $`\beta_n`$ is the common probability of retention. The selected reverse bound uses normalized receiver cost or wire length plus seed information at most $`\log_2(1/\beta_n)`$. The forward projection followed by requested decoding and data processing gives $`F_p\le f`$ in the limit and exact requested rows by full support. Extend to singular tests by approximating each with full support and passing to a compact limit of posterior and channel laws. The row equality survives even where an input disappears. This proves necessity for each prior. Uniformity in overlap is only after the block limit.

For the upper price $`r_c`$ the common experiment in (1) meets the hypotheses of [common coding](j20-timing-inclusion-posterior.md#common-coding-and-minimax), with finite approximations preserving requested moments and arbitrarily small rate slack. This gives vanishing-error wire rates. Public activation with probability $`\beta`$ meets the normalized receiver bounds. Thus it suffices to lower bound $t$ and upper bound $`r_c`$.

## Capacity geometry and a dual estimate

Use the parent's $`\Pi,Q,\mathcal A,\mathcal T`$. The common output $Q$ is positive after removing unused columns. Otherwise mixing in a missing output gives an entropy gain of order $`s\log(1/s)`$ against linear costs. Strict output entropy concavity ensures uniqueness. The row directional derivatives at a maximizer and the divergence chain give

```math
g(v)=C-I_v(K)=\sum_x v_x(C-d_x)+D(vK\Vert Q),\qquad C-d_x\ge0.
```

Hence $`v(\mathcal T^c)=O(g(v))`$. Also $`v(\mathcal A^c)=O(\sqrt{g(v)})`$ by [Nakiboğlu and Cheng v5, Theorem 1, (48)](https://arxiv.org/pdf/2304.14219v5#page=6) applied to the full finite simplex, followed by norm comparison and compactness off the maximizing set. The simplex is polyhedral and a point input is suboptimal since $`C\gt0`$. The parent's minimal-face proof works as well. Rows outside that face among the tight rows have uniformly positive slack in a supporting affine functional, and nontight rows can offset only $`O(g(v))`$ of it.

Suppose (2) fails on $`B\supseteq\mathcal A`$. Project the compact convex set of coefficient vectors of $`H_\pi`$ onto $`\ker K_B`$. If its nearest point to zero were nonzero, that point would itself work in (2). Thus for some $`\pi\in\Pi`$ there are real row multipliers $`\lambda_x`$ such that, writing $`G_{xy}=\pi_x\log_2(K_{xy}/Q_y)`$ on positive cells and zero elsewhere,

```math
\sum_{x\in B}(G_{xy}-\lambda_x)K_{xy}=0\qquad\text{for every }y .
```

This single maximizing prior may be singular or a mixture of extreme points. For any supported channel $D$ and any column factors $`b_y`$, including zeros,

```math
L_\pi(D)=\sum_{x\in B,y}(G_{xy}-\lambda_x)(D_{xy}-b_y K_{xy}).
```

The row constraints remove the multipliers and the column equations remove the reweighting. For uniform $u$ on $B$ use $`b_y=(uD)_y/(uK)_y`$. The joint arrays $`u_xD_{xy}`$ and $`u_xb_yK_{xy}`$ are probability laws with divergence $`B_u(D)`$ in the parent's notation. Pinsker bounds $`L_\pi(D)^2`$ by a fixed multiple of $`B_u(D)`$. The constant can depend on the multiplier size, support probabilities and number of rows. No division by $`\pi_x`$ is needed.

## Lower price

For posterior $q$ the moment equality $`\mathbb E qD=\rho K`$ enforces support whenever $`q\gt0`$. In that range expand $`I_v(D)=I_v(K)+L_v(D)+B_v(D)`$. The two linear terms weighted by $q$ integrate to zero. For $`p_0=\pi`$, the remaining saving is bounded above by

```math
O(A)+\mathbb E\left[\mathbf1_{\{q\ge\rho/2\}}\left((q/\rho-1)L_\pi(D)-q B_{p_1}(D)\right)\right].
```

Indeed $`q\lt\rho/2`$ has mass $`O(A)`$ by Pinsker and all terms needed there are bounded, using the original information at $`q=0`$. The other omitted remainder is nonnegative. Taking identical maximizing priors and just bounding the linear form gives $`\Delta\le O(\sqrt A)`$ with $`A_p=A`$.

For failure on $B$ use the dual estimate. If $`p_1\ge\epsilon u`$, concavity of the nonnegative remainder in its input prior gives $`B_{p_1}\ge\epsilon B_u`$. Maximizing a linear function of $`\sqrt{B_u}`$ minus a positive quadratic bounds the saving by $`O(A/\epsilon)`$. Let $`\bar\pi`$ maximize with support $`\mathcal A`$ by averaging. For $`B=\mathcal A`$ take $`p_1=\bar\pi`$ and fixed positive $`\epsilon`$. For $`B=\mathcal T`$ take $`p_1=(1-\epsilon)\bar\pi+\epsilon u`$. Then $`g(p_1)\le\epsilon^2\sum_y((uK)_y-Q_y)^2/(Q_y\ln 2)`$ by the log bound and tightness. Taking $`\epsilon`$ a sufficiently small fixed multiple of $`\sqrt\Delta`$ leaves at least half the required saving. In each case $`\sum_x\min(\pi_x,p_{1x})`$ stays positive uniformly. The common mass erasure comparison in [the scale bound](j20-timing-inclusion-scales.md) gives $`A_p=\Omega(A)`$. This proves the linear and intermediate lower bounds.

## One common upper scheme

Membership disclosure with probability $`\Delta/((1-\rho)C)`$ suffices for linear cost. For useful $z$ with maximum absolute coordinate one, use the parent's signs, fair on requests and of mean $`-u`$ otherwise. Reverse information is $`O(u^2)`$ by comparison to the fair sign. For sign $`\sigma`$ put $`b_y=1+\sigma a z_y`$ with $`0\lt a\le1/2`$. Multiply columns on $B$ by these factors and leave other rows unchanged. This is stochastic by (2), with requested mean $K$.

For each resulting $D$ separately take $`\varphi(x,y)=x\ln(x/y)-x+y`$ with the usual zero conventions. Direct cancellation gives

```math
(\ln2)B_v(D)=\sum_{x,y}v_x\varphi(D_{xy},b_yK_{xy})-\sum_y\varphi((vD)_y,b_y(vK)_y).
```

The reference arrays need no normalization. Dropping the last sum, the first vanishes on $B$ and costs at most $`2a^2v(B^c)`$ elsewhere by $`b-1-\ln b\le2(b-1)^2`$. The linear term is exactly $`\sigma a h_B(v)`$ with $`h_B(v)=\sum_{x\in B,y}v_xK_{xy} z_y\log_2(K_{xy}/(vK)_y)`$. Continuity follows by bounding the marginal log coefficient by $`(vK)_y`$. Thus $`h_B`$ has a positive lower bound near all maximizers. Averaging signs gives

```math
F_p\le F_p^0-(1-\rho)ua h_B(p_0)+O(a^2)\big((1-\rho)p_0(B^c)+\rho p_1(B^c)\big).
```

For $`B=\mathcal T`$ take a sufficiently small constant $a$ to absorb the error in half the capacity gaps. For $`B=\mathcal A`$ complete the square in each square root gap, leaving half the gaps and a cost $`O(a^4)`$. Take $`a=c_0\Delta^{1/4}`$ for sufficiently small fixed $`c_0`$ in this case. In both cases take $`u=L\Delta/a`$ for sufficiently large fixed $L$. Near maximizing $`p_0`$ the gain pays for the forward saving. Elsewhere its fixed capacity gap dominates all vanishing errors. This gives costs $`O(\Delta^2)`$ and $`O(\Delta^{3/2})`$ respectively, uniformly even at vanishing row masses.

## A singular intermediate case

Four letters reveal themselves with probability one half and otherwise erase. Duplicate the first row and add a sixth row uniform on the four reveals. At uniform input on the four ordinary rows the output has four masses $`1/8`$ and erasure mass $`1/2`$. Every row has divergence one bit to this output. The capacity identity forces the sixth row unused by erasure mass, and allows any split on the duplicate. The vector with reveal entries one and erasure entry minus one satisfies (2) with value one on active rows. The extra tight row kills that direction and the tight matrix has full column rank. Its row alone represents the gradient coefficients in the dual estimate with multiplier one.

[Python](j20-check-endpoint.py) checks 512 exact multiplier identities, including zero columns and splits down to $`10^{-40}`$. At density one half and $`u=a^3`$ it optimizes both input priors for the upper scheme over the sixth-row mass, since concavity and symmetry allow uniform other letters. At $`a=2^{-15}`$ both optimizing outside masses are about $`a^2/2`$ and the saving divided by $`a^4`$ is about 0.319663. These are diagnostics. [Lean](j20-check-endpoint.lean) checks the two multiplier cancellations at trust zero with standard axioms. The probabilistic and asymptotic arguments are hand proofs. Parent code replayed. No priority claim.
