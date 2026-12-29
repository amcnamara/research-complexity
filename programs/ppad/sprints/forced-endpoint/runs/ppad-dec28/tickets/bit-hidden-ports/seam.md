# Putting an optional correction on a graph endpoint

This gives the converse construction for the signed decision with three unlisted ports of either direction. It works with no supplied face. When given a separate majority description of the bit it also gives a **fixed supplied face with odd port parity**. All correction positions can be exponentially far from their original terminal.

## The two inputs

Use a [source-valid exact graph](../../../../../../CONTROL.md) on $w$ bits. Allow any circuit for an initial bit $a(v)$ at each vertex, in particular the first bit. Attach a circuit $C(v,j)$ on a vertex and an $r$-bit word. At each nonzero endpoint $v$ at most one $j$ is accepted. The promised bit $b$ is common to **all** the corrected endpoint bits

```math
a(v)\mathbin{\oplus}[\exists j\ C(v,j)].
```

Arbitrary behavior at nonanswers is immaterial. A graph endpoint means a vertex with exactly one mutual incidence, excluding zero. A sink has sign $e=1$ and a source has $e=-1$. The initial bits may disagree before correction.

For the supplied version take also an activity and tag circuit on $n$-bit words. Exactly one or three words are active, their **strict majority tag** is $b$, and they have no prescribed relation to particular vertices or correction words. Without this second input take $n=0$ and omit the top insertion.

