# Positive support checks for hidden matchings, paths and cycles

**PRIOR · compare · candidate.** One monotone circuit covers a union of placements with **no location information**. All occupied components of the row may move with the input. In particular the unused sites can simultaneously have arbitrary binary and nonbinary padding. The circuit handles all extensions from the indicated configurations in the [same interior interval with the same physical model](states.md#model-and-local-tables).

## A relaxation of all short-path rows

On the actual socket graph take the following fixed list of fragments. A fragment is a connected set of vertices with a prescribed tuple at each. The edge bits agree internally and every boundary incidence is zero.

* Take one socket with its zero tuple.
* For every path of length one or two, take its vertices with ones on the path edges and all other incidences zero.

A column of the binary incidence matrix $A$ is the indicator of the vertices of one fragment. Its permission is the AND of the specified tuple bits. All these are positive predicates, with $`O(P)`$ gates including their construction since the graph has maximum degree three. Write $`A_x`$ for the enabled columns. Require all direct pins as well. Then

```math
 \mathbf 1\in\mathop{\mathrm{span}}\nolimits A_x                  \qquad (1)
```

is sufficient to exclude all physical negatives. Indeed choose a binary sum giving one at every socket. Sum the local tuples of its selected fragments at each site. There are oddly many, and each fragment contributes equally at both ends of every edge even when only one end is in it. This gives compatible local affine choices. The argument allows any overlaps. Conversely every required short-path positive in the direct cube satisfies (1), by using its components and the remaining singleton zeros. Thus no projection or exterior matching cost is hidden in (1). Computing it cheaply for arbitrary masks of the band is the open step.

Equivalently every odd set of sockets must meet some enabled fragment in an odd number of vertices. Otherwise its indicator proves failure of (1), and the converse follows by extending a basis of the column span. This reduces the compatibility problem to simultaneous binary constraints on the sites of the remaining obstruction.

## When small tests decide the relaxation

Call a vertex live if its zero tuple is absent. Make a graph on the live vertices by joining any two in the same enabled fragment. It is contained in the square of the socket graph, of bounded degree $`\Delta_2\le9`$. An odd obstruction cannot contain a vertex with a zero tuple. Restrict it to each connected component in this graph. Each restriction still has even intersection with every enabled fragment, because all its live vertices are in a single component if it has any. At least one restriction is odd. Thus if every component has size at most $m$, it suffices to test every nonempty connected set $C$ of at most $m$ sites of the **fixed square graph**, and every odd subset $`S\subseteq C`$. Require the OR of the permissions meeting $S$ oddly. An odd obstruction may have disconnected support even inside its component. Testing all these subsets addresses exactly that issue.

There is no absence test on the raw input. The following positive guard guarantees the component bound. Fix a constant $b$ and let $`f_i`$ be the indicator that site $i$ lies in a live component of size greater than $b$. This is an auxiliary mathematical predicate only. From $i$ one needs a connected witness of $b+1$ vertices, with the required missing zeros and enabled fragments. Thus it depends only on ports in a **fixed constant radius** socket neighborhood, for example radius $`2b+2`$. Let $`W_i`$ contain those raw tuple ports. A greedy coloring with a fixed number $D$ of colors ensures disjoint $`W_i`$ within each color, by bounded degree.

For a color class $I$ test

```math
 |x|-\sum_{i\in I} f_i(x)\ge T-u,\qquad T=a+w-1.                 \qquad (2)
```

This is positive. On one neighborhood the raw count minus **any** Boolean indicator is increasing, as a one-bit addition raises the count by one and raises the indicator by at most one. Use its unary threshold table on that constant number of ports by OR over minimal masks. Add one to the value for convenience if it might be negative and adjust the final threshold. Include every other raw port exactly once. Disjointness verifies the formula. In particular it is unnecessary to build an increasing circuit for $`f_i`$ itself. All $D$ thresholds cost $`O(P^2)`$ gates.

Take $`u\ge w-1`$ and $`m=\max(b,Du)`$. Under (2) throughout the interval at most $u$ sites per color can be marked. Every vertex in a component larger than $b$ is marked. Thus the component tests and (2), together with the pins, reject all physical negatives at the stated weights. They accept whenever (1) and the pins and (2) hold. At the bottom, even $`u-w+1`$ marked sites per color are allowed. All these premises persist as tests on increasing the word within the interval. No control on the added bits is needed.

## The two earlier failures at once

Take $b$ at least three and at least the constant length of an owner cycle.

* Choose any disjoint paths of lengths one or two. At their vertices allow just the row tuple among the binary tuples used by fragments. Elsewhere allow zero with **arbitrary** additional permissions. A fragment touching a forced path vertex must include its one-neighbors and hence the whole path, with no other vertices. This uses that every vertex of a path fragment is linked to the others by its ones. Thus no live component here exceeds three. This covers the [forced matching counterexample](https://github.com/amcnamara/research-complexity/blob/2a8449289b75210fed3c4bc043f78a4fbd3b31ed/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-unsound-joins/outside.md#limit-of-this-sufficient-condition) simultaneously over all matchings.
* On any further disjoint owner cycles use the [two complementary words](https://github.com/amcnamara/research-complexity/blob/2a8449289b75210fed3c4bc043f78a4fbd3b31ed/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-unsound-joins/recovery.md#physical-scale-and-what-is-missing), allowing both tuples at each site. More generally take any lists confining all possible path fragments touching these vertices to their own cycle and admitting a short-path row there. Each component lies in one cycle, since path fragments use only one-edges and no such edge leaves the cycle. This works together with the forced paths and all optional sites above.

For $`u=w-1`$ there are no marked sites in those descriptions, so (2) holds at any starting weight in the interval. **Every addition anywhere** up to $T$ is accepted, even if it opens connections to an arbitrary heavily padded exterior. A configuration below the band with no marks is also covered at its extension if the resulting mask satisfies (2), in particular if the no-mark condition lasts up to the lower endpoint. The guarantee does not assume that all extensions from below the band still have few marks.

## Uniform price and scope

There are at most $`N\Delta_2^{2(j-1)}`$ connected sets of $j$ sites by walks on spanning trees, using nine as the degree bound, where $N$ is the socket count. There are at most $`2^j`$ subsets and $`O(j)`$ incident fragments to test per set and subset. With one final AND, the cost is at most

```math
 O\left(P^2+P\,m^2\,162^m\right)
```

binary gates on all weights of the interval with zero NOTs. Take $`u=w-1`$ and $`1\le w\le c\ell`$ with any fixed $`0\lt c\lt1/(D\log_2 162)`$. This gives $`O(P^2)`$ for all sufficiently large orders. The constant depends on the fixed physical graph parameters. For any fixed $`u=O(\ell)`$ scale the degree stays fixed, with the displayed dependence.

[The earlier count test](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/bands.md#share-all-the-guards) charges components of ambiguous tuple lists. Here arbitrary ambiguity at a zero-enabled site costs nothing by itself, even in one giant connected region. The test uses only simultaneous parity constraints on live socket indices. It can still fail when a large region has many independent choices of incident fragments at no-zero sites. This is a limitation of (2). It gives no bound on all positive computations of (1).

**Where the premise first fails.** Use an even linear-length segment of a simple path in the socket graph, small enough for padding. Such a path exists by the [depth-first expansion argument](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#why-the-guards-do-not-supply-this-circuit) with singleton cells. At each path vertex permit a unit toward each immediate path neighbor, with no other choices there. All other vertices have zero. Pair consecutive vertices to get the required row. Pad elsewhere to any tested weight. Every vertex of this path is marked, so at logarithmic width and $`u=w-1`$ condition (2) fails in some color. Thus starting with an undiluted matching **below** the band and allowing all its supersets into the band need not satisfy this guard. The matching row itself gives a linear-size AND accepting the example and all its extensions with no false positives. The first test and this example concern a single circuit over arbitrary placements versus that fixed row.
