# A test using disjoint windows

For irregular $s$ one can improve the [grid test](criterion.md#a-sufficient-condition-for-failure-without-regularity) by using the locations of the small values. Keep $s$ a nonnegative integer function computable in polynomial time on unary inputs. No monotonicity is assumed.

Write $`I_y=[y-s(y),y+s(y)]`$ for a closed interval on the integer line, allowing negative left endpoints. Let $`\pi_s(m,H)`$ be the maximum number of pairwise disjoint such intervals with centers $`m\le y\le H`$. Consider the condition

```math
\exists d\in\mathbb N_{\gt0}\ \exists\eta\gt0\quad
\pi_s(m,m^{2d})\ge m^\eta
\quad\text{for all sufficiently large powers of two }m.
```

**Conclusions.** This condition is necessary for the implication at every oracle. Its failure gives a sparse recursive counterexample, even with the prescribed setup in the [criterion](criterion.md). It exactly characterizes the existence of polynomially bounded, numerically separated time changes defined below. Under the regularity condition of the criterion, it also suffices for the all-oracle implication.

## From a small packing to a sparse grid

Work separately in each block $`[2^k,2^{k+1}]`$, using intervals centered in that block. Select the smallest right endpoint among remaining intervals and delete all intervals containing it. Repeat. Each subsequently selected interval starts strictly after the preceding endpoint. The selected intervals are disjoint, and the selected endpoints hit the whole family. This proves the matching and covering equality for intervals used here, a classical theorem of [Gallai, see Zerbib, Theorem 1.1](https://faculty.sites.iastate.edu/zerbib/files/inline-files/Topological_Methods_in_Combinatorics%20%2816%29.pdf#page=1).

Clamp each selected endpoint to the block, preserving its hits since the centers lie inside. Around each resulting point $a$ put $a$ and all points $`a\pm 2^j`$ for $`0\le j\le k`$ that belong to the block. Include the two block endpoints. The union over blocks gives a unary polynomial-time decidable $Z$, since testing membership requires only enumeration in the current block and polynomial-time integer comparisons.

Take a nongrid center $n$ hit by $a$. Then $`1\le |n-a|\le s(n)`$. On the side of $a$ containing $n$, the distance to $n$ lies strictly between two successive powers of two. Their difference is at most $`|n-a|`$. The corresponding bracket, truncated to the block if needed, surrounds $n$ and has both ends in $Z$. Thus the actual neighboring grid points satisfy the sufficient distance inequalities. Hitting the interval alone would supply only one point. The extra points give the required control on both sides.

Let $H=m^{2d}$ with $m$ a power of two. Each whole block between $m$ and $H$ has packing number at most $`\pi_s(m,H)`$. There are $`O_d(\log m)`$ blocks and at most $`O_d(\log m)`$ points per selected interval. Hence

```math
\pi_s(m,H)\le \#(Z\cap[m,H])
\le C_d (1+\log m)^2\pi_s(m,H).
```

Here $`C_d`$ is a constant depending only on $d$. The first inequality holds for **any** grid meeting the sufficient distance inequalities and including the dyadic endpoints. Each interval centered inside contains its center if that is a grid point, or the next grid point otherwise, always inside the range. Disjoint intervals need distinct points. In the upper bound endpoints shared with adjacent blocks cause no extra interior points.

If the displayed packing condition fails, use exponent $`\eta/2`$ in its negation and absorb the logarithmic factor. This gives the grid hypothesis for every $`d,\eta`$, proving the counterexample assertion.

## Exact numerical meaning

Allow a fixed finite family of strictly increasing integer first-time maps $`F_i`$ on nonnegative times, with nonnegative values. Suppose each sufficiently large original bound $n$ can be assigned one index $i$ and a positive query bound $`Q(n)`$ polynomially bounded in $n$, with

```math
F_i(n)\lt Q(n)-s(Q(n))\le Q(n)+s(Q(n))\lt F_i(n+1).
```

Then the packing condition holds. For $`m\le n\lt2m`$ some one index serves at least a constant fraction of the bounds. Its query windows are disjoint and have centers above $`F_i(n)\ge n\ge m`$ and at most $`m^{2d}`$ for some fixed $d$ and all large $m$. Thus failure of packing rules out even a finite menu of such numerical rescalings.

Conversely, suppose the packing condition holds. Starting with right endpoint zero, repeatedly choose a window whose left endpoint exceeds the previous right endpoint and whose right endpoint is least possible. Break ties by least center. Denote the resulting centers and right endpoints by $`c_j,r_j`$, indexed from zero. Each finite prefix of $b$ choices exists and has right endpoints polynomial in $b$. Indeed one can choose a sufficiently large power of two $`m=\mathrm{poly}(b+2)`$ with $`m^\eta\ge b+2`$. In a maximum packing with centers in $`[m,m^{2d}]`$ at most two disjoint intervals cross its ends. The remaining $b$ or more are contained in it. The greedy right endpoints are no larger term by term than those of any such ordered list, by induction.

Scan possible right endpoints upwards, testing centers from one through the endpoint. Thus the first $b$ choices are found in time polynomial in unary $b$, without knowing the packing constants. Put

```math
F(0)=0,\qquad F(n+1)=r_{2n+1},\qquad Q(n)=c_{2n}.
```

Skipping alternate windows supplies both strict inequalities. This proves the numerical characterization.

For regular windows, [the finite degree construction](criterion.md#a-finite-choice-of-delays) realizes the numbers needed in the positive direction whenever condition 2 there holds. If that condition fails, its wide intervals give a sparse grid and therefore failure of packing. Thus packing is equivalent to the all-oracle implication under that regularity assumption.

**Limit.** For unrestricted windows the numerical construction computes times in polynomial time on a separate input. A blank source must actually reach acceptance at the required time, counting its preparation and oracle writes. Computing $`F(t)`$ could itself take longer than $`F(t)`$ steps. Sufficiency for unrestricted windows would need a timing construction or another reduction. Neither requested window has this gap.
