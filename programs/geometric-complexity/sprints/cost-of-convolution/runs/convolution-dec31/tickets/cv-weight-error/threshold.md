# From a uniform membership error to a face charge

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** A sufficient tolerance for all groups, using just positive description size and dimension, is

```math
 \epsilon\le 2^{-(b+3)D},\qquad D\ge1 .
 \qquad (1)
```

Here $b$ counts the positive inequalities, even if there is no upper budget on the negative side. The more local bound (5) below uses the actual normal directions and face intervals. It can be much better than (1).

## The observation

Use the [fixed signed test (21)](../cv-translate/local.md) and [group costs (18)](../cv-translate/faces.md) at `00eb0698031175440f45d71683aa99e186926eb5`. One exact sum $`R=C+Q`$ of nonempty polytopes in $`\mathbb R^D`$ holds for every signed real price including all ties. Count $b$ and $a$ inequalities in real affine lifts $`U(A)=R`$, $`W(B)=Q`$, with free equations and possibly unbounded fibers. Choose $k$ actual negative rows, keeping **all** inequalities for feasibility. For each feasible sublist $I$ of these rows let $`B_I`$ be its nonempty common tight face, $`P_I=W(B_I)`$ and $`T_I=R+(-P_I)`$. Use the least face $`\tau(I)`$ of $Q$ containing $`P_I`$. The images $`P_I,T_I`$ are compact by polyhedral projection and boundedness.

Use one vector of real weights $`w_I`$, zero allowed. For each vertex $z$ of $C$ require

```math
 \left|\sum_I w_I 1_{T_I}(x)-1_C(x)\right|\le\epsilon
 \quad\text{throughout some open neighborhood of }z .
 \qquad (2)
```

All indicators are closed. There is no randomization or exception at boundaries. Neighborhoods and weights may depend on the presentation. The conclusions hold afresh after each redesign. Only (2) has error.

More locally fix a price $w$ and put $`F_0=Q^w`$, using superscripts for whole maximizing faces. It suffices to test all vertices of $`C^w`$ to get the conclusions on **all nonempty subfaces of $`F_0`$**. Taking $`w=0`$ gives the original statement. For any such subface $G$ fix a price $`u_G`$ exposing exactly $G$ and one vertex $`z_G`$ maximizing it on $C$, chosen in $`C^w`$. Indeed perturb $w$ slightly toward a price exposing $G$ on $`F_0`$, preserving strict losses on both polytopes.

Write $`m_F=\sum_{\tau(I)=F}w_I`$, $`s(G)=\sum_{F\le G}m_F`$ and $`N(F)`$ for the number of nonempty faces of $F$ including $F$. All sums over faces below omit the empty face.

## Price the passage to containment

Work in the $r$-dimensional direction space $V$ of $R$. Differences in $C$ and $Q$ are in $V$. Every $`T_I`$ contains $C$ and lies in its common ambient translate $`z_G+V`$. Outside that translate all indicators vanish. At $`z=z_G`$ a polyhedron containing $z$ locally agrees with $z$ plus its closed tangent cone, because inequalities strict there remain strict locally. By finiteness and rescaling, (2) implies the same error for the tangent indicators at **every** $`d\in V`$.

For each group choose $`q_F\in\mathrm{relint}\,F`$. The tangent cone of $`T_I`$ at $z$ for $`\tau(I)=F`$ is exactly the tangent cone of $R$ at $`z+q_F`$. In fact its polar with the nonpositive convention is

```math
 N_C(z)\cap N_Q(F)=N_R(z+q_F).
```

The two nonnegative support gaps for $`T_I`$ are $`h_C(u)-u(z)`$ and $`h_Q(u)-\min_{p\in P_I}u(p)`$. Their simultaneous vanishing gives the stated normal cone, and closed polyhedral cones equal their bipolars. In particular the only linear inequalities needed for these tangent indicators come from the relative facets of **one** polytope $R$.

