# Keeping the two pruning counts under control

CERT · circuit · candidate

A short **raw** weight interval alone need not fix the count used by the earlier residual. The following construction makes its variation a constant times the number of raised permissions. It also puts the restricted words inside the actual smaller disagreement. We give the local argument first.

## Fixed experiment

Use the [ordered split family](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled four-regular graph, request order, matching, split trees and singleton charge at the first core vertex are fixed before all circuits. There are $`P=16v`$ star permissions. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Accept the upward closure $U$ of coherent edge-address rows. Reject the downward closure $V$ of common binary edge tables meeting the charge equations. Require zero error on both closures, with free gaps. Count physical binary AND and OR and unary NOT gates once each including input complements, with nonuniform design and free inputs, constants, wires, depth and fan-out. The comparison cap is $`P^8`$. Retain [the three lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, full-alphabet Index lifting and connected rational Tseitin degree. The placement and upper implications below need only the supplied graph geometry.

As in [the earlier two prunings](../l3-minimal-faces/bypass.md#two-positive-computations) at `45f4869a5013715a7aecdc9394ceb1c606f47e94`, let $D$ retain the surviving enabled stars, and form $H$ by adding every flip on edges whose slope one is absent at either end after the dual pruning. The dual local states are slope vectors annihilating all differences of enabled stars. Both prunings require edge agreement and keep assignments on at most three vertices with one further extension. We use two elementary facts.

* A family of honest local assignments on every set of at most four vertices, closed under restriction and extension to that size, survives on sets of at most three. Induct over the pruning rounds, using the fourth vertex for the demanded extension.
* At a fixed point, a value forced at a vertex propagates across an edge, and along any chain of deterministic implications. Indeed a surviving singleton must extend to its neighbor with a surviving singleton there.

All unspecified incidences in the layout are fixed to zero. On such an edge the primal bits agree and the slope is unconstrained at both ends. For a vertex with a specified list on the used edges, take duals only on these edges. On an even or odd parity list of arity two or three the dual bit pattern is all equal. On an all-equal list it has even parity. Degree two transmits equality on both sides.

## An equality link with a movable defect

Start with a complete bipartite graph with $m$ vertices on each side, $`m\ge16`$. Expand each vertex into a trivalent tree of its incident edges, using its minimal connecting subtree. Subdivision vertices are allowed. Each original crossing joins its two trees by a path. Give the resulting network one or two external legs at distinct subdivision points, turning those points from degree two to three. The underlying graph before adding the legs is called the body. No hanging trees are included in it. We will also use long subdivisions of this same network.

The body remains connected on deleting any one vertex. To see this inside a branch tree, every remaining piece of that tree has a crossing to the opposite side, and the other branch trees are connected through their unaffected crossings. Inside a crossing, the two sides still connect by other crossings. This also covers the attachment points. For general deletions, mark the branch trees hit and both endpoints of every crossing hit. At most twice the number of deleted vertices are marked. The unmarked trees and their mutual crossings form a nonempty connected subgraph whenever fewer than $`m/2`$ vertices were deleted. It shrinks under further deletions. Use its component in the undeleted body as the allowed location for a defect.

Call the body with even parity at all sites a **parity link**. In genuine solutions summation forces equality on two legs. Every common value extends by paths. With one leg and odd instead of even parity at one prescribed vertex, its only possible value is one, which extends. More generally a connected binary incidence system with given local parities and fixed leg values is soluble exactly when the totals agree, by leaf elimination on a spanning tree. Call the same body with all-equal lists an **equality link**. With two legs it transmits the same global equality. Its local behavior in the dual is that of a parity link.

For the parity case, fix the leg values independently. If their total disagrees with the sum of the demands, allow a single wrong parity at any vertex of the indicated component outside the observed set. In the agreeing case use no defect. Observe the resulting edge assignments only on the given vertex set. Moving a defect along a path in the old component by toggling the path edges takes it to the smaller component when extending observations. No old star changes. This proves the first pruning fact for these assignments. Moreover **every** local star of the right parity matching the attached leg, if any, is seen at a single vertex. Fix it there and solve on the connected remainder with the same choice of defect outside that vertex. The total condition holds because the fixed star has the required parity. In the equality case just use a single common value.

## Join many links

Take a simple subcubic network of ternary parity sites and ternary equality sites, with degree-two wires, unary permissions and a source. Replace each connection between logical sites, including each permission connection, in series by a parity link and an equality link. Place the parity link first from a permission. The source itself is a one-leg parity body with a single odd demand. Separate it from its logical neighbor by the same pair of links. Orders on other connections are arbitrary. A unary permission permits just zero when disabled and both bits when enabled. There are no other unary ends. Subdivisions by degree-two wires anywhere are allowed. In particular one may route all the internal edges of the bodies. All bodies are disjoint except for the specified connections.

For a simultaneous pruning proof in the primal, remove the parity bodies temporarily, leaving stubs. Each remaining component is a wire or equalities with a free common value, one unary with a possibly pinned value, or a single logical site with its incident copies reaching stubs. Adjacent removed bodies may simply share a connecting bit. Choose independently any consistent assignment on each such part. The three-bit lists allow either bit at each individual incidence. The two legs of a removed body may now have different values. Restore every removed body with the preceding local strategy. These choices define one family by taking all such exterior choices and restricting the resulting local assignments. For extension one keeps the witnessing choices and moves only defects. Every unpinned stub can take either bit, so the single-star assertion applies. No logical site requires an assignment on the other side of a removed body.

For the dual interchange the roles of the bodies. The source is now all equal with one leg, allowing either value. A disabled permission permits both slopes and an enabled permission pins slope zero. In the latter case the pin propagates through the first body, now all equal, stopping at the first trivalent site of the next body, now parity. The same separated-components proof applies. In either argument a constrained end touches the first parity body on its side at only **one** leg. Other legs can be chosen freely. No parity body faces two unary restrictions. This is why one link of each kind is used in series.

## The exact change per permission

Every physical vertex other than the following has the full list of locally possible stars surviving the primal pruning. With a disabled permission, on the wire from the unary site up to the first trivalent attachment of the first body only zero survives. At that attachment exactly the two even stars with entering bit zero survive. These equalities follow in one direction by propagation and in the other by the local family. If there are $a$ intermediate degree-two sites before this attachment, enabling the permission therefore gives

```math
 \Delta |D|=1+a+2.                                               \qquad (1)
```

For $H$, with a disabled permission there are no forced-zero slopes along its connection. With an enabled one, let $F$ be the edges from the permission through the entire first body and up to the first trivalent attachment of the second body, **including** the edge into that attachment. All these slopes are forced zero. No other used edge there has forced-zero slope. In particular at the stopping site each of the two other incidences has support for slope one. A true solution of the dual is not needed for this assertion. It follows from survival of the local family. These sets $F$ for different controls have disjoint endpoints.

Write $`M_v`$ for the constant enabled list at any other vertex and $`F_v`$ for these incident edges of $F$. Off the unary site the new list is the union of the translates of $`M_v`$ by all subsets of $`F_v`$. Hence the change is exactly

```math
 \Delta |H|=1+\sum_{v\ne\text{unary},\ F_v\ne\varnothing}
 \left(\left|M_v+\mathbb F_2^{F_v}\right|-|M_v|\right).            \qquad (2)
```

Here the sum of sets denotes pairwise binary sums, with the second space extended by zeros. The first one pays for the newly allowed unary star. No forced edge with an unrelated endpoint is used. Thus both changes depend only on the layout up to the second attachment. The [physical installation](host.md) keeps that part bounded independently of $P$, even though the subsequent routed wires can be long.
