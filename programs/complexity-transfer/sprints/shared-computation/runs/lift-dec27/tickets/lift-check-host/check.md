# Checking the host transfer on every legal output

## Prior exposure and method

This is a separate CHECK for `lift-synth`. I reviewed TRACE and SIGNED earlier. Before freezing I had seen a launch excerpt about routing selected table bits with trees, shifting charges, a test on the complete graph on four vertices with one edge subdivided, and the expander minor lead. I had also seen related commit subjects. I had not seen the host proof. This is an independent adverse test with prior exposure to the strategy. After freezing, I used the public links from the published degree comparison. Before inspecting the pinned proof I checked the public statements, constructed a different source by counting middle cuts, and tested both a selector with shared paths and a host with a charged pendant path.

## External premises

1. **McGuire, public Lean artifact, 26 December 2026.** I checked [the DAG and Tseitin definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37), [Index inputs](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17), [polynomial calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68), [the fixed-alphabet consequence](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L21-L35), [the cut hypothesis](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) and [the rational obstruction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L57-L83). The common relation returns a vertex. No incident bit pattern or address is required at a sink. Number the nodes in reverse topological order. The two lower-numbered children need only cover, with no disjointness or containment requirement on either child. The size parameter counts all nodes.

   In particular `PCAll.rectangle_lower` gives a fixed positive Index alphabet $q$ for all finite inputs and relations. A size at most $2^r$ would give a derivation of one in degree $256(r+1)$ over the rationals. The same syntax occurs in `PCL.tseitin_pc_connected`. For a connected incidence graph on $n\ge4$ vertices this derivation is impossible if every set of size between $n/3$ and $2n/3$ inclusive has more than $3\cdot256(r+1)$ crossing edges. A cut counts distinct edge coordinates. The [upstream audit](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/audit.txt) lists `rectangle_lower` and the underlying `tseitin_polynomial_calculus` under the usual Lean axioms. I inspected the statements and the connected specialization, without rebuilding the external development.
2. **Chuzhoy and Nimavat, [Large Minors in Expanders, v2, 29 January 2019, §1 and Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3).** The expansion is by crossing edges, with the smaller side in the denominator. Take $\min(\alpha,1/2)$ as its parameter and $\Delta$ as degree bound. Every simple guest with vertices and edges **combined** at most $\gamma N/\log_2 N$ is a minor, for some $\gamma\gt0$ depending only on the two fixed parameters. Theorem 1.2 alone would lose an extra logarithm. Only existence is used. I treat this as an external preprint.

## Independent size check

Take $l=6t$ vertices with a fixed perfect matching and a uniformly ordered Hamilton cycle. Retain parallel edges as distinct coordinates if they occur. Set $\beta=1/4096$ and

```math
L=\sum_{j\le\beta l}\binom lj
\le 256^{\beta l}(1+1/256)^l \lt 2^{l/100}.
```

The first inequality weights every counted subset by at least $`256^{-\beta l}`$ in the binomial expansion. The last follows from $\log_2(1+x)\le 2x$ for positive $x$.

There are at most $`2^{l/2}L`$ sets cutting at most $\beta l$ matching edges. Specify one membership bit per pair and the set of split pairs. For any one such set of size $s$ in the middle third, a random cyclic ordering gives a uniform membership string with $s$ ones. At most $2L$ strings have at most $\beta l$ transitions, by recording the first bit and the transition positions. Also $`\binom ls\ge\binom l{l/3}\ge3^{l/3}`$ by choosing one per triple. The probability of any middle set with both small boundaries is at most

```math
2^{1+l/2}L^2/3^{l/3}\lt1
```

for all sufficiently large $t$, since $0.52\lt(\log_2 3)/3$. Fix a successful ordering. Subdivide one edge and put the unique charge there. A middle shore on $n=l+1$ vertices restricts to between $2t$ and $4t$ old vertices. Subdivision cannot decrease that cut. Connectivity follows from the cycle. With $r=\lfloor\beta l/1536\rfloor$ we have $768(r+1)\le\beta l$ for large $t$. The first external premise gives size greater than $2^r$ on this full $q$-address source. This argument needs neither a uniform construction nor an assumption on gaps between known expander sizes.

## From the fixed alphabet to a simple subcubic guest

Make one vertex for each pair of a source vertex and a tuple of addresses on its incident edges. Exactly one copy per vertex matches Alice's addresses. For every edge $e$, plan to connect all pairs of endpoint copies compatible on $e$. There are at most $q^2$ partners per endpoint copy on this edge. To keep degree three, give each copy a separate chain for each incident edge, one chain vertex per partner. Connect the corresponding chain vertices by one link. A pair uses the two prefixes leading to its link.

