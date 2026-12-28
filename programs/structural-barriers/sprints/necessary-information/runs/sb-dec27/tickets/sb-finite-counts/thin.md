# A finite test at each length

**Candidate theorem.** Fix $N\ge K\ge1$. Take $N$ independent uniform binary rows of dimension $K$. Independently of these and of each other the receivers choose uniform subsets of specified sizes. Write $T$ for the probability they all span. For $R$ keep exactly the all-receiver positions shared and redraw every other received occurrence independently. Both probabilities average over the masks, including the size of their intersection.

If some count list gives $T\lt R$, one obtains a failing **sublist** using only counts $K,\ldots,N-1$. Put $D=N-K$. With $h$ distinct counts on the sublist, its length can be taken at most

```math
B(N,K,h)=\max\{100N^2,\ 2h(2^{D+4}hN)^{h-1}\} . \qquad (1)
```

In particular substitute $D$ for $h$ to get an explicit test size independent of the starting multiplicities. The proof below is self-contained in the range $N\ge13$, $K,D\ge4$. The other cases follow from the earlier [small dimensions](../sb-erasure-mean/promotion.md), [small redundancy](../sb-erasure-mean/responses.md) and [finite comparison](../sb-erasure-mean/finite.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. No threshold from the [asymptotic result](../sb-many-receivers/result.md) is used.

## Normalization

A count below $K$ forces both probabilities to zero. If all counts equal $N$, both experiments coincide. Otherwise discard all counts equal to $N$. Success of any remaining receiver forces the full matrix to span, and the common set is unchanged, so this preserves $T$ and can only increase $R$.

Write $n_m$ for the number of remaining receivers of count $m$, $L=\sum_m n_m$ and $h$ for the size of its support. For the shared matrix $X$ put

```math
s(m,k)=\prod_{l=0}^{k-1}(1-2^{l-m}),\qquad s_m=s(m,K),\qquad
f_m(X)=\frac{\#\{\text{spanning }m\text{-subsets of positions}\}}{\binom Nm s_m}.
```

The product follows by exposing columns, with zero for $m\lt k$. Thus $\mathbb E f_m=1$. Conditional independence of the masks gives

```math
F(n)=\frac{T}{\prod_m s_m^{n_m}}=\mathbb E\prod_{m:n_m\gt0} f_m^{n_m},
\qquad H(n)=\frac{R}{\prod_m s_m^{n_m}} .
```

All scores are positive exactly on the event $G$ that $X$ spans. There is a basis in every such $X$ and any larger feasible size extends it. Consequently, on $G$,

```math
2^{-N}\le f_m\le 32/9,\qquad |\log f_m|\le N .
```

Indeed $`s_K\ge(1/2)(3/4)(1-\sum_{i\ge3}2^{-i})=9/32`$. For $\nu=\Pr(G)=s_N$ put $`\lambda=2^{-D-1}`$. The last factor in the column product gives $`\nu\le1-\lambda\le e^{-\lambda}`$.

## Redraw with many nonfull receivers

For any fixed masks let $J$ be the number of common positions. Given their rank $r$, quotient by their span. The conditional normalized redraw scores are nonnegative nondecreasing functions of $r$,

```math
g_m(r)=s(m-J,K-r)/s_m,\qquad \mathbb E_r g_m=1,\qquad
M_m(J)=\max_r g_m(r)=1/s(m,\min(J,K)).
```

The last equality follows by cancellation in the column product. The expectation of the product is at least one by successive nonnegative covariances of increasing functions of a scalar. For $J=0$ it equals one. We will use

```math
1\le H(n)\le 1+2^N e^{-L/(25N)} . \qquad (2)
```

Here is a direct version of the [one-mask estimate](../sb-three-probabilities/absolute.md#a-uniform-contraction) at `052e76a6d0af8a702ec54d21c55cdd025f0824eb`. Expose the masks in any order, starting with all $N$ positions. At a step with $j\ge1$ common positions so far, the next mask has size $m=N-d$ and removes $u$ of the $j$. For a possible resulting size $v=j-u$,

```math
\log M_m(v)
\le \frac{j}{K}(-\log s_m)
\le \frac{j}{K}2^{-(m-K)}\log(32/9)
\le \frac{46}{100}\frac{dj}{N}.
```

Use the initial segment of the increasing list of negative logs of the column factors, then convexity of $-\log(1-x)$ under scaling towards zero. Finally $`2^{D-d}\ge1+D-d\ge D/d`$ and $(1/K+1/D)\log(32/9)\le(1/4+1/9)1.27\lt0.46$, by maximizing at an endpoint for fixed $N$. The estimate $\log(32/9)\lt1.27$ follows already from the exponential series through degree six.

The hypergeometric law gives $`\mathbb E 2^{-u}\le(1-j/(2N))^d`$. This is the mean product of a sample without replacement from $j$ halves and $N-j$ ones. Averaging two entries cannot decrease the elementary symmetric sum, and averaging extremes repeatedly converges to the constant list. Thus

```math
\mathbb E[\mathbf1_{\{v\gt0\}} 2^{-u} M_m(v)\mid j]\le
e^{-dj/(25N)}\le e^{-1/(25N)} .
```

Stop with weight zero if the intersection vanishes. Otherwise the factors $`2^{-u}`$ multiply to $`2^{J-N}`$ and each maximum dominates its value at final size $J$. The expected product of the step weights is at most $`e^{-L/(25N)}`$ by successive conditioning. Multiplying by $2^N$ bounds the entire contribution from $J\gt0$, proving (2). In particular for $L\ge100N^2$,

```math
H(n)-1\le 2^N e^{-4N}\le2^{-3N}\le\lambda/8 . \qquad (3)
```

## Deterministic deletion of receivers

Take $L\ge100N^2$ and suppose $F(n)\lt H(n)$. Write $M=\max_m n_m$, choose a maximizing count $p$ and set $`Q=2^{D+4}hN=8hN/\lambda`$. Suppose $`M\gt2Q^{h-1}`$. We will find a proper nonempty sublist $k$ with

```math
\log F(k)\le -5\lambda/16 . \qquad (4)
```

For $`0\le i\le Q^{h-1}`$ form the fractional parts of $i n_m/M$ for the $h-1$ other positive coordinates. Divide their unit cube into $`Q^{h-1}`$ half-open boxes of side $1/Q$. Two points are in one box. Subtract the earlier index from the later to get $`1\le q\le Q^{h-1}`$, subtract the corresponding integer parts to get $k_m$, and put $k_p=q$. Keep all absent counts absent. Then with $\alpha=q/M$,

```math
0\lt\alpha\lt1/2,\qquad |k_m-\alpha n_m|\le1/Q .
```

This includes $h=1$ using the unique empty tuple. The integer parts are nondecreasing in the index and $k_m\lt n_m+1$ on the support, so $0\le k\le n$ coordinatewise. At the maximizing coordinate the decrease is strict. This selection depends only on the counts. The retained masks are still independently uniform of their given sizes. The redraw common set is recomputed on this shorter list.

On $G$ the rounding costs at most $hN/Q=\lambda/8$ in the log product. The two products vanish off $G$. Concavity of $x^\alpha$ under the probability law conditional on $G$ now gives

```math
F(k)\le e^{\lambda/8}\nu^{1-\alpha}F(n)^\alpha .
```

By (3), $\log F(n)\le\lambda/8$, so $\log F(k)\le\lambda/8-\lambda/2+\lambda/16$, as asserted. In particular $F(k)\lt1\le H(k)$. A shortest failing sublist therefore satisfies either $L\lt100N^2$ or $`M\le2Q^{h-1}`$, proving (1).

The support factor $`\nu^{1-\alpha}`$ is essential to the rounding budget. A proportional deletion when all multiplicities have a common divisor $g\ge2$ costs nothing in rounding. At $L\ge100N^2$ any failure then gives $`F(n/g)\le\nu^{1-1/g}F(n)^{1/g}\lt1`$, with no condition on $M$.

For each fixed $N,K$ the test is finite with rational arithmetic. For example enumerate matrices to form $F$, and propagate intersection sizes by hypergeometric transitions and common rank by independent row additions for $H$. The bound can be very large. It gives no numerical upper cutoff on $N$ itself and does not decide the sign of every residual test.
