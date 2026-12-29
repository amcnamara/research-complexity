# What can a triangle in a cancelling pair tell us?

A full triangle can name a region whose **perimeter** determines the answer even when its own sign is misleading. Fix square boxes of side $S$ on each side of the seam. Require the nonzero signed counts of boxes in each half to agree in sign. Require every box containing a full triangle to be within $R$ boxes of some nonzero count in its own half. For deterministic exact extraction from an arbitrary full triangle, the worst-case number of extra vertex labels is

```math
\frac{S(R+1)}{36}\ \le\ D_R\ \le\ \min\{W-1,4S(2R+1)\}.
```

Here the half-width and height are $W=tS$, with $S=36m$, $m\ge1$, $t\ge2$, $0\le R\le t-1$, all integers. The lower bound is **exact on the five-answer family** below. It holds with the entire supplied component visible. One neutral pair at unrestricted distance can raise the cost from order $S$ to order $W$. Splitting just one pair across a box edge can do the same even if every occupied box has nonzero count.

This is a candidate for the [alternative obligation](../../../../../../OBLIGATIONS.md) of the [forced endpoint sprint](../../../../SPRINT.md). I wrote [the previous analysis](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md) and knew its seam identity, sign vote and unrestricted patch test. Before comparisons I predicted that gluing inside public boxes would tolerate opposite signs, and that one occupied box of net zero would defeat its own perimeter. I tested whether the location or sign of a useful box had to be supplied. The radius dependence and the list bound below go beyond the opening prediction.

## What is observed

