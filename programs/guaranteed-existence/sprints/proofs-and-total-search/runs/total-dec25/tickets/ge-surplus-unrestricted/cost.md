# Integer replacement and precision on the same board

[Support proof](restriction.md) · [Integer lists](overflow.md) · [Exact rational checks](cost.py)

Use all $`2n^2`$ Boolean bits and the three source families in [the model](../ge-surplus-degree/width.md). Allow all literal refinements without degree or symmetry restrictions. For one vector equal to one at every input, let $J$ be the number of distinct nonzero terms after merging and $M$ the sum of their absolute coefficients. Let $`T_{\mathbb R},T_{\mathbb Z}`$ be the minimum masses for real and integer coefficients respectively. Use $`J_{\mathbb R},J_{\mathbb Z}`$ for the separate support minima.

## Optimal orders and the replacement cost

The [empty-row lower bound](restriction.md) and [functional first-overflow list](overflow.md) give, for some constant $`c\gt0`$ and all sufficiently large $n$,

```math
e^{cn}\le J_{\mathbb R}\le J_{\mathbb Z}\le T_{\mathbb Z}\le F(n)
 =4^n\exp\left(-\frac{(\log n)^2}{4\log 2}+O(\log n)\right).
\qquad (9)
```

The third inequality uses the unit lower bound on a nonzero integer's magnitude. The upper list uses unit signs even after merging. In contrast the functional benchmark below has rational price $`O(n^{5/2})`$. Since evaluating on even one input gives $`M\ge1`$, we have

```math
T_{\mathbb Z}=2^{\Theta(n)},\qquad
\frac{T_{\mathbb Z}}{T_{\mathbb R}}=2^{\Theta(n)}. \qquad (10)
```

In particular replacing the polynomial-price vector by **any** integer vector on this relation costs an exponential factor. The replacement may change every mask and use the entire board. Clearing a denominator changes the target and would not give this upper bound. A conversion allowed polynomial overhead in the **full input list length** faces a different comparison. On this family even a real input list is exponentially long. There is no separation here between having polynomial explicit binary support and requiring superpolynomial unary length.

For rational coefficients let $D$ bound the individual reduced denominators. Since every nonzero coefficient has magnitude at least $`1/D`$,

```math
MD\ge J\ge e^{cn}. \qquad (11)
```

This holds also for a common denominator. Sublinear denominator bit length forces exponential mass. More strongly, at most $`M e^{cn/2}`$ terms can have magnitude at least $`e^{-cn/2}`$. At polynomial price, exponentially many terms must therefore each have magnitude smaller than $`e^{-cn/2}`$, requiring $`\Omega(n)`$ denominator bits **per such coefficient** in the reduced-fraction convention. The magnitude statement includes arbitrary real coefficients.

## The polynomial competitor, after merging