Use the [printed grid](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with radius zero, at most three actual perimeter ports per box, full triangles only in boxes of nonzero charge, and sign agreement of nonzero charges inside each half. Here charge means the counterclockwise signed full-face count, equal to entrances minus exits at the perimeter. An entrance reads $01$ and an exit $10$. Use the southwest to northeast diagonal. The bottom exterior pair $`(W-1,0),(W,0)`$ has colours $0,1$. All other exterior colours are $2$. Set

```math
V=2^w,\qquad T=2V+2,\qquad t=3T,\qquad
S=144\cdot 2^{\max(r,n)},\qquad W=tS.
```

A coarse tile contains three by three actual boxes of side $S$. Each half has $T$ coarse columns and $T$ coarse rows.

## One row per possible endpoint

This differs from the [two-port layout](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md) in the placement of the terminals. Every potential endpoint has to be able to change the signs in **both halves** without making a global query.

Number columns from the west and rows from the bottom, starting at zero. For a nonzero vertex $v$ let $`e(v)`$ be incoming minus outgoing degree. Use the initial half

```math
H(v)=a(v)\mathbin{\oplus}[e(v)\lt0],\qquad
c(v)=2v+(T+2)H(v).
```

Reserve columns $c(v),c(v)+1$ for the incoming and outgoing arcs respectively. Left columns end at most at $T-3$. Right columns start at least at $T+4$ and end at most at $2T-1$. Reserve column $T-1$ only at rows zero and one for the exterior source.

For each mutual arc $`u\to v`$ use row $u+1$. From a nonzero $u$ go **down** column $c(u)+1$ starting at row $V+1+u$. From zero instead come up from the inlet in column $T-1$. In either case go across row $u+1$ to column $c(v)$ and up to row $V+1+v$. There is no arc into zero.

In upper row $V+1+v$ use the following rule.

* If both incidences are present, join incoming to outgoing by a step east. This includes a loop.
* With only the incoming arc, continue horizontally to column $T-1+H(v)$ and terminate. With only the outgoing arc, begin at that column and go horizontally to the outgoing column.
* With neither incidence use no horizontal segment in this row.

The highest arc row is $V$. The vertex rows are $V+2$ through $2V$. This separates the two horizontal systems and leaves row $2V+1$ blank. No two vertical runs share a column. A turn already uses the only possible vertical and horizontal runs there. Other intersections are crossings with two adjacent entrances and two adjacent exits. Every single incidence away from the inlet lies at a terminal. The coarse tile opposite that terminal across the seam is empty. In particular **no through route needs the second tile of a correction**.

### Actual boxes and exterior

Apply the [middle-side routing and corner fill](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#refinement-into-actual-boxes) for all nonterminal tiles. An ordinary route enters at the middle box of its side, extends through the center and uses the middle box on its exit side. At crossings turn each entrance to its adjacent exit through the shared corner box, using two disjoint triples of boxes. This may change the pairing of routes. It leaves each boundary incidence intact.

Use the [special inlet](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#the-corner-at-the-exterior-source) in coarse tile $`(T-1,0)`$ and its neighbor, scaled as in the [large-box rule](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#cost-of-the-large-boxes). The four fine boxes of the inlet are at local positions $`(2,0),(2,1),(1,1),(1,2)`$ in that order. The first uses the prescribed exterior pair at its bottom right and a centered top exit. Its east wall has just three initial ones at heights zero through two, followed by background. The matching neighboring box contains no zero. The inlet thus costs at most two ports per actual box, including the exterior. There is no full face and no port on that short shared seam segment.

Each ordinary through box has one entrance and one exit. Keep the perimeter labels, centered on each used side at offsets $S/2-1,S/2$ in increasing coordinate, with $2$ elsewhere. Carry binary labels cyclically across intervening background in a separate copy of the perimeter word. On the first interior ring use the carried value at perpendicular projection, then fill the rest with zero. The only changes of carried value occur at ports. The projections agree at tied corners. No triangle touching a boundary $2$ sees both binary labels and there is no interior $2$. Thus all such boxes have no full face. Blank boxes have constant colour $2$.

At a terminal extend straight through the three boxes of the middle row of its coarse tile, **stopping in the actual box touching the seam**. For a source reverse the directions. Only the first two boxes are through boxes. The last has a port on its far wall (west in the left half, east in the right half) of sign $e(v)$, and is otherwise background. It gives exactly one full face of the same sign. These are all full faces before corrections.

## Two crossings reverse a unit

Fix a terminal for $v$. Its actual row is $`3(V+1+v)+1`$. Write $Y$ for the bottom height of this row. For every word $j$ with $C(v,j)=1$ place two upward seam pairs with lower heights

```math
Y+8j+2,\qquad Y+8j+6.
```

Their ordered colours are $`(z,1-z)`$ with $z=1-a(v)$. Make no changes for nonterminals. The construction makes no decision whether an accepted word exists. A queried height determines a candidate word. There are at least two intervening rows of background. Neither pair can touch a corner, another row's patch or the original far-wall face. The ordered seam word contributes $2z-1$ to the right and $1-2z$ to the left. There is exactly one new full face on either side of each such edge since all other nearby vertices are $2$.

| Correction | Charge in half $H(v)$ | Charge in the other half | Port counts in that order |
|---|---|---|---|
| Absent | $e(v)$ | $0$ | $1,0$ |
| Present | $-e(v)$ | $2e(v)$ | $3,2$ |

Indeed $`e(v)=(2H(v)-1)(2a(v)-1)`$. Each crossing adds $-e(v)$ to the original box and $e(v)$ to the opposite one. Summed over both boxes the original sign is conserved. When present the far-wall port is precisely the minority port. The original full triangle itself persists.

In either case the sign of every resulting nonzero charge in half $h$ is $`(2h-1)(2b-1)`$, since $b$ is the corrected bit. Every full face is in one of the charged boxes, including faces arriving from detached components. No physical box has more than three ports. The exterior contributes exactly one, also equal to the sum of the nonzero graph endpoint signs by mutual-edge cancellation. If $b=1$ the left sum is nonpositive, so the right sum is at least one. If $b=0$ the right sum is nonpositive. This proves the required threshold without requiring the label circuit to compute the correction bit by enumeration.

## Independently supplying a face

Use the last actual row, with bottom height $Y=(t-1)S$. For each active word $i$ of tag $z$ put colours $`(z,1-z)`$ on the upward seam edge at lower height $Y+4i+2$. Put $0,1$ on the diagonal of the cell with southwest corner $`(W-S/2,Y+S/2)`$, in increasing height. Supply the lower triangle with counterclockwise word $021$ and print odd parity. The other triangle is $012$. There are no other new binary edges, by separation from the remaining slots, corners and fixed diagonal. Thus this answer and even its entire detached component are fixed.

If the active tags have signed sum $`m=\sum_i(2z_i-1)`$ over active indices, the two new charges are $-m,m$. Strict majority gives the prescribed signs and $m$ is nonzero. Each box uses one or three ports, possibly mixed. Each added face is covered at radius zero. The insertion contributes zero total and preserves the decision. The graph part accounts for the unit which the majority description alone does not supply.

For a known count $c$ in $`\{1,2,3\}`$ and a unique tagged word $i$, use slots $ci+j$ for $0\le j\lt c$ all bearing its tag instead. Their maximum upper offset is less than $`12\cdot 2^n`$. Print the count or its parity as required. The same proof works, including $c=2$ for even parity.

## Printed cost and observations

At an arbitrary vertex choose a fixed incident box for a shared boundary. Identify the coarse tile, actual box and within-box coordinates using shifts and division by fixed constants. The column determines at most one candidate vertex via the half offset and division by two. Check the assigned half. In an incoming column use the mutual predecessor for the lower end. The outgoing column uses its owner's arc row. For a lower horizontal row the tail is specified, and for an upper horizontal row the vertex is specified. The two cases above give both end columns and the direction. This requires constantly many evaluations of the proposals and initial bit. Through fills need only comparisons with the two port positions in cyclic order. The terminal type and side are known locally.

For a seam query use the row, relative height and low offset bits to identify at most one correction or activity word. Division by $c$ in the count variant uses a constant-state remainder scan. Reject out-of-range indices. No scan of a row, column, perimeter or witness space occurs. In an oracle version a single label needs constantly many whole graph and circuit-output queries. The geometry and supplied data are independent of the hidden answers.

Let $f$ count the combined binary gates of the graph, label, correction and activity circuits after expanding any fixed tables. Put $p=w+r+n+f+1$. The address width is $O(w+r+n+1)$. Products and quotients here are by fixed constants or powers of two. Addition, comparison, division by constants and the fixed number of circuit copies take $O(p)$ gates. The complete [ordered list](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions), headers and any supplied data occupy $`O(p\log(p+1))`$ bits and can be printed uniformly in polynomial time.

## Finite replay

Run `python3 -B seam.py` here. [The check](seam.py) uses the [earlier ordinary fills](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and [nonterminal refinement](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refine.py). It checks $624$ layouts from all source-valid partial injections on four vertices, all three initial nonsource bits and both common corrected bits. Correction positions and majority assignments vary across these layouts. It uses side $36$ with four possible positions, since the largest correction offset is $31$ and the slots fit already. It also checks all $40$ one-or-three signed ballots on four positions separately. The enlarged side in the proof permits arbitrary widths.

The tests check every wall, exterior, charge and face via cached cell counts. They encounter $704$ crossings, $816$ terminals of which $408$ reverse, and $6928$ full faces. On the $39712$ nonempty-subset copies of those faces the original named-port vote needs $10004$ corrections. The unique opposing pair succeeds on all of them. These are finite tests. The routing proof, general size bounds and application to arbitrary graphs are by hand.
