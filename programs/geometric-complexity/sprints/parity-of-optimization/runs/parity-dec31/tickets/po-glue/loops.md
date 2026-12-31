# Odd jumps can close without common endpoints

**GLUE · [faces](../../../../../../OBLIGATIONS.md) · author result.** One endpoint per word can fail even if every odd jump on every wall is the original primitive vector. The sharp cost below counts **different edge directions of the added polytope**, not physical gates. The unrestricted size question in the [brief](../../../../SPRINT.md) stays open.

## Two choices of quantifiers

Write $`a_x=p(x)`$ for the singles and distinct products of $`x\in\{0,1\}^n`$, $`D=n(n+1)/2`$, $`N=2^n`$, $`C=C_n=\mathrm{conv}\{a_x\}`$. Take $`n\ge2`$ and any lattice polytope $Q$ with $`P=C+2Q`$. We use the geometric side of [the proposed characterization, section 2](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically). The implication to parity is immediate by additivity of support at all integer prices, ties included. The counterexamples use nonnegative lattice summands. They concern any supplied valid graph with these added terms or the polytopes themselves. They supply no small graph for $C$ or $P$.

Take a relatively open wall of prices exposing exactly $`[a_x,a_y]`$ on $C$. Work on generic patches so the exposed face of $Q$ is a point or a segment parallel to $`d_{xy}=a_y-a_x`$. One may exclude any finite extra proper subspaces of the wall span. At either side the resulting endpoint of $P$ is an actual slope $`a_x+2q`$ or $`a_y+2q'`$. Write $`E_x(y)`$ for the set of possible first endpoints over **all** such patches. On each patch the two endpoints must be taken together.

* To retain **every** patch, one pays in representatives at $x$ for the union over $y$ of $`E_x(y)`$.
* For **one crossing per pair**, choose one patch independently on every wall. Count distinct selected endpoints at each word. A single representative per word requires one simultaneous choice with count one everywhere. Call $`\{y,z\}`$ a **conflict at** $x$ if $`E_x(y)\cap E_x(z)=\varnothing`$. Even independent changes of patch cannot repair a conflict. Absence of pairwise conflicts alone is no proof of simultaneous feasibility.

Further comparisons that only subdivide constant-slope cells change neither definition. The sets use open patches, so a finite further subdivision always leaves a relative interior sample. Prices can be rational and then scaled to integers. Distinct residue words never share an actual slope.

## The integral loop

For a triangle of words $x,y,z$, choose a generic price exposing just it. Here and below genericity excludes finitely many equalities of vertices unless forced by the span of the price cone. To see exposure directly, project the binary words onto two coordinates on which the three patterns differ. Such coordinates exist by taking one split and separating the indistinguishable pair. Each other bit agrees on the three words with an affine function of those two bits. Penalize the squared discrepancies and the indicator of the missing pattern. These are quadratic on the cube. For a pair the same construction takes one coordinate. Thus the normal span of the triangle is the orthogonal complement of its difference plane. At this price all exposed differences of $Q$ lie in that plane.

Go once around the price in a small transverse plane, in order $x,y,z,x$. Strict losers at the center stay out. Put $`q_i^-,q_i^+`$ for the vertices of the exposed $Q$ face selected just inside sector $i$ on entry and exit respectively. The signed displacement **within** that sector is $`2(q_i^+-q_i^-)`$, including every intervening change. At the wall to the next sector $j$ the jump is

```math
 J_{ij}=d_{ij}+2(q_j^- -q_i^+)=\ell_{ij}d_{ij},\qquad
 \ell_{ij}=1+2k_{ij},\qquad k_{ij}\in\mathbb Z_{\ge0}.
```

Indeed exposed summand faces add, with the same orientation. A changed single coordinate of $`d_{ij}`$ is a unit. Therefore

```math
 (\ell_{xy}-\ell_{yz})d_{xy}+(\ell_{yz}-\ell_{zx})d_{xz}
 =J_{xy}+J_{yz}+J_{zx}
 =-2\sum_{i=x,y,z}(q_i^+-q_i^-).                                  \qquad (1)
```

The odd jumps alone close exactly when all three lengths agree. This only makes the **sum** of the internal displacements zero. For the three selected patches themselves, one needs each displacement zero. In an open sector the directions exposing one vertex form a convex cone, so a genuine change cannot leave and return to that vertex within the sector.

In coordinates $`a_x=0,a_y=(1,0),a_z=(0,1)`$ on the triangle, a segment $`[0,(1,0)]`$ in $Q$ gives lengths $`(3,1,1)`$. The missing displacement is $`(-2,0)`$ in $z$. Instead $`[0,(1,1)]`$ gives lengths $`(1,1,1)`$ and displacements $`(0,0),(2,2),(-2,-2)`$ in order. Both occur on the triangle of the empty word and the first two singletons by using only their single coordinates. For a zonotope the same bookkeeping adds segment by segment. Each parallel generator lengthens that side and switches back in the opposite sector. Each generator in the plane parallel to no side switches in two sectors. Other generators are locally fixed.

