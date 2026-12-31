# The price of inconsistent changes on one chosen policy

**DIMENSION · author necessary condition.** [Policy and notation](policy.md) · [Rank comparison in Lean](Relations.lean)

The following statement concerns **any** correction on the generic bank, even one chosen after seeing the entire dictionary. No independence of the chosen lists is required. Here $p$ is the mask dimension $`\lfloor ku/8\rfloor`$, and the correction space may be larger. Use $Z,C$ also for the maps sending label coefficients to the true and change matrices.

## A rank requirement on a passing list

Allow arbitrary fixed invertible row and output transformations and admissible assigned spaces. For every passing witness of size at most $`kh`$, with maximizing set $T$, we have

```math
 \dim C(\mathbb R^T)\ \ge\ \min(p,|T|)-15 . \qquad (10)
```

This estimate needs only that the corrected exterior columns of $T$ vanish modulo a single space of dimension at most $h$. In particular it does not require the actual rank loss to be attained by the old coefficients.

Indeed put $`j=\min(p,|T|)`$. Take any $j$ labels from $T$ and suppose $`j\ge16`$. The uncorrected alternating images in the quotient have rank at most $`\dim C(\mathbb R^T)`$ because they are negatives of the images of their changes. We claim rank at least $`j-15`$ simultaneously for every such set and quotient. As in [the simultaneous count](exact.md#spreading-the-alternatives), pull back the quotient by the row transformation. Record the relative output transformation and a basis of the pulled-back space using at most $`2u^2`$ real parameters. For a fixed quotient of dimension $n$ there are $`b_0=\binom n2\ge\binom{u-h}2`$ alternating coordinates. For these $j$ labels the $`b_0 j`$ entries form surjective affine coordinates on the masks over the enlarged field, by Vandermonde, invertible output mixing and surjectivity of alternating projection. Complete the coordinates to an affine basis.

A $`b_0\times j`$ matrix of rank at most $`j-16`$ saves at least

```math
 16(b_0-j+16)\ \gt\ 2u^2
```

parameters for large $u$, since $`p\le u^2/64`$. For rank $f$ record $f$ pivot columns and $f$ coefficients per other column. This costs $`f(b_0+j-f)`$ parameters. Hence the saved coordinates more than pay for all transformation and quotient parameters, contradicting joint algebraic independence of the original masks. This proves (10), also for the triangular overlap of [policy.md](policy.md).

Simultaneously, **outside one nonzero homogeneous equation of degree $`u^2`$**, every passing list has $`|T|\ge p`$ and therefore pays at least $`p-15`$ change dimensions. Indeed if $`|T|\lt p`$, then $`\dim U\le\lfloor(p-1)/k\rfloor\le u/8`$, and the pass implication places the query in that sum space after row transformation. With $`b_1=\lfloor u/8\rfloor`$, at most $`(b_1+1)u^{3b_1}`$ sums of at most $`b_1`$ assigned spaces need be covered. In degree $`u^2`$ the ratio of full to restricted dimensions exceeds $`u^{u-b_1}`$, as in [layers.md](layers.md#the-exceptional-union). Root counting bounds the excluded grid fraction by $`u^{-2}`$. This is a necessary charge, not a claim that the rest of the grid passes.

## Where the rank resides

Suppose merely that $u$ independent queries have each chosen one old decoder with residual rank at most $`\ell`$ under this correction. They need not pass. Together they define a linear right inverse $L$ to $Z$ on matrices by decomposing into the direct sum of their $`E_a`$. Then $`\mathrm{rank}(CL)\le u\ell`$. For any $T$ as above put $`J=\mathbb R^T+\mathrm{im}(L)`$. For each $`x\in\mathbb R^T`$,

```math
 Cx=C(x-LZx)+CLZx,\qquad x-LZx\in J\cap\ker Z .
```

By [`discrepancy`](Relations.lean) and (10),

```math
 \dim C(J\cap\ker Z)\ \ge\ \min(p,|T|)-15-u\ell .
```

Thus when $`\ell=o(k)`$ a passing list with $`|T|\ge p`$ needs nearly $p$ dimensions of disagreement on **zero relations** using only that list and the fixed comparison decoders. These relations need not be supported on a single admissible list. A low rank hypothesis on each selected decoder provides no corresponding upper bound on the left. If the changes descend to one ambient linear map, the left side vanishes.

In [the passing construction](policy.md) all $p$ cleanup readings belong to the maximizing set of each designated nonzero table query. They already give change rank $p$. Moreover the coordinate tables span the entire signal space, and the cleanup offsets span $H$. Thus any signal matrix $`X\in H`$ can be canceled by offsets to produce a true zero relation. Its correction is $`X+F(RX)`$. Take a sufficiently small nonzero scalar multiple of $F$ if necessary so that $`I+FR`$ is invertible on $H$ by continuity of the determinant at zero. This preserves all required injectivities. Consequently $`C(\ker Z)=H`$, even with arbitrarily small allowed **positive integer** loss such as one. With plain erasure the same equality holds at loss zero. This is the direct escape from an attempted ambient-map obstruction.

## Keeping the side fixed at the exact cap

The rank requirement can also be tested on a masked transfer of an arbitrary dictionary at the **same** side, without the extra tables of the positive example. Suppose a $`u^3`$-label dictionary serves a fraction $`\delta\ge u^{-k/64}`$ of the grid with one list per query at cost $`s\le ku/32`$. Then a dictionary of the same cap with the above generic bank covers the entire grid at cost at most $`4s+au+p\le kh`$, where $`a=\lceil k/32\rceil`$.

Here are the losses in this amplification. Pad first and delete $`z=p+au\le ku/5`$ uniformly random labels. Each selected list survives with probability at least $`(1-2s/u^3)^z\ge\exp(-4zs/u^3)\ge\exp(-k/320)`$ for large $u$. Fix a deletion preserving a fraction at least $`\delta\exp(-k/320)\gt(e/u)^{a+1}`$. Use [the earlier packing proof](https://github.com/amcnamara/research-complexity/blob/048643d44f75d821aeab8025d7d38e65a9946549/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/density.md). Each digit in $`[0,u^2-1]^u`$ is a scalar times a difference of two retained queries plus a vector in the span of at most $a$ fixed directions. Otherwise $`a+1`$ enlargements by $u$ disjoint translates would exceed the box of side $`u^4+(a+1)u^3`$. Pay $`au`$ labels for the directions and use two digits, charging four lists. This leaves $p$ labels for cleanup. Mask every signal including those directions, then read the cleanup once. No adaptive observation of $W$ occurs.

This calculation separates the true density threshold from the polynomial exceptional fraction in (10). The $`u^{-2}`$ estimate concerns the branch with a small set $T$ of the pass test. It is not a density gap for queries without a passing witness.
