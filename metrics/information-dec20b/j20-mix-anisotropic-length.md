# Two-scale bands at physical length and the information in a mixture label

MIX · `j20-mix-anisotropic` · follow-up to [the two-scale law](j20-mix-anisotropic.md) at `8bc56f821`. Hand argument drawing on [the stable-rank test](j20-mix-band.md) at `34f0bd078`, [checked](j20-check-band.md) at `72023807a`. No new verification of that test here. Independent review of the present deduction and priority open.

## Same rank data, polynomial versus exponential in visible length

Use $`N=2m`$ independent fair signs paired as $`(X_i,Y_i)`$ under $U$. Take even $`m\to\infty`$, $`k=\lfloor\log_2 m\rfloor`$, $`E=4k+k^{-2}`$. For $d$ equal to $2k$ or $4k$ let

```math
 a_d=\sqrt{\frac{E-d}{m-d}},\quad T_d=\sum_{i=1}^d X_iY_i+a_d\sum_{i=d+1}^m X_iY_i,\quad F_d=\{|T_d|\le1\},\quad P_d=U(\cdot\mid F_d) .
```

The weights are known before fitting. This is the single-sign regime $`r=w=1`$, **outside** the growing group assumptions of `8bc56f821`. Both cross matrices have rank $m$, stable rank $E$, operator norm one, and squared Frobenius norm $E$ equal to the fair score variance. The weak products individually have vanishing standard deviation. Their joint standard deviation grows as $`\sqrt{2k}`$ in the first case and vanishes as $`1/k`$ in the second.

Let $`K_\epsilon`$ price one hidden label followed by a visible quadratic Gibbs law as before. All pair interactions, fields, real strengths, component limits and private randomness are free. Only the number of possible labels is charged. Measurements, sample access, graph fitting and time constraints are absent. For every fixed $`0\lt\epsilon\lt1`$ in whole-word TV,

```math
 \log K_\epsilon(P_{2k})=\Theta_\epsilon(N),\qquad \log K_\epsilon(P_{4k})=\Theta_\epsilon(\log N).\qquad (1)
```

Thus the counts are exponential and polynomial in visible length. These **log** orders also apply separately to the minimum Shannon entropy of the label and the minimum mutual information between the label and the emitted word under the simulator. We use nats except when explicitly converting to bits.

The recorded prediction after the growing-group result was a separation at fixed group size by restricting attention to the weak block. The risks were conditional overlap confined to very rare sections, and a boundary atom spoiling removal of weak products. The proof controls both. The structural input is the variance remaining on the many weak pairs after fixing the few dominant pairs. It adds across independent disjoint blocks and is invariant to paired permutations and sign recodings of the score. The proof uses this residual on a **single** joint event. It assumes no independent selection of weak blocks after conditioning.

## Price of fixing the dominant signs

The checked stable-rank test concerns a symmetric zero-diagonal score matrix $W$, with statistic $`x^\top W x/2`$ plus arbitrary affine terms. Write $`s=\|W\|_{\mathrm F}^2/\|W\|_{\mathrm{op}}^2`$. If $`s\to\infty`$, the support of the target lies in an interval of half-width $`o(\|W\|_{\mathrm F})`$ around any center and its divergence against fair signs is $`o(s)`$, then any fixed positive overlap requires $`\log K=\Omega(s)`$. This follows immediately from [the checked formula](j20-check-band.md). We apply it only after finding a conditional law satisfying the hypotheses.

For $`d=2k`$, set $`n=m-d`$ and $`p=U(F_d)`$. Both unweighted sums can vanish, so $`p\ge c/\sqrt{dn}`$ by central binomial masses. Suppose a mixture $Q$ has overlap at least $`\alpha=1-\epsilon`$ with $`P_d`$. For each assignment $x$ of all $2d$ dominant signs, put $`p_x=U(F_d\mid x)`$. The target probability of assignments with $`p_x\lt\alpha p/2`$ is at most $`\alpha/2`$ by averaging $`p_x/p`$ under the fair exterior. They can account for at most that much common mass.

On any remaining assignment with both marginal probabilities positive, the common mass there is at most

```math
 (P_d(x)+Q(x))\,\big[1-\mathrm{TV}(P_d(\cdot\mid x),Q(\cdot\mid x))\big] .
```

