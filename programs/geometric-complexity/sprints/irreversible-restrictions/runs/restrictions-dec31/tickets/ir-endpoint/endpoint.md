# How many rows can one endpoint erase?

**LIFT · author argument for [faces](../../../../../../OBLIGATIONS.md).** The exact tie count below can be arbitrarily large in dimension one, even without a single unused product. It can occur immediately after a legal one-label exposure. I give the full cost above a minimum parent. This example does not improve the [unrestricted rate](../../../../SPRINT.md).

## Accounting on a single descendant

Write $`C_m`$ for the binary singles and all pair products hull in dimension $`D_m=m(m+1)/2`$. Use a pair $`Q,R=C_m+Q`$ represented by polyhedra with real inequalities, free equations and affine outputs. Count each inequality once per system. Take one path of common exposures and projections with final target $`C_n`$, $`n=m-k\ge1`$. At each exposure impose the two optimal-value equations on the entire current preimages. Each projects onto the full corresponding face. Delete just those inequalities tight **throughout** the restricted system by turning them into equations. They stay equations. Nonnegative support deficits add, so the final images satisfy $`X=C_n+Y`$ at every price. Unbounded fibers are allowed.

Let $M$ be the parent cost, $b$ the number of distinct forced deletions along this path and $`N=M-b`$. Use (11) of [the previous deletion rule](../ir-contraction/reweight.md#one-common-table-one-count) at `19cd08a93472671078e63a78225439d24f1a0d5f` on just these $N$ slots. The following conventions fix a table.

* Let $W$ list the outer facet normals of $X$ and let the columns be its vertices $`x_j=c_j+y_j`$. Each decomposition into the target and negative term is unique by exposure, and both summand points win on every incident normal. For each column choose one preimage on each side, shared across prices. For every price choose one pair of optimal LP duals, shared across columns.
* Each physical slot contributes its nonnegative multiplier column times its nonnegative slack row to one side and zero to the other. Call this matrix pair $`B_i`$, ordered negative then positive. The sum is the pair of support slack tables. For example the positive entries are $`h_X(w)-w\cdot x_j`$. Equality terms vanish by feasibility and dual optimality.
* On these remaining coordinates use
```math
 \mathcal A=\{d\mathbf1^\top-W Z\},\qquad
 K=\left\{u:\sum_i u_i B_i=(A,A),\quad A\in\mathcal A\right\}.           \qquad (1)
```
Here $d$ and $Z$ range freely. An intermediate lower-dimensional image uses incident relative normals and both signs of a basis normal to its affine hull, as in the previous rule.

Every $`\theta\in(\mathbf1+K)\cap\mathbb R^N_+`$ gives an all-price child costing at most $`|\mathrm{supp}(\theta)|`$. Indeed the reweighted tables shift both support lists by $d$ and both point lists by the columns of $Z$. All old zeros persist term by term. Every price is a nonnegative combination of normals incident at one old positive vertex, so the corresponding primed column on each side maximizes it. The difference is exactly the target. Each new lift equates the affine slacks on $W$ to a nonnegative combination of its surviving multiplier columns. Those inequalities on the coefficients are its only cost. This contains all new points and stays inside the new hull by the same incident combinations. No smoothness or basis continuation of either old lift is required.

### Count a face with multiplicities

For the fixed table let $`p_i\in K^*`$ be coordinate $i$ restricted to $K$, and let $`B=\mathrm{conv}\{p_i\}`$. Define
```math
 \tau=\max_{u\in K,\ h_B(u)\gt0}
     \left|\{i:p_i(u)=h_B(u)\}\right|,                                  \qquad (2)
```
with empty maximum zero. The exact largest number of vanishing weights is $`\tau`$. For positive support use $`\theta_i=1-p_i(u)/h_B(u)`$. Conversely a nonnegative feasible vector with a zero gives $`u=\mathbf1-\theta`$ with support one. Coincident functionals count by label, including ones on a nonvertex part of the exposed face. Zero functionals never count.

If $z$ surviving products are zero, their coordinate axes belong freely to $K$. Erase them and take (2) on the other slots, adding $z$ once. This follows by the direct sum of those axes with the remaining kernel. It is equivalent to (2) on the full remaining list. It gives no second count for the $b$ forced rows. In particular one can optimize (2) over all admissible choices of the table, since possible counts are integers between zero and $N$. No compactness of the fibers is needed for attainment.

At a strict record low of $`V(m)/f(m)`$ with $`M=V(m)`$, where $V$ minimizes the combined count over all pairs, **every** path and table must have
```math
 b+\tau\le M-V(n)\lt M(1-f(n)/f(m)).                                   \qquad (3)
```
A replacement with excess cost $E$ must subtract $E$ from its deletion credit. For multiple endpoints on a path, restart the accounting on each actual new pair and telescope cost differences. Two different choices of $u$, preimages, prices or paths contribute no sum.

## Joining the changes for a product of lifts

Take a full-dimensional target $C$, a pair $`Q,R=C+Q`$ and a polytope $P$ in the same ambient space. Suppose no edge of $P$ is parallel to an edge of $R$. Add $P$ to both terms using product lifts and the **same** lift of $P$. Index the new positive vertices by the pairs $`(v,z)`$ of vertices of $R,P$ whose normal cones meet in full dimension. They sum to those vertices. Choose the old positive and negative preimages once per $v$, and the same $P$ preimage on both sides once per $z$. At each price in $W$ for $`R+P`$, use the separate support duals of the factors, identical on the two copies of $P$. No sharing between lifts is free.

The bipartite graph on the vertices of $R$ and of $P$ with edges $`(v,z)`$ is connected. Every $R$ edge admits an exposing price with a unique $P$ winner. Indeed its normal cone spans the hyperplane perpendicular to the edge. Within its relative interior avoid the finitely many proper hyperplane sections perpendicular to edges of $P$. A nontrivial maximizing face would contain an edge. Both ends therefore occur paired with that same $P$ winner by small perturbations. Connectivity of the edge graph of $R$ joins all its vertices, and every $P$ vertex occurs by a generic choice in its vertex cone.

On this product table the joint kernel splits exactly as follows.

1. On the original pair use (1) on own columns $v$ with prices $W$ of the sum.
2. On the two copies of $P$ use (1) with columns $z$, these same prices and zero target.

To prove this, write a common change on the paired columns as
```math
 A_{*,vz}=D^-_{*,v}+E^-_{*,z}=D^+_{*,v}+E^+_{*,z}.
```
Here $D$ comes from old slots and $E$ from the added ones. Thus $`D^+-D^-`$ and $`E^--E^+`$ are the same constant column by connectivity. At each price there is a paired winning column with all four contributions zero, even for signed weights. Hence both differences vanish. For two old columns sharing $z$, the difference of their $D$ columns belongs to $`\mathrm{im}\,W`$ by (1). Propagate along paths. Fixing one reference column gives the required affine form for $D$. The same holds for $E$. Conversely two such changes add to a feasible common change on the paired columns.

For either list every price is generated by rows in $W$ incident at a winning column, by using the cones of $`R+P`$. Thus the same slack reconstruction works for the separate tests, including for the zero target on the $P$ system. In particular the old kernel vanishes if its pair is a true minimum. Otherwise move along a nonzero vector, choosing the sign with positive support, until a slot vanishes and contradict minimality. This reasoning requires the product table described above. The price list need not be the minimal list of either separate term.

## An arbitrary multiplicity on a line

Take $`C=C_n`$ with $`n\ge2`$, start at any minimizing pair and choose $P$ to be a three-dimensional pyramid of ordinary extension complexity $h$ embedded in the target space. The orientation can avoid the finitely many old edge directions. Arbitrarily large $h$ are possible. A polygon with $H$ minimum rows gives a pyramid with $`H+1\le h\le H+2`$ by restricting to its base and by homogenizing the base with an interval mass. The polygon can have any integer $`H\ge3`$ by the [successive cuts argument](../ir-lift/polygon.md#5-consequences-for-deletion-and-for-redesign).

Use a minimum lift of $P$. The associated physical row matrices on the separate list are linearly independent. A linear dependence would reweight one list exactly until dropping a row while keeping that body's table, again impossible. In particular there are no zero products. In the joint test on the two $P$ lists, the all-ones vector is a feasible direction. Conversely every direction gives, by a sufficiently small move in that direction, a support function linear on all old vertex cones of $P$. To see this, the target point $z$ on this list continues to win in its primed form throughout every old sum cone paired with $z$. These cones cover its old vertex cone by density and continuity.

Pyramid indecomposability now forces a translation and one common nonnegative scale. Indeed edge vectors remain nonnegative multiples of their old values across neighboring cones. Around any triangle the three multipliers agree. The triangles from joining each base edge to the apex propagate equality to every edge. In a proper affine subspace the orthogonal directions still select every vertex, so the conclusion holds there as well. The change in slack matrix is proportional to the old table. Linear independence on each copy proves that the **only** direction is constant on all $`2h`$ added positions. The product split gives
```math
 K=\mathbb R\,\mathbf1_{\text{two copies}},\qquad
 \tau=2h,\qquad N=V(n)+2h.                                         \qquad (4)
```
Thus the endpoint can exceed the dimension by an arbitrary factor, with nonzero products, and can remove a fraction tending to one. For a collection of factors with no parallel edges across distinct factors or with the old positive body the same split applies inductively since every edge of a sum is parallel to an edge of some factor. All their scales can be sent to zero **in one move** on the same table.

### Making (4) an inherited table

Set $`m=n+1`$ and expose the face $F$ fixing the last bit to zero at the negative last single price $q$. Embed the two terms in (4) in the retained coordinate space, writing the pair as $`Y,X=F+Y`$. The following simplified instance of the [earlier second branch](../ir-contraction/menus.md#the-other-branch-and-all-prices) installs it at $q$.

Take a minimizing parent pair $`Q_m,R_m`$, and a sufficiently large box $U$ centered at zero in $`q^\perp`$. With $`L\gt0`$ define
```math
 \widetilde Q=\mathrm{conv}\big(Y\cup(-Lq+U+Q_m)\big),\qquad
 \widetilde R=\mathrm{conv}\big(X\cup(-Lq+U+R_m)\big).
```
First take $L$ large so the first branches strictly win on both sides at $q$. This is unaffected by the size of $U$. On unit prices near $q$, $F$ supplies the full target support, so the difference is correct. Near $`-q`$ the second negative branch strictly wins already without the box for large $L$, and then its positive partner also wins since $`F\subset C_m`$. On the remaining compact set, the transverse price component is bounded away from zero, so increasing the box makes the second branches win there too. Positive homogeneity gives exactness everywhere.

Use bounded lifts throughout. At a minimum cost such lifts exist by writing the support slack equations on relative facets with the affine hull imposed. Nonnegative multiplier columns can have no unused generator by minimality. Every coefficient is bounded by some bounded output slack divided by a positive entry. A point needs only equations.

For each hull use homogenized copies of the two branches, with masses summing to one and all outputs added. The scaled inequalities and equations imply mass nonnegativity for a bounded lift with nonconstant output. A feasible negative mass could be combined with a positive mass on an arbitrary old point to yield mass zero. Boundedness makes every mass-zero direction zero, contradicting the choice of two distinct old points. Thus **no** mass inequality is needed. The second branches are nonconstant by the box. At the price $q$ exactly their rows are forced, as all first-branch systems have no globally tight inequality. After those deletions the first branches have mass one and all second-branch variables are fixed by equations. The projected pair inherits exactly (4).

The parent uses $`V(m)+4(D_m-1)+V(n)+2h`$ inequalities. The final pair costs $`V(n)`$. The construction **starts with** a minimum smaller pair. It cannot prove a saving against $`V(m)`$ by that choice. The experiment isolates the multiplicity question with the precise excess paid.

**Prior and scope.** The slack change criterion and four-row segment instance are from [the previous ticket](../ir-contraction/reweight.md) at the pin above. The edge argument is classical, see [Wang and Yost, v4, Theorem 1.1(1)](https://arxiv.org/pdf/2102.10868v4#page=2). The joint split, cost accounting and inherited example here are author arguments.