Use the [fixed triangulation and exterior](construction.md#setup) on $`[0,2W]\times[0,W]`$. All diagonals run southwest to northeast. The only exterior vertices with labels different from $2$ are $`(W-1,0),(W,0)`$, labelled $0,1$ respectively. A counterclockwise cyclic permutation of $012$ gives sign $+1$, one of $102$ gives $-1$, and a triangle missing a label has sign zero. The nonzero triangles are called full. Each is a valid answer, including a source or sink in an isolated component. Write $d$ for the sum of signs in the right half and $`b=[d\gt0]`$ for the decision.

The input to the extractor consists of the public geometry, promise parameters, a **cell address and triangle index** of any valid answer, and adaptive access to vertex labels. No orientation, list of occupied boxes, connectivity proof or other advice is supplied. Charge one per label, including preprocessing and repeated reads. Demand exact success on every promised board and every valid answer. $`D_R`$ minimizes worst-case cost over deterministic extractors. The [printed model](#printed-decision) has different observations.

Assign each triangle to its cell. Partition cells from the origin into $`S\times S`$ boxes. The seam $x=W$ is a box boundary. Call a box *occupied* if it contains a full triangle and *charged* if its signed count is nonzero. Promise $`P_R`$ requires both of the following.

1. Within each half all charged boxes have the same sign. The two halves may have different signs.
2. Every occupied box is at Chebyshev distance at most $R$ in box indices from a charged box in the same half. Distance zero is allowed.

Empty halves are allowed. At $R=0$ this includes [the earlier family with one sign per half](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works). To see the insertion rule, put weight $+1$ on counterclockwise traversal of a labelled edge $01$, weight $-1$ on $10$ and zero otherwise. Summing around a face gives exactly its sign, including zero for two cancelling crossings. Shared edges cancel. Thus the sum over any rectangle of cells is its perimeter sum. In particular, if $u$ is the upward seam sum, the right and left totals are $-u=d$ and $1+u=1-d$ respectively.

Changing labels strictly inside a box preserves its count and those of all other boxes. Starting from the earlier family, the promise therefore permits any neutral insertions made strictly inside a charged box or another box within the permitted distance in the same half. No bound on the number of pairs is needed. The [insertion at distance zero](construction.md#insert-the-same-pair-at-a-chosen-distance) realizes both signs together in one box for either value of $b$, making the inclusion strict.

## An observable valid on every component

Take the square of box radius $R$ about the supplied box and clip it to that half. The rectangle contains a charged box by the distance promise. Its signed perimeter sum $z$ is nonzero and has the sign of the whole half by sign agreement. For right-side indicator $r$ return

```math
r\mathbin{\oplus}[z\lt0].
```

On the right this tests $d\gt0$. On the left it tests $1-d\lt0$, equivalent here because $d$ is integral and that half's total cannot vanish. The sign of the supplied face never enters the computation. This also covers endpoints on either side of a path that crosses the seam many times.

Read each perimeter vertex once, retaining the first label for the closing edge. There are at most $4S(2R+1)$ such vertices. The alternative of reading the interior seam costs $W-1$ since both endpoints are fixed. Geometry, counters and the running sum take $`O(\log W)`$ bits of working storage. Checking validity separately costs at most three more labels if desired.

Even without a supplied radius, scan the clipped perimeters at radii $`2^i-1`$ for $i=0,1,\ldots$ until the first nonzero sum. If the nearest same-half charge is at distance $`\rho`$, the last index is $`j=\lceil\log_2(\rho+1)\rceil`$. Summing the bounds $`4S(2^{i+1}-1)`$ through $j$ gives less than $`32S(\rho+1)`$, charging duplicates. If sign agreement holds and there is no such charge, the scan reaches the whole half with zero sum. The other half then has sum one and the answer is $1-r$.

## A fixed witness and an exact cost

Set $k=R+1$, $n=mk$ and $L=6n$, so $6L=kS$. Consider a simple path in a $`2n\times n`$ array with horizontal and vertical steps from $`(n-1,0)`$ to $`(n-1+a,j)`$, where $`a\in\{0,1\}`$ and $`0\le j\lt n`$. Intermediate sites may cross the seam freely. A one-site path is legal. One site query returns absence or the predecessor and successor, with missing predecessor at the start and missing successor at the end.

[The construction](construction.md) places three images of this one path on the physical grid. Copies A and B contribute one positive face each in half $a$, and C contributes one negative face in half $1-a$. The inserted component consists of the two faces of the cell

```math
(X,Y)=(W+6L-S/2+2,3L+2).
```

Supply the lower face with counterclockwise word $021$ in every instance. The other face has word $012$. The only arc of this component goes from the former to the latter. All labels within clipped Chebyshev distance $2L$ of the cell agree for all choices of path. In particular, moving the terminal from the start to its right neighbor already flips the decision without affecting this view. The complete right count is $d=3a-1$, so $b=a$. Both halves have charge. The pair lies exactly $k-1$ boxes from the nearest charged right box and the other answers all lie in charged boxes. These are instances of $`P_R`$ even if one requires the distance to be known exactly at the supplied answer.

Every vertex label needs **at most one** array query. Each path tile is determined by the incident edges at its site, shared labels agree, and the two connecting strips and the inserted pair are fixed. Thus a decision tree for these labels with the specified witness induces an array tree at no greater depth. If the cost bound is guaranteed only on promised inputs, truncate at that bound and complete unreachable branches arbitrarily.

### Why fewer than $n$ queries cannot decide the column

Here is the adversary for the array. It adapts the prefix method in [Gerbner et al., proof of Theorem 1.2](https://arxiv.org/pdf/1211.3000v2#page=8) to retain both prescribed terminal columns. A bound for finding a vertex alone would not imply a bound for its side.

After a list $Q$ of fewer than $n$ site queries, delete those sites. Call the region reachable from completely untouched rows $C(Q)$. There is an untouched row and an untouched column. The column connects all such rows, so the region is connected and nonempty. Adding a query can only shrink this region, since any surviving walk to an untouched row also worked before.

Maintain a simple prefix starting at the given start with its last site in $C(Q)$ and all earlier sites outside it. Initially take the start alone. Leave open the continuation from the last site, with its entering edge fixed. For the next query, while the total remains below $n$, take a simple path inside the old region from the last site to the new region. Extend only to its **first entry**, possibly by zero steps. The new prefix stays simple, with only its last site in the new region. Previously queried sites lie outside the old region, so all prior replies stand. The new query lies outside the new region. It has fixed incidences on the prefix or is absent, even if it queried the former last site.

At a leaf reached in $`q\lt n`$ probes, extend inside the surviving region to either central column of **any** untouched row. A simple extension exists by connectivity and is disjoint from the earlier prefix except at its start. All these paths give the same transcript. Thus one output is consistent with both columns on at least $n-q$ rows, including for list-valued outputs. No Boolean output is correct on all of them. This proves the lower bound $n=S(R+1)/36$ even if the fixed pair and the common neighborhood are supplied for free.

### Matching upper bound on these examples

At $`(W,L+6j+2)`$ in A, the label is $1$ for a step from left to right in array row $j$, $0$ for a step from right to left and $2$ otherwise. This is the lower vertex of the seam edge used by the row's central tiles. Read exactly these $n$ vertices. Assign the three replies weights $+1,-1,0$ respectively. The sum telescopes to the terminal side minus the initial side, hence equals $a$. This is an upper bound on the constructed family alone.

## Where the promise first fails

* **One occupied box of count zero.** At $k=2$ the pair's box has only the two cancelling faces. Its perimeter and even its entire interior are fixed as the decision varies, since its left edge is $W+S$ and the variable part ends by $W+S/3$. Thus one box no longer suffices. Radius one repairs this case. At $k=t$ the same single exception, now at distance $t-1$, forces at least $W/36$ queries anywhere. In every case the pair is inserted into a board with one sign per half. No cancellation elsewhere is needed.
* **One box with the wrong sign.** Set $k=t\ge3$, omit the interior pair and instead place $0,1$ at $`(x,Y),(x,Y+1)`$ with $x=W+(t-1)S$. The surrounding vertices are fixed at $2$. The vertical edge gives the left cell's lower face word $201$ and the right cell's upper face word $021$. This is one isolated arc, with no other new answers. The two faces are in right box columns $t-2,t-1$ counted from the seam, away from column zero containing all earlier right answers. Every occupied box is charged. Exactly one new box disagrees with the sign of the right total. Supply the right face in both cases. The same one-query simulation and the same readout in A give exact cost $W/36$ here too. Thus distance zero by itself does not protect the rule.

## How much does naming a charged box supply?

Let $k=6h$ so that $L=hS$, and return to the interior pair. Suppose $q$ label probes produce a list of at most $`\ell`$ box addresses guaranteed to contain **some** charged box, even allowing either half. Then

```math
2n\ \le\ 2q+(S/6)\ell.
```

For $q\ge n$ this is immediate. Otherwise the common output with the fixed witness above must cover at least $2(n-q)$ different terminal row and side pairs. The cell bands of A, B and C are $`[L,2L),[2L,3L),[4L,5L)`$. No box intersects two of these bands. Its column determines the required terminal side, reversed for C. Its height covers at most $S/6$ terminal rows, including in the vertically reflected B, since each six-cell tile row is aligned within a box row. The fixed pair contributes no charge. Thus each listed address covers at most $S/6$ possibilities, proving the inequality.

With no queries at least $k/3$ entries are necessary. This length suffices on the aligned family. List the $h$ boxes just right of the seam in A and the $h$ there in C. A hits when $a=1$ and C hits when $a=0$. Checking a purported address costs at most $4S$ labels by the perimeter test. A guaranteed list can be used for at most $`q+4S\ell`$ labels in total, returning the first nonzero count's vote. Supplying one correct address for free changes the information available. The square-window upper bound needs no such certificate.

## Printed decision

Fix an integer $c\ge1$. Print $S,t,R$ in binary and a bounded fan-in Boolean circuit of $g$ gates for the vertex labels with all wiring, using the [previous encoding](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#model-and-decision) and the fixed exterior. Let $N$ count the entire description, with $`p=O(\log W)`$ bits for addressing. Allow inspection of every bit. Add $`S(R+1)\le N^c`$ to $`P_R`$. The cap bounds extraction even if the grid itself is exponentially large.

Apply [the ordinary directed endpoint construction](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#implication-to-ordinary-directed-search). Code zero is the exterior source. Across shared $01$ edges the two face proposals are mutual, with a missing proposal at an endpoint set to itself. Faces with no crossings and unused codes loop. Only full triangles qualify away from zero, including both ends of the inserted arc. A constant number of label evaluations together with address decoding and re-encoding takes $`O(g+p^2)`$ gates and $`O((g+p^2)\log(g+p+2))`$ printed bits per map, uniformly constructible in polynomial time. If needed, pad active codes with $g$ zeros and loop inactive copies.

From any returned endpoint, decode the address and evaluate at most $4S(2R+1)$ labels for the vote. Each costs polynomial time in $N$, as does the address arithmetic. A polynomial-time algorithm for ordinary End of Line therefore gives a polynomial-time separator for this capped promise with a single call. The language admitting a full triangle with nonzero window sum and vote one has polynomial certificates and agrees on the promise. For both statements first check syntax, parameter ranges and the cap, and allow arbitrary separator output off promise within the time bound. The promise itself need not be recognized.

This argument provides no fixed locality bound for the maps in [the program control](../../../../../../CONTROL.md). For unrestricted $S(R+1)$ the query cost can be exponential in address length. A query lower bound does not price inspection of the printed circuit. For example, a circuit family for these same boards could include an unused constant gate set to the terminal side. Reading that bit suffices on that encoding. No printed lower bound or reverse reduction follows.

## Comparison and checks

* **Established results.** Friedl, Ivanyos, Santha and Verhoeven, [v1, 24 May 2005, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5), give the signed flow and boundary cancellation in a witness search problem. See the [journal article](https://doi.org/10.1007/s00224-008-9121-2), volume 45, 2009. Gerbner, Keszegh, Pálvölgyi, Rote and Wiener, [v2, 1 September 2016, proof of Theorem 1.2, pp. 8–9](https://arxiv.org/pdf/1211.3000v2#page=8), continue a path into a largest remaining component for endpoint search. The [author copy](https://page.mi.fu-berlin.de/rote/Papers/pdf/Search%2Bfor%2Bthe%2Bend%2Bof%2Ba%2Bpath%2Bin%2Bthe%2Bd-dimensional%2Bgrid%2Band%2Bin%2Bother%2Bgraphs.pdf) and [bibliography](https://page.mi.fu-berlin.de/rote/publications.html) identify the [2017 article](https://doi.org/10.26493/1855-3974.788.89a). Here the untouched rows preserve two specific columns simultaneously. The proof supplies the extra step for a single bit, the list obstruction and the transfer to a fixed labelled witness.
* **Coverage.** Program and semantic searches for signed flow, relative degree, path separators and labelled Sperner boundaries found the parent and an older parity argument. The history index and DOI vectors reported staleness. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) covered arXiv through 25 December 2026, the CS subset of S2AG dated 10 November 2026 with recent citation coverage, and Crossref links from July 2026. Title searches included Sperner queries and end of a path. Neither citation direction yielded local edges under the preprints or indexed DOI records. The Gerbner journal DOI and [FCT proceedings DOI](https://doi.org/10.1007/11537311_22) did not resolve locally. External searches and primary texts supplement that gap. Locators above refer to preprints. Other editions and priority for this combination remain open.
* **Formal boundary.** [Boxes.lean](Boxes.lean) checks conservation-based recovery assuming the given integer counts, one charge in the window and sign agreement. [Rows.lean](Rows.lean) proves the common-output claim for simple paths, the bit lower bound and the list inequality given the capacity premise. Its queries can name even out-of-grid sites, which return absence. The geometry, one-site simulation, capacity calculation, upper bounds and printed compilation are hand proofs. The printed axiom reports list `propext` and `Quot.sound` for `charged_window` and `neutral_insert`, with `Classical.choice` also used for `recover`, `rows`, `half_lower_bound` and `list_bound`.
* **Finite controls.** [The incidence audit](patches.py) covers 17 tile states on both diagonals and 230 answers on 46 whole boards. [The crossing check](crossings.py) covers 119 crossing totals and 33 boards with a split pair. [The list check](coverage.py) covers 16 aligned geometries and 2,652 terminal row and side pairs with four entry directions each. These are selected controls. There has been no independent review.

From the repository root with Lean 4.19.0 pinned in `lean/`, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches
python3 -B "$ticket/patches.py"
python3 -B "$ticket/crossings.py"
python3 -B "$ticket/coverage.py"
(cd lean && "$HOME/.elan/bin/lean" "../$ticket/Boxes.lean" && "$HOME/.elan/bin/lean" "../$ticket/Rows.lean")
node graph/github_math.cjs "$ticket/construction.md" "$ticket/result.md"
```

**Next decision.** Test the agreement of perimeter signs when the partition itself has an unknown translation. The risk is that choosing a nonzero window separately for each witness may yield inconsistent signs. A useful extension would identify a sound vote from the labels with all offset tests charged, or give two admissible boards with a common local view defeating such a vote.
