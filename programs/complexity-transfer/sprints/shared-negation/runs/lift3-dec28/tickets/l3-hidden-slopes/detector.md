# Removing hidden slope identifications on the cubic core

**WINDOW · circuit · candidate.** A single detector handles the hidden trees in the [earlier receiver](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/receiver.md#sharing-one-slope-on-many-edges). The detector takes $`O(P^3)`$ positive gates and **one NOT**, regardless of the number of trees, their sizes or their placement. With the [permission attachment](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/fallback.md#a-single-fixed-physical-map), it suffices to OR in one answer on the guest. This removes even simultaneous unknown identifications. The price of that answer is a separate issue.

## The comparison and the words

Use the [fixed experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison). At each sufficiently large order $v$ keep the ordered Lift2 four-regular host, split links, request order, matching and first core vertex charge, before choosing the circuit. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Each vertex lists the enabled four-bit address tuples. Accept on $U$, the whole upward closure of coherent address rows, and reject on $V$, the whole downward closure of common two-entry table columns satisfying the local parity tests. Pay once per binary AND, binary OR and unary NOT in a deterministic zero-error nonuniform circuit, including shared producers and input complements. Wires, constants, inputs, depth and fan-out are free.

Here we give **one-sided decisions** for this goal. Put $`Z=\{(F_-,F_+)=(0,1)\}`$ for the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). No membership, placement, orientation, or list of repeated coordinates is supplied. The detector will work also on raw inputs outside $Z$ under its stated conditions.