For this $G$ let $`M_G`$ count the distinct hyperplanes perpendicular to normals of facets incident to the points $`z+q_F`$ for groups with nonzero weight, in $V$. Counting all facets of $R$ is safe. Let

```math
 B(L,j)=\sum_{i=0}^{\min(j,L)}2^i\binom Li,\qquad
 A_G=\begin{cases}
 1 & u_G|_V=0,\\[0pt]
 1+B(M_G+2(r-1),r-1)&u_G|_V\ne0.
 \end{cases}
 \qquad (3)
```

Then

```math
 |s(G)-1|\le A_G\epsilon .
 \qquad (4)
```

If the restriction vanishes, $`G=Q`$ and the origin test on the tangent cones suffices. Otherwise take the affine slice $`u_G(d)=1`$ in $V$. The target tangent misses it. A domain tangent misses it exactly when $`P_I\subseteq G`$, since a positive value can be scaled to one. Cut the slice by a sufficiently large closed box in affine coordinates of that slice, retaining a point of every nonempty intersection. In dimension zero the box is a point. The intersections with domain tangents are now empty or compact convex. Their compactly supported Euler integrals are zero or one. Subtracting the integral of the signed error on this box from the signed error at the origin gives $`s(G)-1`$.

The integral itself need not be bounded by $`\epsilon`$. Subdivide the slice by the indicated hyperplanes and the box walls. Keep cells inside the closed box including all ties. There are at most $`B(L,j)`$ cells of all dimensions for $L$ affine hyperplanes in dimension $j$. Indeed each new hyperplane adds two cells per old relatively open cell cut across its interior, and these cuts are distinct cells of the restricted arrangement. Uncut cells or cells contained in that hyperplane add nothing. This gives the binomial recurrence with initial value one, also for degeneracies. Every retained cell is a relatively open bounded polyhedron with Euler weight $`(-1)^{\dim}`$, and the error is constant on it. The triangle inequality proves (4). The number of actual retained cells can replace $B$ in (3). No Euler integral of a lift fiber was taken.