On each such wire Bob offers zero and his cell for the edge and the agreed address. This is well-defined on a shared prefix because the local copy already fixes that address. Alice activates exactly the path for the matching pair, using the second cell there and the first elsewhere. Each internal path vertex has zero incident parity. No two selected paths use the same wire. Even parallel source edges have separate chains.

Add one charged root with a chain and one attachment per copy of the subdivision vertex. Alice activates the path to its matching copy using fixed tables $(0,1)$. All guest charges except the root charge are zero. The active path satisfies the root and toggles just the selected copy. Only degree-two source copies need this extra port. Every guest violation now occurs at a matching copy and names a source violation by forgetting the tuple. All choices on Alice's side depend only on her row, and all table contents depend only on Bob's column and public data.

The guest $H$ is simple and subcubic. There are at most $nq^3$ copies, $3nq^5$ chain vertices for data and $1+q^2$ extra vertices for charge. Thus vertices plus edges are at most $30nq^5$. Taking $t=\lfloor\gamma N/(360q^5\log_2 N)\rfloor$ eventually fits the budget since $n=6t+1\le7t$. Both floors lose only a constant factor for sufficiently large $N$. In particular $r\ge cN/\log_2 N$ for some fixed positive $c$.

## From a minor to a full host

Choose one connecting edge per guest edge. Within each branch set take a tree joining the at most three chosen endpoints. With three, use their median as centre. With two, use either endpoint, and with one use that endpoint. Repeated endpoints give zero-length arms at the repeated vertex. For an isolated vertex choose any centre. The paths from the centre to the endpoints share no edges. Thus each host edge has at most one guest edge to carry. This subcubic step avoids asking a single table to encode the XOR of two unrelated selections.

Let $P$ copy a guest edge value along its path and put zero elsewhere. Let $J$ inject guest vertex vectors at the centres and put zero elsewhere. For incidence boundaries over the two-element field,

```math
\partial_G P=J\partial_H .
```

Indeed each path has just its two ends of odd degree. For the host charge $\sigma$ and guest charge $\tau$ the vector $t_0=\sigma-J\tau$ has even parity. The host is connected by edge expansion. Root a spanning tree and put on each tree edge the parity of $t_0$ below it, using zero off the tree. The resulting public mask $d$ has $\partial_G d=t_0$, by cancellation of child subtrees and even parity at the root. This works across bridges and can put a mask on a data wire. For guest bits $z$ it gives the full identity

```math
\partial_G(d+Pz)-\sigma=J(\partial_H z-\tau).
```

Alice repeats the owning address, or uses zero if there is no owner. Bob repeats the owning table, or starts with two zeros, and adds the mask to both cells. For the second model Alice instead uses the two-dimensional unit vector at that same address and Bob uses the same shifted table. Their inner product selects the required bit. This only restricts the inputs on which the full host DAG is tested.

Take separate inverse images of the two sides of every rectangle. They preserve the full root and every binary cover, including overlap and enlargement. At a sink naming the centre of a copy, return the source vertex of that copy. Every other name has empty inverse image on the composed maps and can be assigned any source vertex. There is no need to split a sink or duplicate a reused node. Consequently either small host DAG would contradict the same source bound.

## Adverse tests and formal coverage

* [host.py](host.py) uses a triangle with a leaf as guest. Its 11-vertex host has maximum degree three and edge expansion $2/5$. An internal chord, two connector choices between the same branch sets, and an unused pendant path are present. Both maps passed all 4,096 input pairs per route. After grouping identical edge images, each route passed 131,072 comparisons of full violation vectors, covering every pair of odd charges and every decoded word. Forcing the final bridge to zero when the only host charge is at the pendant tip creates an illegal extra witness.
* [comb.py](comb.py) tests two parallel edges and a third subdivided edge. It represents all Bob assignments by bits of integers and iterates all Alice rows. Separate ports and overlapping candidate prefixes passed on 4,096 and 331,776 pairs at alphabets two and three respectively.
* [Transport.lean](Transport.lean) checks the charge sum and correction from rooted paths, incidence transport given one owner per wire and the path boundaries, validity of a fixed decoder, both local gadget maps, and same-size pullback of the covers. The local `pullback` uses no axioms. Other printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The external premises, graph construction, choice of paths, and asymptotic estimates remain outside this local Lean check.

Replay from the root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host
python3 -B "$d/host.py"
python3 -B "$d/comb.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Transport.lean")
```
