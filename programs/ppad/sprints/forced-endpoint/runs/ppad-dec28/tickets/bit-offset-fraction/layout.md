# A connection whose turns must be observed

Each logical site is a **box** of the [earlier routing](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#a-block-with-four-signed-port-counts). We stretch the spacing between these sites while keeping every physical box at side $`S=36`$. Neither the prescribed exterior labels nor the southwest-to-northeast diagonals change. Coordinates in this note count boxes, except explicit vertex offsets.

Use [the parameters](storage.md) $`j,n,m,L,a,A,H,q`$. Define the pitch $`U=8LA`$. Each logical site has one square of $U$ by $U$ physical boxes. All such squares are disjoint. In each put a central square of side $`4A`$ starting at local coordinates $`(U/2,U/2)`$. Choose a hub in its first $A$ columns and first $A$ rows. The hub is one physical box. Give it the logical state of the original site, including all four signed port incidences. From the hub run straight to the boundary of the central square on each used side. Unused sides have no track. A box in the central square is blank unless it shares a row or column with the hub.

## Corridors

Link the two central squares at each horizontally neighboring pair by a corridor. It occupies their common $`4A`$ rows in the gap of width $`U-4A`$. Use the analogous vertical corridors. These rectangles have disjoint interiors and disjoint sets of boxes. A horizontal corridor requires a gap column and a central row, whereas a vertical corridor requires a central column and a gap row. Leave the remaining boxes blank.

Describe a horizontal corridor with the axial coordinate $x$ measured from its first gap column and the transverse coordinate $y$ from the bottom of the two central squares. Write $`G=U-4A`$. The two hub rows are $`Y_0,Y_{L+1}`$ in $`[0,A)`$. For this connection take the first $`2L+1`$ words of $a$ bits each from a table entry. Apply bitwise XOR with the same $a$-bit displacement to each word, giving $`Z_1,\ldots,Z_{2L+1}`$ as integers from zero through $`A-1`$. The following coordinates are public translations of the individual words.

```math
 \begin{aligned}
 X_i&=(i-1)A+Z_{2i-1} && (1\le i\le L+1),\\[0pt]
 Y_i&=(1+(i\bmod2))A+Z_{2i} && (1\le i\le L).
 \end{aligned}
```

Starting at $`(-1,Y_0)`$, move horizontally to $`(X_1,Y_0)`$ and vertically to $`(X_1,Y_1)`$. Continue by alternating moves until reaching $`(X_{L+1},Y_{L+1})`$. End at $`(G,Y_{L+1})`$. The two outlying boxes are already in the central squares. The axial coordinates strictly increase between successive vertical steps, with the last strictly below $G$. Consecutive transverse levels are different by the choice of bands. This gives a simple path with no shared segment or self-crossing. At an edge with nonzero current direct the path according to that current. At an unused edge the entire corridor is blank. For a vertical corridor exchange the coordinate names, retaining the physical tile rule for its actual sides.

Every non-hub track box uses the [two-port transit](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement) with zero full faces. Ports use offsets $`17,18`$ and agree on shared sides. In particular boxes adjacent by chance do not connect unless the facing ports are present. A crossing inside a hub uses the original constant tile. Empty boxes are all $2$. Each logical terminal is the only full face of its hub, with the prescribed sign. Neither stretching nor any value of a stored word introduces a cancelling pair.

**Local dependence.** The alternating sequence of segment coordinates is

```math
 Y_0,\ X_1,\ Y_1,\ \ldots,\ Y_L,\ X_{L+1},\ Y_{L+1}.
```

A query at one physical box in the corridor is blank unless its transverse coordinate equals a listed level or its axial coordinate equals a listed bend column. For each matching coordinate its immediate neighbors give the segment limits and direction, with fixed limits at the two ends. Test the two incident unit steps separately. The union of the matching segments gives the exact port state, including both steps at a bend. This description works when several transverse levels coincide. For a vertex shared among boxes fix one incident box by a public tie rule. Its local tile determines the label. The test can mark even matches on unused or out-of-range segments. No observer is given this extra information in the actual transcript.

For the gate cost there is no need to enumerate the product of lengths and widths. After the [table lookup](storage.md#table-lookup-with-variable-wires) all words of one selected entry are available. Even comparing to **every** segment takes $`O(Lj)=o(n)`$ binary gates by parallel word comparisons and one OR for each of four ports. The orientation or absence of the logical edge is available from either one of its two endpoint states.

## What stays public and what varies

Use the [two current fields](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#fields) with

```math
 \begin{aligned}
 Q&=4m,\quad K=32Q^2,\quad B=8K,\quad D=8B=2^{15}m^2,\\[0pt]
 t&=2^n,\quad R=2^{j^2},\quad r=R/(2DU),\quad J=t/(2R).
 \end{aligned}
```

These are integers for large $j$, since $`2DU=2^{19} n^{69/4}`$. Then $`r^2\ge8Q(2Q+1)^2`$. Each field has $`2r`$ by $r$ current sites, each with a $D$ by $D$ block of logical sites. The four edge values at a current site suffice for the state of **any one** of its logical sites by the [rank and track rule](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#a-block-with-four-signed-port-counts). Each current has magnitude at most $`4K+1\le B`$. Use one instance of the first field and $`J-1`$ translated copies of the second. **All repetitions of the second are identical**, including every random position. The addresses of logical sites and neighboring pairs include the type and exclude the repetition index.

For each type the logical rectangle starts at physical box

```math
 (t-DrU,\ 2+\ell R),\qquad 0\le \ell\lt J,
```

using type one for $`\ell=0`$, type two otherwise. It has height $`DrU=R/2`$ and width $R$. Its logical columns on each side remain entirely in their original literal half. Different rectangles are separated by blank rows. Exterior stubs are absent except for the inlet of the first type. Use the [same bottom inlet and public pair](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#hidden-positions-on-the-fixed-board). The inlet starts with the rectangle on physical boxes $`(t-1,0),(t,0)`$ whose only bottom binary labels are $`0,1`$ at vertices $`(36t-1,0),(36t,0)`$. From its top port turn left in row one, then north at the physical hub column of the incoming logical site. This column lies in the logical square starting at $`t-DU+U`$. The vertical extension meets the hub in its bottom-row central square without passing any other hub or corridor. We may expose that hub from the outset. The two faces of the public pair are in physical box $`(t+2,0)`$, from local vertex offsets $`(16,16),(17,17)`$ marked $`0,1`$. Supply the lower face for either answer.

The first current array contributes two positive faces in half $b$ and one negative in the other half. Each later array contributes one of each with the same assignment of signs. This follows by summing each block's inward ports, pairing opposite ports and using one hub per excess port. All these faces vote for $b$. The pair contributes one vote either way, in a neutral box. Thus

```math
 T=2J+3,\qquad V_b=2J+2,\qquad V_{1-b}=1,
 \qquad \mu=1-\frac{2}{2J+3}.
```

Every occupied box is charged except the public box. A right terminal in the first copy is within $R$ of it in box indices. All other occupied boxes cover themselves. Since $`\log J=n-j^2-1`$, the deficit is below $`2^{-N^\alpha}`$ for each fixed $`0\lt\alpha\lt1`$ once $`N=\Theta(nj)`$ and $j$ is sufficiently large. Exact unanimity is outside this example. The arbitrary supplied face promise allows this particular public choice, even when its vote is wrong.

## Seeds and address cost

Every possible hub gets two random $a$-bit offsets. Every possible neighboring edge gets a random table index in $`[0,H)`$ and an independent random $a$-bit displacement. These choices are independent for any $`16m`$ **keys**, counting hubs and edges together. They are independent of the current data and the raw table. To implement this, inject the keys into a binary field of dimension $`s=8j^2+8`$. Use padded logical coordinates, type and a flag for hub, east or north. The field also has enough output bits to extract either pair of variables. Take independent uniform coefficients of one polynomial of degree below $`16m`$. Interpolation on any distinct set of at most $`16m`$ points gives the asserted independence. In a computation that selects new keys based on earlier evaluations, the same guarantee holds up to that limit, by fixing each transcript. This does **not** permit conditioning on failures at arbitrarily many other keys.

Use separate coefficients for the [current heights and the two modes](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/print.md#small-descriptions-realizing-the-current-transcripts), of degree below $`2Q`$ over a field of dimension $`2j^2+5`$. The given dimension fits the smaller $r$ and the same height ranges. In the source distribution the touched heights are independent uniform integers in $`[K,2K)`$. Every opposite transcript allowed by the current comparison can be extended using the second mode, since at most $`2Q`$ interior heights are specified and each can take any value in $`[0,4K)`$. Include both sets of coefficients, the bit, mode and hidden address in the $`O(mj^2)`$ control bits. The control output and the raw table occupy disjoint printed indices. The resulting logical tile and corridor geometry is well defined everywhere, under both modes.

Horner evaluation at a constant number of positions costs $`O(mj^4)=o(n)`$ gates. The long fields for the board require $`O(n)`$ gates for constant division by 36, subtraction, addition, comparison and interval checks. The power-of-two quantities $`U,D,R`$ give shifts, including for repetition and block selection. The remaining coordinates have $`O(j^2)`$ bits. Label calculation uses only constantly many logical sites, corridors and type evaluations. The full circuit cost including lookup and control is $`O(n)`$ gates. We charge all binary indices in the final count.

## Finite controls

[routes.py](routes.py) checks both axes of the corridor by comparing single-box queries to an independently drawn path. It also stretches small current arrays with the [pinned tile routines](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.py), checking port incidence, charged boxes, signs, coverage and population. These tests use smaller geometry than the probability estimates.
