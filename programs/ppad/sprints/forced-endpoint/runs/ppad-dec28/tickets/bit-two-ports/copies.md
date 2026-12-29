# Joining copies indexed by ports that can be checked locally

**The two-port reduction.** At radius zero, with at most two perimeter ports per box including exterior ports, the signed grid decision reduces to [the common first bit](../../../../../../CONTROL.md) at locality at most $12$. The reduction is deterministic, uniform and polynomial in the printed input length. It uses neither lists nor counts of the ports. The side of a box and the number of boxes may both be exponential. A supplied full face, if present, can be ignored.

## The signed data

Use the [parent geometry](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#geometry-and-promise) with $R=0$. Put $W=tS$ with $S$ a positive multiple of $36$ and $t\ge2$. Triangulate the unit cells of $`[0,2W]\times[0,W]`$ by the southwest to northeast diagonal. Boxes are aligned squares of $`S\times S`$ cells. The right half starts at column $t$ of boxes, with indices from zero. Label exterior vertices $2$ except for $`(W-1,0),(W,0)`$ with labels $0,1$ respectively. The interior labels come from the printed circuit.

On each counterclockwise triangle count $+1$ for a cyclic permutation of $012$, $-1$ for one of $102$, and zero if a label is repeated. Call the first two kinds full. Count the oriented edges $01$ as incoming and $10$ as outgoing. A full triangle has just one such edge, of the indicated sign. A nonfull triangle has either no such edge or one of each kind. Upon summing over a box the internal edges cancel. Its signed count is the number of incoming perimeter edges minus the number of outgoing ones in counterclockwise traversal. These perimeter edges are its **ports**. Write $d$ for the right sum. The left sum is $1-d$ because the only exterior port is incoming. The decision is $`[d\gt0]`$.

Two promises matter. All nonzero box counts in a half agree in sign. Every occupied box, meaning one containing any full triangle, has nonzero count. This second assertion is the coverage promise at radius zero. Consequently an occupied box has one or two ports, all of the same sign. On its own, a full triangle and any port of its box are a [short certificate](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#sharpness-of-the-examples). The problem is to make every endpoint carry such a certificate **without having to find the port first**.

## Cut the triangle graph at box boundaries

Use one vertex per triangle. Across every internal edge bearing $0,1$ draw the arc from the triangle reading $10$ to the one reading $01$. For a crossing along a box boundary create a separate vertex for that port in each incident box. In each box draw the arc between its port vertex and the incident triangle according to the same rule. An incoming port sends to the triangle, an outgoing one receives from it. This gives a graph in each box with at most one edge in each direction per vertex.

Every port vertex has a missing incidence. Apart from those vertices the vertices with exactly one incidence are precisely the full triangles. An unoccupied box with one incoming and one outgoing port may have a long path between them. There may be disjoint paths between full triangles inside an occupied box. We will use the graph inside each box intact.

## Which copies meet at a port?

A copy has a tag $T$ consisting of one actual port or a sorted pair of different actual ports of its box. Each copy contains the entire cut graph of that box, including **all** port vertices, even those outside $T$. Keep the singleton copies forward and reverse every arc in a pair copy. The rule for accepting a copy checks only its named positions by their two labels. It never asks whether there is another port.

At the vertex for a port $p$ in a copy, fill its missing incidence as follows.

1. If $`T=\{p\}`$, join to the singleton for the corresponding port of the neighboring box on the same physical edge. Direct the arc from outgoing to incoming. At the only exterior port join instead from a distinguished source.
2. Otherwise toggle $p$ in $T$, staying at the same port vertex of the same box. Join the two copies, from the vertex missing a successor to the one missing a predecessor.

The second rule is local. If $`T=\{q\}`$ with $q\ne p$, both $p,q$ are already known, so form their sorted pair. If $T$ is a pair, the cap forces $p$ to belong to it. Delete $p$ and keep its other member. This operation is its own inverse, never reaches the external singleton $`\{p\}`$ and reverses the orientation at $p$. Thus the proposals agree at both ends. External joins also agree, since both traversals of an edge have opposite order.

For two ports $p,q$ the entire prescription is

| Port vertex | Copy joined outside | Copies joined to each other at this port |
|---|---|---|
| $p$ | $`\{p\}`$ | $`\{q\}`$ and $`\{p,q\}`$ |
| $q$ | $`\{q\}`$ | $`\{p\}`$ and $`\{p,q\}`$ |

With a single port there is just the external join. A box with no ports has no copy and by coverage has no full triangle. These cases describe the resulting graph. A pointer evaluation never branches on the total number of actual ports.

## All answers and their labels

Each port vertex now has both incidences. Triangle incidences did not change within a copy. The distinguished source has just one outgoing edge. Hence the other endpoints are in bijection with

```math
(F,T)\quad\text{where }F\text{ is full and }T\text{ is a nonempty subset of its box's ports}.
```

The endpoint test is local to the vertex and imposes no restriction on reachability. A neutral unoccupied box with two opposite ports has three copies and gives **no** answer. A full face occurs once with its original orientation in a one-port box. In a two-port box it occurs twice with that orientation and once with the opposite one. Its net signed multiplicity stays one. The reversed pair copy provides the missing mate for each extra singleton incidence, in addition to correcting this signed count.

At an answer take the first named port of $T$ in perimeter order. Return the right-half bit of its box XOR the indicator that this port is **outgoing in the original box**. This rule ignores both the orientation of the full triangle and the reversal of its copy. Every named port in an occupied box agrees with the sign of that box. By agreement this is the sign of the nonzero half total. On the right the rule therefore tests $d\gt0$, and on the left it tests $1-d\lt0$. On a left answer the case $d=1$ is impossible, so the two tests agree by integrality. This proves both sides, including all answers from detached components and either tag size. There is at least one answer by the source and finiteness.

## From binary addresses to fixed tables

Use the [printed gate list and headers](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) and let $N$ be their entire length, including any extra face. Let $a$ be the bit length of $2W$, let $g$ count the binary gates of the label circuit, and set

```math
u=\lceil\log_2(2t)\rceil,\quad v=\lceil\log_2 t\rceil,\quad
h=\lceil\log_2 S\rceil,\quad L=\lceil\log_2(4S)\rceil .
```

Use two kind bits for source, triangle or port. Use $u+v$ bits for box indices, one size bit and $2L$ bits for the tag, and $`\max(L,2h+1)`$ bits for the site. The latter gives a port position or local cell coordinates and triangle index. Count perimeter positions from the southwest corner, starting east. Use zero padding, including the unused second entry of a singleton. All zero is the only source code. Test ranges, padding, order, membership of named ports and for a port vertex the presence of its site. Give invalid codes self-loops. On a valid code propose its own word in any missing direction. Such a proposal cannot give a mutual loop at a vertex with one genuine edge. An isolate becomes a loop. Give label zero to the source.

The successor of zero is the port vertex of singleton $`\{S-1\}`$ at position $S-1$ in box $`(t-1,0)`$. Its predecessor is zero. Zero proposes itself as predecessor. All other real arcs are reciprocal by the construction. The neighbors at an internal triangle edge are determined by the diagonal convention. If crossing the cell wall would leave the box, use the port site on that edge instead. A neighboring box changes the side to its opposite and the within-side offset from $j$ to $S-1-j$. All these address rules apply separately to edges meeting at a corner.

For both pointers and the label together the port tests for a tag use at most four vertex labels. A triangle needs three more, or a port site needs two more. No further vertex reads are needed. Use a constant number of schoolbook products of box indices by $S$, comparisons and additions on $O(a)$ bits, allowing space for out-of-range arguments. Decode a position by comparisons with the four multiples of $S$. The exterior override is computed by equalities. Fan-in-two circuits for these operations and at most seven copies of the label circuit give a bound on input width plus gates of

```math
r=O(a^2+g).
```

The result is polynomial in $N$. Arithmetic and table wiring can be generated by loops of polynomial length in $N$. A malformed header or gate list can be sent to a fixed instance. The geometric promises need no recognition.

Apply [the labelled trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) at the conservative locality bound in [its independent check](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md). It takes the above source-valid mutual proposals and label, has a bijection on all answers retaining their labels as first bits, and uses $m=O(r)$ vertex bits. With twelve names per coordinate, repeated if necessary, the two tables and names over all coordinates use at most

```math
2m\left(12\lceil\log_2(m+1)\rceil+2^{12}\right)
```

bits plus a width header, hence $`O(r\log(r+1))`$ printed bits. There is no oracle in these tables and no cost proportional to a full perimeter.

## What generalizes

Suppose the actual port cap is a known polynomial $B\ge1$ and **each occupied box has at least one port and all of its ports agree**. Keep sign agreement within each half. Use all nonempty sorted subsets of actual ports, reversing precisely the even-sized ones. At $p$ the singleton for $p$ still joins outside. Every other tag toggles $p$. It remains nonempty and within the cap since it is a subset of actual ports. The same endpoint proof applies. This is inclusion-exclusion implemented by matching opposite incidences. The signed multiplicity of each full face is one, also seen by fixing any one port and pairing the subsets other than its singleton.

Allow $BL$ position bits and a size field. Checking and toggling use only the listed entries and the site. A loose circuit bound is $`O(B(g+a^2)+B^2a)`$ including input bits, using pairwise comparisons and shifts by selection. There can be exponentially many copies, all addressed by polynomially many bits. For this extension the extra sign condition is essential to the **given vote**. The ordinary three-port and positive-radius promises do not ensure it.

## Evidence

[Copies.lean](Copies.lean) proves the source, legal reciprocal joins, absence of port answers, preservation of triangle endpoints and the two-port vote. It assumes the cut graph has partial inverse edges within boxes, a named missing direction at each port, opposite external mates except for the inlet, ordered port keys and at most two ports per box. The arithmetic lemma uses occupancy and alignment with the half total. Instantiating these conditions, binary coding and the fixed-locality conversion are hand arguments.

[The finite replay](copies.py) uses the [earlier tile fixture](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) for an ordinary turn and perimeter order. Its pointer function reads only the tag and site labels. The test harness enumerates positions independently. Eight boards of box side $36$ with right sums $-1,0,1,3$ include separate cancelling arcs, unoccupied passing boxes and both multiplicities. It checks 129,700 graph words including the roots, plus 200 invalid-code trials. All 70 answers over 34 full triangles vote correctly. Using final endpoint direction instead gives 25 wrong votes. A three-port example satisfying the extra sign condition gives 43 correct answers. With one incoming and two outgoing ports in an occupied box, 12 of 27 answers err on a radius-zero example. Allowing an occupied neutral box at radius one gives 4 errors among 9 answers under the two-port cap. These are tests of this construction.
