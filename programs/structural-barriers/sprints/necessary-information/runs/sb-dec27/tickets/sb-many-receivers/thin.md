# How the other masks reduce a pair contribution

Take fixed nonfull counts $K\le m_i\lt N$ with $4\le K\le N-4$. All masks are independent uniform subsets of their specified sizes. Use [the pair notation](rank.md). For readability write $`C(i,j)=C_{m_i m_j}`$ for different receivers, $`I_{ij}`$ for their overlap size, and $J$ for the number of positions heard by everyone. Write $R$ for simultaneous spanning after redrawing every occurrence outside the common rows privately. The goal of this note is to bound

```math
B=\frac{R}{\prod_i s_{m_i}}-1 .
```

This uses only the **upper** part of [the three-law comparison](../sb-three-probabilities/pairs.md#an-upper-bound-from-pair-intersections) at `052e76a6d0af8a702ec54d21c55cdd025f0824eb`. No lower comparison by representatives is presumed.

## A sum over pairs

Let $s(m,k)$ be the spanning probability for $m$ uniform binary rows of dimension $k$, with value zero for $m\lt k$. At fixed masks, condition on the rank $r$ of the $J$ common rows. The normalized redraw scores are

```math
g_m(r)=s(m-J,K-r)/s_m,\qquad
\mathbb E_r g_m=1,\qquad
\max_r g_m=M_m(J)=1/s(m,\min(J,K)).
```

The maximum follows from the column product. Each score is nonnegative nondecreasing. Add the scores in any order to a product in expectation. Each increment is a covariance with the preceding product. Express that covariance by two independent ranks and telescope the product difference. Every individual difference has the same sign at the two ranks. Replacing the other factors by their maxima and including additional maxima, which are at least one, bounds this increment above by the corresponding sum of pair covariances times maxima. Since the pair covariance at common count $J$ is $`c_{m_i m_j}(J)`$, we obtain

```math
B \le \sum_{i\lt j} C(i,j)\beta_{ij},\qquad
\beta_{ij}=
\frac{\mathbb E\left[c_{m_i m_j}(J)\prod_{\ell\ne i,j} M_{m_\ell}(J)\right]}{C(i,j)} . \qquad (1)
```

This is an upper bound for the normalized excess, which may overcount a common gain many times.

Fix a pair. Tilt the two masks by $`c_{m_i m_j}(I_{ij})/C(i,j)`$, so the starting size $`I_{ij}`$ is positive. Expose all other masks in any order. On a step the current size $u$ loses $h$ positions to a mask of size $m=N-d$. By [the first pair order](rank.md#pair-facts), the covariance shortens by at least as much proportionally as $F(u)=2^u-1$ does. Upper bound each maximum using the size immediately after its own step. Thus $`\beta_{ij}`$ is at most the mean product of step factors

```math
\frac{F(u-h)}{F(u)} M_m(u-h)
\le \mathbf1_{\{u-h\gt0\}} 2^{-h} M_m(u-h). \qquad (2)
```

Paths reaching zero contribute zero. In particular the other masks still have their original conditional laws, even though the chosen pair was tilted.

## Single-step bounds

For $0\le z\le1$ the hypergeometric removal count satisfies

```math
\mathbb E[z^h\mid u]\le (1-(1-z)u/N)^d .
```

Indeed this is a mean product of $d$ entries sampled without replacement from $u$ copies of $z$ and $N-u$ ones. Averaging any two entries cannot decrease the elementary symmetric sum. Repeatedly averaging the extremes converges to the constant list. This is the [dense-mask estimate](../sb-three-probabilities/dense.md#single-step-estimates).

For $u\ge1$ and $h$ feasible we have, for all sufficiently large $N$,

```math
\log M_m(u-h)\le\frac{u}{K}(-\log s_m)
\le\frac{u}{K}\,2^{-(m-K)}\log(32/9)
\le\frac{ud}{3N}.
```

For the first step take the initial part of the increasing list of negative logs in the column product. For the second, use convexity of $-\log(1-x)$ and the square bound $`s_K\ge9/32`$ from the first two factors and a union bound on the rest. Finally $`2^{m-K}\ge1+D-d\ge D/d`$ for $D=N-K$. Also $(1/K+1/D)\log(32/9)\lt1/3$ eventually, uniformly by checking $K=4,N-4$. This extends the [absolute contraction](../sb-three-probabilities/absolute.md#a-uniform-contraction) to the two smaller dimensions used here.

The conditional expectation of (2) is therefore at most

```math
\min\left(e^{-ud/(6N)},\ (32/9)m/N\right). \qquad (3)
```

For the second bound use $F(u-h)/F(u)\le(u-h)/u$ and take the mean. Also

```math
\mathbb E[2^{-4h/5}M_m(u-h)\mid u]\le1
```

since $`1-2^{-4/5}\gt1/3`$. These are uniform for every positive incoming size.

## Four consequences

1. Every $`\beta_{ij}\le e^{-(L-2)/(6N)}`$. One can also multiply the second bounds of (3) for any selected subset of other receivers, using one for the rest.

2. Suppose $m_i,m_j\ge\epsilon N$ for some fixed $\epsilon\gt0$. Then, with constants depending only on $\epsilon$, for every other receiver $\ell$,

```math
\beta_{ij}\le e^{-c d_\ell}+O(e^{-cN}),\qquad
\beta_{ij}\le e^{-c(L-2)}+O(e^{-cN}),\qquad c=c(\epsilon)\gt0. \qquad (4)
```

In fact the tilted probability that $`I_{ij}\lt \epsilon^2N/2`$ is exponentially small. Use (1) of [the pair facts](rank.md#pair-facts), $`\mathbb E I_{ij}\ge\epsilon^2 N`$ before tilting, and Jensen on $`2^{I_{ij}}`$. Its contribution costs at most that probability by (3). Otherwise use receiver $\ell$ first and (3) for the first assertion. For the second, restrict first to paths staying above $\epsilon^2 N/4$. The conditional expectation bound gives a constant factor below one at every step. On paths falling below that level reserve $`2^{-h/5}`$ from (2) at each step. The total number removed is at least $\epsilon^2N/4$, and the expected product of the residual factors is at most one. This proves (4) by adding the bounds.

3. If $m_i,m_j\ge\epsilon N$ and some other count is $o(N)$, (4) gives $`\beta_{ij}\le O(e^{-c' N})`$ for some $c'\gt0$. By contrast, for a pair containing the only two small counts the first bound above can be close to one. The [case split](comparison.md) retains nearly the whole actual pair gain in that case.

4. If $L$ is fixed and every $d_i=N-m_i$ stays bounded, then

```math
\beta_{ij}\le (4/7+o(1))^{L-2}.
```

Indeed every incoming size is $N-O(1)$. The expected $`2^{-h}`$ is at most $(1/2+o(1))^d$. For $d=1,2,3$ the respective bounds on $M_m$ are $8/7,4/3,2$ by the union bound since $m-K\ge4-d$. For $d\ge4$ use $32/9$. In each case the limiting product is at most $4/7$.
