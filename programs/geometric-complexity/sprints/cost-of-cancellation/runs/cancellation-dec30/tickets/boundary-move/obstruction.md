# A boundary score whose winning covers cannot all cross

**Candidate counterexample.** Use the [same short marks and replacement](transport.md), with $q=60$, including the original choice of color pairs. In the **closed** test the trace works. Here open the marked tubes and allow one nontrivial meridian. Both endpoints still give exactly the same observations and the same classes under the common-exterior bijection. Yet there is a choice of tree and orientations for which even the union of all oriented bordisms with product marked boundary and extending five-sheeted cover misses winners on **both** sides. No prescribed matching of ties is assumed.

## One boundary condition and one price

Use any [ordered host with the cap construction](https://github.com/amcnamara/research-complexity/blob/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) on $n\ge2$ measured vertices. This includes the [common host](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/routing.md) with $n=a(2a-1)$. Place the first singleton $K$ as a surface-circle parallel in a thin collar at its cap. Reserve the intervening product annulus to the cap. All other marks can stay on the outside of that narrow collar, using their prescribed parallel excursions there. The ball exchange is away from it. These are bounded local choices in the original templates. Use the annular framing on $K$.

On every other mark prescribe trivial meridian. This lets us fill those tubes back at once. On $K$ prescribe **identity parallel and a three-cycle meridian**, up to simultaneous conjugacy. Price every other singleton by $+1$ on its moved-sheet count, all remaining coordinates by zero. Use connected five-sheeted covers over each fixed base up to isomorphism. This boundary experiment differs from the original closed test precisely in allowing that nontrivial meridian with the indicated parallel. No additional prices on the cap interiors or on a chosen cover are used.

Let $p$ be the least odd integer at least $n-1$ and put $`b=8^{p-1}`$. The following claims hold on this one price.

* There are $148b$ tied classes at each end. The common-exterior matching preserves every old reading, yet no pair in that matching extends over such a bordism.
* Even allowing a different oriented bordism for **each** pair, at least $68b$ winners on each side have no partner. Any one-to-one partial matching using extensions has at most $68b$ pairs. These are necessary bounds. Existence of a pair attaining the permitted residue is not asserted.

## Arrange the drilling word

Use the two fixed padding summands away from all marks. In the first subdivision call the edges along $K$ marked. In the second subdivision use the reviewed colors **01 and 23**. A contact corresponds to a flag in the first subdivision,

```math
v\subset e\subset f\subset \sigma ,
```

of vertex, edge, triangle and tetrahedron. It joins the disk nodes $(v,e)$ and $(f,\sigma)$. Delete the two nodes $(v,e)$ for each marked $e$ temporarily. The remaining contact graph is connected. Each first tetrahedron has at most one marked edge because an edge on the old graph has first-subdivision colors 01. Among its four faces the adjacency graph across unmarked edges is a complete graph missing at most one edge. Each adjacency is implemented by a common surviving node $(v,e)$. Every surviving such node meets a face. Neighboring tetrahedra also connect across their common face using either endpoint of any unmarked edge there. The dual graph is connected.

Take a tree on that remainder. For each marked $e$ attach both removed nodes as leaves to the same $(f,\sigma)$ with $e\subset f\subset\sigma$. Their two contacts are consecutive along that disk circuit, since the flags differing only in $v$ share the face omitting color zero. When the tree switches splice the leaves, these two excursions remain consecutive with only that connector between them. No other switch splits their shared dual edge.

In the complement of $K$ each excursion is a signed meridian. Indeed its dual disk intersects the curve once at the midpoint of the corresponding second-subdivision edge. Both disks and the short joining path lie in the open star of $e$ in the first subdivision. Each flag point in the disks has positive barycentric coefficients on both endpoints of $e$. That open star is an open interval times an open disk, with $K$ the central interval. Thus the connecting path identifies the two meridians with the same orientation convention. A pair with opposite signs cancels as based excursions after transport to one contact. This argument uses the intervening path and does not commute meridians based at different places.

Orient all pairs oppositely except **one** pair with equal signs. After removing the cancelling excursions, all remaining disk circuits except the exceptional pair bound disks missing $K$. The remaining tree tour without that pair contracts in the complement by successively splicing these null loops. Restoring the pair inserts a meridian square or its inverse up to conjugacy. The tangle strings are homotopic to their center routes off $K$. It follows that in $W$ with the $K$ tube removed, the drilling knot $J$ represents a conjugate of the square of a meridian of $K$, up to inversion. In the closed $W$ it is still null-homotopic. The reviewed contraction, framing and hyperbolic filling hypotheses downstairs all hold. The orientation choice and tree have linear size. This is an allowed instance of the construction, with no assertion that every tie-breaking convention makes this choice.

## Count the classes on the old side

Work in one based frame and compose permutations rightmost first. The sign is trivial. Indeed the complement of $K$ in an integral homology sphere has first homology generated by its meridian, which here acts evenly. Use the [verified cap equations](https://github.com/amcnamara/research-complexity/blob/2a9097e08b82d3d3de73ddb2f8b922aea2abc38a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) in $`A_5`$. For a cap write

```math
h=A^3=B^5,\qquad r=A^{-1}B^2,\qquad \ell=h r^{-15}.
```

The common circle on the product side has image $m$. At the distinguished collar, removing the parallel makes a pair of pants times the parallel circle. The circle acts trivially by the boundary condition. Two of the pants directions give $m$ and the cap meridian $r$, with the third the drilled meridian. Choosing basings and orientations, write $r=m\delta$ with $\delta$ an arbitrary three-cycle. Reversing the product order just conjugates the free choice of $\delta$ by $m$. Conversely these data determine the collar action. There is no extra stable letter, since the pieces join along a tree. The original sphere exchange still preserves the group in the presence of this disjoint collar.

The other caps have meridian $m$, and the terminal filling still gives $`m=c^{-15}`$ for a surface boundary $c$. In $`A_5`$ this makes $m$ trivial or a double transposition. In the trivial case every other cap is trivial by normal generation and all priced counts vanish. In the second case each other longitude is $1$ or $m$. Call the latter cap active. The surface relation, with the distinguished parallel trivial, requires odd total activity including the extra unmeasured parity cap. Every priced count can be four simultaneously by making all $n-1$ other measured caps active and choosing the parity bit accordingly. This gives $p$ active caps and is necessary to win. The paired readings with the original routes are also fixed, since these routes are on the product side of the collar and the distinguished surface boundary is trivial.

For fixed double transposition $m$, an inactive ordinary cap has $A=B=m$. On an active cap $h=1$ and $`A m=B^2`$ must be a five-cycle. Indeed $A$ has order dividing three and $B$ order dividing five, so $A m=1$ is impossible. A three-cycle $A$ must meet both pairs of $m$ and its fixed point to join the three cycles into one. All eight choices do so, and determine $B$ by squaring in reverse, $`B=(A m)^3`$. This makes every winner transitive. Simultaneous conjugation fixes $m$ to one chosen double transposition. Its centralizer in $`S_5`$ has order eight and acts freely on the eight active choices, since a permutation commuting with a five-cycle is a power of it and no nontrivial such power commutes with $m$. Fix the first active choice. No relabeling remains. The remaining ordinary cap choices contribute exactly $b$.

For the distinguished cap, $\ell=1$ forces $`h=r^{15}`$. The table gives counts per fixed $m$, before multiplying by $b$.

| Order of $r$ | Choices of $\delta$ | Choices of $(A,B)$ per $r$ | Total | Of these, order five with $A\ne1$ |
|---:|---:|---:|---:|---:|
| 2 | 4 | 1 | 4 | 0 |
| 3 | 8 | 7 | 56 | 0 |
| 5 | 8 | 11 | 88 | 80 |

For the first column of counts, using the fixed point of $m$ and both letters of one pair gives order two. Omitting the fixed point gives order three. Using the fixed point and one of each pair gives order five. For order two the cap is inactive as above. Otherwise $h=1$ and $`A r=B^2`$ must be identity or a five-cycle, again determining $B$. For order three take $`A=r^{-1}`$ or a three-cycle meeting the support of $r$ in just one letter, with six possibilities. For order five take $A=1$ or one orientation per triple. To see the latter, cut the cyclic word just before the three letters. The original successor order on the three cut arcs is a three-cycle. Multiplying it by one of the two three-cycles keeps one cycle and multiplying by the other gives three. This proves the table and the class count.

## A number that any extension must preserve

For a closed oriented three-manifold $Y$ with a five-sheet action use its principal $`S_5`$ frame bundle $E$. Fix $H=\langle(123)\rangle$, identify it with the additive group of $`\mathbb F_3`$ and form the associated 40-sheet cover $E/H$. The principal $H$-bundle $E\to E/H$ gives $`u\in H^1(E/H;\mathbb F_3)`$. Use the Bockstein $\beta$ of the coefficient sequence with middle term $\mathbb Z/9$ and outer terms $\mathbb Z/3$, the injection being multiplication by three. Put

```math
D(Y,E)=\langle u\smile\beta u,[E/H]\rangle\in\mathbb F_3 .
```

Sum over components with their lifted orientations. Changing the generator negates both factors. Conjugacy preserves the number since it preserves the isomorphism class of the principal bundle. Any extending action makes the two numbers equal by naturality and evaluation on a boundary, even if the image in the interior is larger.

To apply it here, close the other marks by their meridians and close $K$ by its prescribed parallel. These slopes have identity image. An extension over any proposed relative bordism closes too, by attaching solid tori times intervals to the product boundary. The bundle over each boundary cylinder is a pullback and extends since the slope dies. A change of frame along an end does not change the closed isomorphism class, by uniqueness of descent from the exterior. Thus the resulting closed $D$ is necessary for **every** allowed pairing.

We use three elementary evaluations.

1. **Replacing a filling.** For the same action on a common region, the change of $D$ is the number on the new filling glued to the reversed old filling via their boundary charts. Use the same identification of bundles from the common region. On the associated covers take compatible fundamental chains and a common classifying map for the cyclic bundle on the union of the three pieces along the common boundary. Evaluate a single representing cocycle there. The common region cancels. This also proves additivity under connected sum by taking the splitting sphere and trivial balls. An action factoring through a free group gives zero, since on a graph every degree-one class on the associated cover lifts modulo nine.
2. **A cyclic test.** On a closed oriented three-manifold with cyclic group of order $d$ divisible by three but not by nine, suppose the generator acts by a three-cycle. Exactly four cosets in $`S_5/H`$ are fixed, since the normalizer has size $12$ and $H$ has size three. On each such copy the class is a nonzero homomorphism to $`\mathbb F_3`$, unique up to sign. It cannot lift to $\mathbb Z/9$, since every possible generator lift has order nine. Hence $\beta u\ne0$. The first and second cohomology over the field are each one-dimensional by duality, so their pairing is nonzero. All four copies contribute equally. The other orbits have length three and trivial induced cyclic bundle, since the stabilizing loops act by the identity. Thus $D\ne0$. This number depends only on the oriented piece and the conjugacy class of the image of the generator. For image order prime to three, the intersection with every conjugate of $H$ is trivial and the number is zero.
3. **Change at the drilling knot.** For each natural pair, the two fillings glued oppositely have cyclic group of order $60$ generated by $\lambda$, by the slopes $\mu$ and $\mu+60\lambda$. In the old filling this parallel acts by a conjugate of $`\delta^{\pm2}`$, a three-cycle. The first two evaluations give the **same nonzero shift** $\Delta$ for every winner. Padding contributes zero since it has trivial image. This alone excludes every natural pair.

## Why switching partners at a tie cannot work

It remains to control the **set** of old numbers, since a shift could permute a set with three values. In the old closure, filling the distinguished parallel on the drilled collar splits off the zero surgery $R$ on its torus knot. Take an arc from the drilled cuff back to itself separating the other two cuffs. Its product annulus caps by two disks in the new solid torus to give a splitting sphere. Each side, after capping the sphere with a ball, fills its adjacent piece along the parallel. One can see this by cutting the pants along the arc into two annuli. On each remaining torus collar the disk filling attaches a two-handle along the circle and the ball finishes a solid-torus filling. On the cap this kills precisely $\ell$, the preferred longitude.

The outside contributes a constant $`D_0`$. In common frames all its product and terminal images are fixed. To check independence of the remaining active choices, cut off each such exterior and fill both sides separately along the primitive difference of longitude and meridian, changing signs as required by the boundary convention. Both images are $m$. The two solid tori so inserted, glued oppositely, give a double with identical meridian slopes and group $\mathbb Z$, contributing zero by evaluation 1. Therefore the number is the sum of the two capped numbers. All active choices are conjugate on their own capped piece. The other pieces are fixed. No independent conjugation of a *whole glued action* was used.

For $R$ the representations with $A,B$ commuting contribute zero, since the abelianization is $\mathbb Z$. This covers the row of order two. For the other rows $h=1$. We detail the Seifert calculation to keep the sign dependencies visible.

The exterior of $T(3,5)$ fibers over a disk with two exceptional fibers of orders three and five. For instance use the circle action of weights three and five on the unit sphere in $`\mathbb C^2`$. A regular orbit on a product torus is the knot and the axes are exceptional. Removing the three orbit neighborhoods leaves a pair of pants times the regular circle. The circle represents $h$ up to inversion, since it runs parallel to the knot on its torus and winds three and five times around the two Heegaard solid-torus cores respectively. We use the [torus-knot convention](https://arxiv.org/pdf/1303.4943v5#page=14). On the knot boundary $`\ell=h r^{-15}`$, so the third filling in $R$ has distance fifteen from the regular fiber. The other distances are three and five. In each axis torus the core gives $A$ or $B$ up to orientation and basing, and a section direction maps to a power of that generator prime to the corresponding distance. This follows from the determinant-one basis change with the regular fiber. At the third cuff $r$ is a section direction. Changing a section by fiber turns has no effect here.

Instead fill all three cuffs along the regular fiber, which is allowed since $h=1$. This gives a free group, hence zero. Replace the fillings one at a time. Each correction is on the double of two solid tori with the indicated distance, hence cyclic of that order. The section direction generates this cyclic group. The middle correction of order five always vanishes. The order-three correction is a fixed nonzero $c$ when $A$ is a three-cycle and zero when $A=1$. The order-fifteen correction vanishes for $r$ of order five. For $r$ of order three, both the order-three and order-fifteen corrections are constant throughout that row, since $A$ always has order three and all three-cycles are conjugate. Their sum is zero by the example $`A=r^{-1}, B=1`$ in that very row, which factors through the abelianization. This avoids choosing a sign by comparing unrelated lens-space charts.

Consequently precisely the last column of the table contributes $c$. After subtracting $`D_0`$ and dividing by $c$, the old multiplicities at $0,1,2$ are

```math
(68b,\ 80b,\ 0).
```

The new list is translated by $`d=\Delta/c\in\{1,2\}`$. The two supports overlap in one value. On one side its multiplicity is $68b$, on the other $80b$. This proves both failures of totality and the matching bound. Reversing the move negates the shift and gives the same bound.

**Scope.** The construction and its adversary use one old set of short loops and the same prices. The obstruction only prices the extra demand for an extending flat action. It survives arbitrary interior size and allowing relations at ties. Endpoint scalar computation pays none of it. With the disk choice in [the positive trace](transport.md) even that extra demand is inexpensive. The example supplies no invariant lower bound for unrestricted scalar circuits or lifts.
