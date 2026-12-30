# Simultaneous extraction at every planar scale

Use the model of [the two-end theorem](../single-direction/ends.md) at `d9683e56eef3fdfbee96a6a52d56f30192899aff`. At one fixed size let $W$ be a nonempty compact convex price set, $U=\mathrm{span}(W)$, and $C=\mathrm{conv}(X)$ the centered target projected to $U$, with $X$ finite, $0\in X$ and $`h_C=0`$ on $W$. Write $`h_T(w)=\max_{z\in T}w\cdot z`$ for the support of a nonempty polytope. A width $r$ witness is an addition $Q$ and nonnegative vectors of length $r$ satisfying

```math
 f(w)\cdot g(x+z)=h_Q(w)-w\cdot(x+z)
 \qquad(x\in X,\ z\in Q)                                               \qquad (1)
```

at every tested $w$. Columns are shared across prices, including ties and losing translations. Equal sums can always use one representative. Convex interpolation extends the columns to all $C+Q$. Orthogonal projection leaves evaluations unchanged. Equations are free, inequality slacks supply the individual factors, and no negative lift bound is assumed.

Suppose finite $`\eta_m`$-nets of $W$, $`\eta_m\to0`$, admit (1) with fixed $r$ and additions $`Q_m`$ inside a fixed finite distance of an affine plane. Everything may change with the net. Translate the additions so the planes are linear, which cancels out of (1). Take the planes in $U$ by projection. If their dimension is at most one on a subsequence apply the two-end theorem. Otherwise take a subsequence with the planes converging to a plane $E$ (for example, pass to convergent orthonormal frames). Write $p(w)$ for the restriction of the price to $E$, in any fixed basis.

**Extraction.** There are at most $`2^r`$ closed angular sectors in the plane of $p(w)$ whose inverse images cover $W$. On each of them the entire price family has width at most $r$. The parts used can be taken with disjoint open interiors and with nonempty strict price patches spanning $U$. A single closed ray of $p$ meeting $W$ outside the origin needs only one such witness, even if the ray is a sector boundary. *Every* sector witness includes the full slice $p=0$. Thus any fixed line through zero in the plane of $p$ costs at most $2r+2$ for both of its rays, with one common addition. Sector counts and coordinates below refer to one simultaneous extraction.

## Compare actual differences before taking a limit

For each support of a row factor occurring on a menu, retain an optimizer at one row with that support. Its zero-word column vanishes in every coordinate of the support. Thus it optimizes simultaneously on every row with that support. Restrict to the hull and repeat labels to obtain $`N=2^r`$ translations $`z_{mj}`$. This uses no bound on the number of original vertices. It is the compression of [the line proof](../single-direction/ends.md#reduce-the-labels-before-taking-limits).

Pass to a single subsequence on which every pair difference either converges or has norm tending to infinity with convergent unit direction. Bounded difference is an equivalence relation. For distinct classes $s,t$ let $`d_{st}`$ be the unit limit of the difference of a point in $s$ minus one in $t$. This direction belongs to $E$ by the transverse bound. Changing representatives adds a bounded term and has no effect on the limit. In particular $`d_{ts}=-d_{st}`$. Taking all pairs is essential when some divergence scales are negligible compared to others.

Consider the strict inequalities

```math
 w\cdot d_{st}\gt0 \qquad(t\ne s).                                    \qquad (2)
```

Keep $s$ if they hold somewhere in $W$. There is only one sector for each such class, by intersection of planar halfspaces. If there is a single class, take the entire plane. At prices off all comparison hyperplanes the comparisons eventually form the strict order of the class representatives and give a unique top class. These prices are dense in $W$ because no comparison vanishes throughout the spanning convex set. Thus the finitely many retained closed sectors cover $W$. For a retained class the closure of its strict price patch in $W$ is precisely the weak version of (2) inside $W$, by segments to a strict anchor. The same segments show that the patch spans $U$. A nonzero ray has constant weak comparisons, and the origin satisfies all of them.

Let $`J_s`$ be the labels of $s$ and center them at a fixed representative of that class. Write $`q_{mj}^s\to q_j^s`$ for their centered positions and $`Q_s`$ for the hull of the limits. For any strict $w$ and any approximating menu rows $`w_m\to w`$, the evaluation gap between a kept label and any label from $t\ne s$, divided by the norm of their difference, tends to $`w\cdot d_{st}\gt0`$. Therefore the discarded labels eventually all lose. This argument uses the individual divergence scales, with no uniform separation assumption on $w$.

For coordinate $k$ let $`c_{msk}`$ be the maximum of the original column entry over $`x\in X,j\in J_s`$. Divide these entries by $`c_{msk}`$ and multiply the corresponding row entry by it. Zero maxima give zero coordinates. Fix simultaneous limits of the finitely many normalized column lists **before** taking any row subsequence. At rows where some label in $s$ wins, every rescaled row coordinate is at most

```math
 \max_{w\in W}\|w\|\left(\max_{x\in X}\|x\|+
       2\sup_{m,j\in J_s}\|q_{mj}^s\|\right) .
```

Use nonnegativity and a column attaining one. For each strict price take a convergent subsequence of such rescaled rows. The finite support maximum passes to the limit in (1). For each boundary price use the same bound and the segment to a strict anchor to pass to the limit once more. The columns are fixed throughout. Interpolate to get (1) for all points of the hull. This treats the entire annihilator slice even if its actual finite optimizers are discarded in every retained sector.

## Cost of one recombination

For each retained $s$ let $`r_s`$ count the coordinates in the limiting factorization used with a positive product somewhere on its patch. Other coordinates may be dropped. With $k$ retained sectors the full width is at most

```math
 \sum_s(r_s+1)\le k(r+1).                                             \qquad (3)
```

Indeed the positive outer lift for $s$ has variables $a\in U,y\ge0$ and equations $`w\cdot a+f_s(w)\cdot y=h_{Q_s}(w)`$ on its closed patch. A finite basis of the augmented equations suffices. It contains $`C+Q_s`$ in projection by the columns. Bound the projection by one lower bound on the sum of the evaluations at a basis of prices in the patch, using the minimum over $`C+Q_s`$. Each evaluation already has an upper bound. This gives a polytope $`T_s`$ exact on that patch even with unbounded fibers. Use Minkowski sums to set

```math
 T=\sum_s T_s,\qquad
 Q=\mathrm{conv}\bigcup_s\left(Q_s+\sum_{t\ne s}T_t\right),\qquad
 h_T-h_Q=\min_s(h_{T_s}-h_{Q_s}).                                     \qquad (4)
```

The last equality follows by support addition and maximum. Each difference is nonnegative since $0\in C$. We have $C+Q\subseteq T$, with exact support at every tested price. Every applicable branch is exact at a tie. Choose one feasible lift per sum in the product lift. Optimal dual multipliers at a tested price dotted with its inequality slacks give (1), with no constant gap. The same formula on a subcollection covers the corresponding union of patches. If a single patch suffices use its original width. This proves the line-of-prices assertion as well.

[The normal cone criterion (17)–(18)](../dense-mixtures/walls.md) at the same pin gives another explanation. The normal cone of the exposed sum face is the intersection of the local normal cones, so the inclusion required at a price survives as soon as one summand supplies it. Formula (4) also specifies the common columns. Charging the copies in (3) is an upper bound. The number of sectors is not a lower bound after redesign.
