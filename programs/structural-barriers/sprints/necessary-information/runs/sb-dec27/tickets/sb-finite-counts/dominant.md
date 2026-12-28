# A repeated count and one weak receiver

Keep the [notation of the finite reduction](thin.md#normalization). All counts here are feasible and nonfull. Suppose one receiver has count $a$, $M\ge1$ have count $b\ge a$ and $t$ further receivers have arbitrary feasible counts $c_j$. Let

```math
1+C_{ab}=\mathbb E f_a f_b,\qquad \nu=s_N .
```

Then the actual normalized probability satisfies

```math
F(n)\ge (1+C_{ab})^M \prod_{j=1}^t\binom N{c_j}^{-1}
\ge \nu^{-M}\prod_{j=1}^t\binom N{c_j}^{-1}. \qquad (1)
```

Indeed $f_a$ is a density supported on the full-rank event. Each additional score there has at least the displayed lower bound. Jensen applied to $f_b^M$ under this density gives the first inequality. The second uses the [pair count order](../sb-many-receivers/rank.md#pair-facts) at `a45e80db1d83e5301de6c5d34b55389c5f06ae89`, since $\mathbb E f_a f_N=1/\nu$. This argument does not assume the weakest receiver can be repeated at will.

For $t=0$ the [center argument](../sb-erasure-mean/center.md) already proves $T\ge R$ for all $M$. The additional statement (1) bounds growth with $M$ even after introducing further counts. For example in the main range of [the redraw estimate](thin.md#redraw-with-many-nonfull-receivers), if $L\ge100N^2$ then

```math
M\lambda\ge\lambda/8+\sum_{j=1}^t\log\binom N{c_j}
\quad\Longrightarrow\quad F(n)\ge H(n),\qquad \lambda=2^{-D-1}.
```

Before imposing this length condition one can use (2) of that estimate directly in place of (3). A large but fixed number of exceptional receivers costs a fixed additive amount on the log scale.

## Two frequent counts

More generally keep any two counts with combined multiplicity $M$ and let $c_j$ be the remaining list. Then

```math
F(n)\ge \nu^{1-M}\prod_j\binom N{c_j}^{-1}. \qquad (2)
```

On the full-rank event with its conditional probability law, $f_a\nu,f_b\nu$ have mean one and nonnegative covariance by the same pair order. If $u\ge v\ge1$ are the two multiplicities and $x,y$ their normalized scores, use $u x y\le x^u y^v+(u-v)y+v-1$ by arithmetic-geometric mean. Taking expectations gives the bound for the two powers, followed by the same worst-case factors for the others. For a single retained count use Jensen. In particular a failure with $L\ge100N^2$ requires

```math
(M-1)\lambda\lt\lambda/8+N(L-M).
```

There is also a constraint on a large counterexample from [integer thinning](thin.md#deterministic-deletion-of-receivers). Every singleton has thinned multiplicity zero since $\alpha+1/Q\lt1$. If the largest multiplicity exceeds the threshold there and only two counts repeat, a failure would thin to a normalized actual probability below one with at most two counts. Equation (2) with an empty exceptional list rules this out. Thus discarding the weak receiver in that construction is harmless for the conclusion, without assuming any general rule for deleting a weak receiver.

## Why prolonging a list does not resolve the question

A full receiver can be removed when seeking failures. Appending a full receiver can decrease the redraw, so a hypothetical failure has no guarantee of persistence. Duplicating the profile changes the matrix weight to a power, with $`F(gn)\ge\nu^{1-g}F(n)^g`$ by conditional Jensen. This is a lower bound and cannot preserve an upper bound on success. Neither operation changes the transmission length.

For increasing length, adjoining $u$ extra positions and increasing every count by $u$ only recreates the old mask law on the old positions if one conditions on every extra position being heard by everyone. For count $m$ the probability of including all the extra positions is $\binom Nm/\binom{N+u}{m+u}$. The conditioning also introduces new common random rows which affect the rank. For example, even without increasing any counts, the probability two receivers of count $K$ sample identical masks changes from $1/\binom NK$ to $1/\binom{N+u}K$. A negative conditional term alone would not settle the new average. If the [asymptotic candidate](../sb-many-receivers/comparison.md) holds, no construction preserving a negative sign at unbounded lengths in this same model can exist.

## Exact controls

[check.py](check.py) uses the pinned parent programs to calculate both probabilities and the actual pair gain. On 48 profiles at $(N,K)=(7,3),(8,4)$, ranging over every $K\le a\lt b\lt N$ and four values of $M$ per pair, (1) holds and $T\gt R$ in every case. The largest $M$ is 32. It also checks 11238 hypergeometric contractions at $13\le N\le20$, the exponential constant by its rational partial sum and three integer thinnings with very large multiplicities. The retained vectors are $(1,0,0),(21,7,3,0),(38721,23900)$. These last tests concern rounding and support only. None of the input lists is asserted to fail.
