# One uncoloured radius-four equation forces doubling

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Use **one finite simple undirected graph of maximum degree three**, with no vertex colours or given directions. At every possible root take the induced closed four-ball with true degrees and omit only edges internal to its distance-four layer. Let $h$ count these exact rooted types. There is a fixed nonnegative integer linear form $L$ such that the orders with $L(h)=3$ are precisely

```math
 N_s=9+\sum_{i=0}^{s} (4+(i\bmod3))\,3\cdot2^i+18\cdot 2^s,
 \qquad s=0,1,2,\ldots . \qquad (1)
```

These begin $39$, $87$ and $195$. Consecutive gaps are at least $`42\cdot2^s`$ going from $s$ to $s+1$. The whole histogram monoid is therefore neither semilinear nor finitely generated. Indeed an intersection with one equation followed by summing the coordinates of a semilinear set is semilinear and hence ultimately periodic in one dimension. A finitely generated monoid is itself linear. The same negative conclusion holds for full induced four-balls with true degrees by projection.

The geometry changes from [matched pairs on a hexagonal lattice](https://github.com/amcnamara/research-complexity/blob/7030f2e6e3b5bf5a38f6c882c8b50625183f56e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-plain/proof.md) to circular rows doubling at each descent. A spacer has room for one pendant path encoding the row index modulo three. The eight-step check compares consecutive child positions, including those on different parent sites. No grid, planarity, connectedness, embedding, choice of parent or global consistency is assumed of a graph submitted to the equation.

## 1. The local structure

Here are the tests on a graph. All names and numbers in the tests are **decoded**. Section 2 budgets the distance needed to use the definitions. A failure at any vertex invalidates the graph.

Reject isolates and adjacent leaves. At a nonleaf count its neighbours that are nonleaves. Require at least one. Call it auxiliary if the count is one and core otherwise. Every auxiliary vertex must have its unique nonleaf neighbour in the core. The two possibilities are a stem of degree two with one leaf, and a fork of degree three with two leaves.

At core vertices designate the following spacers by the indicated tests.

| Phase | Test | Required neighbours |
| --- | --- | --- |
| 0 | Degree two | Two ports |
| 1 | Degree three with a leaf neighbour | Two ports and a leaf |
| 2 | Degree three with a stem neighbour | Two ports and a stem |

Reject overlaps. The remaining core vertices are plain. Call a plain vertex a port if it has one spacer neighbour, a centre if it has none, and reject higher counts. A port takes its phase from its spacer. These role definitions precede the checks in the last column.

* Every centre is cubic. A top centre has a fork and two ports, both of phase zero. Otherwise it has three ports. For some $j$ modulo three, two have phase $j$ and one phase $j-1$. These are the only allowed patterns. Its two equal-phase ports are outgoing, and any remaining port is incoming. The centre's phase is the outgoing phase.
* Every port is cubic. Besides its spacer it has either two centres or a centre and a fork. Require that exactly one of its centres uses the port as outgoing. Call this centre its owner. If there is another centre, that centre uses the port as incoming and is called its child. A port without a child is terminal.

Each port $p$ now has a mate $`\rho p`$ using the other outgoing port of its owner, and a mate $`\delta p`$ using the other port at its spacer. Both have the phase of $p$. These are two fixed-point-free involutions. Require $`\rho p\ne\delta p`$. Require terminal status to agree with **each** mate.

## 2. Checking the octagons with no exterior information

Test at every nonterminal port $p$ of phase $j$. For each of its two mates $q$, let $U$ be their shared owner or shared spacer, respectively. Put $X$ equal to the child of $p$. Require a simple eight-cycle in this order

```math
 p,\ X,\ p',\ D',\ q',\ Y,\ q,\ U,\ p . \qquad (2)
```

Here $p'$ is a neighbour of $X$ other than $p$, $D'$ is a spacer of phase $j+1$, and $Y$ is a centre. All phases are modulo three. Apart from the adjacencies and distinctness in (2), **no test at all on $q'$ is needed**.

We explain how all the tests are functions of the observations. Internal vertices through distance three expose every incident edge, including to the last layer. Vertex degrees in the graph are available even in the last layer. In particular the distances in the observation agree with distances from the root.

1. Auxiliary and core status need just degrees through distance one. Spacer recognition needs distance two, since one must recognize a stem. Port and centre recognition need distance three. Thus each root can check the basic neighbour list of its role, even when port or centre recognition is required on a neighbour. A centre reads each adjacent port's phase by testing its spacer at distance two, using information through distance four. This checks the outgoing and incoming patterns at all centres.

2. Once the preceding checks hold everywhere, the following fast decoding is exact **at a neighbour of a known port**. Look at its degree, number of leaf neighbours and number of neighbours of degree two. This triple is visible even when that neighbour is at distance three from the root.

| Neighbour of port | Degree | Leaf neighbours | Degree-two neighbours |
| --- | ---: | ---: | ---: |
| Centre | 3 | 0 | 0 |
| Spacer 0 | 2 | 0 | 0 |
| Spacer 1 | 3 | 1 | 0 |
| Spacer 2 | 3 | 0 | 1 |
| Fork | 3 | 2 | 0 |

A centre sees only cubic ports and possibly a cubic fork. All spacers have two cubic ports. This proves the table without any hypothesis about rows.

3. At a port root inspect each adjacent centre. Its other neighbours at distance at most two are ports or a fork, distinguished by the two leaves of a fork. For these ports their neighbours lie within distance three, so the table gives their phases. This recovers the direction of every incidence at the adjacent centres. The port can check its ownership, identify its child if present, and find $`\rho p`$. It finds $`\delta p`$ among the two core neighbours of its spacer. Both mates are within distance two, so the presence of a fork at either is visible by the same table. This suffices for the terminal test.

4. In (2) the vertex $X$ has $p$ incoming, so it has two other ports, one of which must be $p'$. Now $D'$ and $Y$ are neighbours of known ports $p'$ and $q$ respectively at distance at most three from the root. The table reads both. The two remaining incidence edges meeting $q'$ are visible. In fact every edge of a length-eight cycle through its root has an endpoint within distance three. The test can enumerate (2) without using any edge joining two last-layer vertices.

These are successive checks of necessary local data, implemented simultaneously by testing the conjunction at every root. Reject a failed or undefined parse. For soundness first use the basic checks at every root, then the exactness of the table, then the port checks everywhere, then (2). The tests never assume global role labels.

## 3. Which endpoints the cycle actually joins

The reason for three phases is the following direction check. An auxiliary or a leaf cannot lie on a cycle, since the auxiliary has only one nonleaf neighbour. Thus $q'$ on (2) must be the other port at $D'$, of phase $j+1$. At $Y$ it meets the port $q$ of phase $j$. This excludes a top centre. In a non-top pattern with these two distinct phases the outgoing phase must be $j+1$, since the other phase is its predecessor modulo three. In particular **$Y$ is the child of $q$**, and $q'$ is outgoing at $Y$. Two alternating phases would make that last inference ambiguous. Also $p'$ is outgoing at $X$. Hence the children of $p,q$ are linked through a spacer between their outgoing ports.

## 4. All components and all orders

Make a horizontal multigraph on centres, giving each spacer an edge between the owners of its two ports. There are no loops by $`\rho p\ne\delta p`$. Each centre has degree two by its outgoing ports. Its connected components, called rows, are cycles of length at least two, allowing a double edge. The ports with owners on a row of length $a$ form one cycle of length $2a$ under the alternating moves $`\rho,\delta`$, since traversing a spacer crosses a horizontal edge and changing to the other port follows the row. This cycle has two distinct neighbours at each port. The port phase and terminal status are constant around it.

On a nonterminal row each of its $2a$ ports has a child. They are **all distinct**, since a centre has at most one incoming port. For both neighbours of each port in the alternating cycle, Section 3 gives an edge between the corresponding child centres in the horizontal multigraph. Thus every child in the image already has two distinct horizontal neighbours in that image. Both its incidences are used. The image is connected and has no exit, so is an **entire row of length $2a$**, of phase one greater. This excludes splitting, folding and partial coverage, even from an upper row of length two.

Any row containing a non-top centre is one such image, by following that centre's incoming port to its owner. All centres on it then have an incoming port, and the preceding row is unique by incoming uniqueness. Following predecessors strictly decreases the positive length. Thus every row comes from a row consisting entirely of top centres. Neither a cycle of rows nor a finite component without a top row is possible. Every vertex belongs to this structure, since every auxiliary attaches to the core, every leaf to a nonleaf, every spacer to ports and every port to its owner.

Let $B$ be the number of roots failing the local tests and $T$ the number read as top centres. Count only successful parses towards $T$. Use the single equation

```math
 L(h)=4B+T=3 .
```

These are fixed linear counts since the type list is finite and all tests are invariant under rooted isomorphism. The equation forces $B=0,T=3$. Every top row has at least two centres. There is therefore **one** top row and it has length three. Each row has at most one successor and the entire finite graph is one chain ending at a terminal row, say of index $s$ starting at zero. It is connected.

At index $i$ there are $`3\cdot2^i`$ centres, twice as many ports, and one spacer per centre. Each spacer has a pendant path with $`i\bmod3`$ extra vertices. Every fork contributes three extra vertices counting its leaves. There are three top forks and $`2\cdot3\cdot2^s`$ terminal forks. These contributions give (1), including the single-row case.

Conversely construct such a chain for each $s$. At each row put two outgoing ports per centre and a spacer between the right port of each centre and the left port of the next, cyclically. Add the indicated pendant paths. Use the cyclic list of ports, left then right for each centre, as the list of new child centres in the next row, one new centre joined to each port. Thus consecutive ports have children adjacent in the new horizontal cycle. Complete missing incidences at the top and bottom by fresh forks with their two leaves. All vertices have degree at most three and there are no repeated edges or loops. Each required octagon runs along a two-edge upper link, the two descent edges and a four-edge lower link. These are simple cycles because the two rows are distinct and the children are distinct. All tests pass.

## 5. Scope

The order set is elementary to recognize by the recurrence in (1). Diverging gaps here give no time lower bound. The argument uses simultaneous exact rooted types, with access to degrees, neighbour multiplicities and the identities of merged paths at the fourth layer. It does not claim the equation is an ordinary rank-five vote or any particular two-variable formula.

[Dawar and Kopczyński, Theorem 3.1 and Example 3.2](https://arxiv.org/pdf/1609.01789v4#page=6) already use doubling to obtain sparse spectra, with partial functions and a unary predicate. [Adler, Köhler and Peng, Lemmas 3.10 and 7.14 and Claim 7.15](https://arxiv.org/pdf/2304.03810v1#page=49) give a related obstruction via profiles on uncoloured subcubic graphs at larger radius, as detailed in the [earlier comparison](https://github.com/amcnamara/research-complexity/blob/7179e723b145148c70d5fda5e9bc6f739180043e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-balls/counts.md#a-missing-face-at-a-larger-radius). Here the point is to force all the geometry at **four steps**, even after deleting the last-layer edges. The uncoloured three-step problem with the analogous deletions stays open. Independent review and priority are open.
