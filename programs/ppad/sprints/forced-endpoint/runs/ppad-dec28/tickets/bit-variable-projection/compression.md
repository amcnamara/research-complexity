# Constant-factor compression with fixed wires

This is the remaining step of [the arity argument](arity.md). It uses the [nine-party tensor identity](wedge.md) and [the fractional reservations](reservations.md). As in that argument the field is the two-element field. The spectral inputs from the November 24 preprint are premises throughout.

**Candidate theorem.** For every $`\epsilon\gt0`$ there are constants $`Q,K,D_*`$ with the following property. Given a trivalent bit network of volume $s$ with $e$ exterior bits and tensor $T$, some $`1\le d_*\le D_*`$ copies of $T$ have a single bit network of arity at most $Q$ and volume at most

```math
                         d_*\big(\epsilon s+K(e+1)\big).
```

The identity is exact under any use of the exterior wires, including summation after tying wires. The coefficients and local tables may be nonuniform. The aim is a volume bound with constants independent of the **order** of the input graph. In particular no connected component of unbounded order is contracted as one local table.

## What one step must do

Allow arbitrary tensors at the vertices of a loop-free $d$-regular multigraph on $p$ vertices, $`d\ge 4`$ even. Use one bit per edge. Call these edges ordinary. Also allow a separate list of exceptional wires, including the exterior bits, with maximum incidence $h$ per vertex.

A step takes a bounded number of tensor copies. It reduces the number of ordinary edges **per copy** by a factor at most $`1-\kappa`$, with $`\kappa\gt 0`$ independent of $d,h$. The new ordinary graph is again regular and loop-free of even degree at least four. The new degree, number of copies, maximum exceptional incidence and growth factor of the number of exceptional wires per copy are bounded in terms of $d,h$ only. Every exterior bit retains one specified location. The step is an identity of tensors for arbitrary original vertex factors.

## Packing triangles

First produce moving sites whose mutual edges partition into triangles. In this packing an edge of integral weight $b$ represents $b$ individual bit wires. Merging vertices at one site means taking their product as a local factor, respecting the original wire order.

Let $g=d+1$. Use $g$ disjoint copies of the graph as a base. Choose a multiple $F$ of $8$ and $`2^g`$. Stack $dF/4$ copies on this base, so every base edge has multiplicity $dF/4$. We next add edges from further copies of the old graph.

* A second graph consisting of $d/2$ copies of the original has $pd/2$ vertices. Index the edges of **one** base copy bijectively by these vertices. Properly color the second graph with $g$ colors numbered from zero by greedy coloring.
* Take $g$ copies of the second graph, numbered modulo $g$. A vertex $v$ of color $a$ in copy $r$ is assigned the base edge with index $v$ in base copy $r+a$ modulo $g$. This is bijective, and adjacent vertices are assigned edges in different base copies.
* Repeat this last collection $F$ times, once for each binary vector of length $g$ with equal repetition. At a vertex of color $a$ put its factor at the first or second end of its assigned base edge according to bit $a$. For each edge joining vertices assigned to base edges $uv,wz$, the four possible links between their endpoint pairs each occur $F/4$ times.

Split each of those four multiplicities in half. Use the first halves to make triangles with $uv$ and the second halves with $wz$. For instance there are $F/8$ triangles on $u,v,w$ and $F/8$ on $u,v,z$. Thus each adjacent assigned edge consumes $F/4$ copies of $uv$. There are $d$ such incidences, exactly exhausting the stack. There are no loops. The graph has

```math
      C=3dF/4,\qquad D=dC,\qquad
      gp\ \text{sites},\quad gC\ \text{original copies},\quad
      D\ \text{edges incident per site}.
```

The degree also follows by counting factors at a site. There are $dF/4$ from the stack and $dF/2$ from assignments to its $d$ base edges.

Repeat the packing a fixed number of times to make the number of base copies $a$ divisible by $d$. There are now $n=ap$ moving sites, from $aC$ original copies. For their anchors use $2a/d$ copies of the original graph, with **one edge for each of the $n$ sites**, in any bijection. Stack $D/2$ copies on each of those graphs. This uses another $aC$ original copies. Each such edge gives the two anchors of its assigned site and has weight $D/2$. Regard anchors of different sites as distinct until the end of the routing, then identify those at the same vertex of the anchor graphs. Exactly $d$ abstract anchors occur at each resulting vertex, called a host.

Dividing all edge weights by $D$ gives exactly the demand in [the reservation calculation](reservations.md), including the ratio between the anchor edges and the edges of the moving graph. The packing has used no extra ordinary wires per copy.

## Scale and allowed information

Use the rational constants $`\eta,\gamma,J,\delta`$ of that calculation. Let
$`\lambda=(\gamma/2-\eta)\delta\gt 0`$. Formula (7) together with the extra direct reservations costs at most $`1-3\lambda/4`$ per moving site, regularly distributed over the abstract anchors. We count both ends of loops and retain these slots even if local. All capacities are rational and fixed in advance.

