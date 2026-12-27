# The fourth deletion on every four-regular expander

**Extension of [the two thresholds](radii.md).** The prism assumption there can be dropped. For every sufficiently large simple four-regular expander of fixed positive expansion with any odd charge, at two addresses, the minimum size with $k$ NOTs for $`\uparrow A`$ against $`B_4`$ is at least

```math
2^{\Omega(v/(2^k\log_2 v))}
\quad\text{for sufficiently large }v/(2^k\log_2 v).
```

The constants and external premises are as in [the sparse span projection](projection.md). In particular this applies to the singleton charge and $P=16v$. Together with [the one-NOT circuit](bob.md) up to three deletions **in each row** this gives a sharp transition. The two-addition result for $`A_2`$ versus $`\downarrow B`$ from [the first threshold](radii.md#why-two-additions-suffice-for-hardness) already holds on all these graphs. Each lower bound permits arbitrary redesign and counts all gates as in the sprint.

More generally take fixed $`4\le d_w\le\Delta`$ and permit $`2^{d_w-2}`$ deletions per row $w$. The same lower bound holds, whereas $`2^{d_w-2}-1`$ per row leaves enough points to span at least a hyperplane in every nonempty raw row and admits the one-NOT upper bound. This extension uses minimum degree four.

## Keeping the degree-three centers apart

We first show that for any simple subcubic guest $J$ of sufficiently small size $`O_{\alpha,\Delta}(v/\log v)`$ we can route a subdivision in the host with every two degree-three centers at **host distance at least three**. The extra factor in the minor budget is constant.

Let $`R=8\Delta^2`$. Replace each degree-three vertex of $J$ by three vertex-disjoint paths of $R$ vertices each. Connect its three old incidences to the starts of different paths. Make $R$ new candidates, with candidate $i$ linked to the $i$th vertex of each path for $`1\le i\le R`$. A path vertex has at most its two longitudinal neighbors and one candidate, counting the old incidence as a predecessor at the start. Each candidate has degree three. The enlarged graph is simple and subcubic, with at most $4R$ times the old number of vertices. Its vertices plus edges are therefore at most $10R$ times the old vertex count.

Apply the expander minor theorem to this enlarged guest and take internally disjoint paths between centers as in [the basic routing](projection.md#from-variable-occurrences-to-a-simple-subcubic-graph). For each replaced vertex we now have a group of $R$ distinct candidate **host** vertices. Groups are disjoint. Choose one per group so that no two choices are at distance one or two in the host.

Here is the local lemma calculation. Choose independently and uniformly by group. For every conflicting pair from distinct groups forbid selecting those two particular candidates. A host vertex has at most $`\Delta^2`$ other vertices within distance two. Hence any event has probability $`R^{-2}`$ and at most $`2R\Delta^2`$ neighboring events sharing a group. It is independent of the collection of events on disjoint groups. Put $`x=2/R^2`$. Then

```math
x(1-x)^{2R\Delta^2}\ge x(1-2R\Delta^2 x)\ge R^{-2}.
```

For completeness, conditional on avoiding any subcollection of other events, a particular event has probability at most $x$. Induct on the size of the conditioning set. First condition on avoiding just the nonneighbors, retaining the original probability. Avoiding the remaining neighbors costs at most a factor $`(1-x)^{-1}`$ per neighbor by the induction hypothesis applied successively. The inequalities above give the desired bound. Positivity of each conditioning probability follows along the same induction by multiplying the conditional avoidance factors. Thus all bad events can be avoided.

At each chosen candidate retain its three links and the three initial path segments leading back to the old incidences. Discard the remaining links and tails. The retained arms meet only at that candidate. Replacing these guest edges by their routed paths still gives internally disjoint arms, including when an initial segment has length zero. The result is a subdivision of $J$. Only the chosen candidates represent degree-three vertices of $J$. Host edges discarded during this step now count as unused. Distances were measured in the whole host before discarding anything.

## Supplying a nonzero mask without a second layer

Take $J$ to be the subcubic system from [the projection](projection.md) **after** replacing three-way equalities by triangles as in [the prism proof](radii.md#why-four-deletions-suffice-on-the-prism). The triangles are in the guest. Their images can be long subdivided cycles, even in hosts of large girth. Call just the three selected centers for each such triangle *taps*. Their local equations require their three used incidences to agree. They use two independent equations, leaving every spare edge there free. All other used vertices need at most one equation, including path equality, degree-three parity, degree-two equality and unary tests. Free all unused incidences initially.

Let $F$ be the unused host edges with **neither** endpoint a tap. At each vertex incident to $F$ impose one more equation, requiring even parity on all its incident $F$ bits. This never interferes with the original system. All new variables can be set to zero and the old equations ignore them. Each local tuple port is still a constant or an uncomplemented source bit.

Every used nontap vertex has an incident edge of $F$.

* If it has three used edges, it is a degree-three center. By spacing it is adjacent to no tap and has at least one spare edge.
* Otherwise it has at least two spare edges. At most one of its neighbors can be a tap, since two distinct taps would be at distance at most two. Simplicity excludes two edges to a single tap.

For a true input use any feasible assignment extended by zeros on unused edges. For a false input take the odd dual certificate before triangle replacement. Extend it across the triangles by the [triangle identity](AffineCover.lean) so that every tap has a nonzero mask. Transport along the paths by equality. Add the new even-parity equation at **every** endpoint incident to $F$. Each edge in $F$ now has coefficient one at both ends, and no old coefficient or right side changes. Set every other unused coefficient to zero. Thus every constrained vertex has a nonzero mask, including unused vertices with an added equation. A vertex still having zero mask is unconstrained and has right side zero.

The odd sum of right sides gives a Bob cover for the assigned charge by the [incidence correction](bob.md#when-does-a-word-have-a-bob-cover). A nonzero mask enables $`2^{d_w-1}`$ raw tuples. The projected row is nonempty and has codimension at most two. Indeed the original single parity or unary constraint is locally satisfiable and disjoint from the added parity, and the two equalities at a tap are consistent. At least $`2^{d_w-2}`$ tuples remain. Unconstrained rows retain all ports. This proves the deletion guarantee. Since the guest expansion used only a constant factor, the parameter choice in [the projection proof](projection.md#parameters-and-dependency-status) applies with smaller constants.

This is a hand extension. The extra routing argument uses the standard probabilistic local lemma, proved in the needed form above. The affine certificate and triangle identity have [separate formal coverage](AffineCover.lean). [Spacing.lean](Spacing.lean) verifies the representative selection by a separate counting argument under the event count bound. See [the replay](checks.md#what-lean-covers) for the reduction to that bound. No claim here treats all negative words as if they were affine. The affine words form a hard subset of the permitted negatives.