This is the finite slice argument behind [Lawrence, Theorem 16, p. 323](https://link.springer.com/content/pdf/10.1007/BF02187915.pdf#page=17) and the [exact local calculation](../cv-one-vertex/cone.md#polarizing-the-local-equality) at `5ff266b69bdede0f2c6b586213768de8e33ad682`, with the subdivision now charged explicitly. The bound concerns ordinary scalar errors on the primal memberships.

## Invert once

For each $`F\le F_0`$,

```math
 \left|m_F-(-1)^{\dim F}\right|
 \le \epsilon\sum_{G\le F} A_G .
 \qquad (5)
```

Indeed the Euler sum over nonempty subfaces of $G$ is one. The Möbius function of each interval $`[G,F]`$ is $`(-1)^{\dim F-\dim G}`$, by the face figure and the Euler relation, see [Jagadeesan–Durst v1, Theorems 18–19, pp. 6–7](https://arxiv.org/pdf/1410.5449v1#page=6). More explicitly, the interval is the face lattice of a section of the tangent cone of $F$ at a relative interior point of $G$, modulo the directions of $G$, with the bottom mapped to the empty face for $`G\lt F`$. Hence the alternating interval sum vanishes except on singleton intervals. Summing the errors $`s(G)-1`$ with these interval signs recovers the deviation of $`m_F`$, giving (5).

Thus $`\epsilon\sum_{G\le F_0} A_G\lt1`$ forces all these groups to have nonzero total. If that product is at most $`\eta\lt1`$, each group has the prescribed sign and magnitude at least $`1-\eta`$. Counting only the terms with $`P_I\subseteq F_0`$ and $`w_I\ne0`$, the number of such terms is at least $`N(F_0)`$, their total absolute weight is at least $`(1-\eta)N(F_0)`$, and the **union of rows appearing on those terms** has size at least $`\log_2 N(F_0)`$. For an error bound on the containment sums themselves one could take $`A_G=1`$. This last hypothesis is different from (2).

### Why the positive price suffices

A face of $R$ pulls back to a nonempty exposed face of $A$, and different faces have different pullbacks. Each is the intersection of the rows tight throughout the face, including the empty list for the whole lift. This is valid with unbounded fibers by the relative interior argument in [exits.md](../cv-translate/exits.md). Hence $`N(R)\le2^b`$. The face $`R^u`$ determines $`Q^u`$ as the set of all second components in decompositions of points of $`R^u`$ into $`C+Q`$. Thus $`N(Q)\le N(R)`$, and also $`N(Q)\le2^a`$ from its own lift.

For $`r\ge1`$, the number of relative facets of $R$ is at least $`r+1`$ by boundedness in its affine hull. Thus $`M_G+2(r-1)\le3\cdot2^b`$. Encode a signed subset of at most $j$ indices by its sorted list padded to length $j$ to get $`B(L,j)\le(2L+1)^j`$. Consequently

```math
 \sum_{G\le F_0} A_G \le
 2^b\left(1+2^{(b+3)(r-1)}\right)
 \le 2^{(b+3)r-2}.
 \qquad (6)
```

Condition (1) therefore gives $`\eta\le1/4`$ even with $D$ replaced by $r$ when $`r\ge1`$. For $`r=0`$ both summands are points and a single origin test gives the conclusion for every $`\epsilon\lt1`$.

## Consequences and limits

For the [local formulas result (2), (5)](../../reports/2027-01-01-local-formulas.md) at `8b681f296643928d71a6cb4b4748053c95b20bc0` take **one** vector. Its face count uses the fixed face $`C^w`$ selected before choosing the pair. Applying (5) here to that face gives the same single-vector count even if (2) is required just at its vertices. Specifically, for $`C=C_n`$, $`D=n(n+1)/2`$, $`b\le n^A`$ with fixed $A$, $`\ell=\lceil\log_2 n\rceil`$ and $`\ell^6\le M\le n/\ell`$, the published count implies

```math
 k\ge\log_2 N(Q^w)\ge D(\log_2 M-O_A(\log_2\ell))
 \quad\text{if }\epsilon\le 2^{-(n^A+3)D}.
```

At $`M=\lfloor n/\ell\rfloor`$ this is at least $`(1/2-o(1))D\log_2 D`$. The earlier count uses exact support faces, which remain unchanged here. Its proof is an author input. The smaller prescribed set of vertices and the single shared coefficient vector matter. A menu of different vectors would not supply a single approximate zeta system, and no robustness claim for such a menu is needed.

At any fixed $`\epsilon\lt1/2`$, thresholding the same observations at $`1/2`$ gives an exact rule on the membership bits in each required neighborhood, including boundary points. Thus the [independent local review](../cv-check-local/review.md) at `1c0b6e2ec8b9213e3f63281f16e74d74599ed9af` already implies $`k=\Omega_A(n^2/\log_2\log_2 n)`$ at a single vertex, whose augmented moment matrix has rank one. This consequence uses its established ordinary extension complexity input. It does not require (4) or give nonzero mass in every face group. At error $`1/2`$ the empty sublist alone with weight $`1/2`$ meets the tolerance for any correct pair, since its domain contains $C$.

The estimates apply to real coefficients. For integer weights the left error in (2) is integer, so any $`\epsilon\lt1`$ already gives exact local equality. No approximation of a support function or of either polytope has been used.

## Checks

[Threshold.lean](Threshold.lean) checks the signed cell estimate, finite inversion under the matrix identity, the absolute error propagation under that identity, and nonvanishing below unit deviation. The geometric slicing, cell count, interval premise, row accounting and applications are hand arguments. Run `python3 -B replay.py` from this directory with the checkout's Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The four reports use at most `propext`, `Classical.choice` and `Quot.sound` with `--trust=0`.
