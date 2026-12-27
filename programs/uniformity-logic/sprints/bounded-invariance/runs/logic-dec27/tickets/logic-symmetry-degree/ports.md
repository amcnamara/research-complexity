# Reading a finite local rule from one start in degree three

Let $A$ be a finite alphabet, of size $`q\ge1`$. A structure for the rule consists of a nonempty finite set of cells, a letter at each cell and two permutations $`h,v`$. A rule is a fixed Boolean test at a cell of letters and equalities at a finite list of walks from there, using $`h,v`$ and their inverses. Require it at every cell. This includes the equality $`hv=vh`$ when requested. There are no constants or quantifiers over distant cells in such a rule.

**Translation.** Put $`k=q+10`$ and $`c=3+8(k+1)`$. There is a computable ordinary two-variable sentence over equality, simple adjacency and a unary first point $F$ with the following properties.

* The number $b$ of true first points of any graph satisfies $`2b\le n`$.
* At any positive $n$, exact half is attained on a labelled graph of maximum degree at most three if and only if there is a structure of $m$ cells satisfying the rule with $`n=2cm`$. In fact any graph attaining exact half for this sentence has the described degree bound.

All counts on a graph use the very same edges. Its labels give no predicates. The argument below charges for every point of every coded cell, even when other starts fail.

## Intended graph

A cell of letter $`j\in\{0,\ldots,q-1\}`$ has three hubs $`R,H,V`$. The following table lists the arms incident to each hub. An arm with code $r$ consists of a path of $k$ new vertices from the hub with one extra leaf attached to vertex $r$ along the path. Its tip is vertex $k$. All codes are between $2$ and $`k-2`$. The unmarked tail at $R$ is a simple path of $c$ new vertices ending freely, with no side leaves.

| Hub | Incidences |
|---|---|
| $R$ | tail, $2$ to $H$, $`9+j`$ to $V$ |
| $H$ | $3$ to $R$, $4$ outgoing, $5$ incoming |
| $V$ | $6$ to $R$, $7$ outgoing, $8$ incoming |

Join tips $`2,3`$ by an edge, and likewise $`9+j,6`$. Externally join tip $4$ at each cell to tip $5$ at its $h$-image and tip $7$ to tip $8$ at its $v$-image. The two arms of a connection have different vertices, even when both hubs are the very same vertex. A connection goes from hub to hub in $`2k+1`$ steps. Fixed points and repeated destinations cause neither loops nor parallel edges of the simple graph. A cell has $c$ vertices off the tail and $c$ on it. Exactly the tail is intended to vote true.

## Naming positions in two variables

Every name used for a vertex in the description means a **unary formula checked to be a singleton**. These are abbreviations within the two-variable syntax. A set $U$ is a singleton if inhabited and $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. Write $`N_U(y)`$ for $`\exists x\,(U(x)\land E(x,y))`$. Thus we can take neighbors, use Boolean operations, check equality and inclusion of sets, and test whether the whole neighborhood of a named point equals a given union of names. Inside a unary formula the other variable may be rebound. Every designation is built from earlier ones starting at the actual $F$. Loops of fixed length in this description are finite expansions before the bound is given.

For a singleton $S$ form layers of distance from $S$ by adjoining neighbors to a ball and taking differences. A point at depth $i$ is terminal there if it has no neighbor in layer $`i+1`$. For a neighbor of $S$, the test for an increasing-layer path through it to a terminal at depth $i$ is unary. Start with those terminals and work backwards by taking neighbors and intersecting the preceding layer, down to layer one. This uses **existence** at each step and does not count paths.

**Starting on the tail.** Among the neighbors of $F$ choose the unique one with such terminals at two different depths at most $`c+k`$. From a true tail point at distance $i$ from $R$, that direction sees the two side leaves at depths $`i+3`$ and $`i+10+j`$, both on shortest paths. The other direction, if present, has only the free end. Follow the chosen neighbor and then unique forward neighbors, excluding the previous point. For some $`1\le i\le c`$ require that position $i$ is the root of the cell test below, with $F$ at position $i$ on its tail counted from the root. This is a finite disjunction. No correct inference about terminal depths on malformed graphs is needed for soundness.

**Reading a hub.** From a named hub classify each neighbor by its set of terminal depths through $`k-1`$. Code $r$ means exactly the singleton set $`\{r+1\}`$, and the tail has the empty set. Require one neighbor in each specified class and no others. At a genuine hub the arm interiors are disjoint up to this distance and their paths continue. Even an external connection back to the same hub first joins the two tips at depth $k$, beyond the tested depths. The only terminals in range are the indicated side leaves.

