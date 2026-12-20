# One sibling under hidden approximate cut ranks

RANK · `i20-rank-sibling` · 20 December 2026 · start `3841451fb` · [original-trajectory sampling](i20-rank-access.md) · [positive-prefix sampling](i20-rank-robust.md)

## Guarantee and its limit

Use the [access model](i20-rank-access.md#two-access-guarantees) of one original trajectory and at most one independent suffix conditional on its prefix at one predetermined cut. Call the fresh suffix the sibling. All trajectories are independent. Let $P$ have length $N$ and known alphabets of sizes at most $q$. At each internal cut assume a nonnegative joint probability fit $`F_t`$ of ordinary rank at most $r$, within TV $`\alpha_t`$ of $P$. The learner does not know the fits or errors. Write $D$ for TV.

For rational $`0\lt\varepsilon\le1`$, $`0\lt\zeta\lt1`$, there is a learner returning rational forward kernels with whole-word law $G$ such that, with probability at least $`1-\zeta`$,

```math
D(P,G)\le\varepsilon+21r\sum_{t=1}^{N-1}\sqrt{\alpha_t}.
```

All persistent labels are counted. The width is $`O_r((N/\varepsilon)^{2(r-1)})`$, and training queries and bit work are polynomial in $`N,q,1/\varepsilon,\log(1/\zeta)`$ and input bit length for fixed rank. In particular this gives vanishing TV for fixed rank, $`\varepsilon\to0`$ and $`\sum_t\sqrt{\alpha_t}\to0`$. A sufficient condition is $`\sum_t\alpha_t=o(1/N)`$ by Cauchy–Schwarz. For a bounded number of imperfect cuts, vanishing aggregate error suffices.

The learner uses the joint distribution of the two compressed suffix symbols at each cut. A family below shows that even **exact** knowledge of the unconditional sibling pair laws from the current cut onward can leave the necessary successor distributions ambiguous. It prevents replacing the sum of square roots by any bound vanishing with the aggregate error alone **for that restricted decoder choice**, with width independent of alphabet size. The original prefixes and earlier cut data can contain additional information.

## Learn backwards from a small observed table

Write

```math
L=\lceil8rN/\varepsilon\rceil,\qquad \eta=1/L^2,\qquad
W=(1+2L^2)^{r-1},\qquad B=qW .
```

Use the [backward suffix grouping construction](i20-rank-access.md#common-construction). A suffix at cut $t$ has compressed symbol $`C_t=(X_{t+1},S_{t+1})`$, with $`S_N`$ constant and $`S_t=h_t(C_t)`$. The map $`h_t`$ has at most $W$ values. Its forward decoder, given a label, emits the letter and the next label together. Let $A$ be the row-stochastic matrix taking $c$ to the decoder distribution at $`h_t(c)`$. In column notation, a law $p$ becomes $`A^\top p`$.

Use separate batches at each cut, conditioning on the already learned later encoders throughout. Let $U$ denote the true prefix, $p$ the random column vector of conditional probabilities of $`C_t`$ given $U$, and

```math
H=\mathbb E[pp^\top].
```

The original and sibling suffixes give one observation of $H$, by conditional independence. No query occurs on the sibling's path. Estimate $H$ by the ordered pair frequency table $`\widehat H`$. Its first coordinate denotes the original symbol, its second the sibling symbol. One batch of

```math
m\ge \frac{B^4}{8\eta^2}\log(4NB^2/\zeta)
```

paths gives $`D(H,\widehat H)\le\eta`$ except with probability $`\zeta/(2N)`$, by coordinate Hoeffding at tolerance $`2\eta/B^2`$.

Normalize the fitted rows at $U$, replacing any zero row by any normalized nonzero fitted row, then compress the suffixes by the same map yielding $`C_t`$. Call the resulting conditional vector $a$. As in [the joint-to-conditional estimate](i20-rank-robust.md#what-to-estimate), $`\mathbb E D(p,a)\le2\alpha_t`$. The $a$ vectors span dimension at most $r$. Consequently

```math
H_0=\mathbb E[aa^\top],\qquad
\mathrm{rank}(H_0)\le r,\qquad
D(H,H_0)\le 2\mathbb E D(p,a)\le4\alpha_t .
```

Here $U$ retains its true marginal and the distance bound follows by replacing one factor at a time.

**Cluster the first coordinate of the measured pair**, using the second in place of the unknown prefix. Precisely, use [the empirical weighted median grouping bound](i20-rank-access.md#group-the-measured-posterior-columns) on $`\widehat H^\top`$ with tolerance $\eta$. Each positive original symbol $c$ is a point given by the empirical conditional law of its sibling symbol and weighted by its empirical frequency. Select up to $W$ centers by one-swap local search, assign each point to its nearest center, and normalize original symbol frequencies within each group to obtain the decoder. Unseen symbols go to label zero. This step uses no estimated conditional rows at individual prefixes.

For clarity the inherited bound applies to **any** joint table within TV $\Delta$ of a joint law of rank at most $r$. Normalized fitted columns have affine dimension at most $`r-1`$ and TV diameter at most one, hence a net of radius $\eta$ of size $W$. The weighted mean distance from empirical columns to normalized fitted columns is at most $`2\Delta`$. Replacing ideal centers by actual group members therefore gives cost at most $`4\Delta+2\eta`$. Weighted single swaps with stopping tolerance $`\eta/k`$ for $k$ centers give at most five times this cost plus $\eta$. Replacing centers by conditional group means costs at most a factor two. With $`\Delta=D(\widehat H,H_0)`$, the resulting decoder satisfies

```math
D(\widehat H,A^\top\widehat H)\le40\Delta+22\eta,\qquad
\beta=D(H,A^\top H)\le160\alpha_t+64\eta .
```

The second estimate pays twice for the empirical error and uses contraction. The width and work limits hold on all samples.

## Why pair accuracy controls actual continuation error

Write $`v=p-A^\top p`$, $`u=a-A^\top a`$. For any test $f$ with $`\|f\|_\infty\le1`$,

```math
\mathbb E[(f^\top v)^2]
=f^\top(H-A^\top H)(f-Af)\le4\beta .
```

Indeed $`\|f-Af\|_\infty\le2`$ and the matrix absolute sum is $`2\beta`$. Thus $`\mathbb E|f^\top v|\le2\sqrt\beta`$ for every such test. The absolute value is inside the expectation. This controls signed discrepancies with arbitrary cancellations across different prefixes.

The $u$ vectors lie in a space of dimension $`d\le r`$. There exist $d$ tests $`f_j`$ of max norm at most one such that $`\|u\|_1\le\sum_j|f_j^\top u|`$ on that space. Indeed maximize the absolute determinant of a basis drawn from its closed absolute sum unit ball in any coordinates. Each coordinate functional has norm at most one by column replacement. Extend it with the same norm by Hahn–Banach. The triangle inequality gives the claim, including the zero-dimensional case with the empty sum. Only existence is used.

By stochastic contraction $`\mathbb E\|u-v\|_1\le 2\mathbb E\|p-a\|_1\le8\alpha_t`$. We conclude that the true layer loss satisfies

```math
\begin{aligned}
\ell_t&=\tfrac12\mathbb E\|v\|_1\\[0pt]
&\le \tfrac12\sum_{j=1}^d\mathbb E|f_j^\top v|
+\tfrac{d+1}{2}\mathbb E\|u-v\|_1\\[0pt]
&\le r\sqrt\beta+4(r+1)\alpha_t
\le 8r/L+21r\sqrt{\alpha_t}.
\end{aligned}
```

Use $`m_0\ge B^2L^2\log(4NB/\zeta)/8`$ separate original trajectories for the empirical initial distribution of $`C_0`$ with TV error at most $`1/L`$ except with probability $`\zeta/(2N)`$. For the true prefix-label law at each cut, applying the learned kernel costs exactly $`\ell_t`$ relative to the next true prefix-label law. Applying it to an earlier discrepancy cannot increase TV. Sum the layer errors including initialization and union bound the conditional failure probabilities to get the result.

Sample counts are rounded upward, using the ceiling argument's bit length to upper bound each natural logarithm. There are $`m_0+(N-1)m`$ original paths and $`(N-1)m`$ fresh suffixes. The [parent rational cost bounds](i20-rank-access.md#final-estimates-and-costs) apply with pair counts of total $m$ in place of the repeated-sample table. In particular the product of positive original-symbol counts times $`2m`$ is a common denominator for weighted median costs. At most $`W/\eta`$ improving swaps are made per cut, each search testing at most $`B^2`$ swaps. The time-dependent kernels use fresh local randomness with no persistent information beyond the current label. An internal clock would multiply the width by at most $`N+1`$.

## An ambiguity specific to choosing successor laws from sibling moments

Consider the following restricted design rule. At cut $t$, the list of at most $W$ next-letter distributions available to the forward labels may depend on the **unconditional** full suffix pair laws at $t$ and later cuts, known exactly, and independent random coins. We also allow the prefix marginal at $t$. The mixing weights used after any history may be arbitrary, even informed by the whole target. This tests the information in those sibling moments for choosing the list. The comparison is to the population moments. We do not assume that every learner discards the paired prefixes or uses only these moments.

### A two-letter block

Choose even $k$ and a balanced sign vector $`\sigma\in\{-1,1\}^k`$. Let $`0\lt\delta\le1/2`$ and

```math
h=\frac{2\delta^2}{1+2\delta^2}.
```

The first letter names a row. The two common rows $`b=\pm1`$ have mass $`(1-h)/2`$ each. Their second-letter distributions are

```math
p_b(0)=1-\delta,\qquad p_b(i)=\delta(1+b\sigma_i)/k,\quad 1\le i\le k .
```

The remaining first letters name $`k^2/4`$ exceptional rows of equal mass totaling $h$. In a fixed indexing order enumerate the pairs with one positive and one negative index. The corresponding row emits either endpoint of its pair with equal probability. The first-letter marginal is independent of the sign vector. Replacing every exceptional row by a common row gives a rank-two fit at cost at most $h$.

The second-letter sibling table is **identical for every balanced sign vector**. Entries involving zero are independent of the signs by averaging over the two common rows. For positive $i,j$ the common contribution is $`(1-h)\delta^2(1+\sigma_i\sigma_j)/k^2`$. The exceptional contribution is

```math
h\left(\frac{1-\sigma_i\sigma_j}{2k^2}+\frac{{\bf1}_{i=j}}{2k}\right).
```

Since $`h=2(1-h)\delta^2`$ the sum is $`h/k^2+h{\bf1}_{i=j}/(2k)`$. This is a concrete rare-contamination construction. Nonidentifiability from grouped observations in general already occurs in [Vandermeulen and Scott v1, Theorems 4–5](https://arxiv.org/pdf/1502.06644v1#page=5). Here we need the approximation cost and the effect on finite lists of successor laws.

### Any fixed small list misses most splits

Let $V$ be the span in $`\mathbb R^k`$ of the list's positive-symbol restrictions and the all-ones vector. It has dimension at most $`W+1`$. A uniform balanced sign vector satisfies

```math
\Pr\left[\mathrm{dist}_1(\sigma,V)\le k/8\right]
\le (k+1)33^{W+1}e^{-k/8}.
```

In fact a close vector has absolute sum at most $`2k`$. Cover this ball in $V$ by a net of radius $`k/8`$ of at most $`33^{W+1}`$ points by the same packing argument. Some net point would be within $`k/4`$ of the signs in absolute sum. Its signs, breaking zeros arbitrarily, then disagree in at most $`k/4`$ coordinates. For independent unbiased signs the probability is at most $`e^{-k/8}`$ by Hoeffding. Conditioning on balance costs at most $`k+1`$ since the central binomial mass is maximal.

Outside the bad event, any mixture $Q$ of the list disagrees with **each** common law on positive symbols by

```math
\sum_{i=1}^k |p_b(i)-Q(i)|\gt\delta/8.
```

Otherwise $`b(kQ_{1:k}/\delta-{\bf1})`$ witnesses closeness to $V$. Thus the squared Hellinger loss $`J=1-\sum_i\sqrt{p_b(i)Q(i)}`$ is at least $`\delta/768`$. If $Q$ gives positive symbols total mass at most $`2\delta`$, Cauchy–Schwarz applied to the difference and sum of square roots bounds the squared displayed discrepancy by $`12\delta J`$. For larger mass the reverse triangle inequality on the positive coordinates gives $`2J\ge(\sqrt2-1)^2\delta`$.

### Repetition and the exact scope of the obstruction

Concatenate $M$ independent blocks using independent uniform balanced splits, and take $`\delta=1/M`$ for $`M\ge2`$. Every boundary cut is exact rank one. Every internal block cut has a rank-two fit at error at most $h$ by tensoring with the unaffected earlier and later laws. Hence $`\sum_t\alpha_t\le Mh\le2/M`$.

At a block's internal cut the unconditional sibling law factors as the displayed table times two independent copies of the subsequent blocks. Later cuts' suffix pair laws also forget that block. The prefix marginal at this cut contains earlier blocks and the common first-letter marginal. Consequently, conditional on all other signs and the rule's coins, each list is fixed independently of its own split. A union bound makes every list miss its split except with probability at most

```math
M(k+1)33^{W+1}e^{-k/8}.
```

For any bound $W$ depending only on $M$ and the accuracy parameters, choose even $k$ large enough to make this at most $`1/10`$. There is then a fixed family of splits on which the rule misses all blocks with probability at least $`9/10`$ over its coins.

For any common prior history, the conditional affinity of the two laws of a full next block is at most

```math
\sqrt{h+(1-h)(1-\delta/768)^2}\le 1-\delta/3072 .
```

Indeed sum over the first letters using Cauchy–Schwarz on their square-root masses, bounding the second-letter affinities by one for exceptional rows. This handles arbitrary simulated first-letter probabilities and conditional mixtures. Iterating gives affinity at most $`(1-\delta/3072)^M\le e^{-1/3072}`$ for the word laws, so TV is at least $`1-e^{-1/3072}`$ by bounding common mass by affinity. A history null under either law contributes zero to the recursion.

This exhibits a nonvanishing error with vanishing aggregate fit error for the specified list rule. The same argument gives cost of order at least $`\min(1,M\delta)`$ for general $\delta$ in the stated range, while $`M\sqrt h`$ is of order $`M\delta`$. The alphabet grows here. The example leaves open learners using prefix-linked data when choosing the lists, earlier-cut information, or width growing with alphabet size. Even the simple two-letter joint law carries the split in its common rows. No impossibility result for the full one-sibling access model follows.

## Checks and remaining gap

[Python](i20-rank-sibling.py) implements the compiler with the stated bounds. At $`k=8`$ it checks all 70 balanced splits at each $`\delta=1/4,1/32,1/1024`$. Prefix marginals and sibling tables match exactly. Each rank-two replacement costs at most $h$. A signed test verifies the second-moment bound. Worst conditional decoding losses for the two-center empirical grouping on exact tables are respectively $`7/36,35/2052,1027/2097156`$.

A separate test uses two independent four-symbol rare sets with the same split, $`\delta=1/8`$ and seed 715. It enforces the cut and one-call restriction. With reduced counts $`L=16,W=3,m=6000,m_0=4000`$, 22,000 original trajectories and 18,000 fresh suffixes gave widths $`1,3,3,3`$ and whole-word TV about 0.13764. These counts have no theorem confidence claim.

[Lean](i20-rank-sibling.lean) checks the scalar second moment from cross moments, sign cancellation, and the small-tail Hellinger conversion (`Sibling.second`, `cancel`, `smallTail`). All report `propext`, `Classical.choice` and `Quot.sound`. The basis, learning, volume and amplification proofs are handwritten. Independent review is open.

The [repeated-suffix method](i20-rank-access.md) gives $`80\sum_t\alpha_t+\varepsilon`$. Whether aggregate fit error alone suffices with polynomial training under one sibling and unrestricted use of the observed trajectories remains open. No priority or optimal width is claimed.

```sh
python3.13 -B metrics/information-dec20/i20-rank-sibling.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-sibling.lean)
```
