# A planar square with the exact accepting time

Let $`B(\theta,n)`$ ask for **one** connected, planar, bipartite, simple undirected graph, cubic at every vertex, on $`n\gt0`$ vertices. Exactly half the substitutions of a singleton $F$ must satisfy the ordinary two-variable sentence $`\theta(E,F)`$ with equality. The test has no other inputs. For a fixed blank nondeterministic machine $M$ with acceptance times $`A_M`$ measured in individual joint transitions, the following candidate gives the full spectrum.

```math
 \{n:B(\theta_M,n)\}=
 \{C_M(t+1)^2:t\in A_M\},\qquad C_M=60(q_M+5)+50 .
```

Here $`q_M`$ counts the nonempty finite letter alphabet actually compiled, with two parity bits and all the sign, multiplier, carry, digit and history fields below. One can take the entire product, disallowing unused tuples locally. Fix it and expand the whole sentence **before** the size query. No padding, rounding or promise of an encoding is used.

## Preserving the clock interface

Use the [cube reader](decoder.md) and CLOCK's [direction tests](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/blocks.md). For each index $a$ take distinct neighbors under $`P_a`$ and its inverse, discarding the root itself. Each must differ in exactly one parity bit $`p,r`$. Allow at most one per index changing $p$, called $`X_a`$, and at most one changing $r$, called $`Y_a`$. These are partial involutions by symmetry and uniqueness. Decode

```math
 R=X_p,\qquad L=X_{1-p},\qquad U=Y_r,\qquad D=Y_{1-r}.
```

The changed bit makes opposite steps partial inverses. The undirected adjacency on distinct cells is unchanged, so connectedness transfers **after coverage**. Require perpendicular availability to be constant along each step, and defined perpendicular pairs to commute. This gives the four commutations with missing moves interpreted as stays. The physical permutations need no commutation test. All these conditions branch on letters and equalities of finitely many endpoints. Inspecting directions after two logical steps takes at most three physical steps.

