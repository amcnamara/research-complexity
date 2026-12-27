# Using the planar restriction to remove the carry fields

CLOCK · [drawings](planarity.md) · [face argument](Euler.lean) · candidate

The [original connected](../logic-clock-connected/squares.md) and [cubic](../logic-clock-cubic/spectrum.md) clocks exclude closed grids by row sums even on nonplanar inputs. Their planar drawings already suffice for the prescribed equivalence. There is also a smaller compilation **using the external planarity assumption in soundness**. It needs no digit, row multiplier or carry. It preserves the exact time set, with a new cost computed from its own alphabet before any size query.

## Local changes

Keep the two decoders, missing-step semantics, commutations, perpendicular availability tests, signs and machine payload. In particular self-steps are forbidden on the logical grid. Remove the entire multiplier rule and its fields. On the four logical directions right, up, left and down impose the following tests at each root $x$.

1. Distinct directions defined at $x$ lead to distinct roots.
2. No defined two-step walk from $x$ ends at a defined one-step neighbor of $x$.

These are comparisons of named endpoints from the same first-point test. They use the [existing two-name operations](../logic-clock-connected/ports.md#tests-from-a-first-point) and at most two logical steps, within the old radius. In the cubic compiler use the [finite translation of moves](../logic-clock-cubic/blocks.md#from-total-permutations-to-partial-moves) before comparing. A missing direction contributes no endpoint. At balance the second test is exactly absence of triangles in the simple logical neighbor graph, since every step has its inverse. A return along an edge ends at $x$, so it is harmless.

Test 2 can be omitted in the cubic version. Each distinct step flips exactly one of the two bits, hence their sum modulo two properly colours the logical graph. Horizontal and vertical endpoints cannot coincide either. Only opposite directions need be compared for test 1. For the free-tip version restricted externally to bipartite graphs, test 2 is also automatic. Adjacent logical roots are joined by an odd walk of length $3(2k+1)$ through the hubs, so any bipartition of the physical graph restricts to one on the logical roots.

## Why a corner now exists

The proof first needs exact half. By the pinned disjointness and exact-neighborhood arguments this gives full coverage by connected checked cells with no unparsed joins. Contract each cell in a plane drawing, discarding local returns and duplicate edges. These minor operations preserve planarity. In both decoders the resulting simple graph is exactly the undirected graph of defined logical moves. In particular a transposition that uses two physical strands contributes only one neighbor. Planarity at this step is an external hypothesis. The formula has no access to the drawing.

Recall the sign transitions along a horizontal edge,

```math
 (-,-),\quad(-,0),\quad(0,+),\quad(+,+).
```

Forbid positive at the first point and negative at the last point of a horizontal path. Use the reversed sign vertically. Each path has one zero and a cycle has none. Suppose there is no zero. Finiteness and the partial inverse tests then force every line on either axis to be a cycle. At each vertex there are four actual moves, all to different neighbors by test 1. Thus the simple connected planar graph of cells has $v$ vertices and $m=2v$ edges. Its faces number $f=v+2$. But each face walk has length at least four. Length one needs a loop. Length two would need a parallel edge or an immediate reversal, impossible at a degree-four vertex of a simple graph. Length three is excluded by test 2. Counting both sides of each edge gives

```math
 4(v+2)=4f\le 2m=4v,
```

a contradiction. No lower bound on the two cycle lengths was tacitly assumed.

A zero has two path lines. Following both backward to their endpoints using the commuting moves with stays gives a common corner. As in [the coordinate argument](../logic-clock-connected/squares.md#why-a-connected-system-cannot-contain-two-squares), the rectangle from that corner maps bijectively onto the whole connected system and counting zeros along the two axes forces equal side lengths. The history rules recover one accepting time $t$ with side $t+1$.

Conversely, every honest square passes both new tests. Use the sign of column minus row, the run and, for cubic cells, the two parity bits. The [same drawings](planarity.md) work for the smaller alphabet, including a singleton. No choice of slope is required. The proof uses external planarity only in the first direction.

For a direct product alphabet write $r$ for the number of assignments to the other fields, including the signs and any parity bits. Each removed tuple had six digit choices, two multiplier choices and four choices for each carry. Thus a full product of $192r$ letters becomes $r$. With this convention the new costs, including all ports and voters, are

```math
 K_{\le 3}=16r+182,\qquad K_{=3}=64r+704.
```

Use the appropriate $r$ separately in each formula. This is a comparison of explicit full products. A prior optimization discarding unused letters could change the ratio. The exact size is still $`K(t+1)^2`$ and the successful count is precisely half. No minimality or running-time speedup is claimed.

## Three ways an attempted simplification can fail

Use a machine with one blank-preserving stay instruction back to its initial state and no accepting stop. It has no accepting times. On a closed system put the same positive sign everywhere and use the stationary instruction on all rows with blanks and no heads. No boundary check initializes a head or demands a stop. The instruction constraints preserve this headless configuration. The examples below use commuting permutations as logical steps, so all availability and inverse tests hold.

* **Omit test 1.** On a pair of bits flip the first bit horizontally and the second vertically. Every neighbor occurs twice among the four directions. The simple quotient is a four-cycle. The free encoder after reducing its hub paths is a cube, with the outward and inward hubs as the two parts and three neighbors per hub. It is planar. In the cubic version let **both** physical permutations be the same perimeter cycle on the four cells with their coordinate bits. Each index gives one neighbor on each axis, so both opposite directions coincide. Before the diamond replacements the two hub cycles and the links between matching hubs again give a cube. The two versions therefore need a distinctness check even on planar witnesses.
* **Omit test 2 in the general free version.** On residues modulo six take right $+1$ and up $+2$. The four neighbors are distinct, and the logical graph is the octahedron. At each vertex the opposite pairs among its neighbors differ by three modulo six. The two outgoing directions are therefore consecutive, as are the two incoming directions. Split each vertex within a disk accordingly. Subdivisions, leaves and tails preserve the drawing. This false witness has genuine triangles at the logical level.
* **Remove external planarity after deleting the carry rule.** Take the two unit shifts on a periodic four-by-four square. The simple quotient is four-regular and bipartite and passes both tests. Its free graph is connected and subcubic. The Euler contradiction excludes it precisely when a planar graph is required.

In each case every intended voter passes the weakened rule. Coverage bounds the count by half, so equality holds. The examples refer to the specified local history rules on arbitrary graphs. They establish the failure of those omissions, with no claim about all possible compilers. [Closed examples](closed.py) checks the quotient tests, uses the published first-point readers and verifies the physical rotations in the first two cases.

## Formal boundary

[Euler.lean](Euler.lean) imports the [published sign and square lemmas](../logic-clock-cubic/Assembly.lean) at `3de535068cbeadb1d0d4fb7a66a988201ad43e3f`. The theorem `planarSquare` takes a finite connected board with partial inverses and commuting perpendicular moves with stays, both sign rules, the two tests and a conditional face hypothesis. If all directions are defined, that hypothesis supplies a face successor on four darts per vertex advancing along edges without immediate reversal, face labels constant under this successor, a representative of every face and Euler's count. The four initial darts of each representative walk are pairwise distinct by `short`, and different face labels separate these sets. The resulting injection contradicts Euler's count in `obstruction`. The sign proof then yields the square cardinality. No digit hypothesis appears.

Supplying the face data from a plane drawing of the contracted graph, the two-variable decoders, the history interpretation and the reverse construction remain hand arguments.
