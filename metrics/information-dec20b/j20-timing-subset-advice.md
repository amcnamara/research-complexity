# Advance information for one private subset entropy

TIMING · `j20-timing-subset-advice` · 21 December 2026 UTC · start `fa517abbc`. **Direct corollary with a covering argument.** The ticket suggested shattering. Before testing I knew [the fixed late loss `00e946ca4`](j20-timing-late-entropy.md) and predicted logarithmic savings using a Hamming cover.

## Experiment and answer

Keep the first criterion of that note. On $`S=d+1`$ letters $`\{0,\ldots,d\}`$, let $`\alpha=1/2`$, $`N=n\alpha^2`$ and $`A_0 S\le\log N\le B_0 S`$ for fixed positive constants. Logs are natural except bits. For a subset $A$ fixed before any randomness, announce a deterministic function of $A$ with at most $`2^h`$ values, for an integer $`h\ge0`$. This is the only advance access to the question. The server and all users know this value. Each of $n$ fresh users has an independent draw from $p$ and replies once under $`\alpha`$ local differential privacy at every setting. The server can use independent coins and previous replies to choose each setting. Bits for settings and replies are free. Afterward a decoder sees the whole record $T$ and $A$. Write $`H(u)=-u\log u-(1-u)\log(1-u)`$ by continuity at the endpoints.

Define
```math
 V_d(j)=\sum_{i=0}^j\binom di,\qquad
 k=\min\{0\le j\le d:V_d(j)\ge 2^{d-h}\}.
```

Uniformly in $h$ as $d$ grows, optimizing over announcements, reporting and decoding,
```math
 \inf\sup_p\max_A \mathbb E_p(\widehat H_A(T)-H(p(A)))^2
 \asymp (1+k)\frac{\log^2 N}{N}.
 \qquad (1)
```

Thus the order with a known question holds exactly when $`(d-h)_+=O(\log d)`$. Indeed bounded radii have polynomial volume, and every fixed polynomial is eventually reached at some bounded radius by the binomial coefficients. Saving any fixed positive fraction of $d$ costs a factor of order $d$, since $`V_d(k)\le(ed/k)^k`$ for positive $k$ by weighting the binomial sum at $`k/d`$.

## What must be paid within one announcement

Restrict questions to subsets of $`[d]`$ omitting zero. If $`k\ge2`$, some announcement cell contains at least $`2^{d-h}\gt V_d(k-1)`$ sets. [Sauer, Theorem 2](https://www.sciencedirect.com/science/article/pii/0097316572900192) gives $k$ shattered letters $I$. For each $`B\subseteq I`$ fix a representative $`A_B`$ in the cell with trace $B$. The reporting procedure is identical for every representative, including all adaptive settings. For laws supported on $`I\cup\{0\}`$, the target mass is $`p(B)`$.

Here is why the [rare mass argument](j20-timing-late-entropy.md) still applies even if $`k\ll\log N`$. Given samples from any law $q$ on $I$, independently replace each by zero with probability $`1-\tau`$, $`\tau=N^{-1/4}`$, hiding the substitution. Use the common announcement. At each history the new kernels $`L_i=(1-\tau)Q_0+\tau Q_i`$ satisfy
```math
 L_i-L_j\le\tau(e^\alpha-1)Q_j
 \le\tau(e^\alpha-1)e^\alpha L_j.
```
Consequently the new privacy level is at most $`\alpha'=4\alpha\tau`$. Average out independent decoder coins, clip entropy answers to $`[0,H(\tau)]`$ and invert on $`[0,\tau]`$, dividing by $\tau$ to estimate $`q(B)`$ by $`U_B`$. The slope before inversion is at least $`H'(\tau)\gtrsim\log N`$. For independent uniform signs $z$ on $I$ and $`B_z=\{i:z_i=1\}`$, Bessel's inequality gives
```math
 \left\|\mathbb E_z[z(2U_{B_z}-1)]-q\right\|_2^2
 \le 4\mathbb E_z(U_{B_z}-q(B_z))^2.
```
Indeed $`2q(B_z)-1=z^\top q`$. The expectation of the right side is at most a constant times the original worst fixed-question risk divided by $`\tau^2\log^2 N`$. This only uses averages of expected errors. Project the vector to the simplex if needed.

[Duchi, Jordan and Wainwright v4, Proposition 6 (33)](https://arxiv.org/pdf/1302.3203v4#page=19) lower bounds worst squared Euclidean error by $`c k/(n(\alpha')^2)`$ since $`n(\alpha')^2=16\sqrt N\gg d^2\ge k^2`$. Independent server coins can accompany the first release in [their sequential model (1)](https://arxiv.org/pdf/1302.3203v4#page=2). This proves the required order from below. For $`k=0,1`$ use just $`A=\{1\}`$, its own announcement and the same substitution on $`I=\{1,2\}`$. A single mass answer and its complement estimate both probabilities, so (33) in dimension two gives the baseline even with the full question.

## How to use the announcement

Complement a question containing zero, preserving entropy. Cover the resulting binary cube of dimension $d$ by at most $`2^h`$ centers of radius at most $`64k`$. At $`k=0`$ send the exact set. For $`k\ge d/64`$ one center suffices. Otherwise $`1\le k\lt d/64`$ and consecutive binomial ratios up to index $`3k`$ are at least $`d/(4k)`$. Thus
```math
 \frac{V_d(3k)}{V_d(k)}
 \ge \frac{\binom d{3k}}{2\binom dk}
 \ge \tfrac12(d/(4k))^{2k}\gt d,
```
where the last bound uses $`16^{2k-1}\gt8k`$. Independent uniform centers miss any particular set with probability at most $`\exp(-2^h V_d(3k)/2^d)\le e^{-d}`$. A union bound over $`2^d`$ sets proves existence. Fix the cover publicly once and announce the first covering center $C$ by index.

Use half the users to estimate $`p(C)`$ by binary randomized response, flipping their membership bit with probability $`1/(1+e^\alpha)`$ and debiasing. This has variance $`O(1/N)`$. The others give an independent unbiased histogram $V$ with $`\mathrm{Cov}(V)\preceq c'I/N`$ by [§5.2.2](https://arxiv.org/pdf/1302.3203v4#page=19), flipping each one-hot bit independently with probability $`1/(1+e^{\alpha/2})`$ and debiasing. Add $`(\mathbf1_A-\mathbf1_C)^\top V`$ for the normalized question. This costs at most $`64c' k/N`$ more variance. Clip the mass to the unit interval and use $H$. Clipping both arguments inward by $`1/N`$ for the derivative bound gives
```math
 |H(u)-H(v)|\le(\log N)|u-v|+2(1+\log N)/N .
```
This proves (1).

[Edmonds, Nikolov and Ullman v1, Theorem 1 and Remarks 2–3, pp. 4–5](https://arxiv.org/pdf/1911.08339v1#page=4) treat noninteractive linear workloads with simultaneous maximum error, including a distributional interpretation. Their lower bound does not directly cover this fixed-question mean squared error with adaptive settings. The present conclusion uses the multinomial bound, shattering and the covering construction. No randomized advance messages or simultaneous guarantee are claimed. Local and primary searches found no identical statement. Independent verification and priority remain open.
