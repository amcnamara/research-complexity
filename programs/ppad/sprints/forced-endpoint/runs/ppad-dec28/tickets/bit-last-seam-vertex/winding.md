# Exact transcript constraints without a path promise

Use [the same fixed square](cone.md). Here the cost is still one colour per vertex queried. The following is a structural test for a transcript. It puts no further restrictions on loops, on labels away from full faces, or on the positions of the probes. It characterizes which single full faces are still possible. The argument does not prove an adaptive bound on the number of probes.

## A criterion using closed walks

The anchors $A$ are the exterior and all vertices queried so far, with a single specified colour $`c(u)`$ at each. For a walk segment of length $s$ between anchors of colours $a,b$ let
```math
r(s,a,b)=(s+a-b)\bmod 3,\qquad m(s,a,b)=s-r(s,a,b),
```
using least nonnegative residues. For a closed walk $G$ meeting anchors split at every occurrence of an anchor. Let $`m(G)`$ be the sum of the segment bounds in the direction of traversal. For a triangle $f$ use the winding number $`w_f(G)`$ about an interior point of that triangle, positive for a counterclockwise circuit.

**Claim.** A colouring with exactly one full triangle, positive at $f$, agrees with the transcript if and only if
```math
m(G)\ge 3 w_f(G)
```
for every such walk. It suffices to test walks that visit each anchor at most once cyclically and have no repeated interior vertex within any one segment. Different segments may meet in unobserved vertices.

For necessity, take the representative in $`\{-1,0,1\}`$ of the change of colour on each directed edge. The sum on a counterclockwise triangle is three times its sign, with a nonfull triangle contributing zero. Decomposing a closed walk into simple circuits and summing over enclosed triangles gives $`3w_f(G)`$. A segment sum is at most its length and congruent to its endpoint difference, so at most $m$.

For sufficiency fix an integer antisymmetric edge function $t$ with circulation one around $f$ and zero around all other triangles. One construction follows a simple path of adjacent faces from $f$ to the outside. On each crossed edge give value one in the counterclockwise direction of the face being left, and minus one in reverse, using zero elsewhere. Its sum on any closed walk is $`w_f(G)`$ by the same circuit decomposition. Write $`t(P)`$ for its sum on a segment $P$.

Seek integers $h$ on vertices, congruent to the prescribed colours on $A$, satisfying for both directions of each edge
```math
h(v)-h(u)\le 1-3t(u,v).
```
On anchors impose the segment inequalities
```math
h(v)-h(u)\le m(s,c(u),c(v))-3t(P).
```
Writing $`h(u)=c(u)+3z(u)`$ gives integer difference bounds for $z$. Their sum on each cycle of anchors is nonnegative by hypothesis. Such a finite family is feasible over the integers. Attach a new origin with zero-weight edges to all anchors. For each anchor take the minimum weight of a path from the origin. Nonnegative cycles may be deleted, leaving finitely many simple paths, and the minimum at the end of each edge is at most the minimum at its start plus its weight.

It suffices here to use only segments with no repeated interior vertex. Removing an interior detour of length $l$ and winding $w$ leaves a segment whose upper bound after the $t$ adjustment cannot increase. Indeed $`3w\le l`$ by simple circuit decomposition and the minimum circuit length for nonzero winding. Rounded bounds separated by a length increase of $l$ differ by at least $`3w`$. This also explains why simple cycles of anchors suffice. These scalar facts are in [Winding.lean](Winding.lean).

Now extend from the anchors by taking at a vertex the minimum of $`h(u)+|P|-3t(P)`$ over paths from any anchor $u$. Again cycles have nonnegative cost. The segment inequalities, summed through all intermediate anchors, ensure no prescribed integer decreases. The resulting function satisfies the edge bounds. Reducing modulo three, the directed edge increments are exactly $`h(v)-h(u)+3t(u,v)`$. Their sums around the triangles give precisely the desired signs.

The construction gives the existence of a table. Full table lookup costs at most $`O(H^2\log H)`$ bounded fan-in gates with an additional logarithmic factor for printed wire names. It does not furnish a succinct extension for arbitrary anchor data at exponential side length.

## What a single reply can eliminate

Call a walk tight for $f$ when equality holds in the criterion. Let $f$ be possible before an interior vertex $p$ is queried. Consider every tight closed walk through $p$ exactly once cyclically. Suppose its segment through $p$ has colours $a,b$ at the ends, with lengths $s,t$ to and from $p$. The reply $c$ retains $f$ exactly when **every** such walk satisfies
```math
r(s,a,c)\le r(s+t,a,b).
```

Splitting the segment reduces its bound by zero when this inequality holds and by three otherwise. Before the split all slacks are multiples of three. Therefore a violated constraint on a tight walk is sufficient for exclusion. Conversely a new violation has a witness visiting each anchor including $p$ at most once. A walk with only $p$ anchored cannot violate the bound, since its length is at least three times its winding and the bound rounds down to a multiple of three. The witness must therefore have split an old segment on a tight walk. The old segment in this statement can have an interior repetition even if each new segment is simple. The declarations `insertion` and `cut` verify the residue calculation.

