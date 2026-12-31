# What survives the entire offset line?

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author result. The rate question is **Open**.

One common test sees at least $`D_n=n(n+1)/2`$ independent directions of changes invisible in the scalar. To turn the test into deletion, project these directions modulo those already used by **one** full child. This projection can have dimension just **one**, even using every generic price and both orientations of the chosen split. Obtaining that behavior from any exact parent costs at most $`5n+2`$ extra maxima. There is also a version with the first true switch indispensable in both children and at most three dimensions left by the projection.

## Signed readings and one simultaneous reduction

Use the [full model and notation](switch.md#model-and-conclusion) of (5). Thus $m=n+1$, $`n\ge2`$, $D=D_n$, $`P_x=(x,p(x))`$ is the vector of singles and pairs, and $`H=\max(A,s+B)`$ for $`A=h_n(a,J)`$, $`B=h_n(b,J)`$. Homogenize first. Write all $M$ physical comparisons in topological order as a column $X$. Each entry is the positive part of one gap. For $`w=(a,b,J,s)`$,

```math
 X_i(w)=\left[\ell_i w+\sum_{j\lt i}a_{ij}X_j(w)\right]_+,\qquad
 H(w)=\ell w+cX(w).
```

All coefficients are arbitrary real constants. Raw bypasses, the linear slot added to a positive part, and all shared linear combinations are free. No sign hypothesis applies to any internal reading.

Fix a legal child as in [the brief, (3)](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons). Let $`\Phi(u)`$ be the vector of directional derivatives of **all** these positive parts at that one center on its child price map. Differentiate strict slots and take a single maximum per tie. The functions are continuous, homogeneous and piecewise linear with finitely many cells. Define

```math
 U=\mathop{\mathrm{span}}\nolimits\{\text{columns of } D\Phi(u)-D\Phi(u')\},
```

using all full-dimensional open cells in child price space, including cells that give the same output formula. Use the original physical coordinates even for readings that could be pruned.

The row vectors annihilating $U$ are exactly the combinations of entries of $`\Phi`$ that are linear in raw child prices. Indeed equality of gradients on all cells gives one linear formula everywhere by homogeneity and continuity. Thus the dimension of the span of the entry functions modulo linear functions is $`\dim U`$. Process the entries in order, keeping a basis modulo linear functions. A dependent entry has one identity using earlier entries and raw prices everywhere. Substitute that identity at every consumer. Strict slots are dependent. Each independent entry is a tie whose gap is available using the current basis, hence costs one maximum. Induction implements every entry and the scalar jointly for every price. There is no paid repair and one may prune further. For **any** subspace $`E\subseteq\mathbb R^M`$ of measured changes, this proves

```math
 \Delta=M-M'\ \ge\ M-\dim U\ \ge\ \dim E-\dim(E\cap U).          \qquad (11)
```

The last expression is a lower bound on a saving. A small last expression can coexist with large actual savings. We will measure $E$ away from the child using the full offset transition. The observations for $E$ can come from many tests of the same physical graph. The child and $U$ stay fixed throughout (11).

## A centered sum on each real line

Set $`p=(a,b,J)`$ in this note and write $`\theta(p)=A-B`$. At the two extremes of an offset line,

```math
 X(p,s)=l^\pm s+r^\pm(p),\qquad d_s=l^+-l^- .
```

The slopes are constant vectors independent of $p$ by homogeneity and continuity at the two unit offset directions. The intercepts are the directional derivative vectors at those directions with offset variation zero. In particular they are continuous, homogeneous and piecewise linear in the full $p$. These formulas are exact for sufficiently large positive or negative $s$ at each $p$. The thresholds can be taken uniform on compact sets by inspecting finitely many resolved gap rows.

For each distinct slope change time $\tau$ let $`j_\tau`$ be the right slope of $X$ minus the left slope. Record **one vector at the time**, including all downstream effects. Then $`c j_\tau=0`$ except that $`c j_\theta=1`$. A continuous piecewise affine reading changes its intercept by minus the time times the slope jump. Consequently

```math
 \begin{aligned}
 \sum_\tau j_\tau&=d_s,\qquad
 N(p)=\sum_{\tau\ne\theta}(\tau-\theta)j_\tau,\\[0pt]
 r^+(p)-r^-(p)&=-\theta(p)d_s-N(p),\qquad cN(p)=0 .
 \end{aligned}                                                   \qquad (12)
```

This uses signed sums even when an internal slope changes many times. The comparison that switches first at the true wall drops out of the centered sum along with every simultaneous change there.

Write $\partial$ for differentiation in the paired directions $`(v,v,F)`$ of $p$, giving $D$ columns. On a generic line the columns of $`\partial N`$ belong to the span of the actual $`j_\tau`$ away from the true wall on that same line. To see this, list all linear rows of formally resolved gaps. Each with nonzero offset coefficient gives one candidate time linear in $p$. Include every candidate winning equality and resolve the two side winners. Avoid nontrivial equalities between times, and nontrivial zeros of offset-independent rows. Identical times remain grouped. On every open region so obtained, the intervals between consecutive times have fixed choices in gate order, allowing identically zero gaps. Each jump vector is constant there. Differentiation in (12) changes only its scalar weight. This argument uses formal choices to partition prices and charges jumps of actual computations only.

## A test of rank at least the full child dimension

Fix generic $`(a,J)`$, with first winner $x$. For each of $`D+1`$ words $y$ consisting of zero, all singletons and all pairs, take a generic $`b_y`$ giving that unique second winner. Large independent fields with the required signs suffice. Each line is generic by avoiding the finite exceptional tests independent of $b$ first and then the remaining ones with $`b_y`$. One may include further probes with repeated winners. At $`p_y=(a,b_y,J)`$ set

```math
 L_y=\partial r^-(p_y),\qquad R_y=\partial r^+(p_y).
```

Choose one probe indexed by $0$ as anchor. Take $E$ spanned by all columns of

```math
 \partial N(p_y),\qquad L_y-L_0 .                             \qquad (13)
```

The second term records dependence on the losing field on the far left. It too comes from scalar-invisible slope jumps. Move $b$ along a generic polygonal path at fixed $`(a,J)`$ and a common sufficiently negative $s$. Across each facet met, the full gradient difference of $X$ is a column times the facet normal by continuity. A transverse crossing measures this column up to a nonzero factor in the slope along the path. Genericity here can be secured by projecting the finitely many lower-dimensional intersections onto $`(a,J)`$. A generic fiber misses those with deficient projection and meets the others in codimension at least two. Facets independent of $b$ are avoided. Use a detour if necessary. Summing the paired gradient differences gives the stated inclusion. The scalar remains $A$ throughout. In particular $cE=0$. One can enlarge $E$ by taking the span over all such slices and by including the reversed split $`(b,a,J,-s)`$ after subtracting the free offset from the output.

**Claim.** Even the original finite test satisfies $`\dim E\ge D`$. The vertical part alone could vanish in a graph that computes both sides independently of $s$ and takes one final maximum.

Here is the linear algebra fact used to prove the claim. Compare gradients of a vector of hinge readings at an anchor cell and finitely many other cells. Restrict all gradients to the same fixed linear map of directions. For gate $i$ make a single array $`X_i^*`$ whose entries are its gradient row differences from the anchor, indexed by the test cells. Then

```math
 \dim\mathop{\mathrm{span}}\nolimits_{i,y} X_i^*(y)
 \ \le\ \dim\mathop{\mathrm{span}}\nolimits_i X_i^* .          \qquad (14)
```

Process gates in order. A dependent array adds no new individual row direction. An independent array adds at most one. Indeed let $`v_i`$ be the restricted gap row at the anchor, and use choices $`\sigma_i^0,\sigma_i^y`$ there and at the test cell, respectively. Then

```math
 X_i^*(y)=\sigma_i^y\sum_{j\lt i}a_{ij}X_j^*(y)
              +(\sigma_i^y-\sigma_i^0)v_i.
```

Persistent zero gaps permit either choice. This proves (14) by induction, also for restricted input graphs. [Arrays.lean](Arrays.lean) checks the dimension induction and the one-hinge step.

Apply (14) to the far right cells at the probes relative to the far left anchor, with directions $`(v,v,F,t)`$ now including offset variation $t$. The concatenated matrix has blocks

```math
 [\, R_y-L_0\mid d_s\,],\qquad
 R_y-L_0=(L_y-L_0)-d_s\partial\theta(p_y)-\partial N(p_y).
```

The array rank equals its column rank, at most $`\dim E+1`$. Yet the scalar gradient differences are $`(P_y-P_x,1)`$, in the left span of (14) since the bypass cancels. They span $`D+1`$ dimensions. Subtract the zero-word row, then subtract the singleton contributions from each pair. This gives every coordinate and leaves one row with final entry one. Thus $`D+1\le\dim E+1`$, proving the claim.

## The obstruction at additive linear cost

Start with any graph computing $H$, even one of size $`G(m)`$. Precompose with [the all-price cap transform](../ir-opposite/result.md#exact-control-on-all-prices) at `f844f54f461cb246063ecaa42fd98f80ec6cd379`. Equivalently use [the two price lists (6)](switch.md#separate-affine-germs-at-the-true-transition) with both buffers zero. Feed the old graph $`(f_0,f_1,J,c_1-c_0)`$ and add $`c_0`$ to its output. The cap inequalities prove equality with $H$ at all prices. The $`5n+2`$ additional positive parts depend only on $`(a-b,s)`$. Keep all of them as physical coordinates. Let

```math
 \mathcal D(v,F)=X_{\rm old}(v,v,F,0)
```

padded with zeros in the helper coordinates. On the far left the old input is $`(a,a,J,0)`$ and on the far right it is $`(b,b,J,0)`$. The old part of $`d_s`$ is zero. There is a nonzero helper entry, for instance the change in slope of $`[\sum_i[a_i-b_i]_+-s]_+`$ is one. The two projected derivatives at the negative and positive unit offset centers, in directions $`(v,v,F,0)`$, are both exactly $`\mathcal D(v,F)`$. This also holds at the tilted strict fixing centers in [the switch construction](switch.md#model-and-conclusion). Write $U$ for this common derivative space in (11).

The helpers have zero paired derivative. Thus $`L_y-L_0=0`$ on every slice and

```math
 \partial N(p)=(I-d_s c)\big(D\mathcal D(a,J)-D\mathcal D(b,J)\big).
                                                                    \qquad (15)
```

Indeed the scalar row $c$ applied to the parenthesized difference gives $`\partial\theta`$, since the same linear bypass cancels, and (12) gives the rest. Reversing the line exchanges the two sides and changes the sign of the difference. It gives the same span.

For each generic $J$ let $`S_J\subseteq U`$ span the columns of all parenthesized differences in (15) with that $J$. We can realize every pair of open field cells by generic probes and fill out the other members of each test. Let $`E_J`$ use all these probes. Because $`S_J`$ has zero helper coordinates and $`d_s`$ has a nonzero helper coordinate,

```math
 E_J=(I-d_s c)S_J,\qquad
 E_J\cap U=S_J\cap\ker c,\qquad
 \dim E_J-\dim(E_J\cap U)=1 .                              \qquad (16)
```

The last equality uses that $c$ is nonzero on $`S_J`$, since a change of winner changes the output gradient. This proof works unchanged after summing over **all** generic $J$ at this split, with $`S=\sum_J S_J`$. In particular (13) sees at least $D$ dimensions even with the losing-field term zero, and at least $`D-1`$ of them belong to both full children. Equations (15) and (16) apply also to any finite test (13) spanning the required winner set, with the corresponding span of differences.

### Identifying the common changes within a single winner

There is an intrinsic description of the intersection in (16). Fix any generic $J$, with either sign allowed for each nonzero pair price. Let $`B_J`$ span the columns of the differences defining $`S_J`$ for which **the same word wins** at both fields. The output has no gradient change, so $`B_J\subseteq S_J\cap\ker c`$. In fact

```math
 B_J=S_J\cap\ker c=E_J\cap U,\qquad \dim B_J\ge D-1 .          \qquad (17)
```

These are actual changes inside winner chambers of the surviving graph. Each such chamber is open convex as a set of fields. A generic path in it measures the generating directions by transverse slope jumps, as for (13). They are also in the span of actual off-wall **vertical** slope jumps of the parent by (12) and (15). A direction in both spans need not equal one jump from either set.

To prove (17), reduce all full Jacobians $`D\mathcal D(v,J)`$ modulo $`B_J`$ in the range. There is now just one matrix $`F_x`$ per winning word $x$. When two chambers meet along a relatively open facet in the fields, continuity gives

```math
 F_y-F_x=\nu_{xy}(P_y-P_x)
```

for a column $`\nu_{xy}`$ in the quotient, with $`c\nu_{xy}=1`$. The pair-price columns are included. Indeed refine the ambient fan by the score equalities as well as the graph. At generic $J$ each field facet admits a relative interior point outside the restrictions of ambient codimension-two faces. Across that ambient facet the gradient change has the full score-difference normal. The genericity justification is the same finite projection argument used for (13).

Every cube edge gives such a facet. Force the common coordinates by large signed fields and tie the remaining bit. On every two-bit square one diagonal also gives a facet. Absorb all interactions with the fixed coordinates into the free fields and set both effective fields to $`-J_{ij}/2`$. The scores for the four patterns in order $`00,10,01,11`$, after subtracting a common term, are

```math
 0,\quad -J_{ij}/2,\quad -J_{ij}/2,\quad 0.
```

Thus exactly the endpoints of the appropriate diagonal tie for first. Each of the two triangles in this square forces its three multipliers equal by summing the differences around it. Two side normals are independent already on the singles. So all four edges of each square have one multiplier. Every two incident cube edges lie in a square and the cube is connected. All edge multipliers therefore coincide. Telescoping along cube paths shows $`S_J/B_J`$ is generated by this one column. Its image under $c$ is one. This proves the equality in (17), and (14) applied to the diagonal graph at the different winners gives $`\dim S_J\ge D`$.

Even the sum over generic $J$ has $`S\cap\ker c=\sum_J B_J`$. To see that the multiplier has one representative independent of $J$, take fields far out in the two open orthants giving words zero and the first singleton. Fix generic rays in these orthants once. On each ray every resolved linear row with nonzero field part has eventual sign independent of $J$. A row involving only pair prices has zero field derivative. More explicitly, the field columns of each component's Jacobian are eventually independent of $J$ because its finitely many possible linear pieces must agree in value at the limiting field ray with pair prices zero. Choose the ray avoiding equality of any two pieces with different field parts. The difference of the two eventual first field columns represents the common multiplier for every generic $J$. This yields the assertion after taking spans.

## The version with a necessary first switch

Use the graph of [equations (5)–(10)](switch.md) at `ed0adbace4cb4424db8629a7988bcb98e478d9f2`, including all helpers and both joint outputs. Keep the implementations in that proof, with $`\min(u,p)=u-[u-p]_+`$ and $`|u|=2[u]_+-u`$. Its cost is $`K+5n+17`$ with $K$ the supplied joint size, plus one if a signed split is requested. In (13) take the span of **all** probes in both orientations of this split. For either full projected derivative $`\Phi_\pm`$ at the corresponding unit offset center and its space $`U_\pm`$, we have

```math
 \dim E-\dim(E\cap U_\pm)\le 3 .                              \qquad (18)
```

Here are details for all the hidden readings. Write $`q_-=(a,J)`$, $`q_+=(b,J)`$ just for the **retained prices** in this calculation. Let $`h^D(v,J)=h(v,v,J)`$ be the chosen diagonal joint gap. With $`e=|J_{12}|`$, put

```math
 \eta_-=\beta+\lambda_1,\qquad \eta_+=\beta-\lambda_0,\qquad
 w_\pm(v,J)=[h^D(v,J)+\eta_\pm e]_+ .
```

There exist one common vector function $F$, fixed columns $`k_\pm,\nu`$ and functions $`B_\pm`$ of the field difference alone such that

```math
 r^\pm(p)=B_\pm(a-b)+\Phi_\pm(q_\pm),\qquad
 \Phi_\pm(q)=F(q)+k_\pm e+\nu w_\pm(q).                       \qquad (19)
```

All functions in (19) are homogeneous. To check this, inspect the positive parts at sufficiently large offsets of each sign, dropping their terms linear in $s$.

* The threshold positive parts in (6) have fixed choices. Each entry is clipped at zero or above the full range. The resulting helper readings use only $`a-b`$ and fixed multiples of $e$. Keep $`[J_{12}]_+`$ itself in $F$. Every joint gate reads the same diagonal graph at the corresponding retained prices.
* At either extreme $r=T$ in (8). The readings forming $T,r,o$ are fixed combinations of functions of $`a-b`$, the offset and $e$. The gap $`u_*`$ equals $`h^D+\eta_\pm e`$. Its absolute value uses exactly $`w_\pm`$ as the paid positive part. The first clip has first positive part $`u_*+r`$ and second zero. The minimum passes $`d_*`$, with positive part $`[d_*-r]_+=0`$. The marked reading is $`[h^D]_+`$ on both sides.
* In (9) the correction has positive parts $`Z-o+2r`$ and zero. The optional duplicate $`[g]_+`$ is zero or $`\lambda_0 e`$. The last radius is positive, equal to $`T-2w_\pm+h^D+(\eta_\pm-2\beta)e`$. Since $W=Q$ exactly, the final clip has this same first reading and second zero. In particular the coefficients of $`w_\pm`$ are the same column on both sides.

Setting the two fields equal gives the derivative formula in (19), since the difference term then vanishes. Hence $`L_y-L_0=0`$ in either orientation, and $`R_y-L_y`$ is the difference of gradients of $`\Phi_+`$ and $`\Phi_-`$ at the two retained prices. Use one chosen derivative function at **both** price points and correct the other evaluation by (19). The resulting columns lie in the sum of its child space and the span of $`k_+-k_-,\nu`$. Equation (12) adds at most $`d_s`$, proving (18). The two expressions can be evaluated off all exceptional hyperplanes simultaneously, then extended to every open cell of the test by constancy of its gradient.

The same three columns work for both children. In particular $`E\cap U_-\cap U_+`$ has dimension at least $`D-6`$ by the two codimension bounds in $E$. This intersection statement is about shared information. Formula (11) still uses just one child. With two smaller minima in the joint graph, (10) prunes all the way to the same minimum child on either side. Bound (18) uses the full derivative **before** such pruning. It puts no upper bound on the pruning gain, on charges using the individual jump vectors in place of the centered sums, or on probes splitting another label.

## Scope and replay

The [earlier common resolution](../ir-opposite/wall.md) at `0e28cc08bf3cb6ec4893d0fe538f7e24df1ef560` charges sign reversals by the rank of resolved gaps. The [adjacent-cell calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` tracks individual signed gradient contributions. The [common wall family](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/common.md) at `5db491d41715f366ace6b3a2d2549f4790895f11` transports reversals along true faces. Here the coordinates are simultaneous changes in **all paid positive parts**, and (11) uses their relation to global derivative identities.

Propagation through triangles is classical. See [Przesławski and Yost, More indecomposable polyhedra, v1, Proposition 1 and discussion on page 3](https://arxiv.org/pdf/1607.00643v1#page=3). Equation (17) applies the argument after dividing out the within-winner changes, with triangles in the adjacency graph at a fixed pair price. No triangular face in a single field slice is needed. I compared indexed history and program evidence on slopes, adjacent winners and cancellation, and inspected the preprint and the Extracta Mathematicae record. The [offline coverage limits](switch.md#comparison-and-checks) apply. The citations and references queries for `arxiv:1607.00643` and `doi:10.48550/arxiv.1607.00643` matched one arXiv title with no resolved S2AG identifier or Crossref links. A separate journal DOI and priority remain unresolved.

[Arrays.lean](Arrays.lean) proves the subspace induction for (14) and the algebra of one hinge on Lean 4.19.0. Axiom reports for `old`, `arrayBound` and `hingeStep` use only `propext`, `Classical.choice` and `Quot.sound`. The actual cells, slope and gradient calculations, graph substitutions, cost and genericity arguments are hand proofs.

[jumps.py](jumps.py) works with two fixed four-score lists, exact fractions and both signs of the pair price. It inserts roots in gate order, measures all simultaneous slope changes between the two outer probes, checks both telescopes in (12) and compares the spans of finite paired probes. [offset.py](offset.py) now optionally exposes its gap values for this test. Across twenty lines per graph the sampled ranks were as follows. Both derivatives gave the same figures.

| Graph | Off-wall events | Rank of individual jumps | Rank of (13) | Sample child rank | Rank of (13) modulo child | Individual jumps modulo child |
|---|---:|---:|---:|---:|---:|---:|
| Zero buffers | 118 | 14 | 3 | 3 | 1 | 12 |
| Transferred switch with signed cancellation | 377 | 26 | 5 | 5 | 2 | 23 |

The finite test checks paired differences in both directions and uses a fixed set of field cells. For positive pair price, moving the first field across zero at a large positive second field while keeping both bits selected was needed in this sample to span the two hidden directions in (17). The table illustrates the loss of information on taking moments. No sample proves a universal rank or a minimum.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-offset
python3 -B "$d/offset.py"
python3 -B "$d/jumps.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Arrays.lean"
)
node graph/github_math.cjs "$d/moments.md"
```
