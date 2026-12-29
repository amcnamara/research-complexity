# What the parity of a supplied box buys

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

The signed threshold with a supplied triangle and parity is equivalent to **two descriptions of the same bit**. One is a common endpoint bit graph. The other is a circuit with **one or three** active tagged words. Even parity, or a known exact count of any size allowed here, replaces the latter by **one** word. The odd ambiguity is unavoidable with few label queries, even if two names are allowed. The unrestricted printed equivalence to the unique case remains open.

[Access bound](exchange.md) · [Constant-box family](layout.md) · [Printed bits](printed.md) · [Exposure, comparisons and checks](evidence.md)

## Exact decision and maps

Use the [printed geometry and gate list](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with $R=0$. Tile $`[0,2W]\times[0,W]`$ by unit cells with southwest to northeast diagonal, $W=tS$, $t\ge 2$, $S$ a positive multiple of $36$. Each half has $`t\times t`$ boxes of side $S$. All exterior vertices have colour $2$ except $`(W-1,0),(W,0)`$ with colours $0,1$. Each full triangle has three different colours. Its sign is positive for a cyclic shift of $012$ counterclockwise and negative for a shift of $102$. The charge of a box is the sum of these signs. Write $d$ for total right charge. The decision is $`[d\gt0]`$.

A port reads $01$ (incoming) or $10$ (outgoing) in counterclockwise traversal of a box perimeter. Count exterior ports. Require at most three ports in **every** box, nonzero charge in each box containing a full triangle, one sign among all ports in such a box, and agreement of all nonzero charges within each half. Port lists are absent. Supply, when specified, a cell and triangle index for **any** full triangle and one bit for the parity of its box's port count. Charge the entire printed description including the header, wires and these fields. Promise membership is never tested.

Let $G$ be [common first bit](../../../../../../CONTROL.md) with explicitly named tables at locality $12$. For a set $A$ of positive integers let $T(A)$ be a printed two-output circuit on fixed-width words. One output indicates activity and the other gives a tag bit. The number active belongs to $A$, and all active words have the same tag. A joint instance of $G$ and $T(A)$ promises **agreement across both descriptions**, including all graph answers outside the source component. There is no matching requirement on witnesses.

| Information given | Equivalent decision by uniform deterministic polynomial-time many-one maps |
|---|---|
| No triangle | $G$ |
| Any full triangle alone | $G$ jointly with $`T(\{1,2,3\})`$ |
| Any full triangle and parity | $G$ jointly with $`T(\{1,3\})`$ |
| As above, restricted to odd parity | $G$ jointly with $`T(\{1,3\})`$ |
| Even parity, or count given, or any prescribed count $c$ from one through three | $G$ jointly with $`T(\{1\})`$ |

**Vote.** Internal edges cancel because their two counterclockwise traversals disagree. The charge is the incoming count minus the outgoing count. The exterior contributes exactly one, so the left sum is $1-d$. In an occupied box any port gives the bit

```math
[\text{right half}]\ \mathbin{\oplus}\ [\text{outgoing in this box}].
```

Indeed, the direction gives the sign of the box and hence of its half. In the left half a negative sign means $1-d\lt0$. A box with nonzero charge cannot lie in a half of total zero, so this is equivalent there to $d\gt0$ by integrality. A full triangle's own sign need not give the sign of the box.

### From any grid to the graph

Specialize the [subset construction](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md#what-generalizes). Direct each internal binary edge from the triangle reading $10$ to the one reading $01$. Here a binary edge means one bearing both $0$ and $1$. At a port split the incidence off to a port vertex, with an incoming port sending to its triangle. Every vertex has at most one predecessor and one successor. Besides the ports the one-incidence vertices are exactly the full faces.

For each nonempty sorted subset of actual ports copy the whole cut graph of that box. Reverse even-sized copies. At a port $p$ join the copy tagged by $`\{p\}`$ to the corresponding singleton across the wall, directed outgoing to incoming, or from the special source at the exterior inlet. In all other copies toggle membership of $p$ in the tag and join the two copies at that port. This operation is an involution, keeps the tag nonempty and of size at most three, and matches opposite missing incidences. There is no need to test that a list is exhaustive. At an unoccupied box of charge zero these joins leave no answers. A portless box contributes no copies and has no full triangle.

The other endpoints are now exactly pairs of a full face and a nonempty subset in its box. For one, two or three ports this gives respectively one, three or seven endpoints per face. Pairing by a fixed port as above leaves net signed multiplicity one. Label every answer by the vote using its first named port in the **original** box, independently of reversal. Thus every answer gives the requested bit.

Use the [binary addressing convention](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md#from-binary-addresses-to-fixed-tables) with two size bits, three perimeter indices and unique zero padding. Invalid codes loop. Missing proposals point to self. The source is the all-zero word with predecessor itself and successor the singleton at position $S-1$ in box $`(t-1,0)`$, whose predecessor is that source. Thus the mutual-edge test has the required source. For both proposals and the label together, test up to six vertex labels for the tag and three for the site. For $a$ the bit length of $2W$ and $g$ label gates, address arithmetic, comparisons and copies of the label computation give width plus gate count $`r=O(a^2+g)`$. The [labelled trace conversion](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) at its [reviewed bound](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) gives $O(r)$ vertex bits, locality at most $12$ and $`O(r\log(r+1))`$ printed bits including all names and tables. It preserves every answer with its label as first bit. This uses the published internal conversion as a premise. The nine label evaluations refer to the circuit before conversion.

### From the supplied data to the tagged words

Use fixed-width perimeter indices between zero and $4S-1$, in increasing order with no redundant encodings. With no count data, accept any one actual port as a word. This gives one, two or three words. With odd parity accept a single actual port. There are one or three such words. With even parity accept a strictly increasing pair of actual ports. The only possible positive even count is two, so exactly one pair works. Use a common width and fixed zero padding if needed. In either case take the vote on the first port. With a known exact count $c$, accept the strictly increasing tuple of $c$ actual ports. This works even when $c=3$. The order, presence and padding tests use at most six label evaluations and $`O(a^2)`$ additional gates. Uniqueness of a guessed tuple provides no address for free.

### Joint converse

First use the [refined graph layout](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md), alone for the unsupplied case. For graph width $w$ take $`t=3(2\cdot2^w+2)`$, $S=36$. Every occupied box has one port. The other boxes have at most two ports. The exterior feeds the known source. Every nonzero endpoint gives exactly one full triangle with sign positive for a sink and negative for a source. Every full triangle arises this way. Sinks lie in the half of the bit $b$ and sources in the opposite half. Thus $`[d\gt0]=b`$ including when no other source exists. Every full triangle has literal southwest label $b$ by the choice of the terminal turns.

For the joint case apply the [enlargement and blank top row](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#an-exact-classification). For $n$ input bits of the activity circuit take $`S=144\cdot2^n`$. At first use slot $i$ for active word $i$. In the prescribed-count case with unique active word $i$ use slots $ci+j$ for $0\le j\lt c$ instead. Use $c=2$ for the even branch and any allowed fixed count for the version giving the count as data. Set $Y=(t-1)S$. For each used slot $p$ give the seam vertices at heights $Y+4p+2,Y+4p+3$ labels $`(z,1-z)`$, in increasing height, where $z$ is the active word's tag.

In the box just left of this seam segment, give the diagonal of the cell at $`(W-S/2,Y+S/2)`$ labels $0,1$ in increasing height. Supply its lower triangle of word $021$. Its companion has word $012$. All remaining labels in the top row are $2$. Different vertical pairs have at least two intervening rows. They miss the corners and the diagonal. Each contributes one full triangle on each side with opposite signs. The diagonal contributes an isolated cancelling pair at fixed addresses. For $k$ used slots the two new charges are

```math
-(2b-1)k,\qquad (2b-1)k.
```

Both boxes have $k$ ports of a single sign each. Their signs respect their halves. The right sum changes by $`(2b-1)k`$, preserving the threshold. The two boxes jointly contribute zero, so the first graph still supplies the unit of exterior charge. The parity to print is always odd for $`T(\{1,3\})`$, and otherwise known from $c$. When there is no count data, use one slot per active word and omit the parity field. No activity search or count is needed.

Compute the candidate slot from its address, checking the range and the low two bits. For replication divide by the fixed $c$ to obtain the word. This can be done by a constant-state remainder scan. Box addressing uses constant multiples and shifts. After expanding the fixed-locality graph tables let $f$ count the combined binary gates and put $r'=w+n+f+1$. As in the cited layout, the resulting gate count is $O(r')$ and all fields and indices take $`O(r'\log(r'+1))`$ bits. The spare row can be enlarged without enumerating it. All maps can reject malformed syntax in polynomial time and work on both promised sides with zero error.

## What is unique

It follows by pairing reductions that the promise problems reducible to the parity version are exactly those separately reducible to $G$ and to $`T(\{1,3\})`$. The same holds for a known count with $`T(\{1\})`$. Thus replacing the odd auxiliary description by a unique one is possible **if and only if the joint odd problem maps to a unique tagged circuit**. One may retain the graph already available. A unique tagged circuit need only describe the bit. It need not choose among the original ports.

For total languages, intersect the languages reducible to $G$ with those having polynomially bounded polynomial-time verifiers on the two sides. The correct side must have exactly one or three accepting strings and the other none. In [restricted counting notation](https://arxiv.org/pdf/2109.14764v5#page=2) the extra condition is $`\mathrm{RC}_{\{1,3\}}\cap\mathrm{coRC}_{\{1,3\}}`$. Guessing an active word proves necessity. Combining the two verifiers with a selector and canonical padding proves sufficiency. For the unique branch the latter condition is exactly $`\mathrm{UP}\cap\mathrm{coUP}`$. A fixed-length encoding of variable-length witnesses must include the length or an unambiguous terminator. For a promise, the verifier counts need hold only on promised inputs.

The [earlier one-or-two case](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md) maps to the odd case by retaining singletons and adding each strictly increasing active pair as one additional word. One active word stays one and two become three. In the reverse direction even a two-name description encounters the [query obstruction](exchange.md). The [linear printed-bit cost](printed.md) permits a full polynomial-time pass through the input. Neither lower bound rules out that ordinary reduction.

## Boundaries and cancellation

The fixed exterior supplies no bit. On the seam the right charge is the number of upward $10$ edges minus upward $01$ edges. The ordered labels or the oriented crossing list therefore suffice. One oriented port in the supplied box also suffices. Given a polynomial-size exhaustive candidate list there, test the two labels of each until a port is found. A count alone only controls the number of successful guesses.

[The earlier two boards](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#what-is-visible-on-the-boundary) have identical **unoriented positions of all ports**, including the count in every box, and opposite answers. They already satisfy the present promises. Even the entire detached supplied component is the same. On the other hand, knowing both which boxes are occupied and the exact counts in those boxes determines the bit. Sum the counts over occupied boxes of each half. By purity and sign agreement these are $`\lvert d\rvert`$ on the right and $`\lvert 1-d\rvert`$ on the left. The former minus the latter is $`2[d\gt0]-1`$.

### Complete face addresses no longer suffice

Here are two grids with identical **lists of all full triangle addresses**, identical port parity in **every** box, and opposite decisions. At cap two the [earlier absolute charge rule](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#complete-face-addresses-can-dispense-with-signs) recovers the bit from the addresses alone. At cap three a positive odd number of faces can have absolute charge one or three.

Use the four central boxes $X,Y,U,V$ and tiles of side $36$ from [the constant-box layout](layout.md), here with $t=2$ and $S=9\cdot36$. Index tiles from the seam horizontally and the boundary between the rows vertically. Thus $`(-1,-9)`$ is the inlet tile, and $`(0,-9)`$ its special neighbor. Write

```math
A=(-3,1),\quad B=(-3,4),\quad C=(-3,7),\quad D=(2,4),\quad E=(2,7).
```

Follow each line through every intervening tile. Use through fills at all intermediate tiles and single-port fills at the terminals, retaining the inlet prescription.

| Decision | Inlet continuation | Two other routes |
|---|---|---|
| Blue | $`(-1,-9)\to(-1,1)\to A`$ | $`D\to B`$ and $`E\to C`$ |
| Red | $`(-1,-9)\to(-1,-8)\to(0,-8)\to(0,4)\to D`$ | $`B\to(-2,4)\to(-2,1)\to A`$ and $`C\to E`$ |

The routes in each grid are disjoint. Each left terminal uses its east edge and each right terminal its west edge in both grids. Hence the five terminal face addresses agree. In each of the blank tiles $`(-7,4),(6,4)`$ put the isolated diagonal pair at local cell $`(18,18)`$ as above, leaving everything else outside the routes and inlet neighbor blank. This adds the same four addresses. One can supply the same lower triangle in $U$ for odd parity, or in $V$ even with count two disclosed.

| Decision | Port counts in $X,Y,U,V$ | Charges in $X,Y,U,V$ | $d$ |
|---|---|---|---|
| Blue | $`(2,0,3,2)`$ | $`(0,0,3,-2)`$ | $-2$ |
| Red | $`(2,2,1,2)`$ | $`(0,0,-1,2)`$ | $2$ |

In red the two left terminals $A,B$ cancel inside $U$. This changes its absolute charge without changing any address. The two outer columns of boxes are blank. [Cell enumeration](addresses.py) checks every wall, face, port count and exterior colour. The information comparisons here withhold underlying labels and circuits.

## Literal colours and scale

If the southwest vertex of every full triangle must literally equal the target bit, that extra promise already holds in the unsupplied converse. The graph equivalence survives. With a supplied triangle one label evaluation then suffices. Mere unanimity of that colour does not identify it with the signed answer. For instance, route the sole exterior unit to a single terminal in the right half, turning to enter the final box from the bottom. Its lower triangle has southwest colour zero and positive sign. A west entrance there would give colour one. These turns can be realized by starting with the [special inlet](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#the-corner-at-the-exterior-source), going north one box, east across the seam, then north one box for the bottom entrance, with $t=3$, $S=36$. Stopping just after the east step gives the west entrance. In both grids $d=1$. The mixed-sign pair in the supplied converse uses only the signed promise.

**In fact every signed equivalence in the table survives fixing all full triangles to the same prescribed southwest colour** $`\alpha\in\{0,1\}`$, independent of the answer. Here is the extra construction for the converses.

In any one-port terminal square of side $s$ divisible by $36$, preserve its wall and subdivide into nine squares of side $s/3$. Start in the middle square on the port's side. On the outer ring walk cyclically in one fixed sense to the middle square on the desired final side, stopping on the first visit. From there go to the center. Direct this path inward for an entrance and outward for an exit. Use the ordinary through fill along the ring, a single-port fill at the center and blank elsewhere. The wall port still begins at $s/3+s/6-1=s/2-1$ measured in increasing coordinate. The center contains the only full triangle. Choose a bottom final side for a positive face and a west side for a negative face when $`\alpha=0`$. The bottom face uses the start of the counterclockwise port as southwest, the west face its end. Exchange the two choices for $`\alpha=1`$. The charge and all perimeter labels are preserved.

Apply this rule to the terminal boxes of the graph layout. For the extra upper slots replace the direct seam pairs by facing squares of side $36$ with bottom height $Y+36p$. Use a centered east port on the left and west port on the right, with the same upward order $`(z,1-z)`$ as before, and the new fills. Every other wall of these squares is blank. Even with three copies, $`36\cdot3\cdot2^n\lt S`$. The separate diagonal lies at horizontal distance $S/2\ge72$ from the seam. Give it labels $`\alpha,1-\alpha`$ so both faces there also start at $`\alpha`$. Its supplied lower triangle address stays fixed. These are constant-size refinements with the same asymptotic description bounds.

In [the access family](layout.md), apply the rule to the lower single-port **tiles**, and use slots at $S+36i$ above. No new table read is needed, since each modified tile uses its old type or the single slot record. Even $`\alpha=0`$ throughout therefore suffices for the lower bounds. [The tile test](literal.py) compares all perimeter labels and the sign and southwest colour of the unique full face for every choice of side, sign, prescribed bit and size in $`\{36,72,144,288\}`$. These comparisons do not impose a prescribed colour on the separate example with identical address lists.

For polynomial $W$ scan the seam even without a face. For polynomial $S$ and a supplied face, scan its $4S$ perimeter edges even with exponentially many boxes. For polynomial $S$ without a face, already $S=36$ gives the graph converse when $t$ can grow exponentially. Succinctly large $S$ permits the tagged-word insertion. The [label lower bound](exchange.md) works even at $t=2$. It concerns access, independently of the number of gates needed to print a particular oracle. There is no assertion of hardness for polynomial-time algorithms reading all gates.
