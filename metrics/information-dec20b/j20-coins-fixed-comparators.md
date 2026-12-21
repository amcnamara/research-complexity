# Fixed comparison lists need a second logarithm

COINS · `j20-coins-fixed-comparators` · 21 December 2026 UTC · start `712fe5acb`

## Decision

**No.** At hard total duration $`O(\sqrt n)`$ the optimal order of returned bits for precommitted lists is $`\Theta((\ln n)^2)`$, allowing a sufficiently large constant in the duration bound. Even randomized lists obey the lower bound. [Adaptive comparisons](j20-coins-spectrum-bits.md) `41c130fdc` attain $`\Theta(\ln n)`$ bits at the same order of duration. The gain concerns use of earlier replies to set later measurements.

Use the same coherent experiment. There are $n$ fixed unknown $`p_i\in[0,n^{-1/2}]`$ summing to one. At positive integer time $t$, a fresh total $`C_t`$ sums independent indicators with probabilities $`\sin^2(t\arcsin\sqrt{p_i})`$. Only $`\mathbf1_{\{C_t\ge z\}}`$ is returned. Draw the entire list of pairs $`(t,z)`$ independently of the input before seeing any replies. Pay one bit per shot and every duration, with respective worst-tape bounds $b$ and $T$. Settings, independent randomness and computation are free. From the replies return one probability law within line Wasserstein-1 distance $`0.05`$ of $`\sum_{i:p_i\gt0}p_i\delta_{-\ln p_i}`$ with probability at least $`2/3`$ for every array.

In fact the necessary bound proved below is

```math
 \frac{b}{\ln n}+\frac{T}{\sqrt n}=\Omega(\ln n). \qquad (1)
```

No achievability along the entire tradeoff is asserted.

## Precommitted upper bound

Use [the normalized mean grid, (1)–(2)](j20-coins-spectrum-bits.md), from [the full-count filter](j20-coins-charge-cost.md) `07e8be175` checked at [`eea904eca`](j20-check-charge-cost.md). There are a fixed number of frequencies and $`J=\Theta(\ln n)`$ indices per frequency. For each frequency the time at index $`j=J-k+1`$ lies between $`c n^{1/4}`$ and $`C\sqrt n\, r^{1-k}`$ with fixed $`r\gt1`$. It suffices to estimate the means $`\mathbb E C_t/t^2\in[0,1]`$ with summed absolute error at most $`6/A`$ per frequency for a sufficiently large fixed integer $A$.

At that index take all $`D=A\min(J,k^2)`$ thresholds $`\lceil i t^2/D\rceil`$, $`1\le i\le D`$, on separate shots. Report the largest yes index divided by $D$, or zero if none. The variance of each normalized total is at most $`1/t^2`$. With probability $`1-o(1)`$ every underlying normalized total is within $`1/D`$ of its mean by Chebyshev and a union bound over $`O(J^2)`$ shots, costing failure probability $`O(J^4/\sqrt n)`$. On that event each estimate has error at most $`2/D`$ by adjacent bracketing, including endpoints. Since $`1/\min(J,k^2)\le1/J+1/k^2`$, summing gives the required error. Per frequency the duration is bounded by $`AC\sqrt n\sum_{k\ge1} k^2r^{1-k}=O(\sqrt n)`$.

## A family with a random offset

For the lower bound take $`m=\lfloor(\log_2 n)/40\rfloor`$, $`B=\lceil\sqrt n\rceil`$ and independent uniform variables $`X\in\{0,1\}^m`$ and $`U\in\{0,\ldots,\lfloor B/2\rfloor\}`$. Each instance is a fixed array across all resets.

* The background has $`B-U`$ entries $`p_H=1/(2B)`$ and $`BU`$ entries $`p_L=1/(2B^2)`$. Its total mass is exactly $`1/2`$.
* For $`0\le j\lt m`$, packet $j$ has $`N_j=\lceil n^{4/5}\rceil\,2^{4j+2X_j}`$ entries of size $`1/(2mN_j)`$. Each has mass $`1/(2m)`$.

