# How many formulas can select even the first child?

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · candidate method obstruction · [history bound](library.md) · [finite checks](checks.py) · [formal lemmas](Row.lean)

There is a second obstacle before the long histories arise. Allow a helper to choose freely among rational formulas for **one row** of the conditional pair matrix. Even if the helper sees every bit and all cancellations, a subexponential number of formulas of subexponential degree cannot always supply that row. The formulas take the numeric edge fields as arguments. Charging the number of formulas is essential.

## Statement and price

Use $`r\ge6`$, $k=3r$, $`d=\binom k2`$ and the [full grid](../../../../MODEL.md#the-registered-test). Denote the two unsigned field arrays by $P,Q$ here and set $Y=P-Q$. Require a first random-member transition on genuine nonzero inputs that tie on some cut. It suffices to require it on the positive inputs constructed below. As in [the one-sided model](library.md#what-the-recursion-may-do), children need only be safe normalized nonnegative states with degree identities. Allow splitting the outgoing weight among any number of children, and impose only the normalized miss inequality (2) there.

Fix a set $U$ of $u$ labels, $`2\le u\le r`$, and $`a\in U`$. For each positive edge $e$ that reveals $a$ consider only the vector

```math
              v_c^e=\sum_{b\in U}z^e_{bc},\qquad c\notin U.
```

The row of $a$ itself is zero after its deletion. When $`U=\{a,b\}`$ this reads only the row of $b$, except for two known zeros.

At a given size allow a menu of $M$ rules. The choice for each positive edge may depend arbitrarily on the input. Each rule specifies a set of possible nonzero coordinates. Outside it the vector is zero. For every coordinate in that set specify a nonzero real polynomial in the $2d$ numeric fields of degree at most $D_0$. Whenever this rule is used, a zero there requires that polynomial to vanish. No restriction on the values away from zero is needed. A vector of rational functions qualifies by taking its nonzero numerators where denominators are defined. A positive rescaling, even input dependent, makes no difference. For an entire child array with such formulas, a zero cross sum forces every nonnegative summand to vanish, so any one potentially nonzero summand supplies the required polynomial. Rational formulas of decoded $Y$ are included by linear substitution. Use ambient nonzero polynomials after substitution.

**Claim.** For $`r\le l\le 2r-1`$ one must have

```math
 M\left[\binom{k-u-(r-2)}{l-u}+(r-2)D_0\right]
       \ \ge\ \binom{k-u}{l-u}.                                      \qquad (1)
```

* With $u=2$ and $l=2r-1$, the first binomial on the left is $`\binom{2r}{3}`$ and the right side is $`\binom{3r-2}{r+1}`$. The latter is at least $`2^{r+1}`$. Even this **one fixed row** forces exponential growth of $`M(1+D_0)`$.
* With $`u=\lfloor r/2\rfloor`$ and $l=r$, the ratio of the first binomial to the right side is at most $`(1-(r-2)/(k-u))^{r-u}`$. The right side grows exponentially and the ratio decays exponentially. Now the examples have all singleton means below $1/2$ for large $r$, and all labels in $U$ have mean $`O(1/r)`$.

The price in (1) concerns a whole vector rule. Independently selecting from two rules at each coordinate can already describe exponentially many vector rules. High degree can be cheap to compute with reuse. Neither a count of arithmetic gates nor a count of lift inequalities follows.

## Tight cuts span hyperplanes

For each $l$-set $`S\supseteq U`$ write $B$ for its complement, $`|B|\ge r+1`$. The homogeneous loss form is

```math
 L_S(Y)=\frac{\sum_{i\lt j} Y_{ij}}{\binom r2}
      -\frac{\sum_{i\in S}\sum_{j\ne i} Y_{ij}}{r-1}+Y(E(S)).
```

It vanishes on all masks having one or two hits in $S$. Their edge indicators span its kernel. To see this, let edge coefficients $x$ sum to zero on all these masks.

1. Hold $r-1$ labels of $B$ fixed and vary the one hit in $S$. For any two hits, all $`(r-1)`$-subset sums of the difference of their cross rows vanish. Swapping one summand and using the zero sum makes the rows identical. Denote their common value at $`j\in B`$ by $`y_j`$.
2. The edges inside $B$ satisfy $`x_{ij}=-(y_i+y_j)/(r-2)`$. Indeed subtracting this proposed array gives zero sum on every $`(r-1)`$-subset. For two labels of $B$, compare these sums with the same other $r-2$ labels. Every such sum of incident differences is zero, and $`r-2\lt|B|-2`$. The swap argument gives identical incidences, hence a constant array, necessarily zero.
3. For hits $`i,j\in S`$ and any $`(r-2)`$-subset $T$ of $B$ the remaining equation is $`x_{ij}+\frac{r-1}{r-2}\sum_{v\in T}y_v=0`$. Hence all $`y_v`$ are equal and determine everything.

Thus the annihilator has dimension one. A zero-hit mask has loss one, proving full dimension of the cone and that these are facets. For distinct $S$ their pulled-back linear forms $`L_S(P-Q)`$ are nonproportional. Indeed the coefficients on internal, crossing and external edges are respectively $`1-2/r`$, $`(2-r)/(r(r-1))`$ and $`2/(r(r-1))`$. A proportionality must be positive by nonnegativity on masks and the largest coefficient identifies $S$. The swap step is also used for full span in the [earlier grid proof](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#packing-the-signs-including-zeros).

## A box of required corners on each facet

Put $`N_0=\binom{k-u}{l-u}`$. Let $C$ be the sum of the edge indicators of all masks consisting of two labels of $U$ and $r-2$ labels of $B$. Choose $d-1$ independent tight mask indicators $`v_j`$ as above. Use the inputs

```math
 H=8kru\,dN_0,\qquad
 Y=H C+\sum_{j=1}^{d-1}t_jv_j,\quad P=Y+Q,\qquad
 t_j,Q_{ij}\in\{1,\ldots,N_0\}                                       \qquad (2)
```

with all these parameters independent. There are $2d-1$ free numeric parameters. This affine parametrization fills the hyperplane $`L_S(P-Q)=0`$ when extended to real parameters. Integer choices give required corners with genuine cancellations. The largest field is at most $`8kru\,d\,2^{2k}+d2^k`$, below $`2^{4k}`$ for $`k=3r\ge18`$ and far below the $dJ$-bit capacity. All edge entries are positive, since a kernel spanned by vectors missing a given edge would have that coordinate as its defining form.

The perturbing fraction in the normalized mask mixture is at most $`1/(8kru)`$. In the dominant part each label in $U$ has mean $2/u$ and each label in $B$ has mean $`(r-2)/(k-l)`$. Thus throughout this box

```math
 q(a)=h_a/r\gt 1/(ru),\qquad 2-h(U)\le 1/(4kru)\lt q(a)/(2k).         \qquad (3)
```

## A child must use many neighbors

Use the exact average reinsertion deduced from one-sided comparison in [the history proof](library.md#what-the-recursion-may-do). At $F(S)=0$ every positive miss child has $`F^e(S)=0`$. It satisfies $`h^e(S)\le2`$, since summing the losses on all single deletions of $S$ gives $`(|S|-2)F^e(S)+2-h^e(S)\ge0`$. For a hit child $`z^e(E(S))=0`$ by exact reinsertion, the revealed row being zero. Thus $`h^e(S)\le1`$ by safety. In either case the quantity

```math
               2-\mathbf 1_{\{i(e)\in S\}}-h^e(U)
```

is nonnegative. By the singleton identity its mean is $`2-h(U)-q(S\setminus U)\le 2-h(U)`$. By (3) at least one positive $a$-child satisfies $`h^e(U)\ge1-1/(2k)`$.

In this child all positive coordinates of $`v^e`$ lie in $B$. If $`v_c^e=0`$ for $`c\notin U`$, safety on $`U\cup\{c\}`$ gives $`h_c^e\le1-h^e(U)\le1/(2k)`$. The total singleton mass outside $U$ is at least $r-2$ and each singleton has mass at most one. Consequently **at least $r-2$ coordinates are positive**. No assumption about a common hidden law for the children entered this argument.

## Counting the rules

Discard rules with fewer than $r-2$ possible nonzero coordinates for purposes of covering the child just found. In every remaining rule mark any fixed $r-2$ possible coordinates. A given rule has no mark in $S$ on at most $`\binom{k-u-(r-2)}{l-u}`$ cuts. Set aside all such cuts across the menu.

For each other $S$ pick one mark in $S$ from **each** remaining rule. Multiply their specified nonzero polynomials. On every point of (2) at least one rule supplies the necessary child and its selected coordinate is zero. Thus the product vanishes on the box, despite arbitrary input-dependent selection. If $`MD_0\ge N_0`$, (1) already holds. Otherwise the restricted product has degree below $`N_0`$ and vanishes identically on the hyperplane, by successive univariate interpolation. The polynomial ring in the free parameters has no zero divisors. Some selected polynomial therefore vanishes identically there and has the linear factor $`L_S(P-Q)`$, as seen by a linear change of coordinates. The $r-2$ marked polynomials of a rule can pay for at most $`(r-2)D_0`$ distinct such factors. Adding back the set-aside cuts proves (1).

**Attribution and scope.** The facet factor argument is classical. See [Warren, *On the Uniqueness of Barycentric Coordinates*, 2003, Theorem 2 and p. 95](https://www.cs.rice.edu/~jwarren/papers/unique.final.pdf#page=2) for vertex weights on the whole polytope. Here no vertex weights are requested. The argument uses forced support in a single conditional row, adaptive vector rules and a finite grid with duplicate encodings. See also the [shared affine recourse comparison](../../../../../../SECOND-LOOK.md) for another representation with a different output requirement. Priority remains open.

[Row.lean](Row.lean) checks the scalar tie consequence, selection from a weighted deficit, and the finite support estimate. The geometry, interpolation and counting are manual. Direct use of bits, terminal tests accepting these ties, implicit high-degree maps and other certificates of cut signs remain possible. In particular (1) does not price the unrestricted separator.
