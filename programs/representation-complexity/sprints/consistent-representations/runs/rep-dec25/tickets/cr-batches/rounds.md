# Comparing the two-batch cost with unrestricted feedback

Consider the same fixed detection and dense exact-support problem as in the [two-batch proof](proof.md). The one-batch order is $`k\ln k`$, the two-batch order is $`k\ln\ln k`$, and unrestricted feedback costs order $k$. In fact a linear budget needs order $`\log^*k`$ batches. This explains why the gap between two batches and full adaptation persists. Here $`\log^*x`$ counts natural logarithms until the result is at most one.

The one-batch result follows by projecting [the divergence sum (2)](proof.md#divergence-available-to-one-fixed-batch) to the output. A uniform deletion needs at least $`(2/3)\ln(k+1)-\ln2`$ nats, and the average divergence to restoration is at most $`\gamma M_1/(k+1)`$. Repeated singleton measurements suffice. This is also a special case of [SYNTH's nonadaptive bound](../cr-channel/precision.md) at `0641c08163052d3d96f398b89984d357979c4c19`.

For a linear lower bound even with unlimited feedback, divide the $`2k`$ sites into pairs with one independently chosen uniform positive in each. Success requires at least $`(2/3)k\ln2-\ln2`$ nats by binary projection against the product of the input and record marginals. The [stopped information bound of cr-feedback](../cr-feedback/proof.md#amortized-information-bound) at `c09ca034765a64d29b3920822905749562e9acfb` bounds these nats by a constant times expected rows. The next two arguments give the batch requirement for linear cost and its attainability. Neither is needed to establish the two-batch order.

## Pass lists back one batch at a time

Write $`N=k+1`$ and $`\gamma=\theta/(1-\theta)`$. Suppose there are $b$ batches, with all choices in a batch fixed at its start. Define $`x_b=N`$ and $`x_{i-1}=\ln x_i`$ down to $i=1$. Whenever $`x_0\ge64`$, expected cost $M$ under the uniform support must satisfy

```math
 M\gt \frac{N x_0}{6144\gamma}. \qquad (6)
```

If this failed, impose a total cap $`T=\lfloor6M\rfloor`$. Abort before an overrun and pad with empty batches, extending the cap to all hypothetical histories. Success is at least $`1/2`$ by Markov. The case $`M=0`$ has no loss from truncation.

Use the uniform deletion experiment, with the full candidate set $B$ and independent tape given as in [the proof](proof.md#divergence-available-to-one-fixed-batch). At the end, $`L_b`$ lists the unique deletion named by the output if any. Given a list $`L_i`$ after batch $i$, form $`L_{i-1}`$ at the preceding record. Include each index $j$ for which the next observation **under deletion $j$** puts $j$ in $`L_i`$ with probability at least $`\delta_i=2^{-i-2}`$. Lists are functions of the corresponding record and side information. On the true law, passing back this step loses at most $`\delta_i`$ in coverage by conditioning on the actual record and deletion index. Thus $`\Pr(J\in L_0)\ge 1/2-\sum_i\delta_i\ge1/4`$.

We show that this coverage is impossible. Initially $`|L_b|\le1\le N/\sqrt{x_b}`$. Suppose $`|L_i|\le N/\sqrt{x_i}`$ for every record. At any preceding record consider probabilities $`q_j`$ of inclusion in $`L_i`$ under the restored batch law. They sum to at most $`N/\sqrt{x_i}`$. At most $`N/x_i^{1/4}`$ indices have $`q_j\ge x_i^{-1/4}`$. Each other member of $`L_{i-1}`$ costs divergence at least

```math
 \frac{\delta_i x_{i-1}}4-\ln2\ge \frac{\delta_i x_{i-1}}8 .
```

Indeed $`\delta_1 x_0\ge8`$ and this product increases with $i$ since $`x_i=e^{x_{i-1}}`$. The total divergence sum at the prefix is at most $`\gamma T\le N x_0/1024`$. Therefore

```math
 \frac{|L_{i-1}|}{N}\le
 e^{-x_{i-1}/4}+\frac{2^{i-5}x_0}{x_{i-1}} .
```

For $`i\ge2`$, $`\sqrt{x_{i-1}}\ge 2^i x_0`$ by induction starting with $`e^{x_0/2}\ge4x_0`$. Also $`e^{-x/4}\le 1/(2\sqrt x)`$ for $`x\ge64`$. This proves the list bound for $`i-1`$. For $`i=1`$ the right side is at most $`e^{-16}+1/16\lt1/4`$. But $J$ is still uniform given $B$ and the tape at time zero. This contradicts coverage of $`L_0`$ and proves (6).

In particular $`M\le Ck`$ forces $`b\ge\log^*N-O_{\theta,C}(1)`$. If the iterated log already falls below 64 by batch $b$ there are only constantly many logarithms left to reach one. Otherwise (6) bounds $`x_0`$ by a constant. This does not determine a sharp tradeoff for every intermediate number of batches.

## A linear budget using few batches

Use the approximate-then-certify suggestion from the supervisor assignment. The following argument uses just the bit $`\mathbf 1_{\{Y\gt0\}}`$ and two batches per step. Only the measurement cost is at issue.

Suppose there are $r$ remaining positives among at most $`2k`$ sites, with $r$ known. If $`r=0`$ stop. For any $`0\lt\alpha\le1/2`$, two batches of combined size at most

```math
 C_\theta r\big(1+\ln(k/r)+\ln(1/\alpha)\big)
```

suffice to leave at most $`\alpha r`$ positives in conditional expectation, with all removals certified. To prove this claim, use the [one-batch affinity estimate](proof.md#matching-upper-budget-using-only-positive-count-bits) for remaining supports of size $r$. We need only an estimate of size $r$ with few exchanges. There are at most $`(2e^2kr/h^2)^h`$ rivals at $h$ exchanges by the two binomial coefficients. For $`h\gt\alpha r/4`$ this is at most $`(32e^2 k/(\alpha^2r))^h`$. Hence

```math
 \left\lceil\frac{r}{c_\theta}
 \left(\ln\frac{32e^2k}{\alpha^2r}+\ln\frac8\alpha\right)\right\rceil
```

rows give probability at most $`\sum_{h\ge1}(\alpha/8)^h\le\alpha/4`$ of more than $`\alpha r/4`$ exchanges. The expected number missed by this estimate is at most $`\alpha r/2`$. In the next batch use $`\lceil\ln(2/\alpha)/(-\ln(1-\theta))\rceil`$ singleton measurements per estimated member. Remove only sites with detections. These are true positives, and the expected number of positives inside the estimate still unconfirmed is at most $`\alpha r/2`$. The remaining count is known by subtraction. This proves the claim at each history.

Set $`z_0=1`$ and $`z_{j+1}=e^{z_j}`$. At step $j$ take $`\alpha=e^{-2z_j}`$. By induction the expected remaining count before that step is at most $`k/z_j^2`$, since multiplying this by $`\alpha`$ gives at most $`k/z_{j+1}^2`$. The function $`u\mapsto u(1+\ln(1/u))`$ is increasing and concave on $`[0,1]`$ with value zero at zero. Jensen therefore bounds the expected rows of the step by

```math
 C_\theta k\,\frac{1+2\ln z_j+2z_j}{z_j^2}.
```

The sum is $`O_\theta(k)`$ since $`z_{j+1}\ge2z_j`$. Stop once $`z_j\ge k`$. At most $`2\log^* k`$ batches have been used, and the probability of any remaining positive is at most $`1/k`$. This gives uniform success on all supports for large $k$. An arbitrary output on the residual failure event suffices.
