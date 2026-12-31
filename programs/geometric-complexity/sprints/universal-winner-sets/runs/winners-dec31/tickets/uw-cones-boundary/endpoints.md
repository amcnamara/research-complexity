# Even the projected locations on one facet can be too expensive

**Adverse theorem on the actual correlation pyramid.** Use [the notation and complete cone assumption (2)](boundary.md). On an unbounded sequence of dimensions $d$ there is a horizontal zonotope $Z$ with $`O(d^4)`$ inequalities in an interval product lift, independent of $H$, with the following property. For **every** admissible $H$ and every sufficiently large scalar $M$, put $`H'=H+MZ`$. It still satisfies (2). The convex hull of the **marked endpoints** of its crossings with the single direction $`b_{\varnothing}=(1,0)`$ has extension complexity

```math
                         2^{\Omega(d^2/\log d)}.                        \qquad (6)
```

The same lower bound holds for the hull of ordered endpoint pairs of all crossings, and for any lift recording such pairs before projection. In fact the location lower bound survives choosing an arbitrary winning point at each price of any dense subset of the relative interior of the one facet. The resulting closed convex hull has the bound if polyhedral. This includes fresh choices at every visit. Section 3 specifies which extra points are allowed.

Start for example at $H=K$, with $`2^d+1`$ inequalities by vertex weights. Then $M=1$ suffices for (6), and $`H'=K+Z`$ is a **full sum**. Thus the endpoint cost exceeds every polynomial in $b,d$ even with the **total** number $`b\le 2^d+1+O(d^4)`$ of supplied inequalities. Here one may use a product lift with adjacent endpoint representatives. Starting instead from an arbitrary earlier $H$, the increment is polynomial but the scale may depend on $H$. These two statements separate the unconditional counterexample from stability after arbitrary prior refinements.

## 1. The available prices

Write $U$ for the relative interior of the zero-word facet of $N$. At $`z=(0,w)\in U`$, all $`w\cdot c_d(x)`$ for nonzero $x$ are strictly negative. For every doubleton $D$ of labels write

```math
       T_D=(0,-c_d(D)),\qquad z\cdot T_D=-(w_i+w_j+w_{ij})
       \quad(D=\{i,j\}).
```

The $`T_D`$ are linearly independent by their pair coordinates. The displayed evaluations can take **any** positive values independently on $U$. Given positive numbers $`l_D`$, take all singles $`-\epsilon`$ for $`0\lt 2\epsilon\lt\min_D l_D`$, and take the pair coefficients $`2\epsilon-l_D`$. Every raw coefficient is negative. In particular this uses no conditions just outside the wall.