Take any of the following physical placements. These include the pure, padded, and permission examples from the [previous packing test](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/packing.md#joint-affine-and-raw-windows) in the cubic core.

* The main set $D$ is connected in the core, with at least two vertices. Use all its induced core edges. Require the parity $p$ of these addresses at a vertex, including any marked anchor request there, to equal a demand $c$. Demand one at a single vertex $d$ of $D$ and zero elsewhere. This local demand can differ from the public charge.
* Outside $D$ take disjoint trees with one contact edge each to distinct main vertices. The trees use core edges. On each tree vertex require even parity on the tree incidences including the contact where present. At its main endpoint write $z$ for the contact address. Use either $`p=c,z=0`$ (star), $`p=c`$ (bit zero) or $`p+z=c`$ (bit one). Other incidences at these main and tree vertices are free. Unused core vertices may have just zero. Extra disconnected homogeneous forest equations as in the packing test do no harm.
* In the guest take any disjoint direct permission blocks as in the attachment above, including none or a single all-owner block. Each has one marked anchor with a request to $D$, distinct from the contacts. Mark only these requests in the main parities. Keep the exact tuple stars, cell trees, unit trees and anchor equations there. Use zero singletons elsewhere. The isolated filler padding of the earlier test is allowed, since the corresponding requests are free in the used core and zero is available on the fillers.

A block succeeds if its equations can send one through its mark. Equivalently, choose binary coefficients supported on the permissions with equal marginals for each value at the two ends of each retained socket edge, and odd total at the marked socket. Indeed every tree can be filled precisely for even leaf sum, by peeling leaves. The total is then odd at every socket by connectedness. Zero can always be sent.

Every contact address must be zero by summing its tree equations. Hence the placed word is coherent exactly when at least one block succeeds. Send one from just that block and solve the remaining even demands by a tree in $D$. All other requests may be zero. With no success the equations are inconsistent. In a binary affine system inconsistency gives a linear combination with all coefficients zero and right side one. Group by vertex to obtain one slope per incident edge, equal at both ends, with total right side odd. The difference of these right sides from the public charge has even total and is a vector of sums of common edge offsets by a spanning tree of the host. Offset and offset plus slope give the two table entries. Thus a failure belongs to $V$. Conversely, an assignment in the local affine hulls always excludes $V$, since the covering equations hold on the hulls and their sum is contradictory.

For the adverse examples take $D$ larger than every tested region. Putting a defect at a missed vertex, with all requests and contact addresses zero, passes every free-boundary test. Every vertex except $d$ responds by zero, and on failures a response at $d$ would solve the equations. On successes where every block has more sockets than the size of any tested region, the response would need a nonzero tuple vertex per socket of a successful block supported in that region. This too is impossible. Thus the examples used for the lower comparison, including the large-block successes, are in the **actual** $Z$. These facts are not detector inputs.

## One upward guard

In the core form a three-bit list $X_u$ at each vertex $u$ by projecting out the request. If its other endpoint is any guest anchor, first require the request address to be zero. This rule is fixed for all placements. Let $`D_u=\mathop{\mathrm{span}}\{a+a':a,a'\in X_u\}`$ with empty span zero. Membership of any particular vector in $`D_u`$ is increasing and uses constant work by finite enumeration. Call weights one and two short.

The following observation depends on the **three** coordinates. If $`D_u`$ contains any short vector, its short vectors generate it. The only other nonzero candidate is $111$. Adding a short member to $111$ gives another short member. This would fail for the span of $1000$ and $0111$ in four coordinates.

Start with the sites whose direction spaces contain a short vector. In parallel retain a site when it was retained before and, at each core edge, the neighbor was retained before or the site has that edge's unit vector in its direction space. After $v$ rounds write $W$ for the remaining set. All these flags are increasing in the raw word. Every subset of starting sites with units available at its inside ends of all exiting edges survives by induction. At the fixed point $W$ itself has this property.

Let $`o_u`$ mean $`0\in X_u`$. Compute

```math
 B=\bigwedge_u o_u,\qquad
 I_d=[d\in W]\ \land\ \bigwedge_{u\ne d} o_u,
 \qquad I=\bigvee_d I_d ,
```

where $d$ ranges over **all** core sites. No test for a missing zero is needed. Every placement has $`I_d=1`$ at its demand site. Indeed $D$ together with all its trees survives. The projected main and tree parities have a plane of directions. At a star there is one extra pin but at least one other main incidence, and the remaining line has a short generator. All boundary edges of this union are free on the inside. Outside the demand site zero is available everywhere in the core.

## A positive test on the guarded input

Build an undirected graph with one node per core edge and an extra ground node. Join two edge nodes when their pair vector belongs to $`D_u`$ at a common vertex. Join an edge node to ground for an available unit direction. This graph is defined on **all** core sites, including those lost from $W$. Compute reachability by positive transitive closure.

For each $d$, let $`J_d`$ ask whether some $`a\in X_d`$ lies, when extended by zeros, in the span of the graph generators. This is a positive test. The ungrounded components must each meet its support evenly, as follows by summing the generators there. For sufficiency pair the support within each such component and use paths between the paired points, using paths to ground elsewhere. With at most three support points enumerate all pairings and choices of points sent to ground, testing connectivity positively. Use the single answer

```math
 C=B\ \lor\ \neg I\ \lor\ \bigvee_d (I_d\land J_d). \qquad (1)
```

If the projected lists have a coherent assignment, $C$ accepts. Only the case $`I=1,B=0`$ needs proof. The sole site missing zero is some $d$ with $`I_d=1`$. Take the assignment on $W$ and change each exiting address to zero by the available unit at its inside endpoint, working in the affine hull. Use zero outside $W$. At every vertex except $d$ the resulting local point lies in the direction space. Take any $`a\in X_d`$ and add it at $d$ so the point there also becomes a direction. Each of these directions is generated by short vectors, since it is zero outside $W$. Adding in the common edge coordinates cancels the coherent assignment and leaves exactly $a$. Hence $`J_d=1`$.

Conversely if $B$ or some $`I_d\land J_d`$ holds, the projected affine hulls have a solution. For the latter case collect a representation of $a$ by graph generators at the contributing vertices, adding $a$ at $d$. Each shared edge then has even sum of its two incidences, so the local points agree. This argument does not assume anything about the geometry of $W$.

On a placement, the projected hulls are inconsistent even on a success. Projecting out the unmarked requests preserves all main and attached tree equations, and every marked request is set to zero. The tree sums and then the main sum contradict each other. Thus $`C=0`$. This argument continues to work on every subword of a placement **where $I$ remains high**. A missing list elsewhere cannot give a spurious affine solution.

The local tables cost $`O(P)`$, peeling $`O(P^2)`$ including all saved stages, and the omitted conjunctions at most $`O(P^2)`$. The reachability table costs $`O(P^3)`$ with all layers and $`O(P^2)`$ entries per layer. All demands reuse it. Rebuilding per demand would cost $`O(P^4)`$. The pairing tests and final routing use $`O(P)`$ more gates and the **one** complement of $I$. In particular no identification is chosen per potential placement.

## The remaining guest bit

Require one bit $A$ on guest ports that accepts whenever coherent guest choices, with boundary requests free, have **any** anchor request equal to one. Require it to reject on the guest of each failed placement under consideration. On arbitrary $U$, either some anchor request is one in a coherent assignment, or all are zero and the projected core has a solution. So

```math
                   G=C\lor A
```

accepts all $U$ and rejects the stated placed failures. On the pure placements without a block, the OR of raw anchor stars with a nonzero request suffices for $A$. For attachments see the [one-output implementation and scaling](guest.md).

## Opposite guarantee without a guard

There is a second direction which needs **no** complement on the core and rejects every $V$. Use the actual four incident coordinates on core sites, including every request. In the graph of short directions use nodes for core edges and request edges. For a request, a unit from the guest side is also allowed whenever there is a response in guest directions with one there and zero at all other requests. A sound test for only some such responses suffices.

At some core site $d$ require an enabled unit whose edge reaches ground. Require the zero tuple at every **other** vertex of the full graph. OR over $d$. This accepts only outside $V$. The path cancels the unit by adding directions, including any guest response along it, producing an assignment in the physical affine hulls. The zero tests guarantee nonempty hulls elsewhere. It is enough to use a simple path ending at ground, so even a single guest response suffices.

Every successful placement passes if the successful mark can provide that response. Start at the demand site along a path in $D$ to this mark and then take its request. When the demand and mark coincide start with the request itself. The first unit is present and each subsequent pair is a direction, including at intervening contacts since the contact coordinate stays zero. The guest solution sends one just there. All tests are increasing with exact or increasing sound response flags, so this direction covers the **entire upward closure** of these successes. It has the same cubic core cost. It is a separate one-sided result, not an instruction to use two inconsistent choices of the answer.

This use of generator reachability is distinct from local compatibility of pairs of stars. No two-site relaxation is assumed exact, and no path representation of the unknown permission assignment is used. The large block still needs an actual decision.