A simultaneous choice $`r_x`$ over the complete graph would obey $`r_y-r_x=\ell_{xy}d_{xy}`$ on every selected patch. Summing on each triple forces one common odd length $`1+2k`$ by independence of the two directions and connectedness through triangles. Equivalently $`r_x=(1+2k)a_x+2t`$ with $`t\in\mathbb Z^D`$. Conversely such a formula works **if** on every wall some open patch has $Q$ face $`[t+ka_x,t+ka_y]`$, allowing a point. This last requirement is necessary as well. It is precisely where solving just the equations on differences loses information.

## Sharp cost of disjoint endpoint sets

Let $m$ count edge lines of $Q$ up to parallelism. Let $s$ count the ones parallel to correlation sides. If $`b_x`$ counts conflicts at $x$, then

```math
 b_x\le m,\qquad \sum_x b_x\le (N-2)s+2(m-s).                      \qquad (2)
```

In fact the bounds hold even for the number of two-wall tests with a nonzero internal change on **some** local triangle loop, counting each apex and unordered pair of neighbors once.

**Proof.** A conflict forces a change within the $x$ sector on every such loop. That change uses an edge direction $g$ of $Q$ in the triangle plane. Write $`g=\alpha a_x+\beta a_y+\gamma a_z`$ with coefficients summing to zero. At the interior crossing the price losses $h,k$ from $x$ to $y,z$ are both strictly positive. Thus $`\beta h+\gamma k=0`$ and $`\beta,\gamma`$ have opposite signs. Either $g$ is parallel to the opposite side $yz$, or all three coefficients are nonzero.

The support of this expansion is intrinsic to the line. Indeed at most seven distinct correlation points are affinely independent. A nonzero weighting of the cube annihilating all monomials through degree $d$ has support at least $`2^{d+1}`$. For $d=0$ use the constant. For $`d\ge1`$ split at a varying bit and multiply by its two literals, then apply induction to the two nonzero parts. Use $d=2$ on the union of two proposed supports. In particular a side line can serve only that opposite pair, with at most $N-2$ possible apices. A three-point line can serve only that triple and at most the two apices leaving opposite signs on the remaining coefficients. At fixed $x$ each line pays for at most one pair. This proves (2).

**Sharp simultaneous failure.** Require every pair of incident walls to conflict at every word. This forces $`m\ge\binom N2`$ by (2) since $`N\ge4`$. Equality is attained by taking

```math
 Q=\sum_{\{y,z\}}[a_y,a_z].                                          \qquad (3)
```

For the walls $xy,xz$ the segment $`[a_y,a_z]`$ selects opposite endpoints strictly at every admissible price. No other summands can disguise that fact. In any decomposition of a common maximizing point all parts would have to maximize at both prices, since their nonnegative support deficits add. The segment cannot. Every side is length three on $P$, as only one segment is parallel. Thus all odd loops close and **every choice uses exactly** $N-1$ representatives per word when taking one crossing per pair.

Even the sharp $`\binom N2`$ count is possible with **unit jumps everywhere** if $Q$ is unrestricted. Take the image of the second hypersimplex

```math
             Q_2=\mathrm{conv}\{a_i+a_j : i\ne j\}.
```

The wall $xy$ selects only $`a_x+a_y`$ in $`Q_2`$. At a triple the face has the three pair sums, so all side directions occur. No other directions occur. At an exposing price a maximizing pair either has a fixed strict leader and one of the tied next words, or consists of two among the tied leaders. In both cases all maximizing pairs connect by single replacements. On an exposed edge each such replacement must run along it. The conflict persists under further additions by the same support-deficit proof. There is only one patch endpoint per side of each wall before those additions.

**Unit jumps using segments.** For a zonotope every generator parallel to a side increases its odd length. Exclude all side lines. Even for general $Q$ under that exclusion the sharp minimum is $`2\binom N3`$. A line serving one triangle serves no other, and one line cannot cover all three apices. On each unordered triple choose two different distinguished vertices. For each distinguished vertex $z$ include $`[a_x+a_y,2a_z]`$. This segment chooses the first endpoint on $xy$ and the second on both $xz,yz$, giving conflicts at $x,y$. The two segments cover all three apices. Distinct supports, or distinct coefficient lines on a common support, ensure no duplicate or side direction. Each generator is an edge direction by exposing orthogonally to it and generically to the others. Every odd length is now **one**. Both zonotopes retain the conflicts after arbitrary further Minkowski addition, although the lengths can change.

## Cheap splitting on every actual wall

For contrast let $B$ be the unit box on just the $`\binom n2`$ pair coordinates. Adding $2B$ to any given output costs at most $`3\binom n2`$ extra physical gates by adding each doubled positive part. This compares the **incremental** costs only. At every pair $x,y$ there are at least