Use the published graphs $G$ on $m$ vertices of [Göös, Jain and Watson, v1, 24 April 2016, Theorem 1](https://arxiv.org/pdf/1604.07062v1#page=3) ([journal](https://doi.org/10.1137/16M109884X)). The sole external lower bound here is their $`2^{\Omega(m/\log m)}`$ ordinary extension complexity for the convex hull of independent-set incidence vectors. Take the least $d$ with $`\binom d2\ge m+2`$, so $`m=\Theta(d^2)`$. These dimensions occur in the question since $`n-2\lfloor\log_2 n\rfloor-1`$ tends to infinity and has upward jumps of at most one. Relabel $m+2$ different doubleton vectors as $`T_*,T_\circ,T_1,\ldots,T_m`$. Denote their price evaluations by $`a,s,u_1,\ldots,u_m`$.

Use the sum $Z$ of the following segments from zero, one for each vertex and one for each edge of this fixed graph. Their nonzero endpoints are

```math
  D_i=2T_i-T_*,\qquad
  E_{ij}=T_*-T_i-T_j-T_\circ\quad(ij\in E(G)).
```

There are at most $`m+\binom m2`$ intervals, each with two inequalities. This is a common addition used to stress a proposed cost inequality. No small representation of the filtered set is assumed.

## 2. Filtering the locations

Let $F$ be the hull of all vertices of $Z$ uniquely maximizing at some price in $U$. Every such strict choice persists on a relatively open patch of $U$. Moreover **every** optimizer of $Z$ anywhere in $U$ lies in $F$. For a vertex of a tied face perturb toward a price isolating that vertex. It suffices to perturb the tail, since the body is horizontal. For small positive perturbations the price stays in $U$ and strict losers stay out. Convexity gives the assertion for arbitrary tied points.

On the span of the doubleton vectors maximize the negative of the coefficient of $`T_\circ`$, extending this functional linearly to the ambient space. On a strict zonotope winner it counts the selected graph-edge segments. The exposed face of $F$ at value $`|E(G)|`$ has affine image exactly the independent-set polytope of $G$.

* Indeed a strict winner at this value must take all $`E_{ij}`$. Selecting $`D_i,D_j`$ would give $`2u_i\ge a`$ and $`2u_j\ge a`$, contrary to $`a-u_i-u_j-s\ge0`$ since $s$ is positive. Thus the selected vertex segments are independent. Subtract the fixed sum of graph-edge segments and read the coefficients of $`T_i`$ divided by two.
* Conversely, for each independent set use $`a=8`$, $`s=1`$, and $`u_i=5`$ on the set, $`u_i=1`$ elsewhere. All segment signs are strict with exactly the intended vertices selected. In particular $`8-5-1-1=1`$ on an edge with one selected end. Section 1 realizes these evaluations simultaneously. This also proves that the stated face is nonempty.

This verifies the face projection directly on the fixed adverse family. The published lower bound now gives (6) for $F$. With $H=K$ the lower crossing endpoints at this facet are precisely those vertices defining $F$, scaled by $M$. At a strict winner of the zonotope the edge is just a translate of $`[0,b_{\varnothing}]`$. Conversely an edge with this direction is exposed exactly at a price in $U$ and the horizontal summand must have a unique winner there. To see the price assertion, the exposing prices of this edge form a relatively open subset of $`b_{\varnothing}^\perp`$ contained in the closed facet by [the transfer](boundary.md#1-exact-recovery). They cannot touch its relative boundary.

## 3. Earlier refinements, hidden choices and the limit

For any $H$ satisfying (2), adding any polytope preserves (2). At a boundary price a nonsingleton face stays nonsingleton under addition, so use the equivalent test in [Section 1](boundary.md#1-exact-recovery). On $U$, the crossing edges of $H'$ oriented in direction $`b_{\varnothing}`$ have endpoints of the form

```math
                 q+Mv,\quad p+Mv                                       \qquad (7)
```

with $`[q,p]`$ an old crossing and $v$ a strict vertex of $Z$ on that facet. In fact at a price exposing just the new edge, the horizontal summand has no nonzero direction parallel to it. The old face is therefore the edge. Moving slightly to the interior and exterior in the height price identifies the marked and unmarked ends respectively. Conversely every strict $v$ on $U$ occurs in (7). In its patch avoid the finitely many proper equality hyperplanes in $`b_{\varnothing}^\perp`$ between old vertices whose difference is not parallel to $`b_{\varnothing}`$. The old winning face then lies on a line and contains a crossing by (3).

For the selection statement take any dense subset of $U$ and at least one point in $`(H')^z`$ at each of its prices. Allow any further true winners **on $U$**. After division by $M$ their closed convex hull $P_M$ has Hausdorff distance at most $`\max_{y\in H}\|y\|/M`$ from $F$. One inclusion uses the decomposition $`y/M+v`$ and $`Z^z\subseteq F`$. The other uses that every generating vertex of $F$ has a strict open patch, which the dense set meets. This argument also applies to the marked endpoints alone by (7). It permits nonunique decompositions, changing optimizers, points interior to the edge and different selections for each scale.

For clarity, the passage to **exact** extension complexity is as follows. If there are arbitrarily large scales with selected polytopes of cost at most an integer $t$, take a sequence tending to infinity. Fix the finitely many facet directions of $F$ in its affine hull and extend them to the whole space. In $P_M$ choose points approaching the corresponding list of vertices of $F$, one point per vertex. Form the support slack matrices for these fixed directions against those points. They converge entrywise to the slack matrix of $F$, since supports and point evaluations converge. Each admits $t$ nonnegative factors by duality in the supplied lift, choosing a preimage per point and a tight certificate per direction.

Normalize the column of each nonzero rank-one term to have sum one, absorbing the scale into its row. The row entries are then bounded by the corresponding total column sums of the slack matrices. Pad missing factors with zeros. A converging subsequence gives a factorization of the limit of width at most $t$. Such a factorization $`S=UV`$ gives a lift of $F$ by equating its facet slacks in its affine hull to $`U\lambda`$ with $`\lambda\ge0`$. All vertices have preimages by $V$ and all output points satisfy the facets. This is the elementary slack factorization argument of [Yannakakis, Theorem 3](https://doi.org/10.1016/0022-0000(91)90024-Y). Taking $`t=\mathrm{xc}(F)-1`$ proves the claim uniformly over choices for all sufficiently large $M$. There is no quantitative bit bound on this last threshold.

Finally, the hull of **ordered pairs** of all crossing endpoints has a face selecting the zero-word direction. Maximize the negative sum of the single coordinates of $`p-q`$. By (3) the value is zero exactly in that direction and strictly negative on all others, irrespective of edge length. Projection to the first endpoint proves the stated cost for pairs. Even if a different preimage is used on every edge, projecting the recorded pairs retains the same obstruction.

## 4. Exact failure and scope

This refutes paying polynomially for a hull that keeps locations throughout even one facet. It holds with the complete apex condition, arbitrary earlier refinements and, starting with a sum, full sum equality. The common padding can be installed on the original tagged pair as in [Section 3](boundary.md#3-which-costs-survive). For example the full tagged identity with a point as negative term costs at most $`2^n`$ by vertex weights before padding. The same comparison is superpolynomial in that larger budget too, since $`n=d+O(\log d)`$.

Two ways of erasing the obstruction locate the gap.

1. On this facet every normalized difference is **the same vector**. Taking just one representative in that direction or forgetting the common location before taking the hull discards the hard face. The example therefore gives no superpolynomial lower bound on the cost of (2).
2. Allowing every point tied at price zero would even admit all of $Z$ in the unscaled padding component. With the $`T_\circ`$ evaluation changed to $-20$ in the sign test, every vertex subset can coexist with every graph-edge segment. Thus allowing illicit locations at the subfacets spoils the independent-set deduction. Whole-face equality in the original problem supplies no permission to narrow the choices at those ties.

[Angulo, Ahmed, Dey and Kaibel, v2, Theorem 18](https://arxiv.org/pdf/1309.2545v2#page=9) already show a polynomial-to-exponential jump upon discarding all vertices of a facet. The filter here is the set of maximizing locations over a prescribed open part of **price** space in an unchanged correlation test. Compare also [the earlier use of the graph family](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `cf7fdb74fdfe721f478585d25111ef4c8641bf33` for a product of slack tests. No such product is used here. These are author deductions, with priority open.

[Endpoints.lean](Endpoints.lean) checks the exclusion with weak signs, strict attainment, independent scalar prescription and the slack perturbation bound. The printed axioms use only `propext`, `Classical.choice` and `Quot.sound`. [endpoints.py](endpoints.py) checks 10,000 weak sign cases, 33,866 graph and subset pairs through five labels, 13,224 admissible pairs and 8,192 scores with exact integers. The face projection, limit, uniformity over selections and external graph lower bound remain outside Lean.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
python3 -B "$d/endpoints.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Endpoints.lean"
)
```