Pad with zeros. These arrays meet the cap and fit since the background uses at most $`B+B^2/2`$ sites and packets together use $`O(mn^{9/10})=o(n)`$. For any fixed $U$, the packet locations have disjoint ordered ranges with displacement $`2\ln2`$ per changed bit. Common background cancels in the cumulative difference. Thus

```math
 W_1(\nu_{x,U},\nu_{y,U})=\frac{\ln2}{m}\,d_{\rm Ham}(x,y). \qquad (2)
```

We can disclose $U$ for decoding after the list has been chosen. The key constraint is that its value cannot affect the list.

## Response and short durations

For positive $p$ put $`\theta=\arcsin\sqrt p`$ and $`F_t(p)=\sin^2(t\theta)/(t^2p)`$. This is the normalized expected count per unit mass. The geometric sum of $`e^{2\mathrm i j\theta}`$ for $`0\le j\lt t`$ gives by squaring

```math
 1-F_t(p)=\frac4{t^2}\sum_{j=1}^{t-1}(t-j)\sin^2(j\theta),\qquad  \sum_{j=1}^{t-1}(t-j)j^2=\frac{t^2(t^2-1)}{12}.
```

In particular $`0\le F_t\le1`$. For $`p\le1/2`$, $`p\le\theta^2\le2p`$ gives $`1-F_t(p)\le 2t^2p/3`$. Also for $`t\ge2`$,

```math
 1-F_t(p)\ge\frac1{36}\min(t^2p,1). \qquad (3)
```

Indeed if $`t\theta\le2`$, use $`\sin v\ge v/3`$ on $`[0,2]`$ and $`t^2-1\ge3t^2/4`$. If $`t\theta\gt2`$, then $`F_t\le1/(t^2p)\le1/2`$.

For $`t\lt n^{19/100}`$, replace the packet contribution to the **unnormalized** count by an independent Poisson variable of mean $`t^2/2`$. The background is left intact. Each packet site has success probability $`q\le t^2p`$. Replacing each Bernoulli by a Poisson of the same mean costs TV at most $`q^2`$ since their TV equals $`q(1-e^{-q})`$. Raising the combined mean to $`t^2/2`$ costs at most the mean difference by adding independent Poisson noise. That difference is at most $`(2/3)t^4\sum_{\rm packets}p_i^2`$ by the upper loss bound. The entire comparison thus changes in TV by at most

```math
 O\left(t^4\sum_{\rm packets}p_i^2\right)=O(n^{-1/25}), \qquad (4)
```

uniformly over thresholds and words. The replacement depends on $U$ through the background only.

## Intermediate durations mask almost all fixed thresholds

Now $`n^{19/100}\le t\le\sqrt n/10`$. Write $`s=\min(t^2p_H,1)`$, $`u=U/B`$. The normalized mean has the form

```math
 M_t(u,x)=\tfrac12 F_t(p_H)+d_tu+R_t(x),\qquad  d_t=\tfrac12(F_t(p_L)-F_t(p_H))\ge s/144. \qquad (5)
```

Indeed the loss at $`p_H`$ is at least $`s/36`$ by (3). The loss at $`p_L`$ is at most $`t^2/(3B^2)\le s/72`$ for large $n$, using $`p_L=p_H/B`$ when $`s\lt1`$ and the duration bound otherwise.

The range over packet words obeys

```math
 \sup_{x,y}|R_t(x)-R_t(y)|\le C_0 s/m. \qquad (6)
```

To see this let $`p_j=1/(2m\lceil n^{4/5}\rceil\,16^j)`$ be the larger of the two packet transmission values and $`v_j=t^2p_j`$. The alternatives are $`p_j,p_j/4`$. Their responses differ by at most $`\min(v_j,4/v_j)`$ using the upper loss bound for the first estimate and the envelope $`F_t(p)\le1/(t^2p)`$ for the second. If $`s\lt1`$, $`v_0\le s`$ and the sum is at most $`16s/15`$. Otherwise summing the first bound for $`v_j\le1`$ and the second for $`v_j\gt1`$ costs at most $`5\cdot16/15`$. Each packet contributes with weight $`1/(2m)`$, so $`C_0=3`$ works.

