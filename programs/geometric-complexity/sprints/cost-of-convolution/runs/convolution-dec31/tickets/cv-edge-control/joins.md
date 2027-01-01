# Distinct target ties and shallow contacts at every edge

**Counterexample under the faces obligation.** Even requiring the target ties to vary does not force a row count growing faster than $`D\log D`$. Here the joining face is a genuine join with the prescribed edge as one factor. The two visible contact faces have **constant** ambient codimension. The [pyramid control](prism.md) separately gives the first numerical count at linear cost but has too few target faces for this stronger test.

Take the numerical conclusion in [cv-micro, quantifiers](../cv-micro/shallow.md#quantifiers) at `b0c82295ffc5abf63193191063cec464e0627f03` as given. The claim being falsified is that these counts and codimensions alone on a full-dimensional binary body imply a larger order of lift cost. The geometry of its particular target is outside this test.

## Statement and quantifiers

For every sufficiently large $D$ write $`D=6m-1+r`$, $`0\le r\le5`$. There is a full-dimensional binary polytope $C$ and one fixed pair $`R=C+Q`$ with bounded real lifts using $`O(D\log D)`$ inequalities **in total**. Write $`P^w`$ for the whole maximizing face and $`\mathrm{dir}(F)=\mathrm{span}(F-F)`$. In this pair the following hold.

* At **each** edge $e$ a nonzero price $`w_0`$ exposes the join of $e$ with a disjoint cardinality indicating polytope. Arbitrarily near this same price there are $`m!/2`$ distinct prices $w$ in the closure of the wall exposing $e$ alone. The faces $`C^w`$ all retain $e$ and are pairwise distinct.
* At these prices the negative direction spaces are pairwise distinct. So are the positive direction spaces, hence the positive faces. Both $`Q^w`$ and $`R^w`$ have dimension at least $`D-24`$, and are contained in the corresponding faces at $`w_0`$.
* One can instead move onto the open edge wall with the same count and codimension bounds for both bodies. In that version the target face is always $e$.
* Even after dropping **all** contact requirements and allowing arbitrary redesign, the minimum total cost for this $C$ is $`\Theta(D\log D)`$. The large negative motions themselves can be erased. They are features of a single inexpensive pair.

Since $`m!/2=2^{\Theta(D\log D)}`$, the same pair meets both count requirements with more room in the dimension bounds. The observation is exact and simultaneous. Prices may depend on the edge. Neither lift may depend on the price.

## Three independent blocks

Use three copies of the cardinality indicating polytope
```math
 H_m=\mathrm{conv}\{v_A=(\mathbf1_A,e_{|A|}): A\subseteq[m]\}.
```
The bit coordinates are $`x_1,\ldots,x_m`$, the size coordinates $`y_0,\ldots,y_m`$. Each displayed binary point is a vertex by coordinate extremality. The equations are $`\sum y_k=1`$ and $`\sum x_i=\sum k y_k`$. Differences within size one span the zero-sum bit space, and projection to the size coordinates gives the full simplex. Thus $`\dim H_m=2m-1`$.

Form the join of the three copies and $r$ additional single vertices. Each copy is supported on its own coordinate block and each additional vertex on a separate unit coordinate. The affine hull has three bit-sum equations as above and one total mass equation summing all size coordinates and additional coordinates to one. Indeed each block contributes its own direction space, and the block masses and singletons range over a simplex of dimension $`2+r`$. Thus the dimension is $D$. Delete the last bit coordinate in each block and the size-zero coordinate of the first block. The mass equation recovers the latter and the bit sums recover the former three. This gives the required full-dimensional binary $C$. In what follows price lists use the original coordinates. Restriction to the affine hull and this change of coordinates carry all faces and direction spaces bijectively, changing the objective only by a constant on the target. Use the linear part of the coordinate map on negative directions.

### Faces of one block

For an order $`\pi`$, give the bit in position $i$ price $`p_{\pi(i)}=m+1-2i`$. The top $k$ entries sum to $`h(k)=k(m-k)`$. Every replacement of a top entry by a later one loses at least two. The score
```math
 p\cdot x-\sum_{k=0}^m h(k)y_k
```
is nonpositive, with equality exactly at the prefixes, including empty and full. The resulting simplex of prefixes determines the order. The factorial face count and its ordinary cost implication are already in [Pashkovich, v3, p. 3](https://arxiv.org/pdf/0912.3446v3#page=3). The following test uses those faces on a block disjoint from the endpoints.

For later use a single vertex, or the endpoints of any edge **within** a block, can be exposed at value zero with a very small change to these scores.

1. A single vertex, or two nested sets, can be made prefixes of the same order. Subtract one from the size price at all sizes other than those requested.
2. For two different sets of equal size $k$ related by exchanging one element, place their common elements first and the two disputed elements next. Use the midpoint of the two price vectors swapping positions $k$ and $`k+1`$. The best bit sum at size $k$ drops by one, attained at exactly these two sets. All other prefix sums stay the same. Use size prices $`-h(j)-1`$ for $`j\ne k`$ and $`-h(k)+1`$ at $k$.
3. No other pair is an edge. For incomparable sets exchange an element on each side of the difference. The midpoint is unchanged, including the size coordinates. Unless this just interchanges the endpoints, the new pair is disjoint from the original pair of vertices. A supporting hyperplane through the original segment must also contain the new pair.

In both exposing cases the size prices equal a constant minus $`h(j)`$ outside the one or two requested sizes.

## The common negative body

In each block put the following two factors in complementary coordinate spaces of the direction space of the join.

* On the zero-sum bit space $L$, of dimension $`m-1`$, take the polar $B$ of the centered permutahedron $`\Pi=\mathrm{conv}\{p_\pi\}`$ in $L$. Here $`p_\pi`$ denotes the full list assigned according to order $`\pi`$. Differences of swapped vectors span $L$, and their orbit average is zero, so zero is interior in $L$. Each order exposes a facet of $B$ with direction $`L\cap p_\pi^\perp`$. Indeed $`p_\pi/\|p_\pi\|^2`$ meets just that defining inequality with equality, since the order vectors are distinct with equal norm.
* In the size coordinates take the sum of the $`m-2`$ segments from zero to
```math
 g_j=e_j-3e_{j+1}+3e_{j+2}-e_{j+3},\qquad 0\le j\le m-3.
```
The first nonzero coordinates prove independence. These directions annihilate constants, linear functions and quadratics of the size. They satisfy both homogeneous block equations. A price equal to a quadratic plus corrections at $s$ indices can affect at most $`4s`$ of these segments. The remaining segments lie wholly in the exposed face.

For the midpoint bit price $z$ of an adjacent swap, the face of $B$ has codimension two in $L$. In fact the two defining vectors are linearly independent for $`m\ge4`$. The products $`z\cdot p_\rho`$ are largest exactly at the two orders that sort $z$. Exchanging a reversed pair of unequal entries strictly increases that product. The common value is $`z\cdot z`$ by averaging. Thus $`z/\|z\|^2`$ meets exactly the two indicated equalities and lies strictly inside all other defining halfspaces. Their intersection is the full maximizing face for $z$ since the two nonnegative deficits average to zero there.

All six factors together span dimension $`3((m-1)+(m-2))=6m-9`$. Choose any complementary basis in the full direction space and add one unit parameter segment along each of its $`8+r`$ vectors. This direct sum defines $Q$, once and for all. For explicit choices in each block take the two vectors with size part $`e_j-e_0`$ and bit part $`j e_m`$ for $`j=1,2`$. Pairing the size parts with the first and second moments gives independent pairs, whereas the third differences kill both. Use the differences of the remaining size-zero or singleton representatives from the first size-zero representative for the other $`2+r`$ directions.

## The same pair at every edge

Given an edge $e$, its two endpoints touch at most two blocks or singletons. An edge internal to a block must be an edge there by restricting its exposing price. Pick an untouched block $J$. Use these prices for $`w_0`$.

* Give the touched blocks the vertex or edge scores above. Give touched singletons price zero.
* Give $J$ the zero price. Give all other untouched blocks constant score negative one by the size coordinates, and every remaining singleton price negative one.

The exposed face is exactly $`e*H_m`$ with the second factor in $J$. The price is nonconstant on the join, since some vertices lose. Thus its visible linear part is nonzero. No choice of endpoints, including two singletons, requires a new lift.

For each permutation use the prefix score on $J$ multiplied by a common $`\epsilon\gt0`$ and added to $`w_0`$. The whole exposed target face is now the join of $e$ with that prefix simplex. The ties are different because their intersections with $J$ recover the order. Subtracting a further positive constant on $J$ via its mass makes the exposed face exactly $e$, proving closed-wall membership. For the open-wall variant subtract $`\epsilon`$ on $J$ from the start. All prices can be arbitrarily near $`w_0`$ simultaneously, and finiteness of the vertices of $Q$ and $R$ ensures nesting inside their old faces for sufficiently small perturbations. A unit normalization of prices, if desired, preserves these conclusions.

The direction spaces of the factors of $Q$ are independent, so losses of dimension add. The touched bit factors lose at most two dimensions in total, either one for each vertex or at most two for one internal edge. The size directions lose at most eight dimensions in total since there are at most two exceptional sizes counted with blocks. On $J$ only one bit dimension is lost and the size prices are quadratic. Untouched constant scores affect neither type of direction. Charging the entire complement gives
```math
 D-\dim Q^w\le 2+8+1+(8+r)\le24,\qquad
 D-\dim R^w\le D-\dim Q^w .
```

Indeed $`R=C+Q`$ gives $`R^w=C^w+Q^w`$ for the **whole** faces at every price. This includes zero. For either visible face, intersect its direction space with the bit space $`L_J`$. This intersection contains the active polar facet directions and is annihilated by the price. Hence it equals $`L_J\cap p_\pi^\perp`$. Equality of these hyperplanes forces the vectors proportional, thus equal or opposite by their common norm. Keep just the orders with the first bit priced above the second. Exactly half remain. More explicitly, if prices $u,v$ on $`L_J`$ agree in sign on $`a=e_1-e_2`$ with both positive there, and the observed directions coincide, then $`u(a)b-u(b)a`$ is killed by both prices for every $`b\in L_J`$. Hence $`u(a)v(b)=u(b)v(a)`$ and all comparisons agree by taking bit differences for $b$. This is the step checked by `Layers.recoverOrder`. The motion at any point of the target tie has the full negative face dimension by the same contact calculation as in [the open-wall test](prism.md#every-edge-all-signs).

The count is per prescribed edge. Even global distinctness across edges is possible at the same asymptotic scale. There are at most $`(3\cdot2^m+r)^2`$ edges. Choose equal sublists successively, of length $`\lfloor (m!/2)/(3(3\cdot2^m+r)^2)\rfloor`$. Each earlier choice rules out at most one order by negative directions, one by positive directions and one by target ties at the next edge. Each length is still $`2^{\Theta(D\log D)}`$. This observation concerns the varying-tie version.

## Checking access from the open wall

The projection to the first six factors also tests whether the large contact is visible by approaching from prices exposing the edge alone. Compare [the polar pyramid in cv-micro](../cv-micro/ranks.md#a-control-with-the-same-order-of-charge) at `8197af90b81df16a067eb2e93fff9263e02e1c46`. That control already has factorially many polar facets and large traces at one specified edge of a different body. Here we check the visible trace at **every** edge of the binary join.

Fix any finite list of points of $Q$ meeting the negative maximizing face at every price exposing exactly $e$ in a neighborhood of $`w_0`$. Take the varying-tie prices $w$ inside that neighborhood. Write $`Q^w=F+G`$ as a direct sum, with $F$ in the first six factors and $G$ in the complementary segments. Project along the latter. Then the convex hull of the list points in $`Q^w`$ projects **onto** $F$.

Indeed the edge direction is outside $`\mathrm{dir}(F)`$.

* Between different factors of the target join, the edge changes the masses. Within a block between different sizes, it changes the bit sum. Neither change is possible in the first six negative factors.
* Within one size the exchanged bit difference is nonzero on either of the two adjacent orders. The polar face directions are annihilated by both.

Consequently any linear functional on $`\mathrm{dir}(F)`$ extends to a price annihilating the edge direction. Decrease that price on the spare block $J$ by a sufficiently large multiple of its mass. This preserves the restriction and the tie on the edge, and makes every tied spare vertex strictly worse than the endpoints. Add a sufficiently small positive multiple of the resulting price to $w$. Then the new target face is exactly $e$ and the new negative face lies inside $`Q^w`$. A list witness for it projects to a maximizer of the chosen functional on $F$, since the complementary component can be held fixed in the direct sum. Applying this to directions exposing the individual vertices proves the assertion.

In particular the list trace has dimension at least $`\dim F\ge D-24`$. Its direction space projects on the spare bit space to the same hyperplane that distinguishes the orders. This check concerns visible projections only. It makes no claim about the ranks of rows on hidden differences in the [later statement](../cv-micro/result.md#statement-and-proof-map) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`.

## Total price and the minimum

Let $s$ be the number of comparators in a sorting network on $m$ positions. The sorting cost uses the established $`s=O(m\log m)`$ bound of [Ajtai, Komlós and Szemerédi](https://doi.org/10.1007/BF02579338). A network of logarithmic depth has at most $`\lfloor m/2\rfloor`$ disjoint comparisons per level. The count below uses [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8). All equations are free.

**Target.** For each block begin with nonnegative masses at its $`m+1`$ sizes, displayed in the size coordinates. Let the sorted bit output be the sum of the corresponding prefix indicators weighted by these masses. Require the total of all masses and the $r$ extra nonnegative singleton weights to be one. In reverse through a comparator with ordered outputs $`u\ge v`$, impose that its two inputs sum to $`u+v`$ and are each at most $u$. These two inequalities force the order and put the input pair on the segment between the two placements of the output pair. Each reverse step therefore keeps a convex mixture of permutations with the sizes carried unchanged. Conversely each vertex follows its own sort with one unit mass. The bounded lift uses
```math
                         c=3(2s+m+1)+r
```
rows. Zero block mass forces all entries in the block to be zero.

**Polar.** The same reverse comparisons from a fixed ordered vector give a bounded $`2s`$-row lift of $`\Pi`$. After eliminating equations, write it as $`Az\le b`$ with image $`u+Tz`$. By the valid-inequality form of Farkas' lemma the polar consists of $`v\in L`$ admitting
```math
 \lambda\ge0,\qquad A^{\mathsf T}\lambda=T^{\mathsf T}v,\qquad
 b\cdot\lambda+u\cdot v\le1 .
```
One additional bound on the sum of the multipliers suffices for boundedness. Choose a level including one witness at each of the finitely many vertices of the bounded polar. Convexity retains the entire polar. The count is at most $`2s+2`$ including this cap. This is an existence argument on the real descriptions.

**Both lifts.** Each independent segment costs two inequalities. Use a product lift for the positive sum, counting the negative body again. With negative and positive counts $`a,b'`$ respectively,
```math
 \begin{aligned}
 a&\le3\big(2s+2+2(m-2)\big)+2(8+r)=6s+6m+10+2r,\\[0pt]
 b'&\le c+a,\qquad a+b'\le18s+15m+23+5r.
 \end{aligned}
```
The pair is bounded and exact. The [every-parameter sign calculation](prism.md#exactness-and-limits) applies verbatim, using the dimension of the actual negative lift. No prices, individual faces or contact tests receive fresh inequalities.

**After full redesign.** For any other exact pair $`R'=C+Q'`$, distinct exposed target faces force distinct positive faces at the same prices. The preimage of the latter face under addition on $`C\times Q'`$ is the product of the two whole faces, so equality would identify the target factors. An arbitrary polyhedron with $`b'`$ inequalities has at most $`2^{b'}`$ nonempty exposed faces, by the tight rows at a relative interior point. Affine projection cannot increase this count since the preimage of each exposed face is exposed and surjects onto it. This holds for free equations and unbounded fibers. Even the $`m!`$ target faces before discarding opposite orders on a single edge force $`b'\ge\log_2(m!)`$. This is $`\Omega(D\log D)`$ already from the last half of the factors.

Thus the minimum cost **subject to these numerical contact requirements** and the unconstrained minimum for this control both have order $`D\log D`$. The argument survives separately minimizing the two lifts of the fixed visible bodies. If the visible bodies may change, the target lift with a negative point costs at most $`c+0`$ and has no varying negative directions. No exact optimizer of either minimum is asserted. Requiring large negative motion on **every** inexpensive redesign would be an additional hypothesis. The counts by themselves do not control reuse of the same rows across the many faces.

This gives no new all-large-size lower bound or consequential transfer for the original target. The first missing implication is a restriction on sharing rows specific to its geometry which excludes these examples and survives full redesign. [Verification and attribution](checks.md) delimit the formal and finite checks.
