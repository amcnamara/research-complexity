# Routing integer currents on boxes of side 36

We use this local construction twice. First it converts the [two hidden positions](currents.md) into a signed vote with an adversarial supplied triangle. Second it lets us [separate the local current from the global graph](#a-mirrored-square). All coordinates in this file count **boxes** except for explicitly stated vertex offsets. The answer sign is the counterclockwise cyclic order $`012`$, and a face votes by literal half XOR negative sign.

## A block with four signed port counts

Let $`B\ge1`$ bound each absolute current. A block is a square of $`D=8B`$ boxes on each side. Give it four signed inward counts in order south, east, north, west. Neighboring counts across a common side are negatives of one another. For each count $a$ use $`|a|`$ units of the same sign, at lanes numbered $`h=1,\ldots,|a|`$. Each unit crosses a single edge between boxes. A lane position is determined by the block boundary it lies on. Assume the block occupies column $i$ and row $j$, starting from zero in the array.

* On the south and north boundaries use local box columns $`h+B(j\bmod2)`$ and $`h+B((j+1)\bmod2)`$ respectively. Enter on the vertical track in that column.
* On west and east use local rows $`h+B(i\bmod2)`$ and $`h+B((i+1)\bmod2)`$ respectively. Join each horizontally to its private vertical track, column $`3B+h`$ for west or $`2B+h`$ for east. Turn toward larger rows.

These descriptions agree along a shared side. All vertical columns are distinct. The initial horizontal runs use distinct rows at most $`2B`$. Rank the positive lanes and the negative lanes separately in the stated side order and then by lane number, starting at one. For a rank $k$ present on both lists, join the two tracks horizontally in row $`2B+k`$, with turns on those tracks. The smaller list has size at most $`2B`$. For an unmatched rank terminate the track at row $`4B+1`$. Give paths their direction from positive to negative, with an unmatched positive ending in a sink and an unmatched negative starting in a source. Geometric instructions for outgoing tracks are traversed backwards.

All horizontal runs use different rows, and each vertical track belongs to exactly one lane. A turn cannot be on a second horizontal or vertical run. The unmatched ends have distinct columns with no horizontal run on that row. The remaining intersections are transverse crossings of two through routes. The geometry fits because $`4B+1\lt D-1`$ even for $`B=1`$.

**From tracks to labels.** Use the [constant tile rules](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement). Each used side has its middle unit edge, offsets $`17,18`$ in increasing coordinate order. Give this port labels $`01`$ in counterclockwise order at the receiving box and $`10`$ at the departing box. All other boundary vertices have label $2$. Empty tiles are constant $2$. An end tile has interior $2$, so its single port gives exactly one full face with the stated sign. At an ordinary transit, carry forward the last binary label around the rim onto the inner ring by nearest-side projection, filling deeper vertices by zero. The carried label changes only at the ports. Any possible perimeter $2$ in a boundary cell is away from a change, so that cell has at most one binary colour besides $2$. All deeper cells are binary. At a crossing, join each entrance to an adjacent exit using opposite corners of a three by three subdivision into side-12 tiles. Each of the two connections uses two middle tiles and their common corner, with port offsets $`5,6`$ within the middle tile. The same transit rule applies. Rerouting can change paths but adds no full faces. The diagonals stay southwest to northeast.

The block therefore contributes exactly $`|\sum a|`$ full faces with sign given by its total inward count. Each is in its own charged box. This statement includes an entirely cancelling block with many lanes.

**Random access.** To label one vertex, choose one of its incident boxes by a fixed tie rule. Shared prescriptions agree. Four current values for its block suffice. A column determines at most one vertical lane and an initial row at most one horizontal lane. A joining row determines a rank. Four prefix counts and interval tests recover its partners. Unmatched status uses just the opposite total. A constant number of additions, comparisons, parity checks and selections on $`O(\log(B+2))`$ bits recover the tile state from its offsets. No iteration over the lanes or along a path is needed. Division by the fixed 36 uses a constant-size remainder per bit and the divisions by $D$ are shifts when $B$ is a power of two. In general we can round the public bound $B$ up to that effect.

## Hidden positions on the fixed board

Use $Q$ current queries, $K$ as in [the query lemma](currents.md), $`B=8K`$, $`D=8B`$ and $r$ as there. Suppose $`R=2Dr`$ and $`JR\le t`$ for a positive integer $J$. Put the seam between global columns $`t-1,t`$. Each of $J$ copies consists of a $`2r`$ by $r$ array of blocks. Its lower left corner in boxes is

```math
 (t-Dr,\ 2+\ell R),\qquad 0\le\ell\lt J .
```

Use the first field in copy zero. The other copies repeat exactly the second field. Thus the same hidden pair is translated vertically. Heights and base currents of the two **types** are separate. On non-inlet exterior sides of each array use zero current. All array rows fit in their respective strips since $`Dr=R/2`$ and $`R\ge4`$.

The fixed exterior has labels $`0,1`$ only at vertices $`(W-1,0),(W,0)`$, $`W=36t`$, and label $2$ elsewhere. Use the [double-width inlet](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement) in boxes $`(t-1,0),(t,0)`$, one transit rectangle with bottom offsets $`35,36`$ and top offsets $`17,18`$ labelled $`01`$ from left to right. Turn in row one at column $`t-1`$, travel left to column $`t-D+1`$, and turn north to lane one of the south side of the block for site $`(r-1,0)`$. This realizes the sole exterior unit. None of these boxes adds a full face.

In the blank box $`(t+2,0)`$ mark local **vertex** offsets $`(16,16),(17,17)`$ by $`0,1`$ respectively. Their unit diagonal gives exactly the two right faces with words $`021,012`$. Supply the lower one for every instance. They constitute an isolated two-face component. All remaining unspecified vertices are $2$.

For bit $b$, the first array gives two positive faces in half $b$ and one negative in the other half. Every later array gives one of each. Thus the counts, including both spare votes, are

```math
 T=2J+3,\qquad V_b=2J+2,\qquad V_{1-b}=1,\qquad
 d=\begin{cases}J+1 & b=1,\\[0pt] -J & b=0,\end{cases}\qquad
 \mu=\frac{2J+1}{2J+3}.
```

The charge in each occupied box other than the supplied one is nonzero with the correct sign for its literal half. The public box is neutral. Every right terminal in the first strip lies in columns $t$ through $`t+Dr-1`$ and rows $2$ through $`Dr+1`$, hence within $R$ of the public box. This proves coverage. Even when there are exponentially many wires the formula for $T$ has no wire-length term. Choosing $`J=1`$ already gives margin $`3/5`$. Increasing $J$ can give arbitrarily small dissent without changing any local probe budget.

## A mirrored square

This second application takes an $L$ by $L$ array with capacity $B$, including signed boundary stubs. Internal edges must agree when seen from their two ends. Let $`P=DL`$. We describe the gluing in local **box** coordinates with seam between columns $`-1,0`$. Put the given array in $`[0,P-1]^2`$. Make a reflected copy by sending box $`(x,y)`$ to $`(-1-x,y)`$, swapping the east and west incidences and reversing all directions. Build the tile from those new incidences, preserving the diagonal rule. This reverses charges, and the ports touching the seam already agree.

For $`0\le c\lt P`$, join each used non-seam stub to its reflected mate with a path whose direction is forced by the given stub. In the lists below the first and last boxes already contain their boundary ports.

* South at $`(c,0)`$ goes down to row $`-1-c`$, across to column $`-1-c`$ and up to the mirror.
* North at $`(c,P-1)`$ goes up to row $`P+c`$, across to column $`-1-c`$ and down to the mirror.
* East at $`(P-1,c)`$ goes to column $`P+c`$, up to row $`2P+c`$, across to column $`-1-P-c`$, down to row $c$ and back to the mirror.

The south and north vertical runs at a given column are disjoint. All other vertical runs use different columns. South, north and upper east connections have three disjoint sets of horizontal rows. The initial and final east connections occupy disjoint intervals on row $c$. Every intersection away from a bend is a through crossing, and the distinct rows and columns in each range exclude a second route at a bend. The same tile rules give zero new full faces. All boxes used have $`-2P\le x\lt 2P`$ and $`-P\le y\lt3P`$.

For a random access query outside the two squares, the column gives at most a south or north candidate and an outer vertical candidate by subtraction or reflection. The row supplies a horizontal candidate by the displayed ranges. Check its endpoints and query the block boundary to see whether its lane is present and in which direction. Each test uses one boundary value. Thus the lookup needs only constantly many evaluations of the input edge circuit and arithmetic on the printed widths.

Place the two squares in the blank rows of the [copied graph](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#replication-with-a-single-external-source), before its public pair is inserted. For graph width $a$ and $h$ added tag bits this has $`V=2^{a+h}`$ vertices after copying, $`t=2V+2`$ boxes per half across, and no routes above row $V$. Take $`V\ge4P`$. Translate the above coordinates by $`(t,V+1+P)`$. The lowest occupied routing row is then at least $`V+1`$. Place the public pair with offsets $`16,17`$ as above in translated box $`(0,3P)`$. Its global row is $`V+1+4P\le2V+1`$. Its box is blank before insertion. The entire original square on the right is within radius $`3P`$ in box indices.

If all nonzero **site charges** agree in sign and at least one exists, set $b$ to their positive-sign bit. Suppose also that every other endpoint of the original graph has label $b$. Write $C$ for the sum of absolute site charges and $E$ for the number of those endpoints. The reflected array reverses both sign and half, so all $`2C`$ inserted votes agree with the graph bit. Every occupied box except the public one is charged, signs agree within each half and the right square covers the neutral public box. The [old copying count](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#the-public-answer-and-its-two-votes) now becomes

```math
 T=(2^h-1)E+2C+2,\qquad |V_1-V_0|=T-2.
```

No identification of a charged site or a successful certificate is used in printing. This construction works for any distribution of charges over rows and columns.

## Replay

[tiles.py](tiles.py) uses the [pinned routing audit](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and the field functions in [currents.py](currents.py). It checks the labels of the 25 tile states and the two-box inlet once, reusing those physical counts at every occurrence. It verifies port compatibility and every resulting end tile on 2,500 local configurations at capacity two, including both parities of each index. It also checks 689 mirrored arrays with 10,488 crossings and 5,472 full faces before the graph and public pair. Of these, 540 have one nonempty sign class. The mixed and zero controls check only incidence and counts.

The planted test uses capacity four, small heights and one, two or five arrays. It verifies 24 instances with 1,096 crossings and 200 full faces including the public pairs. This is a finite test of the layout, independent of the larger parameters of the probability bound. General incidence, random access and size are hand arguments.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.py
```