From a known predecessor and current point on a connection, take the unique neighbor of the current point other than the predecessor **excluding side leaves**. A leaf in that neighbor set has all its neighbors in the current singleton. This operation follows a specified arm, across its tip and up its mate if required. On the tail itself use ordinary unique forward steps, retaining the final leaf.

## Exact neighborhood checks

Use two levels of checks so the test at one point never calls itself at another point.

1. **Cell.** Starting with $R$, try the finitely many letters. Read its neighbors and follow the two indicated connections for $`2k+1`$ steps to name $`H,V`$. Read both hubs. Name the entire tail and the eight arms from their respective hubs, including their side leaves. Check pairwise distinctness of the $2c$ positions. Require every listed incidence and exclude **every** other neighbor at each position, subject only to the following four exceptions. At each of the tips $`4,5,7,8`$ require exactly one further neighbor besides the preceding point. Its singleton is the outside end of the join and may be another tip of this same cell. This test includes the two internal tip joins in both directions. In particular there are no unexamined edges out of a path interior.
2. **Cell with checked neighbors.** Require the preceding cell test. For each of the four external joins name its opposite hub by crossing the join and taking $k$ more steps to that hub. Take arm $3$ there for a horizontal join or $6$ for a vertical one, continuing $`2k+1`$ steps to a root. Require the cell test at this root, with the corresponding hub and reverse tip matching the walk. Thus tip $4$ meets $5$ and vice versa, and $7$ meets $8$ and vice versa. Check both endpoints of each join. Cells need not be pairwise distinct.

Starting at the recovered root, require the second test at the cells reached by the rule's walks and their prefixes, including the empty walk. At each step use the root supplied by the specified external join. Read the letters and compare root singletons for equality to evaluate the rule. The sentence requires the tail position test, these finite checks and the rule's answer at the starting cell. In particular **no** incoming letter, vertex order or predicate for the set of all good starts enters the formula.

## Disjointness before assuming balance

Call an occurrence passing the second test a checked cell. Count only its own $2c$ positions, even if some of the joins return to this same cell. Two checked cells in an arbitrary graph are identical or disjoint. The following graph invariants prove this externally, so they need not be unpointed two-variable tests.

* Recognize a hub for this argument as any degree-three vertex without a leaf neighbor. The three named hubs have that property, and no other position of their cell has it. All branch points internal to arms have a leaf neighbor. The tail is unbranched.
* Each point of a checked cell has a unique nearest such hub, belonging to that cell. For a tail vertex the only exit is through $R$. For arm position $`i\le k`$ the distances along the connection to the two ends are $i$ and $`2k+1-i`$. The latter is strictly larger. No shorter route to any hub can leave the chain, since off it there are only the designated leaves until an endpoint. This uses the checks on the **opposite** arm as well. In detail, from a path interior, each direction has just one continuation excluding the preceding vertex and leaves. In the outward direction the matched opposite tip has only the join and its inward edge. The prescribed walk therefore cannot encounter a hub any earlier, even if two named cells have not yet been shown disjoint. An attached leaf adds one to both distances.
* If two checked cells share any vertex they therefore share a hub. The neighbor classes at this singleton fix its role from the table and identify each arm uniquely. At $H$ or $V$ its specified inward arm determines $R$. From $R$ the letter and every position are then determined. This proves the assertion without assuming a partition in advance.

Let $m$ count the distinct checked cells. Every true first point is on the tail of such a cell. Hence

```math
 2b\le 2cm\le n .
```

If $`2b=n\gt0`$, these cells cover the graph and every one of their tail positions votes. There is at least one cell. The [formal size argument](Cells.lean) gives both coverage conclusions from disjointness and membership. Each cell is tested from its own tail, as a successful start cannot lie in a different checked cell. Every destination used to evaluate the rule is a checked cell with that unique root. Outgoing and incoming tips match reciprocally, giving permutations on the cells. The rule thus holds everywhere. Extra components, wrong joins and failed tail checks cannot be paid for by a surplus of true starts elsewhere.

Conversely construct the intended graph for any satisfying structure, labelling its vertices arbitrarily. Every tail start passes by the distance and connection checks. The bound just proved rules out further votes. Thus $`2b=n`$. The construction allows several components and requires no global test singling out one of them.

[Finite tests](ports.py) use commuting permutations and equality of adjacent colours as a sample rule. [The application](squares.md) supplies a different finite rule for accepting histories.
