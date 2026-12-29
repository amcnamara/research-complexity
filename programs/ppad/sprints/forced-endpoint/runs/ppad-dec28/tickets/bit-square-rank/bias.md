# Correlation from a mixed minor of a ternary quadratic

Let $P$ be any binary polynomial of degree at most $d$ in Boolean variables, and $Q$ any ternary quadratic in the same variables. Assume the coefficient matrix of $Q$ between **disjoint** sets of variables contains a nonsingular $`t\times t`$ minor over $`\mathbb F_3`$. Use a complex primitive cube root $`\zeta`$. Under the uniform Boolean measure,

```math
\left|\mathbb E_x (-1)^{P(x)}\zeta^{Q(x)}\right|
 \le (1-(1-\sqrt{3}/2)2^{-d})^{t/2^d}
 \le \exp\left(-\frac{t}{8\cdot4^d}\right).
\qquad (8)
```

The coefficient matrix outside that minor can be arbitrary. So can all affine terms. This estimate gives a [rank bound on the actual products](offsets.md). It uses binary differencing as in [Viola and Wigderson, Sections 2.1 and 2.3](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/VW07/vw07.journal.pdf#page=13) for modular sums. The issue here is keeping a large part of the rank of an arbitrary quadratic after many differences. There need not be a list of isolated edges. The determinant argument below handles cancellations within a dense minor.

## A bias bound before differencing

For a ternary quadratic with a mixed minor of order $u$, its complex phase has mean of magnitude at most $`(\sqrt{3}/2)^u`$. Fix all other bits arbitrarily and denote the two remaining lists by $x,y$ and the minor by $M$. The phase is $`f(x)g(y)\zeta^{x^\top M y}`$, with both pure terms of modulus one. By Cauchy–Schwarz in $y$, the square of the absolute mean is at most

```math
\mathbb E_{x,x'}\left|\mathbb E_y\zeta^{(x-x')^\top M y}\right|
=\mathbb E_{x,x'}2^{-|\mathrm{supp}((x-x')^\top M)|}
\le (3/4)^u.
```

Indeed for any $j$ specified coordinates the probability that all $j$ are zero is at most $`2^{-j}`$. The corresponding columns of $M$ are independent, so after fixing nonpivots the equations prescribe the $j$ remaining independent differences, each with maximum atom $`1/2`$. Expand the power of two as the product of $`(1+[\text{coordinate zero}])/2`$ over all coordinates and sum.

## The rank retained by differences

Take independent uniform binary shifts $`h_1,\ldots,h_d`$. For any unit phase $f$ write

```math
D_hf(x)=f(x\oplus h)\overline{f(x)}.
```

The identity $`|\mathbb E f|^2=\mathbb E_{h,x}D_hf(x)`$, followed by Cauchy–Schwarz over previously selected shifts at each repetition, gives

```math
|\mathbb E f|^{2^d}\le
 \mathbb E_{h_1,\ldots,h_d}
 \left|\mathbb E_x D_{h_d}\cdots D_{h_1} f(x)\right|.
```

For the phase of (8) the binary exponent becomes constant in $x$ since each difference reduces positive degree by at least one. A single shift changes a ternary mixed coefficient on positions $i,j$ by the multiplicative factor $`(-1)^{h_i+h_j}-1`$. This is zero or **one** in the ternary field. After all differences an entry survives exactly when the two lists of shift bits on its positions are complementary.

On the original invertible minor give the columns colors in $`\{0,1\}^d`$ equal to their shift lists. Give the rows colors equal to the complements of theirs. These colors are independent and uniform because the two index sets are disjoint. Keep entries of matching color only, setting all others to zero. Write $U$ for the new rank.

**For every fixed column coloring** there is a row coloring leaving the masked minor invertible. Split each original row as a sum of its restrictions to the different column colors. Multilinearity expresses the original determinant as a sum of the determinants over row colorings. At least one summand is nonzero. In a fresh random row coloring all rows matching this choice remain independent, regardless of the remaining rows. Thus for $`0\le z\le1`$,

```math
\mathbb E z^U\le (1-(1-z)2^{-d})^t.
\qquad (9)
```

Apply the preceding bias bound with $`u=U`$ by choosing an invertible minor after masking. Take $`z=\sqrt{3}/2`$ in (9), then the $`2^d`$-th root. The elementary inequality $`1-u\le e^{-u}`$ gives (8).

[Masks.lean](Masks.lean) proves `select`, `survives` and `moment` over arbitrary fields. The last statement sums over every row coloring for fixed column colors, with arbitrary finite color set. Dividing by the number of row colorings gives (9). All axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The phase expansion, differences and probability application are hand proofs. Use [the same toolchain](group.md#one-group-action-with-both-directions-of-the-comparison).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-square-rank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Masks.lean")
```

## Hitting a prescribed list of answers

Suppose every nonzero combination of a list $Z$ of $l$ ternary quadratics has a mixed minor of order at least $t$. The minor can depend on the combination. Let $D$ be a nonempty fiber of $a$ binary tests, each a polynomial of degree at most $d$. Then for any prescribed ternary value $v$,

```math
\left|\Pr[x\in D,\ Z(x)=v]-3^{-l}\Pr[x\in D]\right|
\le \exp\left(-\frac{t}{8\cdot4^d}\right),
\qquad
\Pr[x\in D]\ge2^{-ad}.
\qquad (10)
```

Expand both fiber indicators by the characters of their respective additive groups. The zero ternary frequency gives the main term. Every remaining phase is covered by (8), since a binary linear combination has degree at most $d$. The coefficients in this expansion have absolute sum one. For the second assertion, over the binary field the product of the test indicators is a nonzero polynomial of degree at most $`ad`$. After multilinear reduction, fixing all coordinates outside any highest-degree monomial leaves that coefficient unchanged. At least one point in each such face is in $D$.

In particular every ternary value occurs in the fiber whenever $`t>8\cdot4^d(l\ln 3+ad\ln 2)`$. The same conclusion applies to a nonempty path in an adaptive binary test tree by fixing the tests along that path. This is an exact existence statement. Neither a random choice of the answer nor a small allowed error enters the rank test.
