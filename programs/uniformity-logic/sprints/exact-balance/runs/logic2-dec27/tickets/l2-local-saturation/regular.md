# Joint replacement with no saturation at distance three

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [finite witnesses](blocks.py) · candidate

**Theorem.** Suppose the live part of a finite simple undirected subcubic graph has minimum degree at least two, girth at least six and **no** vertex with a witness at distance three. A witness for $r$ at distance $i$ is a point at that distance all of whose neighbours are at distance $`i-1`$ from $r$. There is a replacement in the same class on the same vertices with components of order at most $`7\cdot10^9`$. It preserves at every vertex its degree, all ordinary rank-four two-name singleton votes and the bit for having a witness at distance four, [the saturation sentence](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_{8s}`$. It works for all marks simultaneously.

In particular this settles the **cubic girth at least eight input** case. There the three shortest paths to a witness, one ending through each neighbour of the witness, have disjoint interiors. The reverse paths witness the other direction. The output is cubic in this case, but we allow its girth to fall to six. The full theorem allows paths sharing an initial edge. It allows any number of isolates. Keep those vertices separately.

## Why the observations reduce to four counts

If the live order is below 23, keep the original. Otherwise the ordinary rank-four vote vector is the same everywhere on the live part, given the isolate count. To check this, start the type of a point at its mark bit and repeatedly attach the sets of preceding types on its neighbours and **distinct** non-neighbours. Three rounds of types followed by taking the set of attained types decide the votes. A quantifier retains at most one other name, testing equality, adjacency or distinct nonadjacency. See the [reviewed type argument](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#what-a-fourth-quantifier-can-observe).

For a live mark use exact layers $`A,B,C`$ of distances one through three. The induced two-ball is a tree. All vertices of $A$ are nonleaves, each supplying at least one member of $B$. At level one the types are mark, first layer, other live and unmarked isolates when present. At level two and then three, within the two-ball the tests are uniform in each layer. The mark sees all of $A$. A member of $A$ has another member of $A$ as a non-neighbour and both touches and misses $B$. A member of $B$ both touches and misses $A$, misses another member of $B$, and has a neighbour outside the two-ball. At least 13 live points are outside the two-ball, one type through level two, always supplying a distinct non-neighbour. Thus no type here records the branching numbers.

All of $C$ touch $B$ and have a spare edge by hypothesis. They also miss a member of $B$. Otherwise a point of $C$ would cover all of $B$ with at most two edges, forcing exactly two members of $A$, each of degree two, on a six-cycle. A degree-two point on a six-cycle witnesses its opposite at distance three by the girth bound. This is excluded. Thus the only exterior live types at level three are the single type of $C$ and the farther type missing $B$ entirely. Both occur since minimum degree and girth give a third layer and a three-ball has at most 22 vertices. An isolated mark sees uniform live types throughout by the same abundance argument. Unmarked isolates only test presence of another isolate.

Write $`(s,f,p,q)`$ for successes and failures of the fourth-distance test among cubic vertices, then successes and failures among degree-two vertices. Matching these four **exact** counts now suffices. After forming one disjoint union, relabel by a bijection within each category. It is immaterial which endpoint supplies a success.

## Finite pieces

Here are the needed populations. [Run the verification](blocks.py) with `python3 -B blocks.py`. The code specifies every edge, checks the hypotheses, forms the exact layers and tests every endpoint. It also compares the full ordinary rank-four types at all 1,144 marks of the eleven listed graphs in one common dictionary.

| Construction | Populations $`(s,f,p,q)`$ |
|---|---|
| `chorded` at 30, 36, 40 | $`(n,0,0,0)`$ respectively |
| `chorded` at negative 40 and negative 54 | $`(0,n,0,0)`$ for orders 40 and 54 |
| `once` | $`(35,1,0,0)`$ |
| `mixed(True)` and `mixed(False)` | $`(30,0,1,0)`$ and $`(30,0,0,1)`$ |
| `cap` | $`(0,54,0,1)`$ |
| `twos(2)` and `twos(3)` | $`(0,336,2,0)`$ and $`(0,450,3,0)`$ |

For an explicit reading of the first rows, on an even cycle of order $n$ index the even sites by $`i=hj+a`$, $`0\le a\lt h`$. Add the matching

```math
 2i\ \longleftrightarrow\ 2\big(h(j+t_a)+\pi(a)\big)+1 \pmod n.
```

The list $`(\pi,t)`$ for orders 30, 36, 40, 40, 54, in the order of the first two table rows, is

```math
 ((0,2,1),(1,1,3)),\space
 ((0,1),(2,5)),\space
 ((0,1),(4,7)),\space
 ((0,1),(2,4)),\space
 ((0,2,1),(1,2,4)).
```

Here $h$ is the length of each vector. These five graphs have girth at least eight. Their witness counts per vertex respectively have distributions of eight throughout, two or four on 18 vertices each, one or three on 20 vertices each, zero throughout and zero throughout. For `once` replace the edges $`(2,23),(34,33)`$ in the order-36 example by $`(2,33),(34,23)`$. Just vertex 4 fails. The two order-31 examples are given by the two upper triangles in `mixed`. In each one only vertex 30 has degree two. They were found by edge switches. Only the fixed lists are needed for verification.

Subdivide edge $`(0,1)`$ of the order-54 example once to obtain the cap. Attach a fresh copy by a bridge to its degree-two vertex whenever filling one free incidence. All its vertices then have degree three. For the pair construction take an eight-cycle, leaving only two opposite points at degree two and capping the rest. For the triple take three paths of lengths two, six and six between two common ends, leaving their three midpoints at degree two and capping all other internal points. In the latter graph one midpoint has two witnesses and the others have one each. This gives odd as well as even increments of the degree-two success count.

## Path facts and filling free incidences

Under the hypotheses, choose for each neighbour of a fourth-layer witness one shortest path to the witness ending through that neighbour. Call this a certificate. The union uses at most 13 vertices. The paths cannot all begin with one edge. Its other end would have the same witness at distance three, with all the neighbours at distance two. Any two paths with different initial edges have disjoint interiors. A meeting at step two would give a four-cycle, the penultimate points are distinct, and a meeting across different depths is impossible. Thus **each chosen edge** lies on an eight-cycle, by pairing its path with one having a different initial edge. No bridge can participate.

In particular a degree-two successful root uses both neighbours. Its chosen witness succeeds in reverse, with the root itself the endpoint. This also holds if two of three paths from that root use the same initial edge. The hypothesis on distance three is important in this step.

Take a subgraph consisting of any union of certificates. Keep all edges of the certificates, with the option of filling omitted incidences by separate caps, including at vertices to be raised from degree two to three. More precisely, assign each retained vertex a final degree at least its original degree and at most three. Fill to these degrees by bridges to caps. This graph still has girth at least six and no third-layer saturation. A third-layer witness of degree at least two would yield a six-cycle by two shortest paths ending through different neighbours. Any shared internal prefix would force a shorter cycle, and each path lies on such a cycle. Thus bridges are excluded. The cap internally had no such witness. In the retained part the endpoint could have no omitted or added incidence since each would give a bridge. The old distance along a length-three path cannot have been shorter, by girth at least six. This would therefore have been an old third-layer witness.

The same reasoning at distance four now excludes bridges by the preceding path fact. No cap vertex succeeds. In the retained part any new success was an old success. Indeed all original edges at the witnessing endpoint still occur, and every chosen three-step prefix to its neighbours has the same length as a shortest path in the original by girth at least six. Hence the old distance to the endpoint is four. A retained certificate still works if its endpoint keeps its old degree, since deleting edges cannot shorten a path and excursions into caps do not help. These arguments also apply between two completions differing only in raising some degrees by additional caps. Success can be lost but cannot be created by such a raise.

## Sufficiently many cubic successes

If $`s\ge2100`$, supply $p$ modulo eight and $q$ modulo nine with at most seven and eight of the respective order-31 examples. Supply $f$ modulo 40 with at most 39 copies of `once`. Always use least nonnegative residues. The remaining degree-two totals and cubic failures are filled by eight-cycles, nine-cycles and the negative order-40 graph. The degree-two votes on the two cycles are respectively all true and all false.

At most $`15\cdot30+39\cdot35=1815`$ cubic successes have been used. The remainder is even since every graph has evenly many cubic vertices in this minimum-degree-two class. Every even number at least 224 is a nonnegative combination of 30, 36 and 40. Indeed $`36i+40j`$ for $`0\le i\le4`$, $`0\le j\le2`$ gives all even residues modulo 30 by reduction modulo five and three after halving. The largest representative is 224. This finishes the large-success case, even for one failure.

## Many cubic failures and few cubic successes

Suppose $`s\lt2100`$ and $`f\ge250000000`$. Select all successful cubic roots. If $`p\le55000`$, also select all successful degree-two roots. Take one certificate for each selected root. For **each endpoint** of these certificates which originally had degree two and succeeded, add one certificate of its own. The second step need not be iterated. If its endpoint also has degree two, that endpoint already has the reverse certificate. The union has at most

```math
 B=26(2100+55000)=1484600
```

vertices. If $`p\gt55000`$ the sharper bound $`26s`$ applies.

Complete this union to the original degrees by caps. Repeatedly raise to degree three, by adding a cap, any retained degree-two point which originally succeeded and now fails. The process stops, since each point can be raised only once. No selected certificate is destroyed. Indeed a first such loss could only come from raising its endpoint. An originally unsuccessful endpoint is never raised. A successful degree-two endpoint of a first-step certificate has the second-step certificate. The latter's own degree-two endpoint, if present, succeeds by reversal as long as the second-step root keeps degree two. Thus neither can be the first raised among these protected points. This also covers the case of one point serving as endpoint for many selected roots.

Consequently there are exactly $s$ cubic successes, counting the promoted vertices as failures. Both degree-two populations are at most their targets, since no new successes arose and all surviving degree-two points have their original vote. If all successful degree-two vertices were selected, none of their target count remains to be filled. Otherwise at least $`p-26s\ge2`$ successes remain. For any such remainder choose a representative between two and nine modulo eight, write it as a sum of at most four twos and threes, and use the pair and triple constructions. Supply the rest by eight-cycles. Fill the remaining degree-two failures with nine-cycles and at most eight unattached caps.

At most $`166B+4\cdot453+8\cdot55`$ cubic vertices have been spent, since at most three caps per retained point are needed including all raises. Thus at least 1,026 cubic failures remain. Their count is even by parity of the total cubic population. Every such even count is a sum of 40 and 54, since $`54i`$ for $`0\le i\le19`$ represents every even residue modulo 40. This gives the claimed replacement in this case as well.

## Bounded cubic population

It remains to treat $`s\lt2100`$, $`f\lt250000000`$. In each component containing cubic vertices, view it as cubic sites connected by maximal chains with only degree-two internal vertices. Include loops and repeated links in this description. If a chain has length at least nine, shorten it to the representative between nine and seventeen modulo nine, putting the removed vertices into disjoint nine-cycles. This preserves simplicity. It cannot affect cycles of length through eight since traversing a changed chain already takes at least nine edges on either graph. Nor can a third-layer witness be created. The same path facts therefore preserve every fourth-layer success. In detail, a certificate uses only edges on cycles of length at most eight, and a competing shorter path to its endpoint would shorten one of the three-step prefixes, impossible by the girth bound. All removed points were failures. Treat whole cycles of length at least nine in the same way, leaving shorter ones intact.

With $c$ cubic vertices there are $`3c/2`$ chains and at most sixteen internal points on each after shortening. Their components therefore have total order at most $`25c\lt7\cdot10^9`$. All other constructions fit this bound as well. The unbounded number of isolates and disjoint pure degree-two cycles causes no issue.

## Consequence and limit

This is a joint theorem rather than just a test for one accepted order. For this class, the exact populations are generated by the finitely many permitted connected graphs through the bound. The class is closed under disjoint union, and the fourth-distance test ignores other components. With at least 23 live vertices use the common ordinary truth vector conditional on the capped isolate count. Otherwise keep the bounded live graph and use exact isolate multiplicity with its capped type. The resulting linear balance tests and population constraints give effective unary periodicity for every fixed Boolean combination **on this class**. One can also apply the [bounded-width argument of PRIOR](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md#precisely-how-much-replacement-is-needed) with one bag per component. This leaves open joint preservation when other ordinary rank-four observations occur.
