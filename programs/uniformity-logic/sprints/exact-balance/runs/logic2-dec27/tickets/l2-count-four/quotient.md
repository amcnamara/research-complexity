# Why fourteen orbits force triple pentagons

COUNT · ordinary rank four · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Consider a connected simple subcubic graph $C$ in which every edge lies on a triangle or pentagon. The short cycles may overlap arbitrarily. The next statement is for **treewidth of this support**. Free edges of a completion play no role here.

**Lemma.** There is an absolute $`w_0`$ with the following property for every sufficiently large prime $p$. Suppose $C$ has $14p$ vertices, an automorphism of order $p$ and treewidth greater than $`w_0`$. Then it comes from a connected simple cubic graph $H$ on $2p$ sites by the following construction.

* At a site take a centre and three neighbours called arms. Its three incident edges of $H$ correspond bijectively to the three unordered pairs of arms. One canonical convention indexes the arms by those edges and uses the pair omitting the given edge.
* For each edge of $H$ make two new vertices joined by an edge. Call this pair a seam. At each of its two sites attach the two vertices bijectively to the indicated pair of arms. Up to exchanging the seam vertices, the choice is a bijection between the two arm pairs. There are two choices, independently per edge.
* The centre, its indicated arms and the seam give one pentagon per incidence in $H$. The three at each site form the [triple pentagon of Mazák, Rajník and Škoviera, Figure 7](https://ceur-ws.org/Vol-3226/paper25.pdf#page=5). The construction identifies opposite sides of these patches in pairs.

For any simple cubic $H$ these are **all** the cycles through length five. The graph determines the sites, arms, seams and bijections canonically. Isomorphisms correspond in both directions, including automorphisms. In the lemma, the specified symmetry acts on the sites with two orbits of length $p$.

## 1. Shifts in the quotient

Any automorphism of order $`p\gt3`$ fixing a vertex of a connected subcubic graph fixes its neighbours and then all vertices by induction on distance. Hence the given action is free. On vertex orbits take the quotient multigraph $D$, one edge per edge orbit. There is no edge reversal by an element of odd order. A loop counts twice. The incidences at a lift vertex project bijectively to those at its image. In particular every projected short cycle is a cyclically nonbacktracking closed walk, possibly with repeated vertices and edges.

Index each fibre by residues modulo $p$ so that the action adds one. An oriented edge of $D$ then adds a fixed shift between the fibres. Reversal negates it. Translate the indices independently, starting from a root of a spanning tree, to set every tree shift to zero. The remaining $`m=|E(D)|-14+1\le8`$ shifts satisfy homogeneous integer equations modulo $p$. Use the signed traversal counts on these $m$ edges of **every** projected triangle and pentagon. Each entry has absolute value at most five. Let $f$ be the rational rank of the equations.

If $`m-f\le1`$ the treewidth is bounded by an absolute constant. Indeed with $`B=8!\,5^8`$, all square minors have absolute value at most $B$. For $`p\gt 2B`$ the rank is unchanged. Zero shifts give a disconnected lift. In nullity one, a nonzero vector of signed maximal minors of independent rows spans the kernel, using the empty minor in dimension one. Rescale every fibre simultaneously so that all shifts are integers of absolute value at most $B$ modulo $p$. Sweep the cyclic indices in order, keeping the first $B$ layers and a sliding window of $`B+1`$ layers. This is a path decomposition with bags of size at most $`14(2B+1)`$. This argument handles loops and parallel edges too. We may thus assume

```math
 m-f\ge2. \qquad (1)
```

## 2. The chosen walks cover every edge

Choose one basis of $f$ of the projected walks by their equations. The same linear dependencies hold for signed traversal vectors on **all** the edges. Indeed a circulation supported on a tree vanishes by deleting leaves. So any edge with nonzero signed count in any walk occurs in a basis walk.

Here is the zero-count case. Some projected walk uses the edge, since its lifts are covered. If its signed count vanishes, it has a forward and a backward traversal. Four occurrences are impossible in length at most five. For a nonloop they would require an immediate reversal and for a loop both cyclic changes of direction would require intervening steps. The two opposite occurrences separate two nonempty closed segments of total length at most three. One segment is a loop. The edge under consideration cannot itself be a loop, as the one-step segment would require a different loop at that vertex. Thus the edge is the unique stem of a vertex carrying a loop. A projected walk using that loop has nonzero signed count on it. Changing direction would require leaving by the stem and returning before each of two changes, too long. Also a pure power of the loop cannot lift closed in at most five steps, since its shift is nonzero by simplicity. Consequently a basis walk using the loop uses the stem as well. This proves coverage as walks, even where cancellation removes a coordinate.

## 3. Counting visits

Let $u$ count degree-three vertices of $D$. Every other vertex has degree two by coverage. Then $`m=1+u/2`$, so $`u\ge2f+2`$. A visit at a vertex uses two distinct incidences, including at a loop. Each cubic vertex requires at least two visits by the basis walks and each other vertex at least one. Hence

```math
 5f\ge14+u\ge16+2f,\qquad f\le6.
```

This forces $`f=6`$ and $`u=14`$. A vertex visited exactly twice has traversal multiplicities $`2,1,1`$ on its three incidences. Both visits use the doubled incidence. Along a walk with only such vertices, single and double edges alternate, impossible for odd length. Every basis walk therefore needs a visit at a vertex visited at least three times. There are at most two visits in excess of the minimum of 28. To supply six exceptional visits requires two vertices visited three times each. All six walks have length five and each visits exactly one exceptional vertex once.

At an exceptional vertex none of the incident edges can join another exceptional vertex or itself. All multiplicities are therefore at most two by their other ends. They sum to six, so all are two. Each of the three possible pairs occurs once. The six arms reached by these edges are distinct, as each ordinary vertex uses just one doubled incidence. On each pentagon the successive edge multiplicities starting at the exceptional vertex are $`2,1,2,1,2`$. The other six ordinary vertices are paired by three doubled edges. Each such edge supplies a seam to two pentagons. Its ends cannot be arms, since a doubled edge at an arm leads to a centre. This gives the stated construction in the quotient, allowing paired incidences at the same site and parallel site edges at this stage.

Lift the basis walks and their translates. They have the prescribed multiplicities at every lifted incidence, as the action is free. Every centre in the lift has the three pairs, each seam is used twice, and all incidences are accounted for. This gives a cubic site multigraph with two free orbits. Connectivity follows by collapsing each site star and tracing the seams between them.

## 4. When the site graph is simple

In a connected cubic site multigraph with a simultaneous shift on two $p$-cycles, the number of edges from each site to the other orbit is either one or three. It is constant within each orbit and equal across them by counting. Three gives three matchings by shifts. If a shift repeats, the underlying simple graph has maximum degree two. One gives a matching and within each orbit either a loop per site or a cycle of step $`a\ne0`$ (the undirected orbit of one edge has size $p$ and consumes degree two). With a loop orbit the underlying simple graph is a cycle with leaves or disconnected. These cases have treewidth at most two when connected. A site decomposition lifts by replacing each site in each bag by the centre, its arms and all incident seam vertices. This uses at most ten vertices per site and preserves the connected bags of a seam vertex since its sites share a bag. Thus $`w_0=14(2B+1)+30`$ suffices to exclude all these cases.

For simple $H$, remove the seam edges temporarily. The edges belonging to any one site form a tree with six leaves at the seam vertices. A short cycle must use an arc in a site tree between distinct leaves, costing at least two edges. Each such arc is taken maximal within its site. Three arcs exceed length five. With two arcs in distinct sites, both switches must be through the same seam by simplicity of $H$, even if they traverse a seam edge. The two different leaves on that seam are distance four apart inside each site. Returning at the very same leaf would repeat a vertex. Two arcs in the same site would require two intervening seam edges as well. The sole remaining possibility is one arc closed by its seam, exactly a designated pentagon.

Only the centres lie on three pentagons, every other vertex on two. The centre neighbours are the arms and the remaining vertices induce the disjoint seams. Each seam identifies its two sites and the bijection of their arm pairs. This proves recovery. Conversely a bijection of decorated site graphs gives a unique map on the arms by the omitted-edge convention and on the seam vertices by their arm neighbours. This proves the automorphism assertion. The site graph is a minor, for example by contracting the centre stars and assigning the two ends of each seam one to each of its sites by contraction.

The quotient argument is a hand deduction about the cyclic symmetry of a short-cycle support. The underlying triple pentagon was already described at ITAT 2022. No classification of general cubic graphs is assumed.
