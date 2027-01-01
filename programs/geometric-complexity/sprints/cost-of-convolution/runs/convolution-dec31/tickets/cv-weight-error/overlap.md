# A sharp threshold when the target and negative image coincide

**Stronger bound under a fan hypothesis.** Keep [the exact model and the uniform error in (2)](threshold.md), with the same weights near every target vertex. Count all the nonempty faces including the whole polytope. Write $`\sigma(H)=(-1)^{\dim H}`$ and

```math
 c(L)=\#\{H\le C:H\cap L\ne\varnothing\},\qquad N=N(C).
```

Work in the direction space of $C$ of dimension $d$, assuming the directions of $Q$ lie in it. A translation of $Q$ is immaterial. Suppose the normal fan of $C$ refines that of $Q$, meaning there is a map $`\pi`$ on faces with $`\pi(C^u)=Q^u`$ for all prices $u$. This includes $`C=Q`$. The map is onto, and the normal cone of $L$ is contained in that of $`\pi(L)`$ by closure. The extra fan hypothesis is only used in this note.

Then for each nonempty face $L$ of $C$,

```math
 \left|m_{\pi(L)}-\sigma(\pi(L))\right|\le c(L)\epsilon .
 \qquad (7)
```

Thus $`\epsilon\lt 1/N`$ forces every group. In this regime $`N=N(R)\le 2^b`$ since the normal fan of $R$ is the common refinement and $C$ already refines $Q$. Equivalently, $`R^u`$ determines $`C^u`$ by taking the first summands, and $`C^u`$ determines both summands.

When $`C=Q`$ is simple, $`1/N`$ is the **exact first error** permitting a zero group when all physical labels are available. For a specified face $L$ the corresponding first error is $`1/c(L)`$. This holds for arbitrary real lifts, with equations free and unbounded fibers allowed, on the fixed exact pair $`R=2C`$. Necessity holds also with any subset of the rows.

## Outward observations

The error bound near the vertices applies at the relative interior of every face in the following sense. Fix a face $H$, choose a vertex of $H$ and then a relative interior point $`x_H`$ of $H$ sufficiently near that vertex to be inside its open test neighborhood. Such points approach the vertex along a segment. Choose $`y\in\mathrm{relint}\,C`$. Write $`e_H`$ for the signed error (observed minus target) at $`x_H+t(x_H-y)`$ for all sufficiently small $`t\gt0`$. The signs stabilize by polyhedrality and $`|e_H|\le\epsilon`$. The direction pairs strictly positively with every nonzero element of $`N_C(H)`$. For $`H=C`$ the normal cone is zero and the test stays inside.

For each nonempty face $G$ of $Q$ a term with least face $G$ has normal cone $`N_C(H)\cap N_Q(G)`$ at $`x_H`$. Its outward value is one exactly when this intersection is zero. The intersection is a face of $`N_C(H)`$, since for $p$ in the relative interior of $G$ and $q$ in $`\pi(H)`$ it is cut out by $`u(q-p)=0`$ on that cone, where $q$ is already maximizing. Consequently it is $`N_C(J)`$ for a coface $J$ of $H$.

Put $`\Delta(G)=s(G)-1`$ using the containment sums of [threshold.md](threshold.md). Then

```math
 e_H=\sigma(C)\sum_{A\ge H}\sigma(A)\Delta(\pi(A)),
 \qquad
 \Delta(\pi(B))=\sigma(C)\sum_{H\ge B}\sigma(H)e_H.
 \qquad (8)
```

To verify the first formula, for a given term of least face $G$ the contributing $A$ are exactly those with $`N_C(A)\subseteq N_C(H)\cap N_Q(G)`$, hence $`A\ge J`$. Here $`G\subseteq\pi(A)`$ is equivalent to $`N_C(A)\subseteq N_Q(G)`$ by using a price exposing exactly $A$. By the Euler interval sum the multiplier is one if $`J=C`$, zero otherwise, as required. The subtracted constant contributes precisely the target value $`\mathbf1_{\{H=C\}}`$. The second formula follows by applying the same upper interval transformation twice, since the intermediate alternating sum on each nonsingleton interval vanishes.

## Change the indexing of the sums

For $`L\le C`$ and $`G\le\pi(L)`$,

```math
 \sum_{\substack{B\le L\\[0pt]\pi(B)=G}}\sigma(B)=\sigma(G).
 \qquad (9)
```

Indeed the price set exposing exactly $G$ on $`\pi(L)`$ is the disjoint union of price sets exposing exactly the indicated $B$ on $L$. For each price $v$, perturb a price exposing $L$ on $C$ by a sufficiently small positive multiple of $v$. Finiteness preserves the strict losses on $C$ and $Q$, giving $`\pi(L^v)=\pi(L)^v`$. In the same ambient price space each exact-face set is a relatively open normal cone with dimension $d$ minus the face dimension, even for lower-dimensional polytopes. Its compactly supported Euler characteristic is $`(-1)^d`$ times the face sign. This uses the ordinary finite polyhedral cell rule, also for relatively open unbounded cells and linear spaces. It gives (9). No unbounded lift fiber enters.

