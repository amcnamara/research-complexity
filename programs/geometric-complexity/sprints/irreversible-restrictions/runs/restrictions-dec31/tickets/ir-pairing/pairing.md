# When two reweighted tables pay for a single circuit

**[Signed obligation](../../../../../../OBLIGATIONS.md) · one-child rule.** Start with the [same exposure and costs as (1)–(2)](rigidity.md#price-one-actual-child). Put $`s=M-N`$ including all changes so far. Use any nonnegative reweighting satisfying [the simultaneous test (11)](../ir-contraction/reweight.md#one-common-table-one-count) at `71f485bfa4c307030fe8b4e699ac855a0fdf1631`. The next test permits new orientations, orders, coefficients and pairings between the two systems. It requires no independence of the old hinges.

## Keep the same marked prices and vertices through the change

Write $`x_j^-,x_j^+`$ for the two **new** marked points, with $`c_j=x_j^+-x_j^-`$ the original target vertex for column $j$. Duplicates are allowed. At an old incident facet normal each marked point remains optimal because each original zero slack is preserved term by term. The normals incident to vertex $j$ of the old positive body generate its closed normal cone $`K_j`$. Hence throughout $`K_j`$ the two new points and $`c_j`$ are optimal for their respective bodies. These cones cover price space. The supports $`H^-,H^+`$ of the new hulls therefore satisfy $`H^+-H^-=h_n`$. Their affine slack tables are

```math
 S_j^\epsilon(w)=H^\epsilon(w)-w\cdot x_j^\epsilon,\qquad
 S_j^+(w)-S_j^-(w)=h_n(w)-w\cdot c_j .                            \qquad (6)
```

This justifies the all-price interpretation even if marked points merge or cease to be vertices. For arbitrary surviving factors originally specified only at the old facet normals, take a common simplicial subdivision of the old cones and interpolate multiplier columns linearly on each subcone. One can triangulate the fan by a common ordering of its rays. Alternatively subdivide by faces, assigning a new ray a nonnegative combination of the values on generators in its minimal face using the same coefficients as for that ray. Both sides use the same subdivision. Then (6) holds by linearity. The canonical multipliers already have this property before subdivision.

## Pair the multiplier columns

For $t$ proposed gates use $t$ pairs of multiplier columns $`L_i,U_i`$, now functions of price. Require them nonnegative, continuous, linear on each cone of one common refinement, with $`L_i U_i=0`$ **throughout** each cone. This can be checked on rays by requiring at least one of the two columns to vanish on *all* rays of each cone. Checking their product separately at each ray would allow both to be positive inside.

For each side ask for coefficients $`l_{ij}^\epsilon,u_{ij}^\epsilon`$ satisfying

```math
 S_j^\epsilon(w)=\sum_{i=1}^t
      \left(L_i(w)l_{ij}^\epsilon+U_i(w)u_{ij}^\epsilon\right).       \qquad (7)
```

One can use the surviving nonnegative products directly, merging equal multiplier columns and carrying their scalings into the slacks. A multiplier used on just one side has zero coefficients on the other. A fresh pair can even use two former upper columns. Extra factors, new pairings and a new factorization of (7) are allowed and counted. For a purely signed test one may instead use **only the difference** in (6), with arbitrary real coefficients $`l_{ij},u_{ij}`$ in (7). This frees any common support change. Fix all data before the price is given.

Choose an order, common signed $`a_{hi}`$ for $`h\lt i`$ and vectors $`v_i`$. Define the discrepancy functions

```math
 E_i(w)=U_i(w)-L_i(w)-w\cdot v_i-\sum_{h\lt i} a_{hi}U_h(w).       \qquad (8)
```

With $E=0$, (8) and complementarity compute both multiplier values with one physical maximum per pair. In general, supply a circuit of $b$ **additional** maxima providing the needed discrepancies. It may use raw prices, previous repairs and already computed pairs, in an acyclic order. Set

```math
 z_i=w\cdot v_i+\sum_{h\lt i}a_{hi}U_h+E_i,\qquad
 U_i=[z_i]_+,\qquad L_i=U_i-z_i .
```

Induction gives the specified columns at every price. At any **single fixed** column $j$, output $`w\cdot c_j`$ plus the table difference in (7). This uses one free signed linear output. The new size and loss obey

```math
             M'\le t+b,\qquad \Delta\ge s+(N-t)-b .                \qquad (9)
```

Any loss of sharing is paid. For example, if separate reconstructions take $`t_-,t_+`$ pairs and $h$ pairs are actually computed once for both, use $`t=t_-+t_+-h`$. Equality of the numbers of surviving rows alone earns no sharing. Every extra maximum used to reconstruct a function must be included, even if that function contributed no slack product. If the exact new bodies lose the common fan, we may still compute the difference and use **fresh** strict padding as in (2), with no extra gate. This last step can change both bodies again.

There is also a converse for the signed version with arbitrary refinement and refactorization. Any exact homogeneous signed child has a representation with $`E=0`$ and $t$ its physical gate count. Use (2), refine by the new common fan, and at each old target vertex $`c_j`$ take matched new endpoints at a generic price exposing that target vertex uniquely. The two new image points differ by $`c_j`$, since their supports differ by $`h_n`$. Subtract the two canonical slack expansions. This gives the signed version of (7) even if neither separately reweighted table is retained. Thus an obstruction to realizing the two new bodies separately need not obstruct the signed child.

## Compute the missing equations from the marked coordinates

Here is a sufficient algebraic reconstruction test for a proposed pairing. It can save having to synthesize any new nonlinear corrections. Write $`l_j^\epsilon`$ for the column of $t$ lower slacks. Seek constants $`b_i^\epsilon`$, translations $`p^\epsilon`$ and the **same** $`a,v`$ in (8) satisfying

```math
 l_{ij}^\epsilon+u_{ij}^\epsilon
       =b_i^\epsilon+\sum_{h\gt i}a_{ih}l_{hj}^\epsilon,\qquad
 x_j^\epsilon=p^\epsilon+\sum_i v_i l_{ij}^\epsilon .              \qquad (10)
```

For given slacks this is a linear system. In the signed version replace the points by $`c_j`$ and use a single signed table. Let $D$ be the span of all $`l_j^\epsilon-l_k^\epsilon`$ **within each side**, taken together, and put $`d=t-\dim D`$. For any solution of (10),

```math
 E(w)\in D^\perp \quad\text{for all }w .                            \qquad (11)
```

Indeed substitute the two equations of (10) into (7), exchange the triangular sums and collect coefficients of $`l_{ij}^\epsilon`$. This gives

```math
 E(w)\cdot l_j^\epsilon
   =\sum_i b_i^\epsilon U_i(w)+w\cdot p^\epsilon-H^\epsilon(w),
```

independent of $j$. This proof holds without any positivity on unmarked suffixes. Consequently full span forces the common triangular recurrence and a cost of at most $t$ outright. For deficient span (8) can be imposed on every ray as additional linear equations in the same unknowns. No general position of the projected columns is assumed.

If a discrepancy remains, at most $d$ scalar functions have to be supplied. Select coordinate functionals forming a basis on $`D^\perp`$ and compute the corresponding $`E_i`$ from raw prices. All others are fixed linear combinations. For example, if each of these is a linear term plus a signed multiple of a positive part of a raw form then $`b\le d`$. Verify such identities on a common refinement including the raw sign walls. In general the number of functions is **not** a bound on their cost.

A second implementation uses earlier pairs. Scan coordinates in order, selecting each coordinate functional independent of earlier ones on $`D^\perp`$. At such an index one may pay to supply the desired difference $`U_i-L_i`$ and subtract the known terms in (8). At other indices the earlier discrepancies suffice. If using old gates for the selected functions, count the union of all required computations, crediting a shared calculation only when it is truly available. Copies recomputed in an incompatible order cost again.

## Where direct restoration fails

Use the four-weight test of [equation (3)](rigidity.md#an-exact-test-for-the-kernel) with independent hinges and a trimmed graph. Suppose both endpoint weights of both systems have gone to zero at every index in $B$. For the remaining index set $R$ keep the old multiplier pairs even if some products have become zero. Equations (10) hold on $R$ with the restricted $a,v$, since all omitted lower slacks are zero. In order, (8) becomes exactly

```math
             E_i=\sum_{h\in B,\ h\lt i}a_{hi}r_h,\qquad i\in R.     \qquad (12)
```

Thus $`d\ge\mathrm{rank}(a_{B,R})`$ by independence. Worse, if the repairs just restore the original ancestor paths needed by a basis of these combinations, **all omitted gates return**. Every nonzero row of $`a_{B,R}`$ occurs in at least one basis combination. No terminal can be in $B$ since its width difference is its nonzero output coefficient. Each omitted gate therefore has a path through omitted gates to a first retained user, so is an ancestor of such a nonzero row. Using original paths to those rows alone costs at least $`|B|`$ omitted maxima. This is an exact failure of that restoration policy. It does not price alternative synthesis of the same functions.

## Endpoints and the record test

For a literal interval reconstruction one must check widths throughout both new systems. With $E=0$, equations (7), (10), nonnegative slacks, a common projection up to translation and strictly positive widths on every feasible suffix give that representation. Test widths backwards on all binary suffix corners, since the width is affine and extrema occur at endpoints. Arbitrary positive lower bounds can be made at least one by common coordinate scalings. For **direct fixing** in (3), a vanished lower slack fixes $`t_i=0`$ at the marked columns, a vanished upper slack fixes $`t_i=U_i`$. If all widths are nonnegative on every completed endpoint choice respecting those fixes, then substitution of the fixed endpoints preserves both supports. Indeed the restricted intervals extend on every suffix by backward induction, all marked points remain, and the original multiplier identity bounds the image by the new support on every price. Different fixes across sides may destroy sharing and must be charged by (9). Fixed **nonzero width** by itself does not fix an endpoint.

For a minimum at a strict record, (9) wins if

```math
              s+N-t-b\ \ge\ M(1-f(n)/f(m)).                        \qquad (13)
```

For example start from a reweighting deleting $z$ of the $`4N`$ terms. If the survivors can be regrouped into $t$ pairs leaving $`g=4t-(4N-z)`$ empty or extra positions (use this interpretation for one product per position, with splits charged as extra), then the left side is $`s+(z-g)/4-b`$. In general use $t$ itself after any merging. The kernel argument guarantees at least its dimension in deleted **rows** for some reweighting. It supplies neither a packing into matched pairs nor a bound on $b$. One needs them on that same child. For instance $`z-g-4b=\Omega(M)`$ and $`s\ge0`$ would give fixed fractional gain. Loss growing faster than $`kM/m`$ at each power's putative records suffices against every fixed degree.

[Pairing.lean](Pairing.lean) checks `matchEnds` for reconstruction by one maximum, `residual` for the marked column identity, and `fullSpan` for vanishing of the discrepancy under the span hypothesis. The common refinement, application to circuits, ancestry and cost arguments are by hand.
