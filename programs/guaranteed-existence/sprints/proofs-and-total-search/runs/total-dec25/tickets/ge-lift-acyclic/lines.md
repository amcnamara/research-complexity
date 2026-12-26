# Acyclic and undirected protocols with the whole answer set

On [the same product](extension.md) one has

```math
\mathrm{SoML}^{cc}(R_p)=\Theta(\log L),\qquad
\mathrm{PPA}^{cc}(R_p)=\Theta(\log L).
\qquad (5)
```

Each upper bound realizes exactly the set of valid outputs on each input pair. The lower bounds even allow protocols selecting any sufficient subset. We use [GKRS, Appendix A, Definitions 13–17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19). All names, ports, orders and vertex labels are public and fixed before the parties see their inputs. Missing pointers use the vertex itself. All vertex queries below are independent deterministic protocols on the given pair. No message from previous queries is needed.

In the graph argument $A$ and $B$ denote successor maps local to this proof. They do not denote parity masks.

## A partial injection and the PPA graph

Use [the site wiring](../ge-lift-fields/fields.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d`. Make a port at each incidence and a permanent port at each site. Include two extra vertices per matching clause bearing its fixed label. There are

```math
w=2M+V+2C
```

such vertices, plus $p$ roots. Permanent wires go from left sites to distinct right sites, the remaining right sites supplied by distinct roots. A selected graph edge gives an external wire from its right port to its left port. An unselected edge gives no external wire.

At a right site with $j$ selected edges the incoming and outgoing port counts are $1,j$, and at a left site they are $j,1$. If they differ, a clause at the site fails. Append as many copies of the first failed clause as needed to the shorter list, using at most two. Pair the lists in order. Run a directed path inside the site from each start to its paired end. Insert all unused site vertices in order inside the first path, which always exists. Each start and end is distinct. Every port has both an incoming and an outgoing edge after including the external wires. The only missing outgoing edges occur at appended ends. Each is a valid matching label. Each root has one outgoing edge and no incoming edge.

Number the vertices with the $w$ ordinary names first, then the roots. Take the **one-step** successor map

```math
B:\{0,\ldots,w+p-1\}\dashrightarrow\{0,\ldots,w-1\}.
```

It is a partial injection. Each undefined entry bears a valid fixed label. Either a forward entry or an inverse entry can be obtained from a single site's report, since external wires agree at both ends. A site uses at most three incident bits and three prefixes, so the cost is at most $12kr$. Roots cost zero. Cycles in this wiring are allowed. We never need to find the end of such a path.

For PPA forget direction and pair the last $p-1$ roots with extra edges, leaving the first root distinguished. Every nonroot degree different from two is a genuine appended endpoint. No opposite arcs collapse into one edge since internal paths are simple and use disjoint ports, while external wires run between sites or to roots. There are no isolated vertices. For **each** of the $F$ answers, including pyramid answers, add a separate triangle bearing that label. Remove one fixed edge exactly on inputs where the label is valid. The two resulting endpoints realize this label, and the intact case creates no output. Thus the cost is at most

```math
\log_2(w+p+3F)+12kr.
```

The same directed wiring before pairing roots also gives PPADS at this bound by using directed triangles with the same deletion rule. The distinguished root is a proper source. Extra sources are allowed and there are no isolated vertices to cause mutual self-proposals.

## Descent with two possible incoming ports

Number the $P$ pyramid intervals from zero. For each interval $i$ introduce an interval vertex and a collector $`c_i`$, for $2P$ vertices in total. The interval vertex bears its implication label. The collectors bear the negative apex label. The actual PLS successor map $A$ uses these rules.

1. If the interval is false, go to its first false immediate predecessor, stopping if none exists. A stop violates the implication, including for a singleton. Level is the interval length.
2. A true interval goes to its own collector. Its level is $p+P+1$.
3. Collector $`c_i`$ has level $p+P-i$. Go to the next collector if present. The last goes to the apex interval if false, stopping with a violated negative unit if true.

All edges strictly decrease the given levels. Each report uses at most three logical bits, thus at most $6kr$ communication bits. A nonapex interval can only receive from its at most two immediate superintervals. The apex can only receive from the last collector. Each collector can only receive from its own interval or the preceding collector. Assign the potential incoming edges at each target $u$ distinct public port numbers $`\pi(v,u)\in\{0,1\}`$. The port can be decoded in either direction without seeing the input. This bounded list is the purpose of the extra $P$ vertices. A single collector for every true interval would have $P$ possible predecessors.

## Rows for SoML

Adapt [the row construction](../ge-synth-intersection/intersection.md) at `a066cf8c2a19aa714f8cdf051f342ac679915a68`, following [Göös et al., Further Collapses in TFNP, v2, Lemmas 2–3](https://arxiv.org/pdf/2202.07761v2#page=7). Here we shorten by the whole surplus $p$ at each step and route by the two possible incoming ports. Set

```math
J=\left\lceil\frac{w+F+1}{p}\right\rceil,\qquad
w_j=w+jp,\qquad w_J\ge 2w+1+F.
```

For each descent vertex $v$ use rows $`j=J,\ldots,0`$, with vertices $`(v,j,i)`$ for $`0\le i\lt w_j`$.

* **Shorten.** For $`j\gt0`$, move to row $j-1$ in the same block. Positions below $w+p$ use $B$ and its fixed labels. An undefined value ends at the current position. Higher positions shift from $i$ to $i-p$ and always have outgoing edges. The two ranges are disjoint, below $w$ and at least $w$ respectively.
* **Route.** At row zero use the label of $v$. If $A$ sends $v$ to $u$, go to $`(u,J,\pi(v,u)w+i)`$. Otherwise stop. All incoming routes use positions below $2w$. The target slot determines the only possible origin, including the origin's position in row zero.
* **Distinguished root.** Use $`(0,J,2w)`$. There is no incoming edge. Since $`w\ge p`$ and $`J\gt0`$, this is a shifted position with an outgoing edge.
* **Realize every label.** For each label number $`0\le t\lt F`$ reserve position $`i=2w+1+t`$ in row $J$ of block zero. Add just two vertices $`(0,J+2,i),(0,J+1,i)`$ with that label. The first always points to the second. The second points to the reserved position if the label is invalid, and stops if valid. This realizes each valid answer at a sink with a predecessor. All occupied reserved positions are outside the route ranges and distinct from the root.

Let $`\ell(v)`$ be the descent level. Give every vertex, including both extra vertices per label, level

```math
\ell(v)(J+3)+j .
```

Every actual edge strictly decreases this integer, even when the row index resets. The maximum value is at most $`(p+P+1)(J+3)+J+2=O(p^3)`$. Each vertex proposes the stated successor and inverse, using its own name when absent. Actual edges are mutual with strict decrease. Self-proposals cannot add a loop. Every sink is a failed matching clause at a shortening, a failed pyramid clause at a route, or a valid extra label. This exhausts isolated vertices and all sinks unreachable from the distinguished source. Positions proved never to report may have an arbitrary fixed answer.

**Locality.** For inverse shortening below position $w$ use one inverse $B$ query, elsewhere add $p$. At the top, divide a routed position by $w$ to determine its possible predecessor and ask for that one descent report. A reserved position in block zero needs at most one label test. Other top positions have no predecessor. One descent report at the present block suffices for both level and any route. In the middle use at most two site reports plus the level, at most $30kr$ bits. At the top the inverse needs at most $6kr$ plus the outgoing site report and level. At the bottom the incoming site report and own descent report suffice. The extra vertices also need at most a label test and the block level. No path length is charged as free communication. Each local report can be reconstructed from its public transcript.

The full SoML graph uses

```math
2P\left((J+1)w+\frac{pJ(J+1)}2\right)+2F=O(p^5)
```

vertices, since $`w,F,P=O(p^2)`$ and $J=O(p)$. The cost including log vertex count is $`O(\log L)`$. The levels and pointers themselves have logarithmic bit length as well. The [cover lower bound](fields.md) gives at least $p/48$ distinct fixed labels in any correct protocol. Indeed each protocol has an output on every input by descent or the odd-degree count, including the distinguished exceptions. This gives the reverse logarithmic bound for (5).

## Formal scope

[Cascade.lean](Cascade.lean) models one input pair after computing $A$ and $B$, with `n` in the file denoting the number $2P$ of descent vertices. `uniqueNext` and `uniquePrior` prove degree bounds. `decrease` proves the numerical level inequality. `properRoot` proves the distinguished vertex is a source with an outgoing edge. `sinks` handles every sink under the local validity premises and `complete` places every valid label at a sink with an incoming edge. The hypotheses include functionality, injectivity of $B$, the two incoming ports for $A$, descent, the two kinds of local validity, and the stated capacity inequalities as used. The local realizations of these premises, communications, counts, PPA and the partition argument are hand proofs.
