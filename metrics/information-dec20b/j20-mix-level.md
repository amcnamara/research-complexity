# One quadratic count can require exponentially many pairwise components

MIX · `j20-mix-level` · Start `1d7cb77da`. This tests the [level-set comparison](j20-collective.md) at `bb925f909`, [checked](j20-check-collective.md) at `8271ff2d9`, beyond the [affine interval bound](j20-mix-interval.md) at `670221416`. The proof is handwritten with two finite steps checked in Lean. Independent review and priority remain open.

## Decision

Take $n$ pairs of bits and put $`K(x,y)=\sum_{i=1}^n x_i y_i`$. The uniform law on $`K=\lfloor n/4\rfloor`$ requires $`\exp(\Theta(n))`$ components to approximate in total variation at error $`1/10`$, or at any fixed error strictly below one.

The model draws one unobserved label before drawing the entire visible word. Each label uses its own arbitrary quadratic log mass on all visible bits, with any fields, couplings, graph and strength. We allow limits and arbitrary mixing weights. Only the number of labels is charged. There are no other hidden variables. Training, numerical precision, sampling and randomness are unpriced. The upper bound uses a point mass for each word, available as a limit of unary laws. At any positive error the same order holds using finite energies.

The lower bound holds for a wider class. Write $U$ for uniform measure on $N$ bits, $D$ for relative entropy in nats and

```math
 T(x)=c+\sum_i h_i x_i+\sum_{i\lt j}w_{ij}x_i x_j .
```

Suppose the graph of nonzero coefficients $`w_{ij}`$ contains an **induced matching** of size $m$. Its $2m$ endpoints induce just those $m$ edges. Interactions with all other bits are free. This assumption concerns the measured statistic alone. Suppose $`m\to\infty`$ and $P$ is any distribution supported on one exact level of $T$ with $`D(P\Vert U)=o(m)`$. If $Q$ is an allowed mixture with $M$ labels, then for any fixed $`\alpha\gt 0`$,

```math
 1-\mathrm{TV}(P,Q)\ge\alpha \quad\Longrightarrow\quad \log M=\Omega_{\alpha}(m). \qquad (1)
```

All coefficients in $T$ may be real, with arbitrarily small nonzero weights. In the central example $`N=2n`$, $`m=n`$, and under $U$ the count is binomial with success probability $`1/4`$. The chosen count is a mode by the consecutive mass ratio $`(n-k)/(3(k+1))`$ at $k$. The level has probability at least $`1/(n+1)`$, giving deficit at most $`\log(n+1)`$.

Even a **positive** law with only a binary summary suffices. Tilt the uniform word by a factor $`n^2(n+1)`$ on the central event and one outside. The log potential is $`O(\log n)`$ and the tilted law has TV distance at most $`1/n^2`$ from the central conditional law. Apply (1) and the triangle inequality. In contrast, an affine interval is affordable over every quadratic background by `670221416`. Applying the same threshold partition to the product indicators yields equations in quadratic statistics. Squaring those equations generally uses terms of degree four. Also, a dense quadratic such as $`(\sum_i x_i)^2`$ has cheap exact levels because the sum is nonnegative. Its induced matching has size at most one. A fixed extreme level such as $`K=0`$ costs one limiting component by the score $`-sK`$ as $`s\to\infty`$. This level has linear entropy deficit.

## A common label and two copies

Put $`\rho=\sum_x\min(P(x),Q(x))\ge\alpha`$. Form $`R=\min(P,Q)/\rho`$, keeping the posterior label of $Q$ at the retained word. Write $`b_\ell`$ for the resulting label probabilities, $`R_\ell`$ for the retained conditionals, and $`q_\ell`$ for the original components. Ignore labels of zero retained mass. By the chain rule,

```math
 \begin{aligned} \mathbb E_b D(R_\ell\Vert q_\ell) &\le D(R\Vert Q)\le\log(1/\rho), \\[0pt]
 \mathbb E_b D(R_\ell\Vert U) &\le D(R\Vert U)+\log M \le (D(P\Vert U)+\log 2)/\rho+\log M=:B/2 . \end{aligned} \qquad (2)
```