Indeed compare each pair of weighted atoms to the smaller conditional atom times the sum of the two weights. Since the weights sum to at most two over all remaining assignments, at least one such section has conditional overlap at least $`\alpha/4`$. The conditional simulator is again a mixture of at most the original count. Substitute the fixed signs and reweight by their probabilities, using continuity on positive sections for limits.

For **every** retained section the conditional target has divergence $`\log(1/p_x)=O_\alpha(\log m)`$ against fair weak signs. Its score is a matching with coefficient $`a_d`$ and a constant offset depending on $x$. The symmetric matrix has

```math
 s=2n,\qquad \|W\|_{\mathrm F}=\sqrt{2n}\,a_d=\sqrt{2(E-d)}\to\infty .
```

The interval still has half-width one. Thus the checked test forces $`\log K=\Omega_\epsilon(m)`$, even along a changing sequence of selected assignments. Point masses give the upper bound. The original full score has stable rank only $2E$ in this symmetric convention. Applying the test directly to that score would miss the conclusion.

## Removing a weak block and charging the remaining one

For $`d=4k`$ let $G$ require the unweighted dominant sum to be zero. The sum is even. A change between $G$ and $`F_d`$ requires absolute weak contribution at least one, so

```math
 U(F_d\mathbin{\triangle}G)\le k^{-2},\qquad U(G)\ge c/\sqrt k .
```

Consequently $`P_d`$ is within $`O(k^{-3/2})`$ TV of $`U(\cdot\mid G)`$ by common mass on the intersection. The parity gap matters because small variance alone would not justify ignoring a term at an endpoint. Condition on the $d$ dominant first signs. Their partners now satisfy one affine equality, imposed by a squared affine penalty in closure. The weak signs stay independent and fair. This uses at most $`2^d`$ labels, which is polynomial.

For the lower bound compare to $`U(\cdot\mid G)`$ at overlap at least $`\alpha/2`$ for large $m$. Fix the entire weak word by the same conditional overlap argument, retaining at least $`\alpha/4`$ on a section. The target there is uniform on the dominant equality with divergence $`O(\log d)`$ against the fair dominant block. The symmetric matching matrix has stable rank $2d$ and the width is zero. Hence $`\log K=\Omega_\epsilon(d)`$. This proves (1).

## Positive families and an external benchmark

[Montúfar, v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) asks for the least count for **exact** containment of one exponential family in mixtures from another on a finite set. Here take the binary pairwise family on all $N$ signs and the one-parameter positive family

```math
 P_{d,\lambda}\propto U\exp(\lambda 1_{F_d}),\qquad \lambda\in\mathbb R .
```

At each fixed TV tolerance the **worst over the entire real parameter** has the same log orders (1), including when component parameters must be finite. Indeed $`p=U(F_d)=O(1/\sqrt k)`$ in both cases by conditioning on the weak contribution and counting at most two even dominant scores in an interval of length two. Thus the complement law differs from $U$ by $`p=o(1)`$. Every family member is a convex mixture of $`P_d`$ and this complement law. Approximate the two terms at smaller fixed tolerance, with one extra label for $U$ and finite approximations to any closure components. Conversely $`\lambda=2\log N`$ already makes the TV distance to $`P_d`$ vanish by $`p\ge c/\sqrt{d(m-d)}`$. This gives the lower bounds with slack.

