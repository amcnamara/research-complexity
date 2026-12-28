# Large source dimension relative to the transmissions

**Candidate theorem.** For $N\ge512$ and $K\ge9N/10$ the binary comparison holds for any three laws of independent masks uniform within counts. There is no restriction on their probabilities of reception or their multiplicities. The constants below are sufficient.

Condition first on which masks are full. If all are full there is equality. Otherwise delete every full receiver. This preserves actual success and the all-receiver set. It can only increase the redraw probability since tests are dropped. The remaining masks still have at most three independent laws, now supported on nonfull masks. A law with zero success gives zero on both sides. Use [the two-law theorem](../sb-erasure-mean/channels.md) or [the two-selected theorem](double.md) if applicable. By [the small redundancy result](../sb-erasure-mean/responses.md) we can assume $D=N-K\ge4$. Write $L$ for the remaining receiver count, which is at least nine.

We apply the [averaged pair bounds](pairs.md). Fix an ordered choice of counts in the support after weighting by individual success. They all belong to $[K,N-1]$. For any chosen pair fix its masks, with intersection size $I\ge2K-N\ge0.8N$. Expose the other $\ell=L-2$ masks in any fixed order. The current size $j$ of the intersection starts at $I$ and ends at $J$. On a step with count $m=N-d$, let $h$ positions of the current intersection be removed. The new size is $j-h$. Define

```math
M_m(j)=1/s(m,\min(j,K)).
```

By [the pair shortening estimate](discount.md#effects-of-the-other-receivers-on-a-pair), the ratio of this pair's upper-bound contribution to its actual pair covariance at $I$ is bounded by

```math
\frac{2^J-1}{2^I-1}\prod_m M_m(J)
\ \le\ \mathbf1_{\{J\gt0\}}\prod_{\text{steps}} 2^{-h} M_m(j-h). \qquad (1)
```

Here the first product is over all other receivers with repetitions. This comparison uses only uniformity within counts and the increasing ratio $c_{ab}(j)/(2^j-1)$. We upper-bound the expectation of (1) by $3/(2\binom L2)$, uniformly in the fixed data. Summing, averaging counts and applying (1) of [the pair lower bound](pairs.md#a-lower-bound-from-four-representatives) then gives $T\ge R$.

## Single-step estimates

For $0\le z\le1$, the hypergeometric removal count satisfies

```math
\mathbb E z^h\le (1-(1-z)j/N)^d.
```

The left side is the average product of $d$ draws without replacement from $j$ copies of $z$ and $N-j$ ones. With their sum fixed, averaging any two entries increases weakly the elementary symmetric sum, since the only changing term involves their product with a nonnegative multiplier. Repeatedly averaging the extremes converges to the constant list by decrease of the sum of squared deviations. This proves the estimate.

For $d=1,2,3$ respectively, $M_m(K)$ is bounded by $8/7,4/3,2$ by the union bound on the column product at $m-K\ge4-d$. For $d\ge4$ it is at most $32/9$ from the first two square factors and the union bound on the rest. In particular $\log M_m(K)\le0.32d$. As in [the discount argument](discount.md#effects-of-the-other-receivers-on-a-pair), $\log M_m(j)\le(j/K)\log M_m(K)$. Therefore at $j\ge1$,

```math
\mathbb E[2^{-2h/3} M_m(j-h)]\le
\exp\left[-(1-2^{-2/3}-0.32/0.9)dj/N\right]\le e^{-1/(100N)}. \qquad (2)
```

For the full weight $2^{-h} M_m(j-h)$ we use two estimates.

* When $j\ge0.745N$ its expectation is at most $0.63$.
* When $j\ge0.6N$ its expectation is at most $0.71$.

Indeed for $j\ge0.9N$ the bounds above give at most $(0.55)^d M_m(K)\le0.63$. Below $0.9N$ with $D\le8$, $m-j\ge0.1N-8\gt40$ and $M_m(j)\le1/(1-2^{-40})$. With $D\ge9$, use $M_m(K)\le1/(1-2^{d-9})$ for $d\le7$ and $32/9$ for larger $d$. Multiplying by $0.6275^d$ or $0.7^d$ proves the respective bounds. These are rational comparisons in [dense.py](dense.py).

## Two ranges of receiver counts

Choose either threshold $\theta$ and its bound $\rho$. On paths ending at or above $\theta N$ every starting size is at least that large. Dropping contributions after crossing below the threshold, the expected product is bounded by $\rho^\ell$ by iteration. On paths with $0\lt J\lt\theta N$ reserve one third of the exponent of $2^{-h}$ for the total loss of at least $(0.8-\theta)N$ positions. Iterate (2) on the remaining product, retaining only paths still positive. The expectation of (1) is consequently at most

```math
\rho^\ell+2^{-(0.8-\theta)N/3} e^{-\ell/(100N)}. \qquad (3)
```

For $7\le\ell\le19$ use $\theta=0.745,\rho=0.63$. Replacing the second term by $2^{-9}$ suffices at every such integer after multiplying by $\binom{\ell+2}2$. For $\ell\ge20$ use $\theta=0.6,\rho=0.71$. After the same multiplication the first term decreases from a value below $1/4$. For the second, $\binom{\ell+2}2\le\ell^2$ and $x^2 e^{-x}\le1$ on the positive line. Thus the contribution is at most $(100N)^2 2^{-N/15}$, decreasing for $N\ge512$ from a value below one. This proves the required bound in all cases. This argument does not require that the three count laws be binomial.
