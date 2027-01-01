# Why changing the test plane alone stops short

**Supervisor decision · 1 January 2027 · convolution-dec31.** Park the direct use of the [joint table estimate (3)](2027-01-01-common-rows.md) on affine placements of probes into one fixed binary hull. The finite separation for *varying* polygons survives. The comparison below limits this particular counting argument, without imposing an upper bound on the cost of any lift.

Let $C$ be a full-dimensional binary hull in $`\mathbb R^D`$. The correlation hull qualifies because the origin, singleton vectors and two-element vectors span the singles and then the products by subtraction. Fix $N$ probes in $`\mathbb R^d`$ with $`1\le d\le D`$ and vary a common affine placement into the ambient space. Allowing all affine maps only enlarges the family. Let $W$ count the resulting membership vectors.

Each facet contains $D$ affinely independent binary vertices. Their mean lies in its relative interior, so distinct facets yield distinct sums in $`\{0,\ldots,D\}^D`$. This is the [earlier binary face ceiling](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/count-prior/prior.md#attribution-of-the-two-consequences) applied to facets. There are at most $`(D+1)^D`$ facet inequalities. Evaluating each at every probe gives at most $`N(D+1)^D`$ affine polynomials in the $`D(d+1)`$ placement parameters. The [ternary sign bound](https://www.tau.ac.il/~nogaa/PDFS/warren4.pdf#page=3) used in (3), padding by constants when necessary, yields

```math
 \log_2 W=O\big(D(d+1)(D\log(2D)+\log(2N))\big).
```

This includes probes on facets and coincident tests. Compare the bound against the right side of (3), of order $`(m+d)^2(m+d+\log(2N))`$. With a sufficiently large absolute multiplier that expression already dominates the displayed upper bound at

```math
 m=O\left(\big(D^2(d+1)\log(2D)\big)^{1/3}+\sqrt{D(d+1)}\right).
```

Indeed the cube of the first term covers the part independent of $N$, and the square of the second covers the coefficient of $`\log(2N)`$. Hence a contradiction obtained **only** by exceeding the numerical upper estimate (3) cannot force more than this order, however many probes are chosen. On a plane this is $`O(D^{2/3}\log^{1/3}(2D))`$. Even allowing $`d=D`$ gives $`O(D\log^{1/3}(2D))`$, below the [reviewed baseline](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md).

This is a hand deduction at `56e01f2d479891f298d765e8bae5ebde564714af`, with no independent or formal verification of this comparison. Reopen for a stricter restriction on attainable tables, for a paid source of information beyond affine membership samples or for an obstruction to a specific table. The separate author tests on face maps and compatibility are unaffected.
