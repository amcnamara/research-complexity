# What fails with singleton groups

The earlier [four-representative lower comparison](../sb-three-probabilities/pairs.md#a-lower-bound-from-four-representatives) for three groups of size at least three pays at least $3/2$ times the largest normalized **same-law** pair covariance. Dropping the multiplicity premise makes even an arbitrarily small fixed positive factor impossible.

Take $K=4$, $L=N$, $p_1=1/N$ and $p_j=1-1/(jN)$ for $2\le j\le N$. Let $a_j$ be the marginal spanning probability for receiver $j$, and let $`C_{11}`$ be the covariance for two independent draws of the first receiver's mask on the same matrix after normalizing by $a_1$. Here the probabilities average over the independent erasures. The [pair facts](rank.md#pair-facts) show that all feasible count-pair contributions are nonnegative after normalization by their individual success probabilities. Keeping the event that both counts are four gives

```math
C_{11}\ge
\left(\binom N4 N^{-4}(1-1/N)^{N-4}s_4\right)^2
\frac{15\cdot16}{2^8 N}.
```

Indeed normalization by $a_1^2\le1$ only helps. The bound is of order $1/N$. But at $j\ge2$ each of the fifteen nonzero directions is missed with probability $`(1-p_j/2)^N\le 2^{-N} e^{1/j}\le2^{1-N}`$. Since joint success implies the first receiver succeeds,

```math
\frac{T}{\prod_j a_j}-1
\le (1-30\cdot2^{-N})^{1-N}-1=O(N2^{-N}).
```

The same obstruction persists if we condition every mask to be nonfull. For receiver one the weight at count four can only increase. For $j\ge2$ the probability of being nonfull is at least $`1-e^{-1/j}\ge 1/(2j)`$, so summing the conditional failure probabilities now costs $`O(N^2 2^{-N})`$. This family refutes the proposed extension of the representative estimate. The averaged comparison itself follows for large $N$ from [the new proof](comparison.md), which uses covariances with receivers actually present.

There is a different limitation to using just the coarse log estimate. At fixed counts $4,4,N-1,\ldots,N-1$ with $K=4$ and fixed $L\ge6$, the actual pair term in the redraw upper bound has $`\beta_{12}\ge(1-4/N)^{L-2}`$. Indeed given the first two masks, each other receiver omits a position in their overlap with probability at most $4/N$. These omissions are independent across receivers. When all preserve the overlap, shortening costs nothing and all maxima are at least one. So the factor $1/2$ alone in the log estimate cannot absorb the first pair, while the other actual pair covariances are exponentially small. This is why [the sparse cases](comparison.md#exactly-one-or-two-sparse-masks) use a conditional union bound or the exact first pair.

## Exact controls

[controls.py](controls.py) compares the two experiments at $N=8,K=4$ using the full-rank image enumeration of [moments.py](moments.py) for actual success. For fixed counts it uses successive hypergeometric intersections for the redraw. Every nondecreasing list of counts from four through seven was included at each displayed $L$. The last two columns are separate tests with independent Bernoulli masks and all probabilities different. They give $10^6 T/R$ rounded **down**. The first profile has $p_j=j/(L+1)$. The second uses the weak receiver and near-perfect formula above for the displayed $L$ with $N=8$.

| $L$ | Fixed count profiles | Using four different counts | First profile | Second profile |
|---|---|---|---|---|
| 6 | 84 | 10 | 2534389 | 1084453 |
| 9 | 220 | 56 | 6767099 | 1172957 |
| 13 | 560 | 220 | 28124705 | 1307890 |

All fixed-count gaps were nonnegative. For the two Bernoulli columns, to compute the redraw, choose $u$ proposed common rows and require them at every receiver. Exclude any additional common rows by inclusion-exclusion on $v$ further specified positions. These latter rows are compulsory **private** occurrences in this summand, since we are calculating a score that shares only the proposed $u$. Conditional on rank $r$ of those $u$ rows, the factor for a single channel is

```math
p^{u+v}\sum_{b=0}^{N-u-v}\binom{N-u-v}b p^b(1-p)^{N-u-v-b}s(b+v,K-r).
```

Multiply the factors, average the common rank and sum with weights $(-1)^v\binom Nu\binom{N-u}v$. This is the common-count inversion in [the parent](../sb-erasure-mean/fibers.md) with the independent channel count sums performed inside.

Finally, at $N=L=64,128,256$ the ratios of the upper to lower bounds for the adverse family in the first two displays were below $`2^{-31},2^{-93},2^{-219}`$ respectively, by integer comparisons. The small examples test the definitions and claimed mechanism. They do not establish the asymptotic theorem.
