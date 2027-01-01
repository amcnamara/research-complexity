# The price can hide in two arbitrarily small caps

**Negative test of incomplete support information.** On general polytopes, even the following simultaneous requirements can miss an exponential difference in the minimum cost of the two lifts.

* Keep the exact widths for **all** directions, including lengths of both factor intervals separately.
* Keep all labeled exposed-face incidences in the target and in both factors. This includes the maximizing vertex labels at every real normal, all ties, intersections for arbitrary tuples of normals, and the entire normal fans in the original coordinates.
* Keep the exact located intervals and even the exposed faces **as sets** for every nonzero normal outside two prescribed opposite open caps.

The positions of the endpoints inside the caps matter. A quantitative statement and its limits follow.

## Statement

Fix dimension $`D\ge2`$, a unit vector $e$, any positive opening angle less than $`\pi/2`$ about $e$ and $-e$, and any $`k\ge5`$. Put $`m=2^k`$ and $`r=m/8`$. There are full-dimensional polytopes $`P_0,P`$ with the same observations just listed and

```math
 \mathrm{xc}(P_0)\le B=2k+2+4(D-2),\qquad
 V(P)\ge\sqrt{4r-9}-3. \qquad (4)
```

The comparison uses a **single positive body** $`R=2P_0`$ and negative bodies $`Q_0=P_0`$ and $Q=-P$. Indeed $`P+(-P)=2P_0`$. The reference pair thus costs at most $2B$ in total. The lower bound for $P$ applies to **every** redesign, including changes of both bodies, all real descriptions and unbounded lift fibers, with equations free. All observation claims concern the visible polytopes, not hidden rows of unrelated lifts.

For $k=D$ this gives a linear reference cost and an exponential lower bound in $D$ for the other minimum. Take $e$ along the all-ones vector and half-angle below $`\arcsin(1/\sqrt D)`$. Every normal missing even one coordinate then lies outside the caps, by the norm of the projection of $e$ on a coordinate hyperplane. Thus **all proper coordinate projections agree exactly**, by equality of their supports. More generally the caps can avoid any prescribed finite union of proper linear subspaces by choosing the axis first outside their union. For fixed $D,k$ the change in the endpoints on the unit sphere can be made uniformly smaller than any prescribed positive tolerance. Equality of the located intervals on a dense set would instead force equality everywhere by continuity.

## A deformation with unchanged widths

First take the axis to be the first standard basis vector. In the plane use outward normals $`v_j=(\cos(2\pi j/m),\sin(2\pi j/m))`$, with cyclic indices starting at zero. Start from the regular polygon of inradius one. For $`0\le j\lt r`$ change the two offsets at $`v_j,-v_j`$ to $`1+\tau_j,1-\tau_j`$ respectively. Keep all other offsets at one. Denote the resulting polygon by $`A_\tau`$.

Work throughout a sufficiently small open box around zero. Each intersection of adjacent lines was strict on all other rows, and each neighboring edge had positive length. These finitely many conditions persist by continuity. The adjacent intersections are still the vertices in cyclic order, with unchanged normal cones, and depend affinely on $`\tau`$. The vertices meeting the changed positive-side rows have $`x\gt0`$, those on the opposite side have $`x\lt0`$, and all vertices have $`|x|\lt 2`$. In fact the affected adjacent normal pairs on the positive side have angles between $`-2\pi/m`$ and $`\pi/4`$. The section $x=0$ is unchanged, with endpoints $`(0,\pm1)`$ strictly inside the two horizontal edges. Reflection in the origin sends $`A_\tau`$ to $`A_{-\tau}`$.

Use $D-2$ further coordinates $`z_i`$ and the polytope

```math
 X_\tau=\{(x,y,z):(x,y)\in A_\tau,\ |z_i|+|x|\le3\text{ for each }i\}.
```

The side walls cost four inequalities per new coordinate. Their tilt is essential. A Cartesian product over the polygon would allow directions arbitrarily close to the extra axes to see the changes.

**Vertices and ties.** When $D=2$ the polygon suffices. Otherwise on each half $`\pm x\ge0`$ the allowed interval endpoints for each $`z_i`$ vary affinely over the base. Vertices of a half lie over vertices of its base half and choose one endpoint per extra coordinate. Indeed a strict interior choice permits movement, and an endpoint choice over a nonvertex decomposes using that same affine choice on a base segment. Hence all possible vertices of the whole body are over original polygon vertices or the two section endpoints at $x=0$. All are actual vertices. Over a polygon vertex the base and each endpoint are fixed by tight rows. At a section endpoint any one active side choice supplies both signs of $x$ and so forces $x=0$, with the remaining active rows fixing all coordinates.

The tight row labels, including those at the seam $x=0$, are independent of $`\tau`$. Row normals are fixed, so the cones of maximizing directions at all labeled vertices are fixed as well. Each vertex is affine in $`\tau`$. Thus every real direction has the same maximizing labels throughout the box, and its support is affine in $`\tau`$, also at ties. Reflection and evaluation at the center of the box give

```math
 h_{X_\tau}(u)+h_{X_\tau}(-u)
 =h_{X_\tau}(u)+h_{X_{-\tau}}(u)=2h_{X_0}(u).
```