For $`d=2k`$ this also forces $`\exp(\Omega(N))`$ labels for exact positive family containment. [Montúfar, Theorem 16](https://arxiv.org/pdf/1008.0204v4#page=11) supplies a universal $`\exp(O(N))`$ upper bound for binary families including all order-two interactions. Thus the high-cost family has exponential order even in the exact problem. The polynomial upper bound here for $`d=4k`$ is **approximate**. Neither an exact minimum nor a solution for arbitrary pairs of exponential families follows.

One bit of level information is supplied as a statistic, and the law within each level is fair conditional on that level. The restriction that each mixture component must itself be a visible quadratic law causes the barrier. A direct exact sampler for $`P_d`$ uses integer binomial tables for the two independent product counts, filters the possible pairs of counts, draws according to the surviving multiplicities, draws the two product strings uniformly given counts, and then draws one fair sign per pair and fills its partner. Testing the band with rational $`a_d^2`$ uses sign-aware squaring. The tables have polynomially many entries of $`O(N)`$ bits. Integer sampling by rejection from the next binary range takes fewer than two attempts in expectation. This gives polynomial expected bit time with fair independent randomness and known parameters, on the same $N$ outputs. For example at the displayed positive tilt $`2\log N`$, accepted multiplicities are just multiplied by $`N^2`$. The result imposes no lower bound on ordinary local randomized sampling, on an unrestricted communication protocol, or on the length of a compact rule for generating label parameters.

## From counts to label information

This step is a deduction from [Cuff, Corollary VII.2, equations (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16), for an arbitrary channel and iid random codebook. Treat the proposal's component sampler as the channel from its label $J$ to the whole word $X$. Write $Q$ for the proposal, $`\imath=\log(Q(X\mid J)/Q(X))`$ in nats. Averaging $M$ iid component laws sampled with the original label probabilities gives expected TV from $Q$ at most

```math
 \Pr_Q(\imath\gt t)+\tfrac12\sqrt{e^t/M} .\qquad (2)
```

For completeness split each component at likelihood ratio $`e^t`$. The high part contributes at most its expected mass. At each word the low part has second moment at most $`e^t Q(x)^2`$, so averaging and summing standard deviations with factor one half gives the other term. Thus arbitrary internal randomness within the same components is preserved.

Suppose a target sequence satisfies $`\liminf \log K_\gamma/R\ge1`$ for **each fixed** $`0\lt\gamma\lt1`$, with $`R\to\infty`$. Then for any fixed $`\eta\in(0,1/2)`$ every mixture of at most $`\lfloor e^{(1-\eta)R}\rfloor`$ terms has TV at least $`1-o(1)`$ from the target. Use this count for $M$ and $`t=(1-2\eta)R`$ in (2). If $Q$ is within TV $`\epsilon`$, the tail probability must be at least $`1-\epsilon-o(1)`$. The negative part of $`\imath`$ has expectation at most one since $`\mathbb E e^{-\imath}\le1`$ under the joint simulator law. Thus after letting $`\eta`$ decrease,

```math
 H_Q(J)\ge I_Q(J;X)\ge (1-\epsilon-o(1))R .\qquad (3)
```

If the lower log counts are only $`\Omega_\gamma(R)`$ with different constants for different $`\gamma`$, fix $`\gamma=(1+\epsilon)/2`$, use a sufficiently small constant multiple of $R$ for $`\log M`$ and half of that for $t$. This gives $`\Omega_\epsilon(R)`$ in (3), sufficient for both orders in (1). Upper bounds follow from $`H(J)\le\log K`$. In particular the linear-bit obstruction survives skew label probabilities, even though the number of possible labels is exponential. The minimum expected binary prefix length lies between entropy in bits and that entropy plus one by Kraft’s inequality and rounding up self-information.

There is a sharp consequence for the growing-group regime of [(1) in the parent](j20-mix-anisotropic.md#model-and-prediction). There $`R=L`$ works for all fixed tolerances. For the upper bound take a mixture at smaller fixed error $`\zeta\lt\epsilon`$ with log count $`(1+o(1))L`$. Give this mixture probability $`(1-\epsilon)/(1-\zeta)`$ and use a dummy component otherwise. Its TV error is at most $`\epsilon`$, and the label entropy is at most the mixing bit plus that probability times the original log count. Sending $`\zeta`$ down to zero after the large-size limit proves that both infima, for label entropy and for mutual information, are $`(1-\epsilon+o(1))L`$. No claim of novelty is made for (2) or the information conversion itself.

## Checks and limits

[Exact Python checks](j20-mix-anisotropic-length.py) cover 282 dominant-sum values at six lengths in both regimes, including loss to rare slices, parity leakage and 243 empirical channel tests with rare labels. [Lean](j20-mix-anisotropic-length.lean) checks common mass at a cell, the overlap extraction and the tail-to-information arithmetic at trust zero. The asymptotic lower bounds, transfer and sampling argument are handwritten. The checked parent stable-rank test is distinct from independent review of these deductions. Priority remains open. The result is a model-specific conversion cost in the sense of [the external benchmarks](../2026-12-20-external-benchmarks.md), with no general resource-theory or experimental claim.
