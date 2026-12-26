# Can rotating the counts save labels?

DEPEND · `cr-two-marks` · `reuse`. Hand proof for a restricted test and an unrestricted construction.

Write $A$ for the fair law on two blocks of $n$ spins, $i,j$ for the two counts of negative signs and $`X=(-1)^i,\ Y=(-1)^j`$. The target is

```math
 P=A(1+X/2)(1+Y/2).
```

A hidden label chooses one normalized visible quadratic Gibbs component on these spins. The list is chosen in advance with one set of label probabilities. Fields, pair strengths and interactions across blocks are unrestricted unless stated. Error is total variation on the entire word. We charge list length. There is no extra shared random seed or auxiliary site. No arithmetic, normalization or sampling costs are inferred.

## One list of linear size

Each fixed count pair is uniform under the conditional target. It is a single component in closure by the penalty $`-M((i-a)^2+(j-b)^2)`$ for fixed levels $a,b$ and $`M\to\infty`$. Keep $`|i-n/2|,|j-n/2|\le20\sqrt n`$. Since $`P/A\le9/4`$, Chebyshev and a union bound give omitted mass at most $`9/3200`$. Select with the renormalized joint masses, using $`O(n)`$ labels. The penalties can be made finite with total error below $`1/100`$ since each of finitely many conditional laws converges in TV. This is a single global label, even though it is convenient to index it by two integers.

## An imbalance test

Let $E$ denote the even-even cell and $`g=2{\bf1}_E-1`$. Then $`P(E)=9/16`$ and $`\mathbb E_P g=1/8`$. For a class of proposals suppose every strict superlevel set $S$ of a component density relative to $A$ satisfies

```math
 A(S\cap E)-A(S\setminus E)\le D. \qquad (1)
```

For a mixture $`Q=\sum_{\ell=1}^K w_\ell q_\ell`$ clip each summand to $`c_\ell=\min(w_\ell q_\ell,(9/4)A)`$. At any word where clipping occurs the sum still lies between $P$ and $Q$. Hence its unnormalized absolute error sums to at most $`2\,\mathrm{TV}(P,Q)`$. Integrating (1) over levels between zero and $`9/4`$ for each weighted density gives

```math
 1/8-2\,\mathrm{TV}(P,Q)\le\sum_{\ell=1}^K\sum_z g(z)c_\ell(z)\le (9/4)KD. \qquad (2)
```

This is the one-sided version of [clipping (3)](../cr-reuse/reuse.md#a-converse-that-allows-a-label-to-span-every-level) at `b0f7337e9629223424ad051c0fd9e5ed9b0be214`. An absolute discrepancy bound for this test would fail even on the entire cube. The inequality for finite mixtures extends to component limits by continuity.

## Convex superlevel sets in the two counts

Suppose the proposal density depends only on the count pair and every strict superlevel set is the integer points of a convex region. This includes arbitrary rotations, slopes, widths and translations of one or two squared linear count penalties, including singular negative semidefinite quadratic parts with fields linear in the counts. The components need not share axes. Then (1) holds with

```math
 D=b_n^2,\qquad b_n=2^{-n}\binom n{\lfloor n/2\rfloor}.
```

Indeed in any finite convex lattice region the number of even-even points exceeds the total number of other points by at most one. If any even-even points occur, order them lexicographically. Between each consecutive pair take the first lattice point after the first endpoint along the segment in the primitive integer direction. It lies strictly between them because the displacement is divisible by two. At least one of its coordinates is odd. Convexity keeps it in the region, and strict lexicographic betweenness makes the choices distinct across the gaps.

To recover the masses, write each of the two binomial mass functions as an integral of indicators of its superlevel intervals, over heights from zero to $`b_n`$. Their product gives an integral of rectangles. Intersect the convex region with each rectangle and use the unit imbalance there. Integrating proves the claim. Equations (1) and (2) now force $`K=\Omega(n)`$ at TV $`1/100`$, matching the construction within the stated class. The same argument permits separate predetermined spin flips per component, since the desired parities just change to one fixed residue class of the two rotated counts modulo two.

Arbitrary visible quadratic proposals need not be constant on count pairs. Permutation averaging each proposal would change its form or the price of the list. The lattice argument by itself gives no such reduction.
