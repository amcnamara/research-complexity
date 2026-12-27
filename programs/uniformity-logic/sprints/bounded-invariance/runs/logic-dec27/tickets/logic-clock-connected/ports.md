# Reading partial moves and preserving connected components

CLOCK · [clock and symmetry](../../../../../../OBLIGATIONS.md) · candidate

A cell system has finitely many cells, one letter per cell and two **partial injections** $h,v$ on the cells. A local rule is a Boolean combination of tests of definedness, letter and endpoint equality on finitely many walks in these maps and their inverses. An undefined step makes the walk undefined. Use the underlying undirected graph of the defined steps to speak of connectivity.

Here is an effective translation. Fix a nonempty alphabet of size $q$, choose $`k\ge q+10`$ and put $`c=3+8(k+1)`$. Over labelled simple undirected graphs, an ordinary first-order sentence with two reusable variable names, equality, adjacency and a singleton $F$ can have the following effect.

* At most half the choices of $F$ on any graph give true.
* At a positive size, exact half holds precisely on encodings of nonempty cell systems satisfying the rule everywhere. Each cell costs $2c$ vertices. Encodings have maximum degree at most three.
* Connected components of the graph correspond exactly to connected components of the system. In particular one may impose connectedness **externally** on the candidate graph.

The [earlier port argument](../logic-symmetry-degree/ports.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06` uses two total permutations. Here one can stop each move at a real boundary. The assignment of external arms also changes so the two outward directions sit together, which will give a planar drawing on a square. We include the checks on partial moves because a missing edge affects more than the final test.

## Layout

Each cell has hubs $R,O,I$. A coded arm runs from its hub through $k$ new vertices numbered from one, ending at a tip. At position $r$ on an arm with code $r$ attach one additional leaf. There are eight arms. The letter index $j$ ranges from zero to $q-1$.

| Hub | Three incident branches |
|---|---|
| $R$ | A private path of $c$ new vertices ending freely, an arm of code $2$, and one of code $9+j$ |
| $O$ | Arms of codes $3,4,5$ |
| $I$ | Arms of codes $6,7,8$ |

Within the cell join the tips $2,3$ and the tips $9+j,6$ by an edge each. For a defined step $h(x)=y$ join tip $4$ at $x$ to tip $7$ at $y$. For $v(x)=y$ join tip $5$ to tip $8$ in the same way. A tip lacking its corresponding step, forward or backward, has **no outside neighbor**. Do not shorten its arm. The cell has $c$ positions off its private path and $c$ on it. Only the private path, called the tail, is eligible to vote. The construction uses no isolated vertex.

All codes lie between $2$ and $k-2$. Every tip is reserved for a single role. Distinct tips are distinct vertices even in the case of a self-step or two equal destinations. A full join gives a hub-to-hub path of length $2k+1$. The graph is simple and subcubic. After removing the external joins, each cell is a tree, including its free tips.

## Tests from a first point

All designations are unary formulas in the original vocabulary. Require a designated point $U$ to satisfy $`(\exists x\,U(x))\land\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. The neighbors of a set are given by $`\exists y\,(U(y)\land E(y,x))`$. Use Boolean operations on such sets, equality of sets by universal equivalence and emptiness by negated existence. A unary subformula can locally rebind the other name. Beginning with $F$, every designation below is built from previous ones. Every finite table and every bounded iteration is expanded before an input size is given.

Use distance layers around a named point, built by repeated adjoining of neighbors and differences. For each layer through a chosen radius compute the next layer too. Call a point in the layer terminal if it has no neighbor in that next layer. For each depth propagate the set of terminals backwards by neighbors intersected with successive preceding layers. Thus a first neighbor can be classified by the depths at which some increasing-layer path through it reaches a terminal.

1. From a tail start require one neighbor showing terminals at two or more distinct depths through $c+k$. Follow this direction and unique forward neighbors excluding the previous singleton to a possible $R$ at distance $d$ from one through $c$. Try these finitely many distances. Require the original mark at position $d$ on the tail parsed back from this root.
2. From each prospective hub classify the neighbors by their terminal depths **only through $k-1$**. A coded branch has the one depth $r+1$. A tail has none. Require one singleton for each expected class and no other neighbors, trying the finite choices of letter. On a real cell the new free endpoint lies at depth $k$, beyond this test. The two side leaves at depths $d+3$ and $d+10+j$ from an intended start are both visible through the direction toward the root. The other direction, if present, leads only to the tail end.
3. Name a coded arm using the specified first neighbor. To advance from position $s$ with $`1\le s\lt k-1`$, exclude the previous singleton and any neighbor whose entire neighborhood is the present point. Check the required unique side leaf at the coded position and no others. **At position $k-1$ keep the unique forward neighbor even if it is a leaf.** No side leaf is prescribed here. Always excluding leaves would lose every free tip. At position $k$ test the set of neighbors other than position $k-1$. It must be empty or a singleton, with a singleton mandatory for internal joins. Use ordinary unique steps on the tail and check its final leaf.
4. A basic cell test finds $O,I$ by the two required internal joins, following the opposite arm back to its hub by excluding side leaves and the preceding point. It names all $2c$ positions, checks pairwise distinctness, and tests **exact** neighborhoods at each, including joins in both directions. The only flexible neighborhoods are the four external tips as just specified. A checked cell additionally follows each present external join back to the opposite hub, then by arm $3$ at $O$ or $6$ at $I$ to a destination root. Require a basic cell at that root with the correct opposite hub and reverse tip, and the reverse join back to this very tip. No outside step is taken on a free tip.
5. Require a checked starting cell and checked cells along every defined prefix of the walks in the rule, including the four one-step walks. At a missing step read undefined directly from its empty tip test. Evaluate the rule on the resulting letters, definedness bits and root equalities. There is no recursion through the test at other first points.

## Why no additional edges can survive balance

Count distinct checked cells, whether their rule test passes or fails. They are identical or disjoint, including in a malformed graph.

For the proof recognize a hub as a degree-three point with no adjacent leaf. The checked hubs have this property. Every other branch point of a checked cell has a side leaf. A free tip is a leaf on an unbranched end. Each named vertex has a unique nearest hub belonging to the cell. On a free arm or the tail there is no other exit. On a joined arm the distances along the chain to its two hubs at a position $s$ are $s$ and $2k+1-s$, strictly ordered for $`s\le k`$. A side leaf adds one to each. Until reaching a hub the exact neighborhoods allow no exit except to a leaf. This uses the opposite basic cell check across the join. It applies even before distinct cells are known disjoint, since each forward continuation on the matched chain is determined by its predecessor and the exclusion of side leaves.

Therefore an intersection identifies a hub. Its depth classes fix the role and arms. From $O$ or $I$ the inward arm fixes $R$, which determines the letter and all positions, including free tips. This proves disjointness. The proof uses degrees and distances externally, with no extra predicates in the sentence.

For $m$ checked cells on $n$ vertices with $b$ true starts, disjointness gives $`2b\le2cm\le n`$. At equality all vertices are covered and every tail position votes, as in [the finite coverage lemma](../logic-symmetry-degree/Cells.lean). There is at least one checked cell at positive size. Thus every cell has its own rule tested and all present neighbors are checked. Reverse joins make each direction a partial injection. The only possible edges between cells are precisely the defined steps. Contracting each connected cell gives the asserted component correspondence. In particular adding even a single bridge between two otherwise separate systems must either change a defined move or fail a neighborhood check.

Conversely in the described encoding of a satisfying system, every tail start passes, including at free boundaries. The inequality excludes any further votes. The two-name comparison is performed afresh for each first vertex on the same graph. No vertex numbers or order are visible.
