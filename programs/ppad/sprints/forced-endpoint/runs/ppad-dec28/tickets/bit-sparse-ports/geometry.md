# A fixed answer and two ports per box

The question is about the [printed signed threshold](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). Keep the circuit for vertex labels and binary geometry. Replace the bound on side length by a bound on the number of actual ports of each box. No list, count or test of absence comes with that bound.

**Claim.** An arbitrary Boolean circuit promised to accept either zero or one word maps to the signed threshold with $t=2$, $R=1$ and **at most two ports per box**. The grid is positive exactly for one accepting word. The map works with an arbitrary answer required as part of the input, since it can supply a fixed one. It also works at radius zero with at most three ports per box. Both bounds include the exterior port.

## Geometry and promise

Take $W=tS$, $S=36m$, $m\ge1$, $t\ge2$ and $0\le R\le t-1$, all integers. The integer grid $`[0,2W]\times[0,W]`$ has the southwest to northeast diagonal in every unit cell. Set labels $0,1$ at $`(W-1,0),(W,0)`$ respectively. All other exterior vertices have label $2$. Assign each triangle to its cell and group cells into $`S\times S`$ boxes from the origin. Indices $`(i,j)`$ denote box column and row from zero. The seam at $x=W$ separates the halves.

A full triangle has all three labels. In counterclockwise order a cyclic permutation of $012$ gives sign $+1$, one of $102$ gives sign $-1$. Any full triangle is a valid answer, specified by cell and triangle index. In particular both ends of a detached path count. A perimeter edge of a box is an incoming port on $01$ and an outgoing port on $10$, in counterclockwise traversal. A shared edge counts once in each box, with opposite signs. Its positions in the two counterclockwise orders run in reverse. The number of incoming minus outgoing ports is the signed sum of full faces in the box. This follows from the identity on one triangle and cancellation along shared edges.

A box is occupied if it has a full triangle and charged if this sum is nonzero. The two promises are sign agreement of all charged boxes within each half, and distance at most $R$ from each occupied box to some charged box in its half, in Chebyshev distance on box indices. Empty halves are allowed. The exterior sum is one. The right sum is $d$, the left sum $1-d$ and the decision $`[d\gt0]`$. In particular **a half with zero total has no occupied box**. Sign agreement excludes any charge there and coverage excludes occupancy.

## A sparse change along the seam

Let $C$ have $n$ inputs and put $`M=2^n`$, $S=36M$, $W=2S$. Only the geometry is public in the label-query version. In the printed version every gate and input index is accessible. The map below prints a circuit, without learning whether $C$ accepts.

Default all interior labels to $2$. For an accepting word of numerical index $i$, put $y=4i+2$. At $x=W$ label heights $y,y+1$ with $1,0$ respectively. Do the same for heights $`y+4Mh,y+4Mh+1`$ where the public constant $h$ is either $9$ or $1$. Each active vertical edge gives exactly two full triangles. If its lower height is $j$, the two counterclockwise words are

* $210$ in the lower triangle of cell $`(W-1,j)`$, of sign $-1$,
* $120$ in the upper triangle of cell $`(W,j)`$, of sign $+1$.

