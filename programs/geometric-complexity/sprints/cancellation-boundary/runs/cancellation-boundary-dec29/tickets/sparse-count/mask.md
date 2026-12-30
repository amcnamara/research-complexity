# A fixed sparse projection with an exact matching control

Keep the entire feasible set of the [mixed host](../local-classes/fibers.md#exact-dictionary) at `3e41f01adc2976ee238afe5efc01905a7b016b00`. The mask specifies which entries are **observed**, imposing no restrictions on raw choices. In particular pairings outside the mask remain feasible at every price. We compare the entire projected hull before and after appending one number.

## A common dictionary

Choose $n\ge4$ input groups. Use

```math
 r=n(n-3),\qquad N=4\lceil r/4\rceil,\qquad s=9N/2 .
```

There are $N$ independent bits $`x_b`$, a partial matching on $s$ rows and one exit to a label in $[N]$ at every unmatched row. Exit labels can repeat. Each bit owns three distinct port rows, all $3N$ rows different. The port injection can be any fixed one. At each port record only its exit to its owner, indicated by $`y_{bt}`$ for $t=1,2,3$. At each of the remaining $3N/2$ spare rows record just the exit to the first label. Call all these recorded exits flags, equal to zero on a matched row. Record a pair entry $e$ on each of the following $3N/2$ disjoint links and on no other pair. The links will also be used to expose a particular face.

Use [FACE's cycle layout](../face-reuse/cycle.md#routing-the-flags) at `7f24f46ff716df168d93e54bf2dcaf48dfe675cb`, including the rounding copies as follows.

1. Order $n$ groups cyclically. Give each $n-3$ copies and put the $N-r$ extra copies at the end of the first group. These copies are the $N$ bit labels. Each copy has a successor in the concatenated cyclic list.
2. Link every third port to the second port of the successor. Within a group call this an internal link. Between groups the second port reads the corresponding edge of the group cycle.
3. Index the first $n-3$ first ports of each group by the incident noncycle edges of the complete graph, in increasing neighbor order. Link the two ports assigned to each noncycle edge. The end in the larger numbered group reads the edge. When $N-r=2$, link the two extra first ports to each other, with no reader.

First ports make a perfect matching amongst themselves. All other ports occur exactly once in the successor links. The designated readers are distinct and there is one per unordered pair of groups, always at port one or two.

The old display $`P_0`$ is the convex hull of

```math
 (x,\ e,\ \text{flags},\ (z_{b1},z_{b2})_{b=1}^N),
 \qquad z_{bt}=x_b y_{bt}.
```

Append $`U=\sum_b x_b y_{b3}`$ for the new hull $P$. All other coordinates are erased, in particular every nonselected pair, alternative exit, individual third product and nonport product. The old list has $N+3N/2+s+2N=9N$ entries, and the new list has $9N+1$. Both counts equal affine dimensions. To see this, take the zero display using alternative exits, vary individual bits, flags and links alone, then take the mixed difference of a bit and its own flag to get each product unit. A third-port difference gives the last unit. These are statements about affine span, with no multiplication of fractional readings.

The old lists and $U$ are fixed before any order or price is chosen. In the XOR chart each retained product uses $2xy=x+y-(x\oplus y)$ and $`2U=\sum_b(x_b+y_{b3}-(x_b\oplus y_{b3}))`$. The old flags and bits make the change invertible on these displays if one keeps the XOR sum in place of $U$. This charges $N$ third-port readings and $O(N)$ arithmetic operations for the sum. It makes no claim to have one short physical loop measuring that number. See [TORSION's physical comparison](../aggregate-cost/result.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f` for a different cost model.

## Exact fibers without prices

On any link the two flags $a,b$ and pair indicator $e$ take the five states

```math
 (a,e,b)\in\{(0,1,0)\}\ \cup\ \{(u,0,v):u,v\in\{0,1\}\}.
```

These states are mutually independent across links, spare flags are arbitrary, and bits are arbitrary. Indeed use the indicated pairs, give every selected flag its exit and give each remaining row any exit other than the displayed one. The products are then determined. Every such binary vector is a vertex in the old display. Its unique value of $U$ lifts it to a vertex of the new display. All generators have this form. This does not identify a unique **raw** matching.

To enumerate the whole fiber, delete all selected pair endpoints and all rows with selected flags. Suppose $z$ rows remain and $d$ displayed links lie entirely among them. Use any partial matching avoiding these $d$ links and put any of $N-1$ other labels at each remaining unmatched row. The exact multiplicity for either displayed generator is

```math
 \sum_{i=0}^d(-1)^i\binom di
 \sum_{j=0}^{\lfloor(z-2i)/2\rfloor}
 \frac{(z-2i)!}{2^j j!(z-2i-2j)!}(N-1)^{z-2i-2j}.
```

This is inclusion-exclusion on the disjoint forbidden pairs among the free rows. Thus a tied set of displayed records gives the disjoint union of their raw fibers. At the zero score all records and all completions tie. If the earlier geometric realization is used, each raw assignment determines the forced row strings, and the associated cover multiplicity uses that realization's separate hypotheses.

## Why the old display has a linear ordinary lift

Delete $U$. In the sequence below a third flag belongs to the predecessor of the indicated copy. For each first-port link joining copies $a,b$, form the path

```math
 y_{\mathrm{pred}(a),3},\ e_{\mathrm{pred}(a),a},\ y_{a2},\space
 x_a,\ y_{a1},\ e^{(1)}_{ab},\ y_{b1},\ x_b,\ y_{b2},\space
 e_{\mathrm{pred}(b),b},\ y_{\mathrm{pred}(b),3}.
```

Here successor and first-port indicators are distinguished even when labels coincide. The $N/2$ paths partition all nonspare bits, flags and pair indicators. At six adjacencies a pair and flag may not both be one. At four adjacencies read the product of the neighboring bit and flag with no restriction. Every old product occurs once. A path therefore has $`2^2\cdot5^3=500`$ displayed states, independently of every other path.

For each pair/flag adjacency with marginal ones $e,y$ use joint probabilities of $00,01,10,11$ equal to $(1-e-y,y,e,0)$. For each bit/flag adjacency use $(1-x-y+z,y-z,x-z,z)$. Require nonnegativity. These tables sum to one and have the indicated common singleton marginals. They glue to a distribution by starting at one endpoint and using each table conditional on the old position to sample the next position. Zero-probability conditioning rows can use any law. The resulting joint distribution proves exactness, as in [Wainwright and Jordan, Proposition 4.1](https://www.cs.columbia.edu/~blei/fogm/2025F/readings/WainwrightJordan2008.pdf#page=78). Use the product across components and the spare flag intervals. Charging even the repeated bounds takes

```math
 (6\cdot3+4\cdot4)N/2+2(3N/2)=20N
```

inequalities. Thus the old display itself has ordinary cost $\Theta(N)$, on **all** prices, including every raw tie. The lower order follows also by the number of independent bit choices. The previously observed forest on a prepared face does not by itself imply this bound on the unrestricted projected hull.

## One fixed perfect matching graph

Here is a second, explicit representation of exactly the same old display. For each path of eleven positions make a layered directed acyclic graph with a source, two states per position and a sink. Include both start arcs, both end arcs and every allowed adjacent transition. There are $4+6\cdot3+4\cdot4=38$ arcs. A spare uses a single position and four arcs. Charge a position's price on entry into state one, zero on entry into state zero. Also charge the corresponding product price on a transition where both participating states are one. Each arc uses at most two input terms. End arcs cost zero.

Create a bipartite graph with a left vertex for every node except the sink and a right vertex for every node except the source. Use the arcs as edges from left to right and add a zero diagonal edge at each internal node. A perfect matching follows a path from source to sink. Every internal node either uses its diagonal or has both an incoming and an outgoing arc. No additional directed cycle is possible. Conversely each path gives one perfect matching, using the diagonals exactly at the unused nodes. The disjoint union has

```math
 V=46N/2+6(3N/2)=32N,\qquad E=60N/2+6(3N/2)=39N .
```

This is a simple bipartite graph. The fixed output sends a matching to its chosen states and product transitions. Thus the graph gives a bijection with displayed generators, respecting every signed objective and every tie, and a linear projection on their convex hulls. Exactly the raw fibers above must be restored. The matching call and the ordinary inequality count are separately justified. Alternatively, the path value uses at most $38-23=15$ binary maxima per long component and one per spare by combining incoming values in order. This counts the sum of indegrees less one per nonsource node. At equal incoming values both predecessor lists remain valid. No number of raw witnesses is charged as a single enumerated output.

The labels, links, factors, simple graph and sparse output wires use $O(N\log(2N))$ bits and $O(N)$ indexed construction operations with direct group incidence indexing. Arc weights for prices of magnitude at most $B$ have magnitude at most $2B$. All totals fit in $O(\log(2N)+\log(2+B))$ bits. The graph reads the displayed list. Expanding the entire dense host is a separate cost.

## Checks

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.py`. The [check](mask.py) verifies layouts through $64$ inputs, all $500$ states and corresponding perfect matchings of one path, and $62$ signed price lists including zero. It counts $499$ and $2364$ raw records giving $100$ displays each on two six-row tests of the fiber formula. The proof for all sizes is by the partition and path arguments.