A fixed comparison is called near if

```math
 |z/t^2-M_t(u,0)|\le (C_0+1)s/m .
```

By (5) the corresponding offset interval has length at most $`288(C_0+1)/m`$. The discrete uniform offset gives near probability $`O(1/m+1/B)=O(1/m)`$. The list is independent of $U$, so this bound holds conditional on the entire chosen list. If the comparison is far, its deterministic answer at the reference mean $`M_t(u,0)`$ agrees with the comparison at the true mean for every word. The true margin is at least $`s/m`$ by (6). The probability of disagreement with the measured bit is at most

```math
 \frac{m^2}{t^2s^2}=O(m^2 n^{-7/50}) \qquad (7)
```

by the normalized variance bound and $`ts=\min(t,t^3/(2B))\ge c n^{7/100}`$.

## Counting the informative replies

It suffices to consider $`b\le m^2`$, since larger budgets already satisfy (1). In a surrogate experiment use the replacements (4) for short shots and the deterministic reference answers for far intermediate shots. Keep the real bits for near intermediate shots and every shot longer than $`\sqrt n/10`$. The total transcript TV change is $`o(1)`$ uniformly, by summing (4) and (7) over the list. This uses fresh preparations and holds conditional on the input and independent list.

Let $K$ be the number of kept bits. Then

```math
 \mathbb E K\le C_1 b/m+10T/\sqrt n . \qquad (8)
```

Condition on $U$, all algorithm coins and all surrogate short replies. The word remains uniform and $K$ is fixed. There are at most $`2^K`$ possible outputs. For one output, any two successful words are within $`0.1`$ of each other in (2), hence have Hamming distance below $`m/4`$. By the [ball bound after (5)](j20-coins-spectrum-bits.md), this allows at most $`\rho^m`$ successful words per output for $`\rho=3^{1/4}(4/3)\lt2`$. For any fixed $`0\lt\gamma\lt\log_2(2/\rho)`$, conditional success when $`K\le\gamma m`$ is at most $`(2^\gamma\rho/2)^m=o(1)`$. Thus worst-input success $`2/3`$ in the true experiment implies $`\Pr(K\gt\gamma m)\ge2/3-o(1)`$ and $`\mathbb E K=\Omega(m)`$. Together with (8) this proves (1).

## Comparison and checks

[Kimmel, Low and Yoder, Theorem I.1](https://arxiv.org/pdf/1502.02677#page=2) attain nonadaptive inverse-error time for binary measurements of one phase. [Kamilov et al., III.A, (3)–(4)](https://bigwww.epfl.ch/amini/Papers/OneBit.pdf#page=2) consider adaptive thresholds for linear projections with a signal prior. [Okoroafor et al., Theorem 6.1](https://pokoroafor.github.io/assets/pdf/median_estimation.pdf#page=11) bound CDF estimation with one threshold per observed sample. In this problem each observation thresholds a new aggregate at a chosen time, and the target is a law of latent modes. The information loss in (5)–(8) is specific to a precommitted list. The background shifts many thresholds simultaneously while short and very long durations are controlled separately. The upper bound is a direct grid transfer. No prior matching lower bound was located in the targeted search. Priority and independent verification remain open.

[Lean](j20-coins-fixed-comparators.lean) checks the triangular sum, scalar slope and interval estimates and mesh algebra at trust zero with standard axioms. [Python](j20-coins-fixed-comparators.py) checks 207 rational response and offset cases, 641 packet designs and 172 numerical multiscale widths. Direct floating subtraction of near-unit responses erased a slope on the scale $`2^{-65}`$. The small-argument numerical control uses the first two loss terms instead. No numerical approximation is used in the proof. The statistical and asymptotic arguments are by hand.
