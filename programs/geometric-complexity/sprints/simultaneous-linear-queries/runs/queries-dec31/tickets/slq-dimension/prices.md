# A limit on a planar tensor test for the joint output

**DIMENSION · prior comparison and author obstruction.** [Choi, Sections 3–4, especially (2)](https://zenodo.org/records/25466113/files/linear-data-structures-rectangle-prices.pdf?download=1#page=3) uses two copies of a scalar query label to charge the number of stored forms and their usages with different exponents. [The preprint](https://aixiv.online/abs/2612.08148) is conditional on two external price theorems. Its Theorem 2 uses a tensor power of a two-basis family. Its scalar target does not price a common set for all outputs.

Here we try the same usage inequality with an entire output vector at one label site. It **cannot force more than $u$ probes using two label sites**, even given the exact value of the test tensor. For any finite number of planar label sites, the analogous comparison cannot force more than $`u^{6/5}`$ probes at cubic storage. Both are below the minimum sprint milestone. The proof uses only elementary geometry and the explicitly specified rules of the test. It does not require any particular spectral point to exist.

## The extension being tested

Fix $m$ queries $`a_j`$ in the [full model](../../../../SPRINT.md). Put a site $O$ at the origin and duplicate the index $j$ on a finite set $B$ of at least two distinct sites away from $O$. At one designated site $`q\in B`$ also place the output index. Put the matrix space at $O$. Consider

```math
 X=\sum_{j=1}^m\sum_{\ell=1}^u
 (a_j\otimes e_\ell)_O\otimes
 \left(\bigotimes_{z\in B} (e_j)_z\right)
 \otimes(e_\ell)_q .
```

Let $`b,d`$ denote the half-perimeters of the convex hulls of $B$ and $`B\cup\{O\}`$ respectively. A segment has half-perimeter its length. Put $`p=b/d`$. Use any value $V$ satisfying the following rules on this placement.

* It is subadditive for ordinary sums and submultiplicative for tensor products grouped by site.
* Linear maps at a single site cannot increase it. Extra trivial factors are free.
* A shared label of size $h$ on any subset of the sites has value at most $`h^{f/d}`$ where $f$ is that subset's half-perimeter. In particular, the label at two sites is $`\sum_{i=1}^h e_i\otimes e_i`$ and $f$ is their distance.

Let $`n_i`$ be the number of lists containing reading $i$. In the tensor coming from that reading, place $`D_i`$ at $O$ and supply the $`n_i`$ labels on $B$. A local map at $q$ appends the decoder vector for that label and reading. Skip unused readings. Thus for average list length $s$, counting a reading only once per list,

```math
 V(X)\le\sum_{i:n_i\gt0} n_i^p\le (u^3)^{1-p}(ms)^p . \qquad (1)
```

The second step pads by zeros and uses concavity. This is the direct analogue of Choi's usage bound. The coefficients may be arbitrary reals. One may extend the field if needed, since this uses only identities.

## A cheaper description of the same target

Let $`r,R`$ be the nearest and farthest distances from $O$ to $B$. Start with the common $m$-label on $B$. Add a shared label of size $u$ between a nearest site and $O$, and one of size $u$ between $O$ and $q$. At the nearest site contract the first new label against $`a_j`$, keeping the label $j$. Explicitly the map takes $`e_j\otimes e_i`$ to $`(a_j)_i e_j`$. The result is exactly $X$. This works even when the nearest site is $q$. Consequently

```math
 V(X)\le m^p u^{(r+R)/d}. \qquad (2)
```

For two sites $`r+R=2d-b`$, so (2) is at most $`(u^2)^{1-p}(mu)^p`$. Even with only quadratic storage the right side of (1) with that storage and $`s=u`$ suffices. This works on either triangle separately, so multiplying the two bounds cannot repair the problem.

For general $B$ we show

```math
 r+R\le 3(d-b)+\frac65 b. \qquad (3)
```

Thus (2) is at most $`(u^3)^{1-p}(m u^{6/5})^p`$. Any valid lower estimate for $`V(X)`$ is compatible with this right side of (1). The estimate is an upper bound on what can be **forced by comparison**, with no claim of a decoder at this cost.

## Geometry of (3)

For a convex polygon the integral of its projection width over a half-turn equals its perimeter. Indeed in each direction, summing the absolute projected lengths around the boundary gives twice the width. Each edge integrates to twice its length. The same argument applies to a segment traversed in both directions. This proves monotonicity of half-perimeter under inclusion.

Take a farthest site $Q$. It is a hull vertex by strict convexity of squared distance.

**Interior or boundary.** Suppose $O$ belongs to the hull of $B$. Then $`b=d`$. For a segment the conclusion follows from the two endpoints. Otherwise triangulate in a fan from $Q$ and take a triangle $`QAB'`$ containing $O$. Move $`A,B'`$ inward on their rays from $O$ to radius $r$. The new triangle remains inside the old one and still contains $O$, since one can rescale the nonnegative coefficients expressing zero and renormalize. Denote the angles of the two new rays on either side of the direction opposite $Q$ by $`\theta,\psi`$, with $`\theta+\psi=2\alpha\le\pi`$. Such a choice is possible because the cone of the rays contains the opposite direction, or the rays are antipodal. Projection onto the direction of $Q$ bounds the sum of distances to $Q$ below by

```math
 2R+r(\cos\theta+\cos\psi)\ge 2R+2r\cos^2\alpha .
```

The third side has length $`2r\sin\alpha`$. Since $`\cos^2\alpha+\sin\alpha\ge1`$, we have $`d\ge R+r`$.

**Exterior.** Now the sites lie in an angular interval of minimal length $`2\alpha\lt\pi`$. Use the outermost points on the extreme rays and $Q$. Write $`\theta,\psi`$ for the two offsets from the direction of $Q$, summing to $`2\alpha`$. If all sites are on the same ray then $`d=R`$, $`d-b=r`$ and (3) follows. Otherwise the tour from $O$ via one extreme, $Q$ and the other extreme back to $O$ is in hull order for these points, with repetitions allowed. Indeed the extreme points and $O$ are on the two supporting rays and $Q$ is farthest. Projecting the two sides adjacent to $Q$ along its direction shows

```math
 2d\ge 2R+r(2-\cos\theta-\cos\psi)
     \ge 2R+2r(1-\cos\alpha).
```

For a direction at angle $`\phi`$ from the angular bisector, with $`|\phi|\le\pi/2-\alpha`$, all the sites have projection at least $`r\cos(\alpha+|\phi|)`$. Including $O$ adds at least this much width. Integrating gives

```math
 d-b\ge r\int_0^{\pi/2-\alpha}\cos(\alpha+\phi)\,d\phi
 =r(1-\sin\alpha).
```

We have $`r+R\le d+r\cos\alpha`$ and $`d\ge r(2-\cos\alpha)`$. By $`6\cos\alpha+9\sin\alpha\le\sqrt{117}\lt11`$ these estimates give

```math
 5r\cos\alpha \le d+9(d-b),
```

which proves (3).

**Stress test.** One cannot just use $`r+R\le 3d-2b`$ to extend the linear ceiling. Take sites $`(3,4),(3,-4),(20,0)`$. Then $`d=5+\sqrt{305}`$, $`b=4+\sqrt{305}`$ and $`3d-2b=7+\sqrt{305}\lt25=r+R`$. This challenges only that geometric estimate.

This hand proof concerns the displayed placement, with a single output site and copies of one label. It allows arbitrary numbers of distinct queries, even the full grid. It does not rule out different tensor encodings or finer inequalities that keep the list identities lost in (1). No general result on planar spectral prices or priority is asserted.
