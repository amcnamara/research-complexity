# Two total permutations with real boundaries

CLOCK · [connected square rule](../logic-clock-connected/squares.md) · [cubic decoder](../logic-symmetry-regular/diamonds.md) · candidate

The gap between the two inputs is at the joins. The cubic decoder needs two outgoing and two incoming joins at **every** cell. The square rule uses partial right and up movements and their partial inverses. Letting the outgoing edge cross a nominal boundary and simply ignoring that edge in the square rule can connect two different computations.

Here is a translation on the **same set of cells**. It preserves the undirected adjacency relation on distinct cells exactly. Two total permutations suffice. Their cycles in intended models have lengths one, two or four. No assumption that the two permutations commute is needed.

## From total permutations to partial moves

Use two bits $p,r$ in each cell letter, intended as column and row parity. Call the physical permutations $`P_0,P_1`$. For each index $`a\in\{0,1\}`$ look at the two cells $`P_a x,P_a^{-1}x`$. Remove $x$ itself and ignore duplicates. Apply the following tests at every cell $x$.

1. Every remaining neighbor differs from $x$ in exactly one of the two bits. Classify it as horizontal for a change in $p$, vertical for a change in $r$.
2. For this index there is at most one distinct neighbor of each kind. Call these partial neighbors $`X_a x,Y_a x`$, respectively. An empty class means a missing step.
3. Take the logical directions to be

```math
 R x=X_{p(x)}x,\qquad L x=X_{1-p(x)}x,\qquad
 U x=Y_{r(x)}x,\qquad D x=Y_{1-r(x)}x .
```

The relation of being a distinct physical neighbor for a given index is symmetric. The changed bit agrees on the two readings of the same edge. By uniqueness, each $`X_a`$ and $`Y_a`$ is its own inverse on its domain. The changed bit is complemented at the other end, so $R,L$ are partial inverses, as are $U,D$. In particular the forward maps are partial injections, with no physical self-link counted as a logical move.

Every nonidentity physical step is one of the four logical steps, and the converse holds. Thus the two undirected edge sets on distinct cells agree. Even a graph with initially arbitrary permutations cannot hide an extra connection between two logical components after passing these tests. A physical fixed point uses two distinct tips **inside** one cubic cell.

Tests of these directions are local in the sense required by the cubic decoder. A missing direction and each choice of its endpoint are finite Boolean tests of the two neighbor labels and root equalities. To translate a bounded logical walk, branch on these tests at each prefix. Stop on an undefined direction. In each successful case the next cell is reached by a single physical step, forward or inverse. Equalities and final letter tests can be expanded after these finite choices. For a logical walk of length at most $b$, the required physical walks, including inspections at its endpoint, have length at most $b+1$ before the decoder's own cell checks. For the square rule $b=2$ suffices. No bit is an input predicate.

## From any rectangle to two permutations

Index columns and rows starting at zero. At a point $(i,j)$ use the parities of $i,j$. For $a=0,1$ partition **each** integer axis into pairs with smaller endpoint congruent to $a$ modulo two. Take the products of pairs and intersect with the rectangle. The two partitions are offset by $(1,1)$, as in the alternating blocks of [Margolus, 1984, Section 6, Fig. 3](https://fab.cba.mit.edu/classes/862.16/notes/computation/Margolus-1984.pdf#page=5). Here both partitions are used simultaneously as static relations, with clipping at every boundary.

In each nonempty intersection let $`P_a`$ act as follows.

| Surviving block | Permutation | Distinct neighbors at each point |
|---|---|---|
| $`2\times 2`$ | Cycle in perimeter order | One horizontal, one vertical |
| $`2\times 1`$ or $`1\times 2`$ | Transposition | Only the surviving axis |
| $`1\times 1`$ | Fixed point | None |

Each $`P_a`$ is total and bijective. The edge to the right of a cell exists in the block of index $p(x)$ exactly when it exists in the rectangle. The edge to its left uses the other index. The same argument in the row coordinate gives up and down. All tests therefore hold and recover exactly the intended partial system. This works without any divisibility condition on either side length. In particular both permutations fix the sole point of a singleton. Reversing the orientation of any cycle has no effect.

The two bits take the slots previously used by the first-column and first-row indicators in the [finite square rule](../logic-symmetry-degree/squares.md). The indicators are recovered as absence of $L$ and $D$. Use absence of $R$ and $U$ for last-column and last-row tests. If a full alphabet consists of two independent boundary bits times a payload alphabet of size $s$, its size stays $4s$. More generally use all four parity extensions of each payload letter, forbidding any unused combinations by the rule. No additional physical cell, cap, vote or arm is needed.

## Formal interface

[Blocks.lean](Blocks.lean) represents missing moves by stays. Its `Presents` hypothesis is equality of the two sets consisting of the point itself and its two neighbors, on one side read from a permutation and its inverse, on the other from the horizontal and vertical choices. Tests 1 and 2 supply that hypothesis and the two `Flips` conditions. Then `backtrack` proves the involution law and `inverses` proves the two partial inverse identities. Apply it to the other axis using `Presents.swap`. The proof of `sameEdges` uses both indices and does not require any geometric shape assumption. `sameConnected` transfers connectivity by closure.

Conversely, within each clipped block the horizontal and vertical swaps, staying on a singleton coordinate, commute and are involutions because they act in different coordinates. They change the corresponding parity bit on each nonstay. The theorem `complete` takes exactly these hypotheses. Its forward rotation selects the horizontal change at equal bits and the vertical one at unequal bits when both are present. On a block with one surviving direction both the permutation and its inverse take that direction. `rotateUndo` verifies the inverse even for those degenerate blocks.

## The commutation test belongs on the decoded moves

For the bottom left point numbered zero of a three-by-three square, with rows numbered consecutively, the construction gives $`P_0P_1(0)=1`$ and $`P_1P_0(0)=2`$ when each cycle starts by moving right from its lower left. A direct use of the earlier example's test on the two permutation successors would reject this valid square. Use the [general local translation](../logic-symmetry-regular/diamonds.md), then check orthogonal availability and commutation **on logical steps**. Only the nonidentity joins matter for connectivity.

The [finite implementation](blocks.py) explicitly tests a second potential failure. In a side-two square $`P_1`$ fixes all four cells. On two copies, replace fixed points at the right side of the first and the left side of the second by transpositions between the two cells in each common row. Degrees, parity tests and perpendicular consistency all survive. The recovered grid is a single four-by-two rectangle. In the square rule each row and each column must have exactly one zero, so this grid fails. With just one transposition the available horizontal steps already differ across a vertical edge. Connecting two singletons of identical parity fails the changed-bit test. Even after recolouring to make one legitimate horizontal step, a two-by-one rectangle fails the sign test.
