# One omitted symbol suffices for independence, yet noisy records still lose the mixture rate

RANK · `j20-rank-mixing-records` · 21 December 2026 UTC · start `35bd4e400`. Hand proof with finite and partial formal checks. Independent verification and priority open.

## Decision

**A fixed observable gap does not suffice.** Fix any integer $`r\ge3`$. Observe independent restarts of the whole stationary binary length-$`n`$ record. Each symbol is independently replaced by a fresh uniform symbol with known probability $`1/100`$. For sufficiently small fixed $`\epsilon\gt0`$ depending only on $r$, returning a law within TV $`\epsilon`$ of the **clean** length-$`n`$ law with probability at least $`2/3`$ requires, in the minimax sense,

```math
 \Omega_{r,\epsilon}(n^{4r-5}) \quad\text{records}.
 \qquad (1)
```

This holds for stationary ergodic sources of exact global real Hankel rank $r$ whose minimal unconditioned row shift is a **rank-one projection**. Its eigenvalue one is simple and all remaining eigenvalues are zero. In fact any past and future separated by at least one omitted site are independent. The source may vary with $n$ but is consistent at all lengths. We assume no limits on computation, memory or representation of the estimate.

At rank three the power is at least seven, exceeding the power five for mixtures of three iid Bernoulli laws in [the full-record comparison](j20-rank-full-record.md) `288653964`. In [the stationary example](j20-rank-stationary-records.md) `13b7e15f8` there was a slow mode in the run schedule. Here there is no such schedule. One omitted sign destroys dependence exactly. Long products of **consecutive** signs still have an observable aggregate effect in the clean record.

## Two positive stationary laws

Set $`m=r-1`$, $`k=2m-1`$, $`a=1-1/n`$ and $`\beta=1/\sqrt n`$. For side $`b\in\{0,1\}`$ use the $m$ indices $`j=0,\ldots,k`$ with parity $b$. Put

```math
 v_j=\sqrt{2^{1-k}\binom{k}{j}},\quad
 A=\mathrm{diag}(a^{j+1}),\qquad
 g_b(t)=v^{\mathsf T}A^t v .
```

The vector has norm one. For $`t\ge0`$ integer the binomial identity gives

```math
 0\le g_b(t)\le1,\qquad
 g_0(t)-g_1(t)=2^{1-k}a^t(1-a^t)^k .
 \qquad (2)
```

Use the following matrices for emitted signs $`y=\pm1`$, with column states $`(u,z)`$, initial column $`\pi`$ and terminal functional $`\ell`$:

```math
 T_y=\frac12\begin{pmatrix}1&\beta y v^{\mathsf T}\\[0pt]
                         \beta v&y A\end{pmatrix},
 \qquad \pi=\binom{1}{\beta v},\qquad \ell(u,z)=u .
 \qquad (3)
```

The word mass is $`\ell T_{y_h}\cdots T_{y_1}\pi`$. Check that these signed matrices give genuine probabilities. Both maps preserve the cone $`u\ge\|z\|_2`$ for sufficiently large $n$ depending only on $r$. Indeed write $`(u',z')=2T_y(u,z)`$. Then $`u'\ge(1-\beta)u`$ and

```math
 \begin{aligned}
 (u')^2-\|z'\|_2^2
 &= (1-\beta^2)u^2-\|Az\|_2^2+\beta^2(v^{\mathsf T}z)^2
       +2\beta y u v^{\mathsf T}(I-A)z\\[0pt]
 &\ge (1-\beta^2-a^2-2\beta(k+1)/n)u^2\ge0 .
 \end{aligned}
 \qquad (4)
```

Here $`\|I-A\|\le(k+1)/n`$ and $`1-\beta^2-a^2=(1-1/n)/n`$. The start is in the cone. Moreover

```math
 C=T_++T_-=\pi\ell,\qquad
 D=T_+-T_-=\begin{pmatrix}0&\beta v^{\mathsf T}\\[0pt]0&A\end{pmatrix}.
 \qquad (5)
```

Since $`\ell\pi=1`$, summing the first or last sign gives stationarity and consistency. Summing a missing sign inserts $`\pi\ell`$, splitting any two specified word events on opposite sides into a product. This cylinder identity gives one-dependence and hence mixing and ergodicity.

### The observable rank and gap