We give exact counts for the reciprocal construction of [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) used in [the functional benchmark](../ge-surplus-cube/price.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`. Let $`m=2n`$, $`Z_j`$ indicate an empty hole, and $`z=\sum_j Z_j`$. Count all marks after the first in each hole by specifying the first and later mark and excluding positions before the first. Use increasing indices. Repeat in each row. If $S$ is total marks and $p$ is the number of nonempty rows, the list of hole counts plus empty rows minus row counts has value

```math
(S-n+z)+(m-p)-(S-p)=n+z .
```

It has $`n\binom m2`$ collision terms, $m$ empty rows and $`m\binom n2`$ negative within-row pair terms. Multiply this list by

```math
\sum_{H\subseteq[n]} a_{|H|}\prod_{j\in H} Z_j
 = \frac1{n+z},
\qquad
a_k=\sum_{i=0}^k(-1)^{k-i}\binom ki\frac1{n+i}
=\frac{(-1)^k}{n\binom{n+k}k}. \qquad (12)
```

The first equality is binomial inversion on the $z$ empty holes. For the coefficient formula expand the integral of $`t^{n-1}(t-1)^k`$ from zero to one. This produces an exact identity with **one** vector. Degree reaches $mn$.

In pair terms the positive cells determine the source and the fully negative holes determine $H$. A hole occupied by a required mark cannot belong to $H$. Earlier positions excluded by the first-mark rule do not create another fully negative hole. In empty-row terms with $H$ proper, the full negative row and the full negative holes are uniquely readable. Only $`H=[n]`$ duplicates the all-zero board mask across the $m$ empty-row terms, all with the same sign. Thus for $`n\ge2`$ the support is exactly

```math
m(2^n-1)+1+n\binom m2 2^{n-1}
 +m\binom n2 2^{n-2}. \qquad (13)
```

The merged peak is $`1/n`$, since the one merged magnitude is $`m|a_n|=1/\binom{2n-1}{n-1}\le1/n`$ and a bare empty term has coefficient $`1/n`$. Put

```math
B_j=\sum_{k=0}^{n-j}\binom{n-j}{k}|a_k|
 =\int_0^1 (1-u^2)^{n-1}(1+u)^{1-j}\,du .
```

The same integral expansion gives the last formula with $`u=1-t`$. For $`j=0,1,2`$ we have $`B_j\sim\sqrt{\pi}/(2\sqrt n)`$ by scaling $u$ by $`1/\sqrt n`$ and domination by $`2e^{-v^2/2}`$ in the new variable $`v=\sqrt n\,u`$ for $`n\ge2`$. As there is no cancellation, the merged mass equals

```math
m B_0+n\binom m2 B_1+m\binom n2 B_2
 \sim \frac{3\sqrt{\pi}}{2} n^{5/2} . \qquad (14)
```

This suffices for (10) independently of the matching lower asymptotic for $`T_{\mathbb R}`$ in [the reviewed comparison](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`.

## Least common denominator of this vector

After merging, the least common denominator is exactly

```math
D_*=\mathrm{lcm}(1,2,\ldots,2n-1).
```

Indeed each $`a_k`$ for $`0\le k\lt n`$ occurs in an empty-row term. By (12) and its inverse, these coefficients have the same least common denominator as the reciprocals of $`n,\ldots,2n-1`$. The merged all-zero mask adds no requirement, since $`m|a_n|=n|a_{n-1}|`$. Each positive integer below $n$ has a multiple in $`[n,2n-1]`$.

This uses only $`O(n)`$ bits. For $`L(b)=\mathrm{lcm}(1,\ldots,b)`$ we have $`L(2b)\mid L(b)\binom{2b}b`$. Indeed at most one power of a given prime lies in $`(b,2b]`$, and its term in the factorial valuation of the binomial coefficient contributes one while every other term is nonnegative. Iterate at powers of two using $`\binom{2b}b\le4^b`$. Conversely the reduced denominator of $`a_{n-1}`$ alone is $`n\binom{2n-1}{n-1}`$, with $`\Theta(n)`$ bits. This attains the bit order required in (11). It does not identify the minimum common denominator among all polynomial-price vectors.

Each rational coefficient has $`O(n)`$ bits even in the common-denominator convention. A literal mask costs $`O(n^2)`$ bits, so the list in (13) has explicit bit size $`O(n^5 2^n)`$ and can be written in $`2^{O(n)}`$ bit operations. Counting only one bit per entry already forces $`2^{\Omega(n)}`$ bits for any explicit rational or integer list by (9). Thus both explicit bit minima have exponential order. These costs do not apply to a compressed description of a recursion.

## Which assumption changes the conclusion

If all holes are occupied, the count before (12) has value $n$ on every promised input. Dividing it by $n$ gives a polynomial-support exact rational identity. Another control follows by dropping exactness and retaining the full cube, as in [the support test](restriction.md). If instead one keeps exactness and removes the within-row sources, the integer bounds remain exponential by restriction of the lower bound and [the plain upper](overflow.md). The same-row subtraction in (12) is then unavailable. In fact [Tripodo, Theorem 1 and Corollaries 5–6](https://hexagonmath.org/pdf/2611.01187v1#page=1) give exponential real mass too in the plain case at this ratio. This last comparison uses the preprint's lower bound. It is unnecessary for (9)–(14).
