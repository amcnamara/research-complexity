# An absolute transmission threshold for three probabilities

**Candidate theorem.** For the three independent binary erasure probabilities in the question,

```math
N\ge100000 \quad\Longrightarrow\quad T\ge R
```

uniformly in $K\le N$ and $L$. The target keeps the positions received by every receiver shared. No assumption bounds how close the parameters are to zero or one.

We use [the pair lower and upper estimates](pairs.md), [the thinning argument](discount.md) and [the large-dimension argument](dense.md). Reduce first to $K\ge6$ and $D=N-K\ge4$ by [dimension five](five.md) and [small redundancy](../sb-erasure-mean/responses.md). We could also use the parent's finite result at small $N$ separately. As in [the large-dimension proof](dense.md), condition on which masks are full, drop those receivers and assume each of the three remaining groups has size at least three. The number remaining is $L$. The laws $\pi_i$ are now proportional to binomial mask probabilities times $`s_m\mathbf1_{\{m\lt N\}}`$. Write $u_i=\mathbb E_{\pi_i} m/N$ and $u=\min_i u_i$. These are conditional parameters **after removing full masks**.

It suffices to prove that the pair terms in (2) of [the upper bound](pairs.md#an-upper-bound-from-pair-intersections), averaged under these independent laws, sum to at most $(3/2)C_{\max}$. Everything below compares to that budget.

## A uniform contraction

Fix a pair of masks, and consider the other $\ell=L-2$ receivers in any order. Start at their pair intersection size $I$ and use the process of [the large-dimension estimate](dense.md). For a current intersection of size $j$ and a further mask of $m=N-d$ positions, let $h$ be the number of removed positions. As there,

```math
\log M_m(j)\le (j/K)(-\log s_m).
```

Using the series for $-\log(1-x)$ on each factor in the column product gives

```math
-\log s_m\le 2^{-(m-K)}\log(32/9)
\le (d/D)\log(32/9).
```

Indeed $2^{D-d}\ge1+D-d\ge D/d$ for $d\ge1$. For $N\ge100$ the coefficient $(1/K+1/D)\log(32/9)$ is below $1/3$. At fixed $N$ take the worse endpoint of $6\le K\le N-4$, and use $\log(32/9)\lt1.27$. Thus $\log M_m(j)\le dj/(3N)$. The hypergeometric bound on $h$ proves at $j\ge1$

```math
\mathbb E[2^{-h}M_m(j-h)]\le e^{-dj/(6N)}\le e^{-1/(6N)}. \qquad (1)
```

The bound with $2^{-2h/3}$ and $e^{-1/(100N)}$ in [the other proof](dense.md#single-step-estimates) also holds under these general assumptions. A path reaching zero contributes nothing. By (1) of [that proof](dense.md) the full normalized contribution of a pair is at most $C_{ij}e^{-\ell/(6N)}$. We can instead extract a stronger gain on the first step and bound the rest by $e^{-(\ell-1)/(6N)}$. We will use

```math
\binom L2 e^{-(L-3)/(6N)}\le144 N^2 . \qquad (2)
```

For instance $\binom L2\le(L-3)^2$ at $L\ge9$ and $x^2e^{-x}\le1$ for $x\ge0$.

## The intersection under a pair weight

For counts $a,b$ and pair intersection $I$ put $S=2^K-1$. From the [character expansion](pairs.md#an-upper-bound-from-pair-intersections),

```math
S2^{-a-b}(2^I-1)\le c_{ab}(I)
\le4 S2^{-a-b}(2^I-1). \qquad (3)
```

Indeed the rank-one term is $S(2^I-1)/((2^a-1)(2^b-1))$. For each rank $w\ge2$ the ratio of consecutive terms is

```math
\frac{(2^I-2^{w-1})(2^K-2^{w-1})}
{2^{w-1}(2^w-1)(2^{a-w+1}-1)(2^{b-w+1}-1)}
\le\frac{2^{w-1}}{2^w-1}\le\frac23 .
```

To count the matrices at rank $w$, factor into two full-rank matrices with inner dimension $w$ and divide by the number of invertible basis changes there. Use $a,b\ge I,K$ to bound the ratio. Summing the geometric majorant and using $a,b\ge6$ gives (3).

Let $\sigma_i$ weight $\pi_i$ by $2^{-m}$ and renormalize, with marginal $v_i$ per position. For every nonnegative nonincreasing function $g$,

```math
\mathbb E_{\pi_i,\pi_j} c_{ab}(I) g(I)
\le 4 C_{ij} \mathbb E_{\sigma_i,\sigma_j} g(I). \qquad (4)
```

This follows from (3) since $2^I-1$ and $g(I)$ have nonpositive covariance under the new laws. No monotonicity of the remaining success event has been presumed.

Here are the two mask facts we need.

1. Under $\pi_i$, $\sigma_i$, or any positive exponential reweighting of their counts, specified inclusions have probability at most the corresponding power of the marginal. The same holds for specified exclusions. Use the decreasing ratios argument in [the discount proof](discount.md#effects-of-the-other-receivers-on-a-pair). The count multiplier $`s_m\mathbf1_{\{m\lt N\}}`$ is log concave on its interval, and reversing the sequence gives the exclusion claim. In particular for $0\le z\le1$ and any fixed set of $b$ positions the expectation of $z$ to the number of received positions there is at most $(1-(1-z)v)^b$, where $v$ is the marginal. Expand each factor as $z+(1-z)\mathbf1_{\mathrm{miss}}$. Applying this successively to both independent masks gives $\mathbb E_{\sigma_i,\sigma_j} z^I\le(1-(1-z)v_i v_j)^N$.
2. $v_i\ge u_i/(2-u_i)$. Weight $\pi_i$ by $e^{tm}$ and denote its marginal by $w$. Differentiation gives $w'=\mathrm{Var}(m)/N\le w(1-w)$ by the preceding pair bound. Hence the log odds of $w$ increase at rate at most one. Integrate from $-\log2$ to zero to obtain the claim.

## Intermediate mean

Suppose $1/8\le u\le49/50$. Use a receiver of minimum mean first among the other receivers. It exists for every pair. Given $I$, average (1) for that first step over its count. Applying the mask bound to its number of omissions gives

```math
\mathbb E e^{-d I/(6N)}\le
\exp[-(1-u)N(1-e^{-I/(6N)})]\le e^{-(1-u)I/7}.
```

Use $1-e^{-x}\ge x/(1+x)$. By (4) and the two-mask estimate, the pair contribution is at most

```math
4 C_{ij}e^{-(L-3)/(6N)}
\exp[-N(1-u) (u/(2-u))^2/8] .
```

Here the same elementary exponential bound was used at $(1-u)/7$. The coefficient of $-N$ in the last exponential is at least $1/2100$ on this interval. Its derivative changes sign just once from positive to negative, and both endpoint values suffice. Summing by (2) costs at most $576 N^2 e^{-N/2100} C_{\max}\lt C_{\max}$.

## Small mean

Suppose $u\lt1/8$. Call a receiver small if $u_i\le1/2$ and write $b$ for their number. We have $b\ge3$.

For pairs of small receivers, first use only the other small receivers in the discount test. Additional masks can be appended without increasing the bound. Indeed the early maxima $M_m(J)$ only increase if evaluated at the earlier intersection, and the remaining ratio of pair covariances is at most the corresponding ratio of $2^j-1$ by [pair shortening](discount.md#effects-of-the-other-receivers-on-a-pair). Apply (1) above to these later steps. Among the first $b-2$ masks one has marginal $u$ and all others have marginal at most one half. Thus, with $B=4^{(b-2)/K}$, the corresponding product satisfies $BQ\le (2^{-2/3})^{b-2}/4$. In particular $(3B-2)Q\lt1$. The sum for these pairs is at most

```math
\binom b2 (2^{-2/3})^{b-2} C_{\max}/4\le C_{\max}.
```

The factor peaks at $b=5$ or $6$ by consecutive ratios, and either bound suffices.

For any nonsmall law $i$, (3) gives $C_{ii}\le4 S\mathbb E_{\pi_i} 2^{-m}\le4 S(3/4)^N$ by $I\le b'$ for the second count $b'$ and the mask bound. For a minimum-mean law, the lower bound in (3) and $`\mathbb E[I\mid a,b']=ab'/N`$ give $C_{\max}\ge S 2^{-N/4} K^2/N$ by Jensen. Thus each remaining $C_{ij}$ is at most

```math
2\sqrt N\left((3/4)2^{1/4}\right)^{N/2} C_{\max}
```

by Cauchy. Using (1) and (2) the sum of these contributions is below $C_{\max}/2$.

## Large mean

Finally suppose $u\gt49/50$. Then $v_i\ge49/51$. For any pair the probability under $\sigma_i,\sigma_j$ of $I\lt0.8N$ is at most $e^{-N/25}$. Indeed the two-mask estimate at $z=1/2$ gives the bound $(2^{4/5}(1-(49/51)^2/2))^N$. By (1), (2) and (4) the total contribution from this event is at most $576 N^2 e^{-N/25} C_{\max}$.

When $I\ge0.8N$ use (3) in [the large-dimension proof](dense.md#two-ranges-of-receiver-counts). The proof of its two thresholds needs only $D\ge9$ or $m\ge N-8$ for all remaining counts, either of which holds here. Its weaker exponential bound was verified after (1) above. For $7\le\ell\le19$ the first term after multiplication by $\binom{\ell+2}2$ is below $1.42$ and the second is below $0.01$ at these $N$. For $\ell\ge20$ the first term is below $1/4$ and the second below $0.01$. Thus the large-mean case also fits the $(3/2) C_{\max}$ budget. This completes the proof.

## An explicit finite reduction

A coarser version of (1) also works for $13\le N\lt100$. In this interval $(1/K+1/D)\log(32/9)$ is at most $(1/9+1/4)1.27\lt0.46$ for $K\ge6,D\ge4$. Use the same endpoint comparison. Thus $e^{-1/(25N)}$ suffices for the single-step factor at every $N\ge13$. In particular the inequality holds if $L\ge 1000N\log N$ for the number of **remaining nonfull** receivers. Indeed $L^2 e^{-(L-2)/(25N)}$ decreases on this interval from a value below one. This is a statement about a conditioned branch and does not discard branches with fewer nonfull receivers.

For smaller multiplicities, after conditioning as above, the difference multiplied by the positive normalizers of the three nonfull laws is a polynomial in three channel probabilities. Its coefficients can be computed by [the parent count inversion](../sb-erasure-mean/fibers.md). Thus these results leave only a bounded list of polynomial sign tests. This does not give the signs, and a negative branch would still require restoring the full receivers for the primary comparison.

[absolute.py](absolute.py) checks the constants by rational inequalities, compares (3) to 1206 exact rank averages and verifies both inclusion and exclusion bounds and the two count means on sixteen examples. The analytic argument and the resulting absolute bound are hand proofs, not an exhaustive search of the complementary range.