Retain the [connected clock](https://github.com/amcnamara/research-complexity/blob/f7531c6fe49f247d65cfa2838e578a4c18265f39/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-connected/squares.md) as in [the cubic proof](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/spectrum.md#what-is-used-from-the-connected-grid-rule). In particular keep the digit test even for planar inputs.

* Horizontally allow sign pairs $`(-,-),(-,0),(0,+),(+,+)`$, with no positive left end and no negative right end. Vertically use the reversed signs. Each path has one zero and no cycle contains a zero.
* Give each cell a digit in $`\{1,\ldots,6\}`$, a row-constant multiplier $`(a,b)`$ equal to $`(2,1)`$ or $`(1,3)`$ and matching horizontal carries in $`\{-1,0,1,2\}`$. At an up step with digits $`d,d'`$ require $`ad-bd'`$ to be the outgoing minus incoming carry of the lower cell. Without any zero all lines would be cycles. On a horizontal cycle the sum telescopes, and the upward image is a whole horizontal cycle by commutation and injectivity. Its positive total doubles or is divided by three. Returning vertically gives $`2^i=3^j`$ with $`i+j\gt0`$, impossible.
* Both axes through a zero are paths. Taking backward endpoints gives a common corner by the perpendicular conditions. From it all rows are translates of the bottom path and all columns translates of the left path. Each coordinate can be read by going backwards to its endpoint, so the rectangle is injective. Its closure and connectedness exhaust the graph of cells. Counting zeros by rows and by columns gives a square. These steps use [Readout.square](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/Assembly.lean) with exactly the connectedness, bit, step, sign and digit hypotheses just obtained.
* In the bottom row enforce blank symbols, heads at zero and initial control. Enforce row agreement of the indexed joint instruction and state. Each nonlast row checks reads at heads, writes, unchanged symbols elsewhere, legal unit motions or stays, the new state and exact next-head arrival from the proper neighbor or this cell. A missing neighbor supplies no head. Require legal moves within the represented tapes. The last row must allow an accepting stop, costing no further transition. Thus side $s$ reads $`s-1`$ transitions. A branch stopping initially uses side one.

Conversely the run of length $t$ fits side $`t+1`$ even after the last move, with heads starting at zero on one-sided tapes (two tracks with a common origin suffice for a two-sided tape). Take signs of column minus row. Starting at slope $`\alpha=1`$, double for $`\alpha\le3`$ and otherwise divide by three, giving $`\beta=a\alpha/b`$ in $`[1,6]`$. At column $i$ take digit $`\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor`$ and incoming carry $`a\lfloor i\alpha\rfloor-b\lfloor i\beta\rfloor`$, with outgoing carry at $`i+1`$. The latter difference lies strictly between $`-a`$ and $b$. This supplies the required finite fields. It remains to realize the two permutations simultaneously on a plane graph.

## Clip before splitting the hubs

The earlier [grid drawing](https://github.com/amcnamara/research-complexity/blob/719e0c8337460fe2f62168d7c0c5fae3b3b9a4ba/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/planarity.md#a-simultaneous-drawing-for-the-cubic-joins) groups by permutation index. The bipartite reader instead needs the two outgoing strands at $X$ and the two incoming strands at $Y$. Boundary transpositions even put parallel strands at different hubs. The criterion for strands sharing both hubs cannot simply be applied there.

Start in the infinite integer grid. Select the unit faces with lower left corner $`(i,j)`$ satisfying $`i\equiv j\pmod2`$. Family $a$ consists of those with both parities $a$. These are the products of the two axis pairings of index $a$. Every edge belongs to exactly one selected face. At any vertex two selected faces occupy opposite quadrants, one of each family.

Orient family zero counterclockwise and family one clockwise, as proposed in the supervisor test. In cyclic order $`E,N,W,S`$ the two outgoing stubs are consecutive, as are the incoming stubs. Indeed each face uses a consecutive pair of slots, one outgoing and one incoming. Reversing the sense reverses their order in that pair. Explicitly the east edge leaves on even rows, the west edge leaves on odd rows, the north edge leaves on odd columns and the south edge leaves on even columns. Global reversal also works.

Intersect the vertex set of each face with the rectangle, retaining the original slots around every surviving point. Act by the oriented cyclic order restricted to the surviving corners. These are total permutations because each family partitions the points.

* Four corners keep their directed perimeter.
* Two corners are adjacent. Keep their common edge and connect the two free stubs back through the interior of this face. This supplies a transposition.
* One corner joins its two stubs inside this face as a return. An empty face contributes nothing.

There is at most one new arc per face. Take small vertex disks and draw the arc in the face outside those disks, bending the stubs into the face just beyond the disk. Selected faces have disjoint interiors and no common edges. Hence the stubs keep their order even at a singleton where both families return. Each surviving grid edge gives exactly the required directional neighbor by the smaller endpoint's parity. No other distinct neighbors arise.

Inside each disk separate the two consecutive groups by a chord in the gaps. Draw the two spokes of each group to its own hub and connect the hubs across the chord, using a fan in each half disk. Now subdivide all connections into the two arms and a tip join. Draw each cube chain beside the corresponding site edge in a private strip. All returns now run between distinct hubs, and even three parallel hub connections at side one have disjoint site sets. This gives a connected planar bipartite simple cubic lift with exactly the stated cost and half the votes.

## How much choice was there?

For these particular clipped blocks on a square of side at least two there are **exactly two** choices of orientations on the full faces permitting a planar lift. This counts choices of permutations on fixed coordinates, without counting drawings, isomorphism classes or alternate block systems.

At an interior vertex the two incident selected faces are full. If their senses agree, the outgoing directions are opposite. In its surrounding three-by-three grid discard detours, contract subdivisions and contract the eight surrounding cell interiors to points. Keep the central pair of hubs joined, and reduce the rim through the four corners to a four-cycle. Each central hub goes to an opposite pair on the rim. This is the [opposite split minor](https://github.com/amcnamara/research-complexity/blob/719e0c8337460fe2f62168d7c0c5fae3b3b9a4ba/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/planarity.md#a-local-obstruction-with-a-global-converse) $`K_{3,3}`$, even if the graph could be redrawn. Thus diagonally adjacent selected faces must have opposite senses.

All even-even lower left corners have the same sense. Decrease the first coordinate by two using two diagonal steps with an intermediate row one lower if possible and one higher otherwise. The presence of this two-step span guarantees room on the other axis because the shape is square. Then reduce the second coordinate the same way. Every odd-odd corner is diagonally adjacent to an even-even corner. [Faces.lean](Faces.lean) verifies propagation from the local constraint. The two choices are attained by the drawing and its reversal. Side two has just one full face. Side one has none and both permutations are forced.

This proves the spectrum claim. Its first possible order is $`C_M`$, with successive possible orders separated by $`C_M(2t+3)`$. Whether each is present depends on the exact stopping time. Dropping connectedness would allow sums, including $`2^2+2^2+1^2=3^2`$ in units of $`C_M`$.