By inversion on $`\pi(L)`$, (9), and then (8),

```math
 \begin{aligned}
 m_{\pi(L)}-\sigma(\pi(L))
 &=\sigma(\pi(L))\sum_{G\le\pi(L)}\sigma(G)\Delta(G)\\[0pt]
 &=\sigma(\pi(L))\sum_{B\le L}\sigma(B)\Delta(\pi(B))\\[0pt]
 &=\sigma(\pi(L))\sigma(C)
     \sum_{H\cap L\ne\varnothing}\sigma(H)e_H .
 \end{aligned}
 \qquad (10)
```

In the last step the sum of $`\sigma(B)`$ over all nonempty common subfaces of $H$ and $L$ is one or zero according as their intersection is nonempty or empty. This proves (7).

## All patterns and sharpness for a simple polytope

Now take $`C=Q=P`$ and $`R=2P`$. Write $`H\vee G`$ for the least face containing both. The intersection of their normal cones is the normal cone of $`H\vee G`$. Thus the outward tests on deviations $`a_G=m_G-\sigma(G)`$ have matrix

```math
 J_{HG}=\mathbf1_{\{H\vee G=P\}},\qquad
 (J^{-1})_{LH}=\sigma(P)\sigma(L)\sigma(H)\mathbf1_{\{L\cap H\ne\varnothing\}} .
 \qquad (11)
```

Indeed the reference weights give the exact local identity by [the earlier (21)](../cv-translate/local.md) at `00eb0698031175440f45d71683aa99e186926eb5`. Equation (10) gives a left inverse, hence an inverse as the matrix is square. This finite matrix identity only needs the same Euler sums. It can also be checked by multiplying out the two indicator expansions
$`J_{HG}=\sigma(P)\sum_{A\ge H,G}\sigma(A)`$ and
$`\mathbf1_{\{L\cap H\ne\varnothing\}}=\sum_{B\le L,H}\sigma(B)`$.
For a simplex the intersection matrix is the connection matrix of its simplicial complex. Compare [Knill, The Energy of a Simplicial Complex, Theorem 4](https://people.math.harvard.edu/~knill/graphgeometry/papers/energy.pdf#page=2). The common-star sum there vanishes unless the union is the full simplex. The polytope identity above follows directly without treating arbitrary face sets as an abstract simplicial complex.

If $P$ is simple, **all** sufficiently local memberships are among these rows. At a vertex $z$ let $S$ be the incident facets whose inequalities the tested displacement strictly violates, excluding ties. In a simple polytope the $d$ incident normals are independent. The common face of the facets in $S$ is a face $H$ whose containing facets are exactly $S$. One can move a little from $z$ preserving those equalities and making every other incident inequality strict. Take $`H=P`$ for $`S=\varnothing`$. For a term of least face $G$ the tangent at $z$ is described by the facets containing both $z$ and $G$, since its normal cone is $`N_P(z\vee G)`$. Thus membership is equivalent to no facet in $S$ containing $G$, precisely $`H\vee G=P`$. The target value is one exactly for $`H=P`$. All statements hold on a common open neighborhood by finiteness. Outside the affine span every indicator vanishes.

Fix a face $L$. Prescribe the outward errors

```math
 e_H=-\frac{\sigma(P)\sigma(H)}{c(L)}
          \mathbf1_{\{H\cap L\ne\varnothing\}} .
```

Taking deviations by (11) realizes exactly those errors and gives $`a_L=-\sigma(L)`$, as needed. No other local test adds error. In particular for $`L=P`$ the resulting weights are

```math
 m_G=\sigma(G)\left(1-\frac{c(G)}{N}\right).
 \qquad (12)
```

Only the whole-polytope group vanishes, since a proper face misses at least one vertex. The maximum local error is exactly $`1/N`$, attained also inside the target. All coefficients are fixed before observing the parameter.

For any lift of $P$ the full preimage of $G$ is an exposed face, cut out by the original rows tight throughout it, and maps onto $G$. Thus assigning the displayed mass to one such sublist and zero to the others is legitimate, including when the lift has lineality or redundant inequalities. Distinct faces use distinct lists and their union costs at most $a$ marks. The construction is a witness about observations on this fixed pair. It imposes no requirement on the efficiency of listing the coefficients.

## Checks

[Overlap.lean](Overlap.lean) checks the signed upper inversion under the alternating interval hypothesis, the collapse to the common-face sum and cancellation at the specified tolerance. Its three additional reports via `python3 -B replay.py` use at most `propext`, `Classical.choice` and `Quot.sound` in [the threshold setup](threshold.md#checks). The fan geometry, Euler hypotheses, sign-pattern exhaustion and physical labels remain hand arguments.

[Finite checks](overlap.py) via `python3 -B overlap.py` cover 35 face lists, 50,323 inverse entries and 11,086 local ternary sign patterns on simplices through dimension six, polygons and prisms. The lists include a nonsimple octahedron for inversion only. On products with an interval mapping to their polygon factor, and on the difference body of a triangle mapping to its first summand, the checks verify (9) and (10) on 8,761 pairs of faces, using coordinate deviations. No independent verdict or priority claim is attached.