Reachable columns span the space. Indeed $`D^h\pi`$ for $`h=1,\ldots,m`$ have lower components $`\beta A^h v`$, independent by Vandermonde since the nodes are distinct and nonzero. These columns belong to the graph $`u=\beta v^{\mathsf T}A^{-1}z`$. The start is outside that graph since $`\beta^2 v^{\mathsf T}A^{-1}v\le n^{-1}a^{-(k+1)}\lt1`$ for large $n$. All powers used are signed sums of word products. On the other side the suffix rows $`\ell D^h`$, $`1\le h\le m`$, have zero first component and remaining components $`\beta v^{\mathsf T}A^{h-1}`$, independent by the same argument. Together with $`\ell`$ they span. The Hankel matrix of $`P(uv)`$ for all words thus has rank exactly $r$.

The identification of a column $x$ with its suffix function $`w\mapsto\ell T_w x`$ is injective by this row span and identifies the whole space with the span of prefix rows. On these functions $`f\mapsto\sum_y f(y\,\cdot)`$ is exactly $C$ via this identification. This verifies the [observable gap convention](j20-timing-one-path.md#observation-and-conclusion) `d8886100d` directly. A hidden-state model or an unobserved extra slow direction is unnecessary.

## Clean separation by a bounded statistic

For a contiguous interval of length $`h\ge1`$ the mean of its sign product is

```math
 \ell D^h\pi=\beta^2 g_b(h-1).
 \qquad (6)
```

Products on disjoint intervals separated by omitted sites factor. Given clean signs $`Y_i`$, put $`X_0=1`$, $`X_j=\prod_{i=1}^j Y_i`$ for $`1\le j\lt n`$, and define

```math
 W=\frac1n\left(\sum_{j=0}^{n-1} X_j\right)^2 .
```

This uses the observed signs alone. The last available sign can be ignored. Each $`X_iX_j`$ with $`i\lt j`$ is one interval product. Hence

```math
 \mathbb E_0 W-\mathbb E_1 W
 =\frac{2}{n^2}\sum_{h=1}^{n-1}(n-h)(g_0(h-1)-g_1(h-1))
 \ge c_r\gt0 .
 \qquad (7)
```

All terms are nonnegative. For $`n/4\le h-1\le n/2`$ there are order $n$ terms with $`n-h\ge n/3`$ and $`1/4\le a^{h-1}\le e^{-1/4}`$, so (2) gives the final bound for sufficiently large $n$.

Although $W$ can grow with $n$, $`\mathbb E_b W^2\le10`$. Indeed among ordered quadruples of indices, four distinct indices give two separated nonempty interval products after sorting, with expectation at most $`n^{-2}`$. Two odd multiplicities give a single nonempty interval and expectation at most $`1/n`$ on at most $`6n^3`$ tuples, by choosing two positions with an equal index. All multiplicities even contribute one on at most $`3n^2`$ tuples by pairing. Divide by $`n^2`$. Thus truncation to $`\min(W,20/c_r)`$ loses at most $`c_r/2`$ in the larger mean. The resulting bounded test gives clean TV at least $`c_r^2/40`$. Use $`\epsilon\lt c_r^2/80`$.

## Noisy closeness on the entire word

Let $`\lambda=99/100`$. Write $`q_b`$ for the noisy density relative to the uniform binary word and use the uniform $`L^2`$ norm. For each nonempty subset of positions, write its maximal consecutive runs in order, with lengths $`h_1,\ldots,h_B`$. Its Walsh coefficient in $`q_b`$ equals

```math
 \prod_{i=1}^B \left(\lambda^{h_i} n^{-1}g_b(h_i-1)\right)
```

by (6) and independent replacement. Here a Walsh coefficient is the expectation of the product of signs over the specified subset. The empty coefficients agree. Each factor has absolute value at most $`\lambda^{h_i}/n`$. Since $`1-a^{h-1}\le h/n`$, telescoping the difference by (2) bounds its magnitude by

```math
 n^{-B-k}\prod_{i=1}^B\lambda^{h_i}
                \sum_{i=1}^B h_i^k .
```

For fixed ordered lengths there are at most $`\binom nB\le n^B/B!`$ placements by choosing the ordered starts. Let $`S=\sum_{h\ge1}\lambda^{2h}`$ and $`R=\sum_{h\ge1}\lambda^{2h}h^{2k}`$, finite constants. By Parseval and $`(\sum h_i^k)^2\le B\sum h_i^{2k}`$,

```math
 \|q_0-q_1\|_2^2
 \le n^{-2k}\sum_{B\ge1}\frac{B^2 R S^{B-1}}{n^B B!}
 =O_r(n^{-(2k+1)}).
 \qquad (8)
```

### Why the reference density works

The uniform reference in (8) alone would not give a chi-square bound between the two actual laws. For a noisy prefix we can update (3) with $y$ replaced by $`\lambda y`$, since the noisy matrices are convex combinations of the clean ones. For the normalized lower column $`w=z/u`$ we get

```math
 w'=\frac{\beta v+\lambda y A w}{1+\lambda y\beta v^{\mathsf T}w}.
 \qquad (9)
```

Put $`K=2/(1-\lambda)`$. Initially $`\|w\|_2=\beta`$. Inductively, for sufficiently large $n$,

```math
 \|w'\|_2\le\frac{(1+\lambda K)\beta}{1-\lambda K/n}\le K\beta,
```

because $`K(1-\lambda)=2`$ and $`n\ge\lambda K^2`$ suffices. The denominator of (9) is the conditional probability of the noisy sign divided by $`1/2`$. Therefore uniformly on all length-$`n`$ words

```math
 q_b\ge(1-\lambda K/n)^n\ge e^{-2\lambda K}
```

for large $n$. This proves $`\chi^2(Q_0\|Q_1)=O_r(n^{-(2k+1)})`$ for the noisy laws by (8).

For $J$ independent records, chi-square plus one is given by the second moment of the joint likelihood ratio, $`(1+\chi^2(Q_0\|Q_1))^J`$. Training TV is at most half the square root of the resulting chi-square. A successful learner must give training TV at least $`1/3`$ since the two clean success sets are disjoint, including for randomized estimation. As $`2k+1=4r-5`$, this proves (1).

## Comparison and limits

* The [earlier one-path result](j20-timing-one-path.md) bounds the number of **symbols** required from one stationary trajectory under the assumed gap. Here the cost counts independent full noisy words. The hard examples even have zero correlation between arbitrary events on opposite sides of one omitted symbol. The crucial distinction is between summing that symbol, which inserts $C$, and using it in a product, which inserts $D$. The latter can preserve a coordinate for order $n$ steps. Fresh uniform replacement damps a run of length $h$ by $`\lambda^h`$.
* [Borodin, Diaconis and Fulman, Theorem 7.1](https://arxiv.org/pdf/0904.3740#page=24) give a determinantal description of one-dependent point processes. Treating a negative sign as an occupied site puts the examples in that class. Factorization at gaps is used here directly. The quantitative positive family of exact ordinary rank and the comparison of noisy and clean records are separate requirements.
* [Han, Jiang and Wu, (1) and Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) address prediction of the next observed symbol in conditional KL for stationary hidden Markov models. Our loss is TV on the entire clean distribution reconstructed from independent noisy records. We use a finite-dimensional cone realization and need no bound on a classical hidden-state count.
* [Fanizza et al., Definition 2.1 and Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=9) use conditioning of the finite correlation matrix. A fixed spectral gap for the shift gives no lower bound of this kind. At any fixed word length, every nonempty product coefficient tends to zero by (6) and factorization. Thus the table of two consecutive length-$`r`$ words tends to the rank-one fair table. It has rank $r$ at each sufficiently large $n$, since both spanning lists after (5) use words of length at most $`r-1`$ and can be padded by summing over earlier or later symbols by stationarity and consistency. Its smallest nonzero singular value vanishes. The same issue occurs on the diagonal quantum embedding with off-diagonal tests zero. See [the SYNTH transfer](j20-synth-stationary-record-prior.md) `ad90c4858` for its quadratic sample bound at fixed conditioning and eventual guarantee for a fixed chain.

The result concerns varying laws at fixed rank, known noise and a sufficiently small constant tolerance. The exact minimax power, a sharp pointwise rate for a fixed source and constraints on physical hidden-state dimension are separate questions. A bounded archive and primary comparison did not give a direct prior implication of (1).

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-mixing-records.py`. Using parameters $`n=65536`$ and $`r=3,4,5`$, rescale each lower coordinate by dividing by $`\beta v_j`$. All arithmetic then uses rational numbers. The script checks 1,536 word probabilities and their Walsh coefficients on **seven-site windows** of the resulting processes, 150 single-gap identities and six nonsingular moment matrices. It also checks the clean statistic, the noisy lower density, Parseval and the comparison with chi-square on those windows. These finite controls do not test the asymptotic separation numerically.

The [Lean file](j20-rank-mixing-records.lean) verifies scalar steps of the cone estimate, the noisy induction, the fourth-moment count after splitting cases, truncation and product telescoping with standard axioms. Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-mixing-records.lean` from `lean/` with pinned project dependencies on `LEAN_PATH`. General cone preservation, minimality, clean separation, the Walsh sum and the statistical lower bound remain hand arguments.
