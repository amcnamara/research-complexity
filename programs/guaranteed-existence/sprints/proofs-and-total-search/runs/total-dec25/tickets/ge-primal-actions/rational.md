# Joint invariance at real cost with a short common denominator

For the [functional board](single.md) with $`n\lt m\le2n`$ let $`d=m-n`$ and $z$ count empty holes. A uniform average of any real proof preserves degree and cannot increase mass. Thus the real optimum is unchanged by either symmetry or both. Such an average alone does not control denominator length and support simultaneously. Here is an explicit accounting at the known whole-cube price.

Use [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) with the [compatible-term count](../ge-surplus-cube/price.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`. For a line with $r$ marks define its excess as $`\max(0,r-1)`$. The sum of hole excesses plus the number of empty rows minus the sum of row excesses is $`d+z`$, by counting marks in both directions.

## Averaging locally

On a line of length $a$ count each mark after the first by requiring that mark and the first, with zeros preceding the first. Average this rule over line orders. For each unordered pair of required positives and each $t$-set of other positions required negative the coefficient is

```math
\frac{2t!(a-t-1)!}{a!}=\frac{2}{a\binom{a-1}t} .
```

Indeed those $t$ positions come first in some order, then either member of the pair, then all others. The sum per pair is one. The resulting test uses only the required extra negatives and has at most $`2^{a-2}`$ terms per pair. A line of length one has no pairs. Use this formula for both kinds of excess, keeping the signs above.

Write $`u_j`$ for the indicator that hole $j$ is empty. Multiply the count by

```math
\frac1{d+z}
=\sum_{S\subseteq[n]}
 \frac{(-1)^{|S|}}{d\binom{d+|S|}{|S|}}\prod_{j\in S} u_j .
```

This follows by integrating $`v^{d-1}\prod_j(1-(1-v)u_j)`$ from zero to one and using the beta integral. Every surviving product is a legal term, including all empty-row literals or a pair in a row or hole. This proves joint invariance on the full cube. The support is at most

```math
2^{n+m}\left(m+n\binom m2+m\binom n2\right).
```

Allow degree $`mn`$. For $`I(d,q)=\int_0^1 v^{d-1}(2-v)^q\,dv`$ the mass is at most

```math
m I(d,n)+n\binom m2 I(d,n-1)+m\binom n2 I(d,n-2) . \qquad (15)
```

A pair precludes the one or two holes carrying its positives from being declared empty. Drop the last summand if $`n=1`$. These are compatible-term upper bounds before possible merging.

## Arithmetic and comparison

Both denominator factors have the form $`a\binom{a-1}t`$ for $`a\le m`$, using $`a=d+|S|`$ in the multiplier. Each divides $`\Lambda(m)=\mathrm{lcm}(1,\ldots,m)`$. Indeed for every prime power $b$ the corresponding floor difference in the valuation of $`a!/(t!(a-1-t)!)`$ is zero or one, and vanishes for $`b\gt a`$. Therefore the common denominator divides $`\Lambda(m)^2`$, whose bit length is $`O(m)`$ by the [parent dyadic estimate](../ge-primal-integral/symmetry.md). Each merged numerator at that denominator has $`O(m)`$ bits by (15) or the support count with multiplicities. Dense masks cost $`O(mn)`$ bits apiece. No enumeration of all orders is needed.

* At $`m=n+1`$, $`I(1,n)=(2^{n+1}-1)/(n+1)`$. The [uniform comparison](../ge-check-six/review.md) at `7e4aa8b652110be998830768fe22caa3247891d3` puts the functional optimum at $`\Theta(n^2 2^n)`$. The explicit list has this order.
* At $`m=2n`$, (15) has leading term $`(3/2)\sqrt{\pi}\,n^{5/2}`$. The [independently checked cube comparison](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7` gives this same asymptotic for the unrestricted real optimum. This comparison concerns mass. The proof also has single-exponential support and linear common-denominator bit length. By [the support test](support.md) and [the joint obstruction](action.md), the latter two orders are necessary at polynomial mass, already for support closed under one action.
* Removing the within-row sources removes the row-excess correction. [Tripodo, Theorems 1–2 and Corollaries 5–6](https://hexagonmath.org/pdf/2611.01187v1#page=1) gives exponential real mass at bounded ratios for the plain board. Both [single-action integer constructions](single.md) still work, and the joint integer lower bound still applies. No claim about the plain common-denominator optimum is needed.

[rational.py](rational.py) compares the line formula with explicit averages through length seven and checks divisibility through 200. It verifies both generator sets, source legality, exact multilinear equality and the cost estimates for $`1\le n\le4`$, $`n\lt m\le2n`$, $`mn\le20`$. At six rows and three holes the list has support 2,977, mass $`357/10`$, denominator 1,800 and maximum degree 18. At five rows and four holes these numbers are 2,906, 251, 360 and 20.