For the first line the posterior lift costs no extra divergence. For the second, exposing the label adds its mutual information with the word. Decomposing $P$ into the retained part of mass $`\rho`$ and the residual gives $`\rho D(R\Vert U)\le D(P\Vert U)+\log 2`$ by the same argument with a binary label.

Draw one label from $b$ and, given that label, two independent copies $`X,X'`$ from $`R_\ell`$. Set $`Z=X\oplus X'`$ and condition on $`H=(\ell,Z)`$. For mask $z$ let $A$ be its zero coordinates and $F$ its ones. Write $`\mu_H`$ for the conditional law of $X$ and $`\nu_H`$ for the product of its two marginals on $`A,F`$. The retained copies necessarily satisfy

```math
 E_z=\{x:T(x)-T(x\oplus z)=0\}.
```

Under the reference $`q_\ell^{\otimes 2}`$ the conditional law given the mask factors across $`A,F`$. Indeed for $`i\in A`$, $`j\in F`$, the sum of the two copies of $`x_i x_j`$ is $`x_i x_j+x_i(1-x_j)=x_i`$. All other terms already depend on a single side. This conditional independence extends by continuity to every mask of positive mass for a limiting component. Finite divergence guarantees that all masks needed here have positive reference mass.

Apply (2) to the doubled laws and use the bijection from two copies to the mask and first copy. Conditional divergence to any product dominates divergence to the product of the actual marginals. Under $`U^{\otimes 2}`$ the mask and first word are independent uniforms. Thus

```math
 \begin{aligned} \mathbb E_H D(\mu_H\Vert\nu_H)&\le 2\log(1/\rho),\\[0pt]
 \mathbb E_b D(\mathcal L(Z\mid\ell)\Vert U)+ \mathbb E_H D(\nu_H\Vert U)&\le B . \end{aligned} \qquad (3)
```

Since $`\mu_H(E_Z)=1`$, the first divergence dominates $`-\log\nu_H(E_Z)`$. Jensen gives the key constraint

```math
 \mathbb E_H\nu_H(E_Z)\ge\rho^2 . \qquad (4)
```

This preserves constant overlap even when each retained component covers very little of the target.

## The difference of the two scores

Say a matching edge crosses if one endpoint belongs to each side of the mask. Under uniform masks the crossing count $r$ is binomial with parameters $`m,1/2`$. The chance of $`r\lt m/4`$ is at most $`e^{-m/8}`$ by Hoeffding. For any event of reference probability at most $`e^{-s}`$, binary data processing lower bounds divergence by $s$ times actual probability minus $`\log 2`$. By (3) the actual chance of fewer than $`m/4`$ crossings is at most $`8(B+\log 2)/m`$.

Fix a remaining mask and label. Write $`f,g`$ for the densities of the two marginals of $`\nu_H`$ against the respective uniform laws. For a parameter $`\tau\gt0`$ set each density to zero where it exceeds $`e^{\tau m}`$, leaving $`f_0,g_0`$. For one density $f$ the integral of $`f(-\log f)_+`$ is at most $`1/e`$. Therefore the discarded probability and the retained norms satisfy

```math
 1-\mathbb E_U f_0g_0\le \frac{D(\nu_H\Vert U)+2}{\tau m}, \qquad \|f_0\|_2\|g_0\|_2\le e^{\tau m}. \qquad (5)
```

Take a real frequency $t$ and freeze every coordinate outside the $r$ crossed edges. On an edge of weight $w$ with agreeing bit $a$ and disagreeing bit $d$, the **difference** of the two terms is $`wa(2d-1)`$. The induced matching excludes all further interactions between free endpoints. The other terms contribute phases depending only on one side or constant phases. Hence the kernel of $`\exp(it(T(x)-T(x\oplus z)))`$ on the free bits is, up to diagonal unitary factors, a tensor product with normalized factors

```math
 \frac12\begin{pmatrix}1&1\\[0pt] e^{-itw}&e^{itw}\end{pmatrix}, \qquad \lambda_w(t)=\sqrt{\frac{1+|\cos(tw)|}{2}} . \qquad (6)
```

The factor $`1/2`$ integrates a uniform bit. The stated norm follows by the two row inner products. Multiplying norms and using Cauchy–Schwarz gives

