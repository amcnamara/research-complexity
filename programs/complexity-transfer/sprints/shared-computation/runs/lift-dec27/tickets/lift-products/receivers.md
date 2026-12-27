# What WIDTH and GAME can use

## Receiving decision

Use the [WIDTH graph and occurrence conversion](../lift-width/width.md) at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f` and the [GAME tuple comparison](../lift-game/separator.md) and [reversed coordinates](../lift-game/reverse.md) at `c6c8286124d4a2d7b510ab2066f72ffdb48c31eb`. The charge in the named WIDTH formula is a singleton. Its product lift has the candidate physical-node bound $`\log_2 s=\Omega(N/\log N)`$, including after the occurrence conversion and padding, where $N$ counts formula variables. The same works for every sufficiently sparse odd charge on the cubic graph. The full all-charge assertion on **this** cubic graph remains open. The distinct [parallel bundle result](bundle.md) changes the physical graph.

GAME can use a one-bit product separator with exact unrefined clause costs **at every charge**. The separator transfers a lower bound if one has been proved for the graph and charge in question. No large-alphabet Index statement alone gives the missing arbitrary-charge lower bound for every cubic product instance. These comparisons leave the full two-address results unchanged.

## A smaller product separator

Consider any unsatisfiable Boolean CNF without tautological clauses. Each variable has two unrestricted local bits $`a_i,b_i`$ with value $`a_i b_i`$. For an occurrence $C$ of a clause write $s$ for its forbidden local assignment, $O$ for the positions of ones in $s$ and $Z$ for the positions of zeros. For every subset $U$ of $Z$, make one port $(C,U)$. The positive image bit is

```math
x_{C,U}(a)=[a_i=1\ (i\in O),\ a_i=0\ (i\in U)].
```

The negative image bit $`y_{C,U}(b)`$ is zero exactly when

```math
b_i=1\ (i\in O),\qquad b_i=0\ (i\in Z\setminus U).
```

Each forward difference names a violated clause. More strongly, on a nonempty rectangle where the clause always fails, every required one forces both parties' corresponding bits to be one. At each required zero at least one side is identically zero. Otherwise a cross pair has two ones. Choose such a side per zero, obtaining a **single port valid on the whole rectangle**. All forward differences are legal regardless of which choices are made. The two images are disjoint because the formula is unsatisfiable.

These $`2^{|Z|}`$ ports per clause are necessary to cover its entire local failure set by rectangles for that clause. Use inputs with both ones at the required ones and exactly one zero at each required zero. Two different choices of zero sides cannot coexist in one such rectangle by crossing. This is a clause-specific minimum. The argument makes no global minimality claim about all possible encodings.

At a vertex of degree $d$ and charge $c$ the number of ports for its wrong patterns is

```math
\sum_{\lvert s\rvert\ \mathrm{mod}\ 2\ne c}2^{d-\lvert s\rvert}
=\frac{3^d-(-1)^c}{2}.
```

Here $`\lvert s\rvert`$ is the Hamming weight. On a cubic host these counts are 13 and 14. All port names use the ceiling of the logarithm of the total port count in bits. The input length of the separator is that total, linear in the formula size at bounded width. The parties' original inputs have $N$ bits each. They can compute the images separately, with free local maps in the communication model. If explicitly charged in a binary circuit, a party can precompute $N$ input complements, use at most the clause width minus one AND gates per nonempty conjunction, and on the negative side at most one further NOT per port. Empty conjunctions are constants.

**Physical costs.** The same total and internal minima hold for original clause search and forward differences on the images. Pull an image DAG back by the two maps and forget $U$. Conversely relabel every nonempty clause sink by a common port as proved above and take the two direct images of every rectangle. A pair of images in a parent has representatives together in that parent, hence is covered. Each terminal remains uniform since the bit tests are functions of the images. All operations are once per physical node, preserve arbitrary sharing and have no injectivity assumption.

As in GAME, the minimum internal count equals the minimum number of binary AND and OR gates for monotone separation, with arbitrary fan-out, free constants and free input gates. From a separator, a gate has the rectangle where its output is one on the positive input and zero on the negative. Children cover it. Conversely at a covered nonempty rectangle if both child signals are one on the entire positive side, take AND. For each negative input some child is zero by coverage. If one child is zero at some positive input, the other child must be zero everywhere on the negative side. If the latter is one on the whole positive side use it alone. Otherwise the former is also zero everywhere on the negative side and OR works. This induction permits enlargement and overlap. Empty nodes can be discarded. A reachable binary DAG with $i$ internal nodes has at most $i+1$ sinks by edge counting. Thus a clause lower bound of $s$ total nodes implies at least $(s-1)/2$ monotone gates.

For a Tseitin formula, a clause determines a defective vertex. In reverse a vertex sink can be refined by inspecting the original star using at most $2d$ bits once at that sink, a bounded factor at fixed degree. In particular the lower bound for vertex answers applies unchanged to clause search, then to the gate comparison above.

**Unrestricted separation.** One NOT suffices for a cubic star, regardless of its charge. For $`r,b\in\{0,1\}`$ choose the wrong pattern $`(r,b,1\oplus c\oplus r\oplus b)`$. Assign any first-position zero to Alice, any second-position zero to Bob, and any third-position zero to Alice. OR the two ports of each row $r$, AND the two ORs and negate. On the positive side a true OR requires Alice's first bit to equal $r$, so the two ORs cannot both be true. On the negative side a zero port requires Bob's second bit to equal $b$, so each OR is true. This uses four gates on the promise. It is not a lower bound for unrestricted circuits or an assertion about an arbitrary total monotone extension.

## WIDTH under zero, one or two deletions

Write $H$ for WIDTH's cubic graph on $`8q^2`$ vertices with $`12q^2`$ edges, $`q\ge3`$. WIDTH's edge expansion bound $1/40$ uses the stated external spectral estimate. Here is a further fact useful for the reverse game. Any two edges may be deleted while keeping connectivity.

On each horizontal row the undirected base multigraph includes the two translation steps $2y$ and $2y+1$. They generate the whole cyclic row. Each column has the analogous property. Each of these connected graphs is even-regular counting loops, and remains connected on deleting one vertex. Indeed its translations are transitive and at least one vertex is not a cut vertex, by taking a leaf of a spanning tree. The base graph after one vertex deletion is connected since the remaining rows and columns are connected through the complete rows and columns. Every nontrivial cut of the full base has at least four edges. If it splits both a row and a column, each contributes at least two. Otherwise it splits every line in one direction.

A cut with at most two edges in $H$ must therefore split exactly one eight-cycle and spend both crossings on it. No matching edge crosses. All unsplit cycles are on the same side by the base deletion property. The opposite ports on the split cycle must form a single nonempty proper interval, with each port matched to another in that interval. Only loop links can do that. Their endpoint pairs are antipodal, and no such interval is invariant under the half turn. This contradiction proves the fact.

Deleting up to two edges thus leaves expansion at least $1/120$. A cut that used to cost $`k\ge3`$ still costs at least $k/3$. With any sufficiently sparse odd charge the [residual argument](positive.md) applies, with constants chosen for the weaker expansion. The original singleton is included. This lower bound uses rational degree on a routed source and the host map, separately from WIDTH's width certificate.

For the occurrence conversion set the four copies of each edge to the same product by copying each input separately. Put one on all helpers and all padding by fixing both inputs to one. Every added clause is true and any returned copied original determines a defective old vertex. Full preimages of all nodes cost no extra nodes. WIDTH has $`N=288q^2`$ before final padding and $`N\lt576q^2`$ at the matching lengths, so the exponent remains $`\Omega(N/\log N)`$. The same conversion applies if a different odd charge is used in the original star clauses, since the incident patterns still give four wrong words per vertex.

## Knowing one reversed port

Fix a port and give its name for free, with the promise that its positive image bit is zero and its negative image bit one. Measure the cost of finding an original violated clause under that promise. For the raw WIDTH graph, every feasible such promise still requires $`\exp(\Omega(N/\log N))`$ physical nodes at the charges just covered.

If there is a required one, set both parties to zero on that edge. Both tests of the port fail, and the edge value is zero. If all positions require zeros, both assigned groups must be nonempty for the reversed promise to be possible. Select one position from each, putting one on the assigned side and zero on the other. Again the two tests fail, while the two actual edge products are zero. Thus the entire product instance on the graph with at most two edges deleted maps inside the promise. A violated clause gives a defective vertex there with unchanged charge. Pulling back the promised DAG is lossless. This argument uses a graph deletion result. The two-copy proof for Index in GAME uses an unused table entry, unavailable for the one-bit product.

For the converted WIDTH formula the same conclusion holds for **all feasible reversed ports**, including the new clauses. Use the variable names and the seven displayed clauses in [WIDTH](../lift-width/width.md). Start with equal copies, private bits one and padding one. The following choices force the named reverse while keeping **all** added clauses true.

* For an original clause with copied variables, use the preceding choices and duplicate each affected pair of input bits to all copies. This costs at most two deleted original edges.
* For $`\neg u\lor v\lor\neg t`$, set both sides of the copy $u$ to zero and do the same on its entire original edge group. This costs one deleted edge.
* In the last six clauses of the private enforcer, in their printed order except the all-positive fourth, choose respectively $b,c,d,a,a$ as a required one to set to zero on both sides. All other private bits remain one, including $t$. Each of these single changes satisfies the six enforcer clauses.
* In the all-positive triple on $b,c,d$, choose $d$ and one of $b,c$ assigned to the opposite party from $d$. Set these two products to zero with the two local violations specified above. At least one of $b,c$ is still one.
* In a grouped all-positive triple of private $c$ variables, choose any positions assigned to opposite parties and set them similarly. They are in separate enforcers. In an all-positive padding triple do the same, leaving all other padding bits one. Since every padding clause has three distinct variables this makes them all true.

In each case where a private $c$ bit changes, the grouped triples still have a one. The copied implications remain valid since $t$ stays one and the copies are equal. This verifies the promise on the entire source rectangle and uses no auxiliary labels as output. A narrower history of a particular protocol need not have this property.

The same raw-graph reversed-port proof works at arbitrary charges on the **locally sparse regular hosts** of [regular.md](regular.md). To see stability, choose the one-defect assignment there before deleting up to two edges. The remaining graph is connected by the edge-connectivity estimate and retains at least one third of its expansion. If a deleted edge carried one, replace it modulo two by a path between its ends in the remaining graph. Such a path has length $`O(\log N)`$ by growing balls from both ends. Only $`O(\log N)`$ zero edges are lost from the original residual expander. The few-deletions argument of [positive.md](positive.md) inside that subgraph retains a linear expander. This is an all-charge result on those families, leaving arbitrary charges on WIDTH separate.

[ports.py](ports.py), run with `python3 -B ports.py`, checks all pairs of cubic local words, the unique witnesses for the ports, the four-gate separator, seven private settings, six nontrivial splits of the positive triple and all 5,778, 18,336 and 44,850 double deletions for $q=3,4,5$. There are 13 feasible reversed ports at charge zero and 12 at charge one. These computations illustrate the local maps. The global comparisons are hand arguments.