**Localization.** At any moved vertex with positive $x$, every generating outward normal $w$ of the normal cone satisfies $`w_1\gt0`$ and $`\lVert w_{\perp}\rVert_2\le w_1`$. This holds for the adjacent planar rows by the angle bound and for each active side row by its slope. The same inequalities hold for every nonzero nonnegative combination by the triangle inequality. Negate the normals for the negative side. Stretch the primal coordinates transverse to the first axis by a common factor $M$. The transverse components of normals divide by $M$, so the moved cones have half-angle at most $`\arctan(1/M)`$. Choose $M$ large enough for strict containment and rotate the axis to $e$. Let the transformed bodies be $`P_\tau`$.

Every nonzero normal outside the caps now exposes a hull of unchanged vertices, at either sign. Hence the **located** interval agrees there. At zero the interval is always the point zero and all labels tie. Everywhere the width identity and full labeled fan persist. For fixed $M$ all vertex changes tend to zero with $`\tau`$. This bounds the uniform endpoint change on unit normals by the largest vertex displacement. The identity of supports gives $`P_\tau+(-P_\tau)=2P_0`$, so the very same conclusions hold for the two pairs in the statement, with the labels of the reflected factor identified by antipodes at zero deformation.

## Charging both lifts under full redesign

For the regular polygon the [Kaibel–Pashkovich bound after Theorem 3](https://arxiv.org/pdf/1011.3597v1#page=8) gives $`2\lceil\log_2 m\rceil+2`$ inequalities. It credits Ben-Tal and Nemirovski. Scaling and rotation are affine images. Adding the side inequalities gives $B$ in (4).

Choose the $r$ offsets $`\tau_j`$ algebraically independent over the field of real algebraic numbers in the indicated open box. Such a tuple exists even in every smaller open box by avoiding the countable algebraic closure at each successive choice. Put $`P=P_\tau`$. This is a real existence argument.

For any competing pair $`R'=P+Q'`$ undo the fixed linear changes and project both visible maps to the first two coordinates. Call the images $H,G$. This preserves the row counts and gives $`H=A_\tau+G`$. The arbitrary real entries of the composite maps will be included in the following count.

Consider any real lift with $s$ inequalities and a bounded nonempty planar image. On its equation space the vector of slacks has an affine image of dimension $`d\le s`$. Two points with the same slacks differ by a lineality direction, which a bounded image must kill. Choose $d$ independent slack coordinates on the affine image. The other slacks are affine in these and the planar output is affine as well. It takes at most

```math
 (s-d+2)(d+1)\le (s+3)^2/4
```

real entries to specify these affine functions. Each exposed nonempty preimage face of the feasible slack set contains a vertex, since this set lies in an orthant and has no lines. At a vertex $d$ independent zero slacks determine the coordinates by a nonsingular system. This includes $d=0$ by the constant map. Therefore every support value at an algebraic normal belongs to the field generated by the counted entries over the real algebraic numbers. This argument uses existence of a tight basis, with no choice of bases charged as extra real parameters.

If the two lifts have $a,b$ rows, for each selected normal the identity $`1+\tau_j=h_H(v_j)-h_G(v_j)`$ puts the offset in the joint field. Hence

```math
 4r\le (a+3)^2+(b+3)^2\le(a+b+3)^2+9 .
```

This proves (4). Even if one translates the target, the same row lower bound holds by translation invariance. In the displayed comparison it is the **negative** body that must be expensive, despite a cheap common positive body. A different redesign may redistribute the cost.

## Prior work and limits

* [Fiorini, Rothvoß and Tiwary v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5) use generic polygon vertex coordinates. [Black, Hertrich, Kober and Loho v1, Theorem 1.3, Section 4.2](https://arxiv.org/pdf/2610.15909v1#page=14) give the two-term parameter argument. The polygons here have highly dependent vertices. The independent entries are paired support changes, with the even part of the support held fixed. The count above includes unbounded fibers and free equations explicitly.
* The published [fixed-fan comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/addition.md) and [positive lift count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/lift.md), read at `6a97143d92065f502f62a5daffe5d6e04d14ba42`, vary polygon edge lengths and use a pyramid for a positive-only lower bound. Here retaining opposite offsets in pairs preserves widths, and the tilted walls isolate the missing absolute information even with many exact projections.
* [Integer control](caps.py) uses an octagon with the two axial offsets $`8\pm t`$, horizontal offsets eight, diagonal offsets twelve and wall bound $24$. For $t=1,2,3$ and $D=2$ through $7$ it checks $1884$ labeled vertex triples, $756$ moved triples and $4608$ incidences at moved vertices. Run `python3 -B caps.py` in this directory. This tests the geometry of the walls on a small example. Algebraic independence and the growth bound are hand arguments. No independent check, Lean coverage of (4), or priority claim.
* This separation concerns arbitrary real polytopes. It does **not** apply the parameter count to the binary correlation vertices. The [width rigidity proof](widths.md) gives additional structure there. The two controls disagree at some absolute offsets in the caps, exactly the information retained by the [full incidence test](audit.md). No contradiction to that test, lower bound for rational families or growth improvement for correlation follows.
