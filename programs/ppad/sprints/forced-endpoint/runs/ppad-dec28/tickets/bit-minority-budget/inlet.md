# A guaranteed exception, even at a fixed address

Use the [signed grid with three unlisted ports](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#problem-and-comparison). The right charge is $d$ and the bit is $`[d\gt0]`$. Each nonzero charge has the sign of its half. Every box with a full face has nonzero charge. Now **at most one box on the board** may have a mixed triple of actual ports. Count the exterior edge. An unoccupied box with one entrance and one exit is legal. It does not use the budget.

If a mixed triple is guaranteed to exist, the supplied problem is equivalent by deterministic polynomial-time many-one reductions to **one uniquely active tagged word**, denoted by $U$. This holds with or without the exceptional address. It also holds with a face required in that box, or with a face required elsewhere and any prescribed count from one through three there. In the first case the supplied count can only be three.

## The unique description

A word gives a box address and three strictly increasing perimeter positions. Require canonical widths, valid ranges and actual ports with both directions represented. There is precisely one such word. Its tag is the right-half bit XOR the indicator of more exits than entrances. Interior edges cancel. The net sign of this box is the sign of its half total. Those totals are $1-d,d$, so this tag is the required bit by integrality. Coverage guarantees that every full triangle supplied as data lies in some charged box. There is no need for it to lie in the exceptional one.

Guessing the address costs two binary indices even if the number of boxes is exponential. At most six vertex labels are tested. With $a$ the bit length of $2W$ and $g$ binary labelling gates, $`O(a^2+g)`$ gates suffice for the port circuit by schoolbook coordinate operations and label evaluation. This produces the circuit for a **unique witness**, without computing the witness. If the box is merely optional the same test has zero or one accepting word. No zero test is supplied.

Independently of the existence promise, if the exact positive port count $c$ of the supplied box is given, guess its $c$ positions in strictly increasing order and use their net vote. This is again unique. Even supplied parity forces $c=2$. If $c=3$ is promised, a pure triple and a mixed triple are both handled.

## One location in both cases

The reverse direction must force a mixed triple on **both** bit values. Let $B=2^n$ be the size of the word space of $U$. Take $S=36B$, $t=2$, $W=2S$, radius zero and the southwest to northeast diagonal throughout. Start with background $2$ except for the prescribed exterior $01$ at $`(W-1,0),(W,0)`$. Put $0,1$ on the southwest and northeast corners of the cell at $`(W-S/2,S/2)`$, giving a detached pair of full triangles of signs $-1,+1$. Supply its lower triangle $021$ with odd parity. Let $X,Y$ be the left and right boxes meeting the seam in the bottom row. The exterior port enters $X$.

At the unique active word $i$ put $y=8i+4$. Use these rules based on its tag.

* **One.** Place upward $10$ edges on the seam at lower heights $y,y+4$. Each gives one negative left and one positive right face. The two edges are separated by background.
* **Zero.** Put $0$ at $P=(W,y)$ and $1$ at its north, northeast, east and south neighbors. Keep its west and southwest neighbors $2$. The two consecutive seam ports have opposite signs. Around $P$ the six neighbors starting east and going counterclockwise read $111221$. Exactly the transitions between one and two give full faces. Both are west of the seam, with opposite signs. There is no other nearby zero, so $Y$ has no full face.

These are adaptations of the [two exits](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) and the [one-sided cancelling pair](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#one-genuinely-hidden-cancelling-pair). Here the pair lies next to the inlet box on the seam itself. It is separated from the bottom since $y-1\ge3$, and the last used height is at most $8B+1\lt S$. Neither pattern meets the detached diagonal.

| Tag | $X$ entrances, exits | $Y$ entrances, exits | Charges $X,Y$ | Full counts $X,Y$ |
|---|---|---|---|---|
| Zero | $2,1$ | $1,1$ | $1,0$ | $5,0$ |
| One | $1,2$ | $2,0$ | $-1,2$ | $5,2$ |

Thus $X$ is the unique mixed box at the **same known address**. Ignoring the exterior would destroy this conclusion. All occupied boxes have nonzero charge, the total is one and the threshold is the tag. The supplied address, parity, exact count three and detached component all agree.

For a supplied face **outside** $X$ use the same diagonal rule translated up by $S$ in the top left seam box. Supply that lower triangle instead. For fixed $c$ from one through three insert the slots $p=ci+j$ for $0\le j\lt c$ in the top row. At each lower height $S+4p+2$ on the seam put upward colours $`(z,1-z)`$, where $z$ is the active tag. The added boxes have $c$ ports each, all of a single sign per box, and charges $`-(2z-1)c,(2z-1)c`$ respectively. They agree with the half signs and contribute zero total. The last slot ends below $S+12B$, and the new diagonal cannot touch it. Print the appropriate parity or count. This also supplies a converse for known-count controls in the optional family.

Each vertex determines constantly many candidate words by offset, shift, range check and division by fixed $c$. The four-neighbor rule can be checked by undoing each possible offset. No step locates the active word by searching. With $f$ gates on the source activity and tag circuit, the cost is $O(n+f+1)$ gates and $`O((n+f+1)\log(n+f+2))`$ bits with all header fields and wire indices.

## What the unique witness does and does not pay for

Even when the mixed address and exact count three are known, deterministic decision from vertex-label access can cost $`\Omega(S)`$ queries. In the bottom-only construction, the sets of possible changed vertices for different $i$ are disjoint. Indeed their vertical ranges go from $8i+3$ to $8i+9$. Simulate on the common background, including the inlet and the fixed detached pair. Before $B$ sets are touched there is an untouched index admitting either tag, preserving all answers so far. This argument includes setup and does not require correctness on the background. Scanning the known perimeter suffices. With the supplied face elsewhere one may scan its perimeter instead. In the printed model a circuit evaluation can depend on the entire description.

One can add arbitrarily many separated interior cancelling pairs, within the area budget, to $X$. For instance for $0\le j\lt B$ put additional diagonals in cells with southwest coordinates

```math
\left(W-5-4(j\bmod D),\,4+4\lfloor j/D\rfloor\right),\qquad D=\lfloor S/8\rfloor-2 .
```

Here $D\ge B$, so only the first row is needed. The cells are at least five columns from the seam and clear of the supplied pair, exterior and one another. Every such pair adds two faces with no perimeter change. The [earlier graph with subset copies](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port) has at least $5+2B$ initially wrong answers from this **one** box, one for each face paired with the singleton minority port. They all use the same opposing pair as correction. This is exponential in $n$ on small unique-word circuits. These are counts for that particular construction. On the guaranteed problem the unique tagged circuit gives a graph with a single answer and at most one successful correction in total. Use the source edge $00\to01$, loops elsewhere and flip just the blue answer if the unique active word is tagged one.

## Finite test

Run `python3 -B inlet.py` here. [The check](inlet.py) uses [the earlier face sign and perimeter routines](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/boundaries.py). It checks all actual edges on every box perimeter and both triangles in every cell incident to a nonbackground vertex. All other cells are constant. At $B=1,2,4,8$ it includes all active words, both tags, the four choices of supplying below or above with counts one through three above, with or without $B$ added pairs, and optional blank controls. It checks $248$ layouts, $3934$ full faces and $120$ neutral right boxes with opposite ports. The $2560$ singleton minority copies counted over these layouts all come from the single exceptional box of their respective boards.