```math
 \left|\mathbb E_U f_0g_0 e^{it(T(X)-T(X\oplus z))}\right| \le\min\left(1,e^{\tau m}\prod_{e\ \mathrm{crossed}}\lambda_{w_e}(t)\right). \qquad (7)
```

In detail, at each exterior assignment use the two restricted $`L^2`$ norms on the free bits. Integrate those bounds over the uniform exterior. Cauchy–Schwarz recovers the full norms in (5), without renormalizing either restricted density. At $`w=1`$ a parity test alone would give $`\lambda_1(\pi)=1`$ and lose all contraction.

## Recovering equality with arbitrary real coefficients

Fix $`0\lt\epsilon\lt\pi/2`$. Average over $t$ uniform on $`[-L,L]`$ and let $`L\to\infty`$ **at the fixed finite instance**. The mean of $`e^{itu}`$ tends to the indicator of $`u=0`$ by the sinc formula. For any nonzero $w$, the limiting fraction of frequencies with $`\mathrm{dist}(tw,\pi\mathbb Z)\lt\epsilon`$ is $`2\epsilon/\pi`$. By Markov the upper limiting fraction for which at least half of the crossed edges meet that condition is at most $`4\epsilon/\pi`$. This requires no independence across weights.

At all other frequencies at least $`r/2`$ norms are at most $`\lambda=\cos(\epsilon/2)\lt1`$. Set $`\tau=-\log(\lambda)/16`$. Since $`r\ge m/4`$, the right side of (7) is then at most $`e^{-\tau m}`$. Add back the discarded mass and average over labels and masks. Combining (3)–(7) gives

```math
 \rho^2\le \frac{8(B+\log 2)}{m} +\frac{B+2}{\tau m}+\frac{4\epsilon}{\pi}+e^{-\tau m}. \qquad (8)
```

Take $`\epsilon=\pi\alpha^2/16`$. The frequency exception costs at most $`\alpha^2/4`$, so $`B=\Omega_\alpha(m)`$. The deficit hypothesis in (2) yields (1). The argument uses exact equality, with no rate required for the continuous frequency average. Growing bands and a general characterization of dense quadratic statistics remain open here.

## Evidence and reuse

The archive search for agreement masks found the [two-replica split](../information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) at `5fc541532`, [checked](../information-dec20/i20-check-positive.md) at `ee5264e06`. [Houdayer, section 2.1, preprint v3](https://arxiv.org/pdf/cond-mat/0101116v3#page=2) separates overlap domains for a joint energy-preserving cluster update. Neither the update nor the earlier entropy charge for a triple mean gives (4)–(8). The spectral comparison is related to [inner-product discrepancy, Lemma 5.5](https://yehudayoff.net.technion.ac.il/files/2016/03/book.pdf#page=66). Here the cut depends on the two sampled words and the difference phase may have real weights. The derivation above supplies the required bound directly.

The [simultaneous replacement argument](../information-dec20/i20-mix-support-panels.md) at `ee6a6e175` handles the repeated even-parity support in the [width example](../information-dec20/i20-mix-support-size.md) at `052bf9cb9` for $`t=1`$. Group the even words and the odd words by the first bit. The resulting rows match all singleton counts and the two tables match all pair counts. The central count here is a dependent slice. [SYNTH](j20-synth-cross.md) at `c13353b58` prices arbitrary nonlinear functions on either side with few separated cross terms. Its conclusion weakens at full cross rank, where (1) still applies to pairwise components. The [affine section obstruction](j20-synth-slices.md) at `6a0c4e310` prices exact covers instead.

[Lean](j20-mix-level.lean) verifies `LevelMask.split` and `LevelMask.contraction`, the latter for the transpose of (6) using real coordinates and a supplied unit-circle identity. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound`. The entropy inequalities, tensor step, averaging and asymptotics remain handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-level.py` with NumPy. The [replay](j20-mix-level.py) uses rational probabilities for two dense components at $`n=2,3,4`$, checks all 672 label and mask combinations and tests the divergence inequalities numerically. Replacing the retained law by its product marginals loses some equality mass on 464 of 512 cases at $`n=4`$, and none at the two smaller zero-count levels. It also tests the binomial bounds at 256 sizes and compares 140 complex matrix norms to (6) with signed square-root weights and extra row and column phases.
