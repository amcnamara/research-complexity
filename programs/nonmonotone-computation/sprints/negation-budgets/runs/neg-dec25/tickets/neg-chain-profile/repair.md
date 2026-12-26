# The cost of changing a supplied law to meet the half-exponent bound

Take $`\gamma=\Theta(\log_2 N/N)`$ and fix $`0\lt\delta\lt1/2`$. Consider **any** replacement law with at most one NOT per draw and

```math
M_{\gamma/16}(G)\le 2^{(1/2-\delta)N} . \qquad (10)
```

There is $`\eta=\eta(\delta)\gt0`$ such that, at all sufficiently large $N$, both statements hold relative to the [three-draw law](profile.md#three-draws).

* Some layer mean of acceptance changes by **at least** $`3/16+\eta`$.
* In **every coupling** of the laws the probability of changing the Boolean answer function of the draw is **at least** $`3/4+\eta`$. Reimplementing the same answer with any other gates counts as keeping it.

The lower bounds permit unlimited circuit size and any change in success probability. They also hold with any starting law having the prescribed acceptance profile. The argument uses the two large drops jointly.

## Guard increases near the center

Retain the notation of [(5)](mass.md#concentrating-the-test-near-a-drop). Define the nonnegative weights

```math
p_k=\binom n j\,\Delta\bar G_j/B,\qquad
k=j-(m-4),\qquad 0\le j\le n.
```

Set other weights to zero. Let $`T=\sum p_k\le1`$. For any unit complex number $z$, test the first differences using $`u_j=z^k`$. For each fixed coordinate, a subcube contributes zero or a unit factor times $`(1+z)^b`$ for some $`b\le n`$. With the same layer approximation error as in (5) this gives

```math
\left|\sum_k p_k z^k\right|
\le\frac{2^{(1/2-\delta)N}\max(1,|1+z|)^n+2^{n+1}\gamma/16}{B}.
```

At $`z=i,-1,-i`$ the maximum factor before taking the power is at most $`\sqrt2`$. By continuity choose a fixed $`h\gt0`$ small enough that on all three arcs of angular radius $2h$ it is at most $`2^{1/2+\delta/2}`$. The right side is then $`o(1)`$ uniformly on all arcs and in the law, since $`\gamma\sqrt N=o(1)`$.

Let $`R=\sum_{4\mid k}p_k`$. Adding the three tests at the arc centers gives $`4R-T=o(1)`$. In particular the two masses at $`0,4`$ sum to at most $`1/4+o(1)`$. To obtain a strict gap, use the arcs as well. Set

```math
w_k=\mathbb E_{t\ {\rm uniform\ on}\ [-h,h]}
     (1-\cos kt)(1-\cos((k-4)t)).
```

These weights lie in $`[0,4]`$, vanish at $`0,4`$ and are at least some $`c_h\gt0`$ at **every other integer**. At each such integer the integrand is positive except at finitely many points. As $`|k|`$ tends to infinity the mean tends to $`1+\mathbb E\cos(4t)/2\ge1/2`$ by expanding the product and integrating cosines.

For fixed $t$ the product is a sum of multiples of $`\exp(i\ell kt)`$ with $`|\ell|\le2`$ and coefficient magnitudes summing to at most four. Multiplying by each of the three central phases to power $k$ therefore only uses points on the chosen arcs. Integrating gives

```math
3\sum_{4\mid k}p_k w_k-\sum_{4\nmid k}p_k w_k=o(1).
```

Consequently, with $`A=p_0+p_4`$,

```math
12(R-A)\ge c_h(T-R)-o(1),\qquad
A\le(1/4-c_h/16)T+o(1).
```

Both binomial ratios at the selected indices tend to one. Thus the sum $`\Delta\bar G_{m-4}+\Delta\bar G_m`$ is at most $`1/4-c_h/16+o(1)`$.

## Two kinds of change

The starting sum of the two declines in acceptance is $`2d=1-\gamma`$. In the new law the sum is at most the sum of the guard increments just bounded. A change of size $e$ in each of the four endpoint means can account for at most $4e$ of the difference. This gives the first conclusion.

For a Boolean answer function $y$, let $`V(y)`$ be the probability over a fresh uniform permutation chain that $y$ falls at either of the two selected steps. Each draw can fall at most once, and only when its guard rises. Hence $`0\le V\le1`$, its old expectation is at least $`1-\gamma`$, and its new expectation is at most the new sum of guard increases. In any coupling, equal functions have equal $V$. The probability of unequal functions is thus at least the difference of expectations. This proves the second claim. For both conclusions one may take $`\eta=c_h/128`$ eventually.

## A positive fraction can be kept

For the original three draws, choose a fixed $`0\lt a\lt1/12`$ so small that the exponential rate in [(9)](redesign.md) is strictly below $`1/2-\delta`$. Use its $`q,L,h_j`$ and put $`\lambda=L/q`$. Write $`\alpha_i`$ for the old weights $`d,\gamma,d`$ at $`i=m-4,m-2,m`$, respectively.

Give guard $`H_{j+1}`$ total mass $`b_j=\sum_i\alpha_i h_{j-i}`$ for $`0\le j\lt N`$. Each $`b_j\le\lambda`$ and $`\sum_j b_j\le1`$. The new mean is the mixture of the three means in (9) with translated centers. Translation only changes the unit phase $`\zeta^{-\ell m}`$ in that calculation. Thus (10) holds eventually, even at zero approximation error.

Keep $`\lambda\alpha_i`$ probability of each original draw, possible since $`h_0=\lambda`$. Allocate all unused guard mass at each $j$ to a draw with the following output,

```math
\begin{cases}
f\lor(H_j\land\neg H_{j+1}) & j\le m-2,\\[0pt]
\neg H_m & j=m-1,\\[0pt]
f\land(\neg H_{j+1}\lor H_{j+2}) & j\ge m .
\end{cases}
```

Use $`H_0=1`$ and $`H_{N+1}=0`$. Every listed draw has an actual fall, with one charged NOT and polynomial threshold cost. Use the positive $f$ for the remaining probability. At a given word at most one local error outside the middle case occurs among these additional draws. The old draws cost at most $`\lambda`$ error together, the middle case at most $`\lambda`$ and the local error at most $`\lambda`$. Thus success is at least $`1-3\lambda`$, more than the requested guarantee eventually. The obvious coupling preserves at least $`\lambda\ge a`$ of the actual draws.

This is a quantitative obstruction to **repairing a small part** of an arbitrary supplied law. The existence of some suitable law for each target is a different quantifier.