Choose a scale $`U=D^2 l B`$, with $B,l$ as in [the local identity](wedge.md), so $U/D$ is integral. Use $U/D$ copies of the entire packing. Each of the $`D^2`$ ordered walks at each center now takes an integral copy of the identity scaled by $lB$. Indeed the prescribed pieces split each $U/D$ moving edge and each $U/2$ anchor edge exactly. Concatenate and slice equalities identically at both ends. A repeated neighbour is first treated as two roles in the identity. Its local maps ultimately meet the same old factor. In particular this split does not identify bits of two original copies.

Use $R$ replicas of this scaled system in **each** class, all contractions using the same fixed layout of reservations across the classes. Thus far the original copy count is

```math
                        r=2aC\,(U/D)\,2R .
```

No old factor is split between two places. Within one replica all factors of a moving site and all maps on that site move together. The anchor factors remain fixed.

Expand the identity separately on each walk and replica. Each term has a selector of length $`s_0`$ with $`s_0/(lB)`$ as small as desired. For a complete list of selectors all supply vectors and local maps are now specified. The following arrangements are **deterministic functions** of these selectors. In a finite local choice fix any one valid answer for each possible input list. We will account for the wires giving the local tables this information.

## Making the fractional placements simultaneous

In each class take the mean supply vector for each walk over its $R$ replicas. The inequality and closeness to the baseline are preserved. Apply (5) at each center in the first class, then (6) at each center in the second. This gives one bias per vertex per class and the local fractional flows for the linearized loads. If switches were independently sampled with these biases, the expected pair loads averaged over replicas would be exactly those for the means. When a vertex occurs twice, give it just one switch as in the reservation calculation.

Here is a bounded-radius rounding rule giving, simultaneously for every walk, the indicated marginals up to $`O_{D,B,l}(1/R)`$ in replica fractions. Color the square of the moving graph greedily in at most $`D^2+1`$ colors. Process colors in order within each class. At the current vertex partition its $R$ replicas by

1. the term indices in **all** walks containing it, and
2. the previously assigned switches for other vertices in those walks.

For each part use the prescribed probability of the plus anchor on that part, rounding its count down and taking the first such replicas in order. The number of parts at a vertex is bounded in terms of $D,B,l$ only. No two distinct vertices of a walk are processed at the same color.

To verify the claim, fix a walk, a term and a specified pattern of switches on its already processed vertices. When processing the next vertex, this event is a union of parts of the partition at that vertex. Its count times the new probability is therefore attained to within the number of parts, also for a minus choice. Induct on the at most three distinct vertices of that walk. This gives the product probabilities times the initial count of that term up to bounded additive error, without an independence assumption on the term lists. Sum over the fixed finite number of terms and patterns. The error in a pair load per walk before scaling, measured in the normalized units of the reservation calculation, tends uniformly to zero. No bound involves $p$.

Route actual bits using the paths of the linearized flows, plus the direct reservations. For each physical pair pool the routes with those endpoints, within each class. Use paths up to their prescribed amounts, discarding unused flow. Take whole bits by rounding each available path amount down. There are boundedly many centers and simple paths involved with a given pair, depending only on degree. The resulting shortfall beyond the direct reservation is at most the above sampling error in bit units plus a bounded number of bits from path rounding. Carry it directly. Reserve in advance a further equal rational amount on all fifteen formal pairs of every walk, totaling at most $`\lambda/8`$ per site. Taking $R$ sufficiently large covers the shortfall, even for a pair occurring only once. Choose $R$ divisible enough for all fixed pooled reservations to have integral capacities. A pair needing direct service always occurs among the six anchors of a walk. Local traffic needs no path.

All this can be implemented without changing which physical wires exist. For each endpoint pair order the supply bits by walk, replica, local pair and bit number. Assign to paths in a fixed order. On each reservation order its users by path and index. Connect corresponding bits by equality along the path and require unused positions to be zero. The two ends of each connection agree because they receive the same relevant selectors. Every setting of the supplied bits then has exactly one completion along its routes. Intermediate places can apply equality and their own local operations in the same table.

## Counting control and exceptional wires

The choices for any one center use only bounded neighbourhoods in the moving graph, also when the graph has many components. In (5) only walks centered there are needed. In (6) use the adjacent first-class values. Rounding switches uses at most $`D^2+1`$ local rounds. A route lies in one center and its neighbours, with direct corrections on a walk. Pooling routes for a given pair, and collecting the users of a given link, each enlarge the radius by a bounded amount. Work with abstract anchors for these operations. Identify co-located anchors only after assigning the slots. Thus each anchor's table needs selectors from only boundedly many centers, including centers which could have used its slots but did not. The bound on the number of relevant walks is independent of $B,l,R$. Lists include all $R$ replicas, never a search over all vertices of the graph.

For each old exceptional wire keep all possible pairs of current locations, at most four, in fixed slots. Use its selected pair and pin the others to zero. At a moving exterior bit leave the exterior leg at a fixed one of its anchors and add an exceptional link for use when it moves to the other. There is one fixed exterior label for each original bit of each copy. These rules cost at most a constant multiple of the previous exceptional count per copy. Both ends can receive the placement data from the two bounded neighbourhoods involved. Each old factor in the unscaled packing had at most $h$ exceptional incidences. Repeating an identical packing $U/D$ times and then $2R$ times does not enlarge the set of **distinct** neighbourhoods required per host. Their lists already include all replicas. The new maximum exceptional incidence is bounded in terms of the fixed parameters.