In particular a reader kills the ambiguity at this query for **every** valid reply precisely when no pair of still possible faces on opposite sides has a common permitted colour. For each such pair it suffices to exhibit up to three tight walks, each tight for at least one of those faces, whose split constraints together exclude all three colours. This is a local condition on a proposed last query. Producing or defeating the required transcripts through $`H-2`$ queries is the remaining issue.

## One unobserved vertex can behave differently with the same seam data

At the interior seam point $`p=(W,W)`$ list the six neighbours counterclockwise, starting at the one directly below. Their offsets are

```math
(0,-1),\ (1,-1),\ (1,0),\ (0,1),\ (-1,1),\ (-1,0).
```

Number the intervening triangles from zero, with the first three on the right. If all other vertices are fixed and no outside triangle is full, the ring has winding one. With centre colour $c$ precisely those edges whose two colours are distinct and both different from $c$ give full faces. A strict change of colour on the ring contributes one or minus one to the sum of increments, which is three. Thus there are either three or five changes. In the first case there is one positive crossing of each colour pair. In the second, one pair is traversed twice positively and once negatively, leaving two centre colours compatible with uniqueness. Indeed the net numbers of traversals of the three directed colour pairs agree on a closed walk.

The following counts are over the 729 ordered words, restricted to the 150 of winding one. [rings.py](rings.py) checks all centre colours and also checks the tight-walk rule just on the incident triangles in both directions.

| Changes | Vertical neighbours differ | Both sides possible | Words |
|---|---|---|---|
| 3 | No | No | 6 |
| 3 | Yes | Yes | 54 |
| 5 | No | No | 36 |
| 5 | Yes | Yes | 36 |
| 5 | Yes | No | 18 |

For instance take the word $`(2,2,0,1,2,2)`$. Centre colours zero, one and two put the positive in triangles three, one and two respectively. Change just the last neighbour to one. The only admissible centre colours are now one and two, with the same two right faces as before. The vertical neighbours still have colours two and one. The lost choice would have created a cancelling pair in addition to the positive. This is a counterexample to inferring that distinct vertical neighbours guarantee ambiguity **when other labels have also been fixed**.

## Realization with the actual exterior

Here is a way to realize each word in the table with no other full triangles. Delete $p$ and its incident edges. Project each remaining vertex radially to its clockwise bounding ray among the six rays listed above, using the vertex's own ray on a boundary. Give each sector the corresponding ring colour. In integer coordinates a sector consists of sums of a positive integer times one ray and a nonnegative integer times the next, relative to $p$. Adjacent vertices project to the same or neighbouring rays. In particular no remaining triangle uses three colours. Let $e$ be the directed increments of this labelling. The sum around the hole is three.

Retain the sector colouring at all vertices at grid distance at least twelve from the exterior. The following argument adjusts only the outer layers. As a reference take the [collar completion](collar.md#all-the-first-crossings) that ends on the seam at height $W$. Its only full triangle contains $p$. Its edge increments on the remaining graph have the same circulations as $e$. Both have zero sums on the ordinary faces and sum three around the hole. By decomposing closed walks these increments differ from $e$ by a vertex potential. On the exterior denote this potential by $h$, adding a constant so that it corrects the sector colours modulo three, with initial value of magnitude at most one at one exterior vertex. On traversing the exterior the sector colouring makes one circuit of the ring, of total absolute change at most five. The prescribed colours make three unit changes. Thus $`|h|\le9`$ on the exterior.

Also set $`h=0`$ at the retained vertices. These prescriptions are compatible with the difference bounds $`h(v)-h(u)\le1-e(u,v)`$. For paths between exterior points use the reference potential. For paths between retained points use nonnegativity. For a path from a retained point to the exterior, the last twelve edges project into at most two neighbouring sectors. Indeed all these vertices are within coordinate distance twelve of the exterior endpoint, which has a coordinate at distance $W$ from the centre. In that box at most one of the ray lines through the centre in directions horizontal, vertical and diagonal can occur. The sector increment sum on this portion has magnitude at most one. Its cost in either direction is therefore at least eleven, enough for the required potential change. The same minimum extension argument now gives $h$ on the remaining graph. Add it modulo three. The new edge increments equal $`e(u,v)+h(v)-h(u)`$, so no new full faces occur.

This uses $`O(H\log H)`$ gates by recording just the outer twelve layers and testing the six sectors, again with a logarithmic factor for printed wire names. For the example pair start with the first word and perform the exterior adjustment once. The last neighbour has only colour two among its neighbours outside the centre, since the surrounding sectors are the last, first and penultimate ones. Changing this neighbour alone therefore preserves absence of full faces outside the star. The pair can use identical data everywhere else.

The comparison with precolouring extension is structural. [Dvořák, Král’ and Thomas, arXiv:1509.01013v2, Lemma 2.1](https://arxiv.org/pdf/1509.01013v2#page=7) characterize extension on a disk quadrangulation via lengths of interior paths and increments along the boundary. Their hypotheses use proper colouring and zero winding. Here arbitrary interior vertices can be anchored, zero edge increments are allowed, and the single prescribed face gives the winding term. No claim of priority for difference constraints or the underlying flow identity is intended.
