# A cheap plane whose limiting sector sums are expensive

**Adverse theorem.** On the [full fractional box](payments.md) let $d=pq-2\ge1$, choose an integer $b\ge1$ and put $m=d+b$. For all resolutions there are witnesses with one fixed plane, two different divergence scales, and width at most

```math
 r_0=2tpq+pq+t(p+q)+2+4m+4 .                                         \qquad (12)
```

There are at least $`2^m`$ exposed sectors. Keep their local limiting additions and require the [sum of local supports](sectors.md#cost-of-one-recombination), even only on the slice where prices annihilate the plane. Then the two [joint costs](sharing.md) obey

```math
 L\ge d\log_2(2^b+1),\qquad J\ge 2^{m-1}.                             \qquad (13)
```

The first bound applies to **any** one positive lift with this total support there, including arbitrary preimages and complete redesign away from the slice. The second applies to joint multipliers, or equivalently the affine transport of the lifted product. It is sharp up to an absolute factor when $tpq=O(m)$. Both bounds survive translation and separate positive rescaling of each retained addition and arbitrary choice of compatible local outers. These bounds concern the specified heights.

For $t=1$, $p=q$ growing and $b=d$, the original width is $O(D)$, while (13) is quadratic and exponential in $D$ respectively. For balanced growing $t,p,q$ take $b=tpq$ to get $`r_0=O(n^3)`$ and a necessary sum cost of order at least $`n^5`$. In both cases discarding the entire supplied addition leaves the ordinary bound $2tpq+pq+t(p+q)+2$. Thus even a loss forced on **every** joint lift keeping the sum can disappear after a change of addition. This rules out a universal constant-cost proof via those sums. It does not refute the proposed reduction under arbitrary redesign.

## A small lift with different residual segments

Use all the independent weight coordinates, writing their centered evaluations as

```math
 (\xi_1,\ldots,\xi_d,\alpha,\beta)=
 \left((X_{aj}-\lambda)/\delta\right)_{aj}
```

in some fixed order. At scale $\lambda=1$ these range over the full unit cube with signs. Write $a,c\in U$ for the vectors evaluating to $\alpha,\beta$. Take $`E=\mathrm{span}\{a,c\}`$. Only the two weight evaluations appear in this plane, so the [payment hypothesis (5)](payments.md) fails. The annihilator slice contains an affine copy of $`[-1,1]^d`$ by setting $\alpha=\beta=0$ and using even payments.

Take $`\epsilon=1/(8(d+1)2^b)`$, $`z_0=0`$ and the triangular polytope

```math
 P_m=\{z:\epsilon z_{i-1}\le z_i\le1-\epsilon z_{i-1},\ 1\le i\le m\}.
```

This uses [Gärtner, Helbling, Ota and Takahashi, v1, Definition 5 and Lemma 12](https://arxiv.org/pdf/1308.2495v1#page=6) and the [parabolic readout](../negative-winners/shadows.md#producing-the-vertices) at `d9683e56eef3fdfbee96a6a52d56f30192899aff`. The latter used $\epsilon=1/4$. Here the smaller value gives simultaneous control of the other readouts.

There are $`2^m`$ vertices $z(\sigma)$, one bound chosen per coordinate by the bit $`\sigma_i`$. Each interval has positive length and all coordinates belong to $[0,1]$. Fewer active bounds cannot fix a vertex, while one per coordinate fixes it by triangular independence. Moreover $`|z_i-\sigma_i|\le\epsilon`$ and the last coordinate determines the vertex by reversing the disjoint branches. Set

```math
 H_0=0,\qquad H_i=\epsilon^2 H_{i-1}+z_i-\epsilon z_{i-1},\qquad
 V(z)=z_m a+H_m c .
```

At either endpoint $`z_i^2-z_i=\epsilon^2 z_{i-1}^2-\epsilon z_{i-1}`$, so $`H_i=z_i^2`$ at vertices. At planar prices proportional to $(2s,-1)$ the exposed vertex maximizes $`s^2-(z_m-s)^2`$. Every vertex wins strictly for some $s\gt0$, including the zero vertex by taking $s$ small. Scaling the price places it inside the two allowed weight intervals.

Let $B(z)\in U$ be the vector specified by the linear readout

```math
 w\cdot B(z)=\sum_{i=1}^d z_i\xi_i-\lambda\tau(z),\qquad
 \tau(z)=\sum_{j=1}^b 2^{-j}z_{d+j}.
```

At resolution parameter $K\to\infty$ use

```math
 Q_K=K^2[-a,0]+
 \mathrm{conv}\big((KV+B)(P_m)\cup(KV-B)(P_m)\big).                    \qquad (14)
```

Distance to the fixed plane is bounded at fixed size by $`\max_{z\in P_m}\|B(z)\|`$. Two copies of the triangular inequalities, homogenized with nonnegative masses summing to one, describe the convex hull by adding the two image points. Zero mass forces zero coordinates recursively. The segment adds two inequalities. Thus the total lift size of (14) is at most $4m+4$. Add the ordinary loss factors, two payments per edge and selector for the one-selector words and [the remaining products](payments.md#pullback-and-one-simultaneous-column) for all other counts. A fixed feasible lift per translation and optimal duals for its support supply the added deficits on the whole box. This proves (12), even before restriction to nets.

## What the limiting heights must retain

Where $\alpha\gt0$, the first segment chooses zero with a gap of order $`K^2`$. Inside a strict shadow sector the second choice has gaps of order $K$ against other base vertices. The two labels at the chosen vertex differ by a bounded vector. Consequently on the strict sector the support, after subtracting the linear evaluation of $KV(z)$, is eventually

```math
 |w\cdot B(z)|.
```

The same conclusion holds along any converging menu rows whose limit is in that strict sector. All $`2^m`$ sectors occur with $\alpha\gt0$ by the preceding exposure argument. At $\alpha\lt0$ the fast endpoint changes. It only subdivides the fan by one line. With vertex labels there are at most $`2^m+2`$ sectors in all. Normalizing only by the largest diameter would have lost the entire second fan.

Restriction to a support-preserving list of translations cannot change these local heights. For each strict sector, the equality on approximating rows fixes the limiting support up to the linear translation used to center the cluster. Equivalently one can keep all the displayed vertex labels and obtain the segment $[-B(z),B(z)]$ directly. At a price with $\alpha=\beta=0$ take the limit from this strict sector keeping all $`\xi_i`$ fixed and using even payments. By continuity **each** local height on this affine cube is therefore

```math
 \left|\sum_{i=1}^d z_i\xi_i-\tau(z)\right|                            \qquad (15)
```

up to an affine function. More explicitly, in any compressed list an eventual maximizing point for a fixed interior direction has to belong to the exposed endpoint pair or their segment. Distinct base vertices have diverging separation, so distinct strict sectors in this half-plane cannot share a bounded class. Centering by such an optimizer shifts (15) only by an affine term after taking a bounded subsequence. The actual finite support on the slice takes a maximum over the labels. The recombination in (4) instead retains the **sum** of the local heights there, since all branches are tied.

## Counting the necessary inequalities on one lift

For each $i$ choose the vertices whose first $d$ bits are the $i$th unit vector, with suffix representing $`j\in\{0,\ldots,2^b-1\}`$ in binary, most significant bit first. On the cube, the quantity inside (15) differs from $`\xi_i-j/2^b`$ by at most $(d+1)\epsilon$. Test all points

```math
 \xi_i=(k_i-1/2)/2^b,\qquad 0\le k_i\le2^b,\quad k_i\text{ integral}.
```

The error is strictly smaller than half the grid spacing. Any two distinct grid points give opposite strict signs in at least one of the selected forms. Its absolute value is strictly convex **between these two points at the midpoint** in the sense of a strict midpoint inequality. All other summands are convex. Adding affine functions, other convex supports or multiplying each displayed absolute value by its own positive constant preserves this strict inequality for the sum.

If a lifted optimizer were common to the two prices, the support would be affine between them. Thus the $`(2^b+1)^d`$ test prices expose distinct nonempty faces. A polyhedron with $l$ inequalities and free equations has at most $`2^l`$ nonempty faces by the tight sets at relative interior points. LP attainment holds also for unbounded fibers. This proves the first part of (13) without specifying any individual multipliers or preimages.

## Simultaneous multipliers cost exponentially more than the input

Retain just vertices with first bit one. Their first coordinate equals one, and $0\le\tau\lt1$. The zero hyperplane inside (15) therefore meets the open cube at $(\tau,0,\ldots,0)$. These hyperplanes are pairwise distinct. Normalization of the first coordinate forces identical prefix coordinates for coincident hyperplanes, hence identical prefix bits. Different suffixes give different thresholds since each is within $\epsilon$ of its binary value and $`2\epsilon\lt2^{-b}`$.

Absolute values of affine forms with these hyperplanes are linearly independent modulo affine functions. Cross each hyperplane in the open cube at a point on no other one. The only jump of directional slope there comes from its own summand, forcing its coefficient to vanish in any affine combination. This proves the second part of (13) by [the joint rank test](sharing.md#removing-the-affine-requirement). Translation and nonzero positive rescaling leave the argument intact.

For a matching upper order take a common bounded outer with the ordinary zero-addition width plus one bounding cut, and add the residual segment for each sector separately. These outers are exact even off their own patches on the box. The common part uses the same multipliers, and each residual segment uses two more, so $`J\le 2tpq+pq+t(p+q)+3+2(2^m+2)`$. This upper bound uses the direct endpoint lists. No claim of a matching upper order for $L$ is needed.