Place a selector's origin at the plus anchor of its center and give each possible user a direct copy of its bits. Equality at the origin enforces consistency and the selector is summed exactly once, rejecting unused codes. If it has no remote users, sum it in the origin's local table. Each origin serves boundedly many hosts by the same neighbourhood bounds. The total number of control incidences per host is at most

```math
                             K(d,h)\,R s_0 .
```

In particular there is **no** separate toll of $`\log R`$ bits per replica. The whole selector list is available to a fixed local table. It can evaluate the finite choice rules, including path indices and all rounding. It can contract every co-located old factor and every co-located map, including internal summations over their attached original half-wires. Its arity can be very large but is bounded independently of the graph order. This freedom is precisely why the later removal of arity needs a coefficient independent of arity.

Choose $B$ and then $l$ so this control degree is below $`(\lambda/8)d\,2RU`$. The constant $K(d,h)$ is already fixed. Only after this choose $R$ sufficiently large for the rounding. With selectors summed, the result is the original network on $r$ copies. Indeed for each legitimate selector list all placements, connections and unused bits are fixed as above, and contraction gives exactly that term of the product expansion. There is no multiplicity from a routing choice. All tables, equality conditions and zero pins are over the same field.

## Counting edges and iterating

Before the saving, the reference degree per host is $`d\,2RU`$. There are $2n/d$ hosts. Thus the number of ordinary edges at this reference degree is $2RnU=rpd/2$, exactly the input count on $r$ copies. From the three budgets, including controls as ordinary wires, the actual maximum ordinary degree is at most

```math
       \big(1-3\lambda/4+\lambda/8+\lambda/8\big)d\,2RU .
```

Absorb loops within a host. Round the bound up to an even integer at least four, still at most $`(1-\lambda/4)d\,2RU`$ by taking $R$ large. Double the entire resulting network and pad each host to that degree with parallel zero wires to its corresponding host in the duplicate. This yields a loop-free regular graph at the new degree. Copy counts double too. The step holds with $`\kappa=\lambda/4`$, independent of degree, as required.

Start with the trivalent input. Absorb loops, replicate twice and pad its internal graph to degree four the same way. Only the $e$ exterior bits are initially exceptional per copy. The ordinary cost is at most $2s$ edges per copy. After $t$ steps this is at most $`2s(1-\kappa)^t`$. The number of hosts costs at most half as much as the final ordinary edges, by regularity. The exceptional wires including the exterior legs cost $`O_t(e)`$ per copy. All degree, arity and replication bounds can be fixed recursively before the order of the input graph is known. Choosing $t$ large enough proves the candidate theorem. Empty products or a scalar alone can also be represented directly with the additive constant in its statement.

## Consequence for labelled projection

Combining this result with [the arity argument](arity.md) gives a **negative answer at the stated width**, subject to the cited external theorems. To match the characteristic hypothesis in the exact batches argument, under a positive projection first apply [the uniform-destinations comparison](destinations.md) to the two-element field. It must have ports, since otherwise the displayed lower bound there is already superlinear in the old print length. Now the exact batches theorem applies in its port case.

Only the intermediate tensor computation uses a field. The forced unique assignment of the endpoint-label test supplies the same zero-one entries over this field. No computational search problem for arbitrary tensors is assumed to be easy. The construction here concerns **networks of internal identities** and does not grant a printer computed access to the old names.

## Checks on the candidate

[Rigidity.lean](Rigidity.lean) verifies the numerical part of (3) in [the local argument](wedge.md) for a finite list with rational weights and distances after clearing denominators. Absorb each weight in its price since the quantities are homogeneous. The inputs include the two squared inequalities for the gradients and the opposite-endpoint inequality when the central interval has positive total length and the gradients are opposite. It derives a common sign for each gradient and handles the zero case separately. It does not formalize the metric or separation theorems. [Charge.lean](Charge.lean) checks the separate averages and cancellation used for [the reservations](reservations.md).

Run `python3 -B packing.py` for finite controls.

* A pair of vertices with four parallel edges, the complete graph on five vertices, the complete bipartite graph with four vertices on each side, and the doubled complete graph on four vertices gave respectively 640, 1,600, 2,560 and 16,128 triangles, counting multiplicities. The test compares the complete multiset of wires assigned by the packing to that consumed by the triangles. The regular degrees were 384, 384, 384 and 3,456.
* The price checks include equal opposite gradients and repeated neighbours. The switch tests use deliberately correlated term lists. Over 16,384 and 65,536 replicas of a triangle the largest absolute error in a joint pattern count was $8447/2048$ in both trials. In contrast, putting the plus choice first independently at each vertex with equal marginal counts produces no mixed pairs.
* Four data bits and four freely repeated requests give 4,096 cases and 4,194,304 word checks of the one-sink example.

These tests do not construct the spectral maps or exhaust the networks of the theorem. The existence, alignment, bounded-radius control and iteration arguments need independent review.