The pair forms a single directed arc, from negative to positive under the [oriented rule](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#implication-to-ordinary-directed-search). Row one stays $2$. The bottom exterior edge enters the lower face of cell $`(W-1,0)`$ with word $012$, a fixed positive answer. There are no other edges containing both labels $0,1$, so there are no unaccounted full triangles. In particular $2\le y$, $y+1\le4M-1$ and $8M-1\lt S$. For $h=9$ the second pair is exactly one box row higher. For $h=1$ it stays in the bottom row. No active pair reaches a box corner.

Write $A$ for the number of accepting words, promised to be zero or one. The following table gives each box's **total number of ports** followed by its **signed count**. The columns name just the two box columns touching the seam. Every omitted box has no ports or full triangles.

| Placement | Left bottom $`(1,0)`$ | Left top $`(1,1)`$ | Right bottom $`(2,0)`$ | Right top $`(2,1)`$ |
|---|---|---|---|---|
| $h=9$ | $`(1+A,1-A)`$ | $`(A,-A)`$ | $`(A,A)`$ | $`(A,A)`$ |
| $h=1$ | $`(1+2A,1-2A)`$ | $`(0,0)`$ | $`(2A,2A)`$ | $`(0,0)`$ |

In both cases $d=2A$. When $A=0$ only the left bottom box is occupied. When $A=1$ the right charges are positive and the only nonzero left charge is negative. For $h=9$ the left bottom box is occupied and neutral, exactly one step from the left top charge. Thus $R=1$ suffices. The same construction fits **every** legal $R\ge1$ by taking any $t\ge R+1$, changing $W$ to $tS$ and using columns $t-1,t$. For $h=1$ all occupied boxes are charged, so $R=0$ suffices. Placing only one of these two seam pairs would leave an occupied left half of total zero, violating the promise.

**Optional fixed isolated answer.** For either placement one can also insert an isolated arc by putting $0,1$ at the southwest and northeast corners of the cell at $`(W-S/2,S/2)`$. The remaining corners stay $2$. The only new binary crossing is the diagonal. Its two faces have words $021,012$. They are inside the already occupied left bottom box. This preserves every perimeter and the promise. Supply the lower face for all inputs, even if its orientation, labels and whole component are revealed. The clipped vertex neighborhood of radius $S/2-2$ is fixed. Thus requiring correctness for an arbitrary answer covers a witness entirely separate from the moving pairs.

## Sharpness of the examples

* One port per box forces decision zero everywhere. The left box containing the exterior inlet already has one incoming port. With this cap it has positive signed count, so $1-d\gt0$.
* With at most two ports and $R=0$, a full triangle and **one** port of its own box certify the bit. Its box must be charged, so it has a port and cannot have both signs among its ports. A positive port votes for the box's side, and a negative one for the opposite. By sign agreement the vote is correct. These are polynomial certificates on the promise for both values even when the face is not supplied. This argument does not construct a common-colour instance.
* With a fixed valid face, adding just one cancelling pair of triangles to the signed multiset, keeping all old signed contributions on their sides, cannot flip the decision under the two promises. The right sum changes by at most one. A flip then requires totals zero and one on the right in some order. The right half must be empty in one instance and the left empty in the other, contradicting the fixed face. Two inserted pairs attain the minimum above. This statement concerns additions, without moving or reorienting existing signed faces.

## One genuinely hidden cancelling pair

For a separate control use $t=2,R=1$. Start with just the exterior and optionally the fixed isolated answer. Instead of either seam placement above, use the internal wall $x=S$ in the left half. When $C$ accepts word $i$, put $0$ at $`P=(S,S+4i+2)`$ and $1$ at its north, northeast, east and south neighbors. Leave the west and southwest neighbors at $2$. No other new label differs from the background.

In cyclic order east, northeast, north, west, southwest, south the neighbors read $111221$. Only the two transitions between $1$ and $2$ can give full faces incident with $P$, and both are to the west. Their signs are opposite. Each of boxes $`(0,1),(1,1)`$ has two ports, one of each sign, along the common wall. The former box contains both new answers, the latter none. No other box gains a port or a face. The original left bottom charge covers the new occupied box and $d=0$ throughout. In particular, distinguishing the empty list from one hidden pair is necessary for **exhaustive enumeration** even on this control. It gives no decision lower bound by itself.

The control also has a short description. For a given vertex test the five possible offsets from $P$, undo the offset, check the column, block and two low row bits, and evaluate $C$ on the intervening $n$ bits. Five copies and a constant number of fixed additions and equality tests suffice.

## Positions, counts and polarity

For a second variant assume a circuit marks **exactly one** word by an activity bit and has a second output $z$ on that word. Use the two seam pairs above with upward word $`(z,1-z)`$. The right total is $2$ for $z=1$ and $-2$ for $z=0$. In the latter case both left contributions from the pairs are positive and the right ones negative. The same sign and coverage promises hold. Every unsigned count in the table with $A=1$ is now **constant**, regardless of both the position and $z$. All supplied answers described as fixed above still work.

For deterministic exact vertex queries, count all preprocessing. The following costs are on these families, with the fixed answer. No printed circuit is accessible.

| Task | Promise | Worst-case queries |
|---|---|---|
| Decide positivity | Empty or one active word in the original two-pair family | $M$ |
| Return all ports of the upper left wall box | Empty or one active word in the single-pair control | $M$ |
| Decide positivity with all unsigned counts given | Exactly one active word with arbitrary polarity | $M$ |
| Find the unique active index with presence guaranteed | Exactly one active word | $M-1$ |

Each vertex can depend on at most one index. In the first two rows, a computation on the empty instance missing an index has the same replies on an instance with just that index active. In the third, answer as on a blank grid away from the fixed labels until the last possible index. At that point its two polarities are still possible. In the last row two untouched indices are indistinguishable, while the last remaining one can be inferred. Probing the first vertex of the corresponding seam pair, or the central vertex of the wall patch, for successive indices gives the matching upper bounds. Here the upper left wall box means $`(0,1)`$. These observations price access through labels only.

## Printing cost

Use [the gate and header format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with $p=n+8$ horizontal and $q=n+7$ vertical bits for $t=2$. Give the circuit $f$ binary truth-table gates on $n$ input bits with outputs activity $a$ and polarity $z$. A constant wire $z=1$ suffices for the original map. At row coordinate $v$ take the two lowest bits $`v_0,v_1`$, the next $n$ bits as the word and the remaining five as block $b$. One copy of the circuit suffices. For interior coordinates print

```math
H=\neg\bigl(([x=W]\land([b=0]\lor[b=h]))\land(v_1\land a)\bigr),\qquad
L=z\mathbin{\oplus} v_0 .
```

The high output $H=1$ denotes background and otherwise $L$ is the binary label. The exterior override is part of the model. Scanning equality to a constant costs one gate per bit starting from true. Two block tests, a horizontal test, an OR, two ANDs, a NAND and an XOR cost $p+15$ gates. With the optional fixed arc add two coordinate tests of $p+q+1$ gates apiece for its southwest and northeast endpoints, then four gates to implement $`H\land\neg(\mathrm{SW}\lor\mathrm{NE})`$ and $`\mathrm{NE}\lor(L\land\neg\mathrm{SW})`$. Thus $g=f+p+15$ without the arc, increased by $2p+2q+6$ with it.

For completeness, put $`w=\lceil\log_2(p+q+g+2)\rceil`$. The list including declared inputs, gates and two output indices costs $p+q+g+2+(4+2w)g+2w$ bits. The header adds $`2(\ell(S)+\ell(t)+\ell(R))+3`$ for binary lengths $`\ell`$ with zero taking one bit. An optional face address costs $p+q+1$ bits. For larger $t$ adjust the widths of the comparison constants accordingly. This deterministic uniform map copies records and rewires indices in polynomial time. A truth table of $M$ bits is never required by the reduction.

## Finite replay

Run `python3 -B replay.py` here. The [finite test](replay.py) uses the [published gate-list fixture](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/replay.py) from the sibling directory. It checks 38 single-pair controls, 68 bottom-row boards and 68 split-row boards, with 888 full triangles overall. Each includes checks of perimeter counts, signs, coverage, the forced exterior and all cells meeting any non-background label. The two seam families exercise each polarity and the empty case, with and without the fixed arc. The gate checks use serialized lists, every row on selected columns and an entire row across the grid. They also check every interior vertex for $M=1$. The fixtures have $M=1,2,4,8$. These tests supplement the general construction.