```math
                 2^{\binom n2-(|\{i:x_i\ne y_i\}|-1)}
```

distinct endpoints over the wall on **each** side. Fix unchanged bits by unit penalties. On the changed bits take any tree and penalize by one each disagreement of the flip indicators relative to $x$ across its edges. The negative total exposes precisely $x,y$. Only tree pairs occur. Perturb every unused pair price with arbitrary small strict signs and adjust one changed single to restore the tie. A unit score gap permits all the choices. Generic refinement keeps those signs. Distinct signs force different box contributions even with an arbitrary original summand, by the same support-deficit argument.

Yet for $`Q=B`$, two translations suffice jointly over **all** walls with one chosen crossing each. A tree edge coefficient in the negative penalty has sign $`(y_i-x_i)(y_j-x_j)`$. If the changes have one sign use an arbitrary tree and positive perturbations. Otherwise choose a spanning tree of the complete bipartite graph between the two sign classes and use negative perturbations. The two selected box contributions are the all-ones and zero pair vectors. For $`n\ge2`$ one choice per word is impossible. Every jump has length one, hence would require a common translation. With all other bits fixed zero, the wall between $00$ and $11$ requires the pair price strictly positive, while $10$ against $01$ requires it strictly negative, by adding the two strict comparisons to the other corners. This shows a **minimum peak count of two**. The two walls also show why pairwise conflicts at a fixed apex need not capture a global obstruction. At any one word take the box signs $`(1-2x_i)(1-2x_j)`$. They agree with every tree needed there, so that word alone can use one endpoint on its whole star.

## Controls and cost boundary

* In $`\max(0,u,2u)`$ the middle term never wins strictly. Independent copies supply arbitrary formal residues at linear extra cost with exactly the same actual slopes as the doubled positive parts. Counting formal terms or deleting their gates without an accounting argument gives no charge here.
* In $`\max(w_1,\sum_{i>1}\max(0,w_i))`$ the final gate has $`2^{D-1}`$ possible difference lines. Set the other signs strictly and the first price to the sum of positives. In particular (2) cannot be read as an inequality counting gates. The directions in (2) also have a location requirement absent from this control.
* Perfect matchings of $K_4$ form a triangle of disjoint incidence vectors. The same loops and segment reversals occur there, with a constant-size comparison of three two-edge scores. A common assignment of actual endpoints cannot be required even for this control. No hardness inference for matching or use of a compiler enters the proof.

For one graph of binary addition and maximum, one fixed choice at each maximum determines one final linear form. Every actual slope occurs by such a choice. Counting $N(N-1)$ distinct endpoints this way gives just $`\lceil\log_2(N(N-1))\rceil`$ as a lower bound on the number of physical maxima. Nothing above proves the graph has to pay separately for its possible choices or to implement $Q$ separately. The zonotopes use large lists of segments. They refute unconditional compatibility, with no claim that forced disjointness comes cheaply in the target family. A further test must price **unavoidable** splitting under arbitrary sharing or obtain a common large family of witnesses with a separate cost bound.

## Evidence and attribution

The [brief](../../../../SPRINT.md) supplies the three controls. At published revision `c691460ccd4b460f8770211cf61912e67aab2ca0` see [merged-fan](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/adjacency.md) on contraction and multiplicity, [scalar-records](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md#when-an-earlier-separator-disappears) for uniqueness of a three-point line by the same low-degree argument, [wall-reversals](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/common.md) for simultaneous comparisons at neighboring prices, and [ir-transition](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-transition/result.md) for the distinction between internal changes and scalar costs. Those records do not serve here as charges for the output endpoints.

[Deza, Laurent and Poljak, Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5) ([journal](https://doi.org/10.1007/BF02988300)) give the triangle fact in cut coordinates, related by $`x_i+x_j-2x_ix_j`$ and the root singles. [Deza and Pournin, Lemmas 3.7–3.8](https://arxiv.org/pdf/1806.07643v1#page=9) ([journal](https://doi.org/10.4153/S0008439518000668)) treat connected fibers and adjacency under Minkowski sums. The direction-preserving map and triangle argument are classical in indecomposability, see [Wang and Yost, section 1](https://doi.org/10.1515/advgeom-2026-0006). Here the question concerns a simultaneous section by actual incident endpoints and the resulting conflict counts. Priority open. No independent review claimed.

**Exact checks.** [loops.py](loops.py) checks 2,925 transverse fans including coincident changes, 4,322 specified box witnesses through four bits, direction separation and distinct hypersimplex images through five bits and finite controls. [Loop.lean](Loop.lean) checks the coordinate telescope, the two independent coefficient equations, the interior sign test, and injectivity given strict segment reversals with arbitrary residual contributions. The geometric reduction, counts and coverage proofs above are by hand. Lean 4.19.0 reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. Replay from the root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue
python3 -B "$d/loops.py"
node graph/github_math.cjs "$d/loops.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Loop.lean"
)
```
