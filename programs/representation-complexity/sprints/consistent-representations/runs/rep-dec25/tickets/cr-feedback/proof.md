# Feedback preserves the logarithmic cost of a hidden partition

MIX · rep-dec25 · cr-feedback · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

**For fixed detection probability, adaptive measurement with the partition costs order $k$ rows. Blind adaptive measurement costs order $`k\ln k`$ rows.** Both statements use worst expected row count and allow adaptive stopping. Information per row can grow without bound at a realized history. The bound that survives is on total information divided by expected rows.

## Experiment and decision

Let $`k=5\cdot 2^b`$ with $b$ tending to infinity, $`n=k^2`$, and $`d=2k`$. The support has exactly $k$ positive positions among $n$. Normalize by $k$ to define masses. Each row selects a binary mask and returns **one count**. If the mask contains $S$ positive positions the observed count $Y$ has law $`\mathrm{Bin}(S,\theta)`$ with known fixed $`0\lt\theta\lt1`$. Detections are independent across included positives and fresh across rows. A complementary count would require another row.

Use [Li et al., version 2, equation (3)](https://arxiv.org/pdf/2601.11797v2#page=5), with $`\theta=1-p`$ in their notation. Their default matrix has independent fair entries and their goal is exact support recovery with vanishing error. Here the policy chooses each row and whether to continue from the available history and independent coins. The target is simultaneous additive error $`0\lt\varepsilon\le1/20`$ fixed on **all** unions of one balanced partition, with probability at least $`2/3`$ for every support and partition. It has $d$ cells of $`k/2`$ sites each. The partition is fixed independently of all experimental randomness given the input. It is disclosed before the first choice in the early case, and only after stopping in the blind case. Allow joint answers, the full transcript, unrestricted storage and unrestricted computation.

The [nonadaptive construction](../cr-early/thinning.md) at `7447d7c7989c14988897824cf4a52ef41b61ce37` gives the upper orders. Its row converse needs a variance bound which can fail under feedback. The following argument replaces that premise.

## Amortized information bound

Let $`X=(X_1,\ldots,X_k)`$ be independent random elements of finite sets. At any fixed history and random tape one row selects binary functions $`B_i=f_i(X_i)`$ and receives the thinned count of $`S=\sum_i B_i`$. The functions may be different in every block and at every history. If $N$ is the number of rows and $Z$ includes the tape and full stopped transcript, then in nats

```math
 I(X;Z)\le C_\theta\,\mathbb E N,\qquad
 C_\theta=\frac{1-\ln(1-\theta)}{1-\theta}. \qquad (1)
```

There is no independence assumption on the posterior. In the partition application one positive lies at address $`X_i`$ in each block, so restricting the mask to the possible addresses produces exactly these functions.

### One row under any posterior

In this subsection work conditionally on a history at which a row will be taken, including the tape. Use its posterior for every expectation and information. Put $`\mu=\mathbb E S`$ and $`p_i=\mathbb E B_i`$. The case $`\mu=0`$ contributes zero. Otherwise comparing the output to a Poisson law of mean $`\theta\mu`$ gives

```math
 I(X;Y)= I(S;Y)
 \le -\ln(1-\theta)+\theta\,\mathbb E[S\ln(S/\mu)]. \qquad (2)
```

Indeed the expected KL to this reference exceeds information by the KL of the output mixture to the reference. Insert the Poisson law of mean $`\theta S`$ in each log ratio. The log ratio of the two Poisson laws is affine in $Y$ for $`S\gt0`$, contributing $`\theta(S\ln(S/\mu)-S+\mu)`$ in conditional expectation, with value $`\theta\mu`$ when $`S=0`$. The remaining binomial to equal-mean Poisson divergence is at most $`-\ln(1-\theta)`$ by the [integration argument](../cr-early/thinning.md#a-row-bound-without-a-lower-occupancy-assumption) at the pinned revision. This uses only the fixed-occupancy part of that calculation. Take zero times a logarithm at zero as zero throughout.

The next step charges the extra term to information on individual blocks. For any positive function $`\lambda`$ of the observed count,

```math
 I(X_i;Y)\ge I(B_i;Y)
 \ge \mathbb E[B_i\ln\lambda(Y)]-p_i\,\mathbb E[\lambda(Y)-1]. \qquad (3)
```

At each $y$ compare the conditional Bernoulli law of $`B_i`$ to its prior tilted by $`\lambda(y)^{B_i}`$. Nonnegativity of this KL gives the bound with the log normalizer $`\ln(1+p_i(\lambda(y)-1))`$, which is at most $`p_i(\lambda(y)-1)`$. This also holds for deterministic $`B_i`$.

Use the **same** function $`\lambda(y)=(y+1)/(\theta\mu)`$ for every block. At occupancy $`s\gt0`$,

```math
 \mathbb E\left[\frac{\theta s}{Y+1}\,\middle|\, S=s\right]
 =\frac{s}{s+1}\bigl(1-(1-\theta)^{s+1}\bigr)\le1. \qquad (4)
```

This follows by integrating $`(1-\theta+\theta z)^s`$ from zero to one. By Jensen for the log, $`\mathbb E[\ln\lambda(Y)\mid S=s]\ge\ln(s/\mu)`$. Thus summing (3), using $`\mathbb E Y=\theta\mu`$, gives

```math
 \sum_i I(X_i;Y)
 \ge\mathbb E[S\ln\lambda(Y)]-\frac1\theta
 \ge\mathbb E[S\ln(S/\mu)]-\frac1\theta .
```

Combined with (2), this is the conditional inequality

```math
 I(X;Y)\le 1-\ln(1-\theta)+\theta\sum_i I(X_i;Y). \qquad (5)
```

The coefficient strictly below one is essential to this proof. The added one in the observation handles zeros without a cost depending on the pool size.

### Accumulating the rows

Pad after stopping with a deterministic symbol. At horizon $m$ include the independent tape in $`Z_m`$. Conditioned on this tape and the preceding history the decision to take a row and its mask are deterministic. Charge the constant in (5) only on live steps. Averaging and applying the chain rule to both sides gives

```math
 I(X;Z_m)\le (1-\ln(1-\theta))\,\mathbb E\min(N,m)
              +\theta\sum_i I(X_i;Z_m).
```

The sum on the right is at most $`I(X;Z_m)`$ by **initial** independence and conditional entropy subadditivity. Equivalently, the difference is the expected total correlation of the posterior, which is nonnegative. Rearrange to obtain (1) at horizon $m$. For finite expected rows the transcript terminates almost surely. The additional information beyond $m$ is at most $`\Pr(N\gt m)\ln|\mathcal X|`$ for finite input space $`\mathcal X`$, since continuation is determined at the prefix and stopped paths have no further data. This proves (1). Any decoder randomness can be included in the independent tape.

## One partition, early and blind

Use $k$ disjoint blocks of $k$ labels and one independent uniform positive among $`2^b`$ reserved addresses in each. The $b$ address columns are independent strings of $k$ fair bits. For column $j$, split each block into two cells according to this bit of the addresses. Pad each half to $`k/2`$ with unused labels by a fixed rule. Every resulting partition is fixed independently of the input and coins. These are legal subfamilies of the worst case.

For one such partition, maximum discrepancy over unions is the total variation of cell masses. It equals Hamming distance between candidate columns divided by $k$, since each differing bit moves mass $`1/k`$ between two distinct cells. From arbitrary answers take the candidate list closest in maximum absolute discrepancy. On simultaneous success its normalized Hamming error is at most $`2\varepsilon`$, so the unconditional expected fraction is at most $`\delta=1/3+2\varepsilon\lt1/2`$. For $`H_2`$ the binary entropy in nats, the observed record must therefore contain at least $`k(\ln2-H_2(\delta))`$ nats on that column. Indeed each conditional bit entropy is bounded by the entropy of its prediction error and binary entropy is concave.

* **Early.** Fix the first column's partition throughout. The policy can depend on that fixed choice. Equation (1) requires $`\Omega_{\theta,\varepsilon}(k)`$ expected rows.
* **Blind.** Use the same stopped record $Z$ in the information bounds for all $b$ possible disclosed columns. There is no simultaneous success requirement across those partitions. The columns are independent, so summing their individual information lower bounds gives a lower bound on $`I(X;Z)`$. Equation (1) now requires $`\Omega_{\theta,\varepsilon}(kb)=\Omega_{\theta,\varepsilon}(k\ln k)`$ expected rows.

The prior expectation is bounded above by the worst expected cost in each case. This argument uses no inference from approximation on one partition to exact support recovery.

### Matching costs without feedback

For clarity, measuring each known cell $R$ times and dividing its average count by $`k\theta`$ gives unbiased masses with summed variance $`(1-\theta)/(k\theta R)`$. Hence expected total absolute error is at most $`\sqrt{2(1-\theta)/(\theta R)}`$. Fixed sufficiently large $R$ and Markov give the early guarantee by summing the estimates on a union.

For the blind upper bound one can use just the fixed-detection case of the [support affinity comparison](../cr-early/thinning.md#what-one-random-row-separates). With independent fair row entries, two supports differing by $h$ exchanges have row occupancy difference $D$ with $`\mathbb E D^2=h/2`$ and $`\mathbb E D^4\le3(h/2)^2`$. Thus $`D^2\ge h/4`$ with probability at least $`1/12`$. Conditional count means differ by $`\theta D`$ and both variances are at most $`k\theta(1-\theta)`$. Centering at the midpoint and applying Cauchy–Schwarz to the difference of the two laws factored into the sum and difference of square roots gives conditional affinity deficit at least

```math
 \frac{(\theta D)^2}{2(4k\theta(1-\theta)+(\theta D)^2)}.
```

Consequently the joint affinity of row and count is at most $`\exp(-c_\theta h/k)`$. It multiplies over independent rows. The probability a specified rival is at least as likely as truth is bounded by that product by taking the square root of the likelihood ratio. Since there are at most $`n^{2h}`$ rivals, $`C_\theta' k\ln k`$ rows make the sum over all rivals tend to zero for $`n=k^2`$. This is an information-theoretic upper bound with unrestricted decoding. Exact recovery here suffices even for every partition together. The two matching upper bounds have fixed lengths.

## Why the conditional variance test fails

Take one binary address column in the same block prior. To force equality of two bits along a particular observation branch, query the first bit's one-side and the second bit's zero-side together, then query the opposite sides together. Require count one on each row. Unequal bits make one row empty. Equal bits give both counts one with probability $`\theta^2`$ regardless of their common value. Chaining this test inside a group of $m$ blocks makes its posterior bits equal and fair on that branch. Selecting their one-sides next yields $`S\in\{0,m\}`$ equally likely, with variance divided by mean $`m/2`$. Already three blocks break the previous variance premise.

A stronger failure uses disjoint groups of sizes $`1,2,4,\ldots,2^{r-1}`$ where $`r=\lfloor\log_2(k+1)\rfloor`$. Chain within each and ignore unused blocks. Conditional on the positive-probability branch of all ones, the groups' common bits are independent and fair. The next occupancy is uniform on $`0,\ldots,M-1`$ for $`M=2^r`$. Its variance divided by its mean is $`(M+1)/6`$. This next row alone carries $`\Omega_\theta(\ln k)`$ conditional information. In fact

```math
 \Pr(Y=y)\le\frac{\theta^y}{M}
         \sum_{s=y}^\infty \binom{s}{y}(1-\theta)^{s-y}
       =\frac{1}{M\theta}.
```

Here the series follows by differentiating the geometric series. Thus output entropy is at least $`\ln(M\theta)`$. Given $S$, adding independent uniform noise on a unit interval converts count entropy to differential entropy and adds $`1/12`$ to the variance. The Gaussian entropy bound gives $`H(Y\mid S)\le\frac12\ln(2\pi e(M\theta(1-\theta)+1/12))`$. Their difference grows at least as $`\frac12\ln M-O_\theta(1)`$. One may stop on the first failed equality test and use the large pool only on the successful branch. A large conditional gain does not violate (1).

## Boundaries

This is a structural extension of the [earlier comparison](../cr-early/thinning.md#decision-and-scope). The row estimate uses fresh independent detections with known fixed probability and one contribution per independent address. It makes no claim of sharp dependence as detection tends to zero or one. If all detections succeed the coefficient in (5) cannot give an amortized bound this way. A prior that starts with correlated blocks may already have an informative first row, as the group example shows if initialized at that posterior. Feedback in this comparison changes the allowed design, and partition estimation changes the loss relative to the published exact recovery problem. No computational efficiency or external priority claim is made.
