# Restriction to smaller members of the very same sequence

The [design restriction](projection.md) can be strengthened. There is no need to infer a lower bound on an intermediate design from a lower bound on the output. We can apply any positive bound on the precise sequence $`F_h`$ directly.

**Self-restriction.** With a sufficiently large constant $K$ in [equation (1)](routing.md), for $`R\ge\ell`$ there is a restriction of the designated $`3h`$ slots with

```math
F_h\big|_{\rm pins}=\bigwedge_{j=1}^t F_b(x_j),\qquad
b=C\lfloor R/\ell\rfloor^2
=\Theta\left(\frac{h}{t\,\log_2^{17/16}(t+2)}\right).
\qquad (8)
```

Here $b$ measures **vertices per shore**, replacing the area parameter in (6). Every $`x_j`$ is the entire $`3b`$-bit cube, and the slots are disjoint. The same holds with up to two extra ignored positions per copy. In particular $t$ can grow with $h$. The constant $K$ can be extremely large, and is independent of both.

## Move the split into the logical graph

At $`r=\lfloor R/\ell\rfloor`$, side $`b=Cr^2`$ has no padding. Take the actual [split and numbered graph](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L122-L164) there. Make one logical label per index, pairing its copies on the two shores by name. This need not be an available logical edge. The two vertices have degree at most three each. The label belongs to the cell of its torus point.

A logical edge goes from a left copy to a right copy. A self-edge can use the corresponding physical stay directly with its own input bit. Each other edge either stays in one cell or follows one of the allowed length-seventeen words, in the indicated direction. This follows from [the split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L45-L60). The internal edges stay at a point, the external ones follow a blueprint color. Insert a **private** waypoint label at each intermediate logical point of such a word, even when that point repeats. This is only a specification of the requested path. It adds no bits. Request one segment per step, using one identity segment for a stay.

Each endpoint or waypoint label gets its own independent representative in its prescribed cell as in [the placement proof](routing.md#random-representatives-and-the-seam). Add a singleton request for every label. Each label occurs in at most seven requests, since a waypoint occurs in just two segments and its singleton. The number of labels per cell per copy is bounded by an absolute $J$. For example take

```math
J=C+3C\cdot16\cdot8^{17}.
```

For each word and intermediate step there is a unique starting point mapping to the cell under that prefix, with at most $`3C`$ outgoing edges. This uses only the permutation property. Multiplicities of words across colors are already counted by the degree bound.

## Check the load estimate again

Allow the identity move as a ninth type. Segment endpoints are distinct **labels**, so the two representatives remain independent even in a common cell. If they coincide physically, the route can eventually be contracted to a stay. At a specified prefix and displacement, at most one physical starting point is possible. It now belongs to at most $J$ source labels per copy and each has at most three outgoing segments. A fixed segment still has joint probability at most $`\ell^{-4}`$ of its required ordered pair. Thus singleton load is at most $`Jt/\ell^2`$ and segment load at most

```math
9(10\ell+1)^2 P\cdot3Jt/\ell^4 .
```

Consequently (4) holds with $`C_0=4000J`$. Independence for disjoint label sets and the neighborhood calculation in (5) apply verbatim with at most seven requests per label. Increase the fixed $K$ to compensate for the change in $`C_0`$. At each physical point at most $`32\cdot7=224`$ requests visit.

Concatenate each logical edge's segments. Erase all cycles, retaining a single point for coincident ends. Each surviving interior visit can be charged to a segment of that edge visiting there. At the given point this count plus the number of actual logical labels placed there is at most 224, since different edges have different segments and each real label has a singleton. Waypoints were private to their edge. They require no further resources.

## One pinning for all logical cubes

Supply each logical label with a distinct old index at its representative, and each remaining interior visit with a private old index, on both shores. The available count $`B_*=2(L_* D_* J_{P*}+1)`$ already exceeds 224 since $`D_*=8^{17}`$. This proof has no dependence on the sizes of the altered design tables.

Use [the private paths and the port pinning](projection.md#wiring-along-a-path), now with one physical path per logical edge. Distinct logical labels placed at a single point still have distinct indices. For a route contracted to one point, including a self-edge, put its bit on the direct pair. Do **not** add any automatic twin at a logical label. Its only permitted matches come from its flagged logical edges. Pin all unused indices to twins and all other unspecified old pairs to zero. Exactly one color per retained pair carries its value, and the fixed internal edges and padding are as before. This gives both implications on matchings without imposing any promises on the flags.

Finally each physical point has at least $`B_*`$ unused slots. For each old left vertex its first port has at most one internal edge and one external edge. With three slots it leaves a free ignored position. Increase $K$ once more so that $`5Ct r^2\le B_* R^2`$, possible by (1). Place every ignored position of the smaller cubes in separate ignored positions here. Pin remaining unused slots to zero. The same argument permits irrelevant edges to have been removed in the host definition. Any used logical edge appearing in some complete matching at all ones lifts to a physical matching by the construction. Edges in no complete matching can be dropped without changing the Boolean function and their bits can use ignored slots. This completes (8) with every input position accounted for.
