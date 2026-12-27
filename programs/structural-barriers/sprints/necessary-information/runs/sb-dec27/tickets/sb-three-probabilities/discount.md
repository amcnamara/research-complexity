# A sufficient channel region without a dimension threshold

**Candidate theorem.** If every receiver has

```math
u_i=\frac{\mathbb E[m_i\mid\text{receiver }i\text{ succeeds}]}{N}\le\frac12,
```

the three-probability comparison holds. In particular this covers $N\ge4K$ when every $p_i\le1/3$. The number of receivers is unrestricted. The conditional mean is for an individual receiver, using no conditioning on other successes. Only the case $K\ge6$ with all three multiplicities at least three needs this argument by [the smaller dimensions](five.md) and [the two-selected result](double.md).

Here is a more general sufficient test in that case. Use [the notation and pair bounds](pairs.md), set $B=4^{(L-2)/K}$ and $Q_{ij}=\prod_{\ell\ne i,j}u_\ell$. It suffices that

```math
(3B-2)Q_{ij}\le1\quad\text{for all pairs},\qquad
\sum_{i\lt j} B Q_{ij} C_{ij}\le (3/2) C_{\max}. \qquad (1)
```

Indeed each $C_{ij}\le C_{\max}$ by Cauchy. If $u_i\le1/2$, then $BQ_{ij}\le 2^{-2(L-2)/3}$. At $L=9$ we have $\binom L2 2^{-2(L-2)/3}\lt3/2$. The left side decreases thereafter since $(L+1)/(L-1)\le5/4\lt 2^{2/3}$. This proves both tests.

## Effects of the other receivers on a pair

The weights $w_d(a,b)$ in [the pair expansion](pairs.md#an-upper-bound-from-pair-intersections) are nondecreasing in $d$. Append a copy of the first row of each nonempty character matrix on $d$ specified positions of nonzero rows. This gives an injection into the matrices on $d+1$ such positions with rank and hence contribution unchanged. Consequently $c_{ab}(j)/(2^j-1)$ is nondecreasing on positive $j$. This ratio is the average of the weights under a fair binomial conditioned positive. Its distribution increases stochastically with $j$ since the ratio of consecutive size laws at $d$ is a positive constant times $(j+1)/(j+1-d)$ on the old support, with a possible additional top atom.

For every feasible $m$ the product formula gives $s(m,K)\ge1/4$. For instance take $m=K$, keep the first two factors $1/2,3/4$ and use $\prod(1-x_i)\ge1-\sum x_i$ on the remaining factors. The terms in $-\log s(m,K)$ are nondecreasing, so the initial $\min(J,K)$ of them sum to at most $J/K$ times the total. Thus $\max g_m\le4^{J/K}$ in [the pair upper bound](pairs.md#an-upper-bound-from-pair-intersections).

Fix a pair of masks with counts $a,b$ and intersection size $I\gt0$. Their contribution in that upper bound, before averaging the other masks, is at most

```math
c_{ab}(I)\frac{(2^J-1)B^J}{2^I-1}, \qquad 0\le J\le I . \qquad (2)
```

A zero $I$ contributes zero.

Under a single success-weighted count law $\pi_i$, the probability of hearing any $d$ specified positions is at most $u_i^d$. To see this, the mask measure is proportional to the Bernoulli weight times $s_m$. The ratio

```math
s_{m+1}/s_m=\frac{1-2^{-m-1}}{1-2^{K-m-1}}
```

decreases on $m\ge K$, with zeros of $s_m$ forming an initial interval. Conditional on some specified inclusions, additionally requiring one further inclusion rather than its exclusion reweights the count on the remaining positions by a decreasing ratio, possibly adding a new lowest atom. Thus each further inclusion can only decrease the marginal for any still distinct position. This follows by scalar covariance with the remaining count and also covers deterministic inclusions. Iterate from the initial marginal $u_i$.

Independence of the other receivers now gives $\mathbb E\binom Jd\le\binom Id Q_{ij}^d$. Write $Q=Q_{ij}$ and expand $(2B)^J-B^J$ in this binomial basis. All coefficients are nonnegative. Hence

```math
\mathbb E (2^J-1)B^J
\le(1+(2B-1)Q)^I-(1+(B-1)Q)^I
\le BQ(2^I-1).
```

For the last step compare coefficients of $\binom Id$ at each $d\ge1$. With $x=2B-1$ and $y=B-1$, the divided difference $(x^d-y^d)/(x-y)$ is at most $(x+y)^{d-1}$ by the binomial theorem. Since $x-y=B$ and $Q(x+y)\le1$ by (1), this gives the comparison.

Averaging (2) over the chosen pair and summing gives $R/\prod_i a_i\le1+\sum_{i\lt j}BQ_{ij}C_{ij}$. The [four-representative lower bound](pairs.md#a-lower-bound-from-four-representatives) proves the result.

## A condition on the input probabilities

For $m\ge K$, the displayed ratio $s_{m+1}/s_m$ is at most $(m+1)/(m+1-K)$ since $m+1\le K2^{m+1-K}$. Thus $s_m/\binom mK$ decreases weakly. Weighting the binomial law by $\binom mK$ gives the count of $K$ forced inclusions plus a binomial on $N-K$ positions. Weighting by $s_m$ gives a stochastically smaller count by scalar covariance. Therefore $u_i\le K/N+(1-K/N)p_i$, proving the stated explicit regime.

## Replay

[discount.py](discount.py) checks 745 pair covariance increments and 896 product bounds at fixed common counts, verifies the character formula directly on three rectangular shapes and compares the four-representative estimate to the exact nine-receiver average at $N=3,K=2$. It tests the half-mean criterion on three larger examples including $N=24,K=6$. The small-count routines import [counts.py](../sb-erasure-mean/counts.py) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. [PairDiscount.lean](PairDiscount.lean) checks the arithmetic combining the supporting planes at four receivers, and the contraction of the differences of powers. The rank comparison, analytic bounds and use of the channel law are hand arguments.
