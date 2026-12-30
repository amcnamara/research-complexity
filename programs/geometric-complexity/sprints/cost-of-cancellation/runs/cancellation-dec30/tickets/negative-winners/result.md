# How many negative vertices can win on every wall?

**FAN · candidate for faces.** Two conclusions survive changing both terms of $`C_n+Q=R`$. A single negative lift gives a better worst-case exponent than the golden-ratio estimate. But even minimizing over all walls need not remove **one vertex** from a given extension's count.

Use $`D=n(n+1)/2`$, $a$ negative and $b$ positive inequalities, real coefficients, free equations, arbitrary affine readouts and binary logs. Count projected negative vertices uniquely winning somewhere on the open wall of an edge $e$, including the entire original fiber at each such price. Call this count $`J_e`$. The negative statements require no positive hypothesis. For the positive consequences assume a simple bounded positive extension, or at most $`2^{O(D)}`$ active basis cones per relevant witnessing edge in the same lift as in [the supervisor's wall bound](../../reports/2026-12-30-060827-wall-cost.md) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc`.

## What changes

1. **One budget.** [Complementary dimensions](polarity.md) give, for $`\gamma=\tfrac14\log(27/4)`$,

```math
 \log J_e\le\gamma a+\tfrac D2\log(1+a/D)+O(D),\qquad
 b\ge\Omega\left(\frac{D^2}{1+a/D}\,2^{-2\gamma a/D}\right).
```

At the old critical budget $`a\le D\log D/(2\log\varphi)+O(D)`$, $`\varphi=(1+\sqrt5)/2`$, this gives $`b=\Omega(D^{2-\gamma/\log\varphi}/\log D)`$ with exponent $`1.007951\ldots`$. [Counting all tied faces](ties.md) preserves the upper exponent. If one wall's visible vertices occupy each projected facet at most $`2^{O(D)}`$ times, remove the factor $`1+a/D`$ in the denominator.

2. **One price.** [Localize within the original wall](local.md) near a price exposing the edge joined with $`C_{n-2}`$. If the negative lift's exposed preimage has $`O(D/\log D)`$ kernel directions after lineality removal, then $`b(a+D)=\Omega(D^3)`$. At $`a\le D\log D/(2\gamma)+O(D\log\log D)`$, a near-linear $`b\le D(\log D)^{O(1)}`$ requires the kernel on **each** such preimage to have dimension $`a/2+O(D\log\log D)`$.

3. **Simultaneous adverse tests.** The [five price features](shadows.md) put every vertex of any shadow of dimension at most $`D-5`$ on every wall. An open set of full-rank maps of a simple deformed cube realizes all its $`2^m`$ vertices on every wall with $2m$ inequalities. Even if we minimize local counts over all switched two-selector joins, [products across pairs of groups](packing.md) preserve the supremal per-row exponent for arbitrary shadows along sequences with $`a\sim cD\log D`$. Both tests allow additional common summands.

### Sufficient scales for the stretch bound

Each entry suffices for $`b\ge D^{3/2}/(\log D)^{O(1)}`$ under the positive premise above. In the first three rows allow an additive $`O(D\log\log D)`$ in the indicated budget.

| Test on the negative term | Allowed leading budget |
|---|---|
| [Total lift vertices](../count-prior/lifts.md), prior | $`a\le (4\log\varphi)^{-1}D\log D`$, coefficient $`0.360105\ldots`$ |
| Arbitrary lift, coupled count | $`a\le (4\gamma)^{-1}D\log D`$, coefficient $`0.362991\ldots`$ |
| A combinatorial cube extension | $`a\le \tfrac12 D\log D`$ |
| Local kernel of dimension $`O(D/\log D)`$ | $`a\le D^{3/2}(\log D)^{O(1)}`$ |

## Sharpness for a cube extension

For an extension combinatorially a cube, the trivial upper bound $`\log J_e\le\lfloor a/2\rfloor`$ gives $`b=\Omega(D^2 2^{-a/D})`$ and the third row. Even for the local minimum in [equation (14)](packing.md#one-negative-polytope), that log upper bound is attainable to within $`O_f(n+a/n)`$ for $`a\ge2D`$ and fixed $f$. In particular the loss is $`o(D)`$ if $`a=O(D\log D)`$.

To see this, partition $`3g`$ bits into triples for $`g=\lfloor n/3\rfloor\ge f+2`$. Put $`p=\binom g2`$ and $`d_0=D-9p=O(n)`$. Use one box of dimension $`d_0`$ for all unused coordinates, including the spare labels. Distribute $`M=\lfloor a/2\rfloor-d_0`$ dimensions as evenly as possible among the $p$ group pairs. Each gets $`m_i\ge9`$ dimensions since $`M\ge9p`$. Use the planar shadow of the simple deformed $`m_i`$-cube on each pair, with the price-feature annihilation in (14).

Before adding the box, every tuple of lift vertices is strictly selected on each wall, since each individual planar image preserves all lift vertices distinctly. Fix one strict price per tuple and wall. Perturb the maps **within their respective nine pair coordinates** to rank nine. This is possible by a nonzero minor in the space of each map, preserving all finitely many strict witnesses at once. Now the box completes the rank to $D$. A price with at most $f$ pinned cut labels still vanishes on the whole support of every unaffected block. Any tuple there can be extended arbitrarily to a full tuple, so the fixed price for that tuple selects the desired part strictly. Refine on the other winning summands as in (14), preserving all projected ties. The product is combinatorially a cube, with $`2\lfloor a/2\rfloor`$ inequalities. At most $`f(g-1)`$ blocks are affected, so

```math
 \min_{e,w}\log J_e(w)
 \ \ge\ M-f(g-1)\lceil M/p\rceil
 \ =\ \lfloor a/2\rfloor-O_f(n+a/n).
```

Thus at $`a=D\log(D/\log D)+O(D)`$, even the minimum over the standard joins can be too large for the cardinality estimate alone to force $`b=\omega(D\log D)`$. At $`a=\tfrac12 D\log D+\omega(D\log\log D)`$ in the same order of budget it can be too large to force the stretch bound by that estimate. These are limits of the count. They give no cheap positive lift.

## First gap and next decision

The [incidence review](../check-incidence/review.md) at `284975aebb9755f68ebe889f6e1a7004b269d9bd` covers the earlier projection bijection and incidence result. The larger face input uses [overlapping orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e`. The present negative bounds and controls are author deductions, without independent review.

There is no reason yet for a redesigned negative lift to have few hidden directions on a standard join. The extremal rate in (15) is only bracketed between $`1/2`$ and $`\gamma`$. A distinct test is to impose signed relations on disjoint pairs of **all** cut labels first, as allowed in [the block restriction](../shallow-image/blocks.md) at `4fb0c1f3ce447158382aca48a71d56ee2f2c2d13`, then apply a localized wall test on the retained correlation coordinates. Test whether some such price forces the hidden dimension in (10) for the given lift. The all-join construction leaves no conclusion for that choice. No deletion cost is inferred from cheap common factors. These results charge ordinary inequalities only, make no sum of physical maximum counts across restrictions, and give no unrestricted positive or class separation.

See [verification and prior coverage](coverage.md) for the proof dependencies, checks, versions and limits of the search.
