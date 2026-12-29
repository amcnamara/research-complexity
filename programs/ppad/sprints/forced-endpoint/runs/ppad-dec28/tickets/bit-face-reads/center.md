# A signed triangular placement with costly exact face addresses

**SYMMETRY · candidate for [alternative and structure](../../../../../../OBLIGATIONS.md).** There is a fixed filling rule on the [diagonal grid](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md) with exactly one signed full triangle per noninitial endpoint. On the explicit overlapping unary family, a fixed polynomial-width deterministic scan for all full-face addresses must reread $`\Omega_{a,b}(m)`$ distinct coordinates, even with polynomial zero padding and arbitrary whole-cube changes of names of fixed forward and inverse locality $a,b$. Here $m$ is the original vertex length. The natural face address has $`2(m+6)+1`$ bits. A constant-width schedule at identity has $`O(m)`$ total repeats, and the best leading count there is half the number of vertices on one shore.

The construction changes only the interiors of tiles with one active side. In particular the grid, exterior labels, routing, signs, bijection and half convention are unchanged. The position inside the tile now conveys no information about the side or sign. This last property matters for transferring a label bound.

## Data and cost

Use the [mutual-edge convention](../../../../../../CONTROL.md) with source zero, $`P(0)=0`$, $`S(0)\ne0`$, $`P(S(0))=0`$. The signed value of an endpoint is indegree minus outdegree. Source zero is excluded. Put $`N=2^{m-1}`$, so a vertex $v$ is an integer in $`[0,2N)`$. Blue means $`v\lt N`$. Use the lattice triangle

```math
x,y\ge0,\qquad x+y\le L=128N,\qquad A=48N .
```

Split unit squares by the northwest-to-southeast diagonal and include the lower half squares along the hypotenuse. On the base use label one for $`x\le A+7`$ and two afterwards. All remaining exterior vertices have label zero. Read a full triangle's labels counterclockwise. Cyclic order $`0,1,2`$ means positive, the reverse negative. Its half is given by $`[X\ge L/2]`$, where $X$ is its least horizontal coordinate.

The address is $`(X,Y,o)`$, the two least coordinates in $`m+6`$ bits each and the lower or upper selector $`o=0,1`$. The lower triangle consists of the southwest, southeast and northwest vertices of that square. Reject codes outside the triangulation and all nonfull codes. The selector is a geometric bit. The sign is computed from the labels. Initially **no label, sign, route, face list or oracle** is supplied with the address.

The labelling circuit, dimensions, all wiring and any relabelling tables are available in full when designing the scan. They can be arbitrary instance-dependent advice. During a scan the only data about the proposed word come from the charged reads. Allow $h$ extra zeros followed by a bijection $H$ of the entire enlarged cube of $`d=2(m+6)+1+h`$ bits fixing zero and preserving the half bit. Its forward and inverse rows read at most $a,b$ names respectively. Require exact recognition of the images of full faces with zero padding on **all** words, including inconsistent copies. The lower bound also works without the two preservation conditions. Use a single predetermined sequence, one input name per step, with at most $w$ states at each step. Count distinct repeated names $D$ and total extra reads $`R=\sum_j(t_j-1)_+`$ for multiplicities $`t_j`$, including copies, selector and padding.

## Boundary and routes

Keep the [original tile words and exterior](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid). Tile $`(i,j)`$ has southwest corner $`(A+16i,1+16j)`$ and side 16, for $`0\le i,j\lt2N`$. Its furthest possible corner has coordinate sum at most $`112N+1\lt L`$. Assign $v$ to $`(v,v)`$. Ignore loops. Route each mutual edge $`u\to v`$ horizontally in row $u$ to column $v$, then vertically to its head. Add one bottom entry at tile $`(0,0)`$.

Use $`+1`$ on an entering side, $`-1`$ on a leaving side, zero otherwise. For clarity, if $p$ is the mutual predecessor of $i$ or $i$ itself when absent, and $z$ the mutual successor of $j$ or $j$ itself when absent, put

```math
c(u,v,k)=[u\le k\lt v]-[v\le k\lt u] .
```

In bottom, right, top, left order the tile word is

```math
\big(c(p,i,j-1)+[i=j=0],\ -c(j,z,i),\ -c(p,i,j),\ c(j,z,i-1)\big).
```

Each side has at most one crossing. Off the diagonal every visit is balanced, including at crossings. On the diagonal only a departure and an arrival are possible, and the extra entry balances the source. Thus every word has sum zero or has a single active side. The latter occur exactly at the noninitial endpoints, with the right sign. This counts all components.

On an active side mark the two positions of increasing Cartesian offsets 7 and 8. Along the counterclockwise traversal of that tile their labels in traversal order are one then two for entry, and two then one for exit. Put zero elsewhere on the rim. Neighbouring tiles reverse sign and traversal together. Keep the previous balanced filling and the zero exterior above the base strip. In the strip the change in base labels lines up exactly with the bottom entry. Squares to the left lack label two, squares to the right lack one and the square across the change lacks zero. No additional full triangle occurs.

## Route the last crossing to a fixed triangle

Divide both axes of a one-sided tile at $`0,5,11,16`$. Index the resulting nine rectangles by column and row from zero. For a positive side the following list gives a route of rectangles, in order, ending at the centre.

| Outer side | Rectangles |
|---|---|
| Bottom | $`(1,0),(1,1)`$ |
| Right | $`(2,1),(2,0),(1,0),(1,1)`$ |
| Top | $`(1,2),(0,2),(0,1),(0,0),(1,0),(1,1)`$ |
| Left | $`(0,1),(0,0),(1,0),(1,1)`$ |

The first receives the prescribed crossing. Put an exit and entry at each successive shared side. On these small rectangles use Cartesian offsets 2 and 3 along each side, with the same sign convention. In particular the outer marks on the middle segment are still at 7 and 8. Rectangles off the route are zero. For negative sign swap labels one and two throughout the positive table. This preserves all equalities and reverses orientation.

**Balanced rectangles.** Traverse the rim from the southwest corner. Lift the values modulo three to integer heights starting at zero, always taking steps of size at most one. A port of sign $`\sigma`$ contributes three steps of that sign. The lift closes and has range at most three for a routed rectangle and at most six for a full balanced tile. It is 1-Lipschitz for maximum-coordinate distance. On a single side this is the step bound, and opposite sides are farther apart than the range. For adjacent small sides, distances below three put both vertices within two of the shared corner. Only the last of those two steps can change height, giving a difference at most two, and at distance one no step changes height. For the 16-square, distances below six keep both values at the corner height.

Use the [clipped extension](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile) for rim heights $h_q$ on rim $Q$,

```math
h(z)=\min\left(\max_{q\in Q}h_q,\ \min_{q\in Q}(h_q+\|z-q\|_\infty)\right).
```

The rim distances give equality at prescribed vertices. Taking a minimum preserves the Lipschitz bound. Reducing modulo three now gives at most two labels in each unit square. Thus no balanced rectangle contributes a full triangle.

**Centre.** Its sole active side is the bottom. Make every interior vertex zero. Only a triangle containing both marks can be full, so exactly the lower triangle at relative square $`(7,5)`$ is full. Its counterclockwise labels are $`1,2,0`$ for positive sign and $`2,1,0`$ for negative sign. The seams agree, and no elementary triangle crosses a seam in its interior.

We have therefore obtained the exact bijection, including mixed valid-source instances,

```math
\Phi(v)=(A+16v+7,\ 16v+6,\ 0),\qquad
v=\lfloor(X-A)/16\rfloor=\lfloor Y/16\rfloor .
\qquad (1)
```

The half test is literally $`[v\ge N]`$. Every sign is preserved and the total signed count is one. Only final witness placement in a one-sided tile has changed. Signed endpoint correspondence itself is prior work, including [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28).

## The address bound

Take the [overlapping unary family](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#the-unary-pair). A connected bipartite graph has $n$ vertices per shore, degrees two or three, an alternating cycle and $`\lceil n/2\rceil`$ disjoint chords. There are $`M=2n+\lceil n/2\rceil`$ edges and $`m=M+1`$ vertex bits. Write $`r_i=[i=1]`$. In the two blue layers the raw edge bits are

```math
A(u)_{ij}=r_i\oplus u_i,\qquad B(v)_{ij}=r_i\oplus v_j .
```

Here $`A(u)`$ denotes the left word, distinct from the base offset $A$. Choose one incident edge $`\pi_i`$ for each left vertex. For each right vertex choose an incident edge $`\rho_j`$ whose left end differs from one. The unary outputs are $`S(x)_{ij}=r_i\oplus x_{\pi_j}`$ and $`P(x)_{ij}=x_{\rho_i}`$, both setting colour zero. The composition fixed sets are precisely the two layers. The arrows run from $`A(u)`$ to $`B(u\oplus r)`$, and conversely $P$ recovers $`A(u)`$. Indeed $`A(u)_{\pi_j}=r_j\oplus u_j`$ and $`B(v)_{\rho_i}=v_i`$. The first arrow reaches the common word $`B(0)`$. The two constant labellings are common words. The source $`A(r)=0`$ is left-only. Thus the exact nonzero endpoint set $F$ is the symmetric difference with zero removed, of size $`2^{n+1}-5`$. There are $`2^n-3`$ negatives and $`2^n-2`$ positives.

For each old blue word, (1) is **two literal copies** of the $M$ edge bits plus fixed bits. Indeed, above its four low bits, $X$ holds $`3N+v`$, the three-bit prefix 011 followed by the $M$ bits of $v$. The corresponding prefix of $Y$ is 000. Both copies cost reads and they must agree. On the full set of old words the three-bit horizontal prefix is 011 or 100 according to the colour. This also gives a whole-cube extension by a permutation of names, XORing payload and colour into zero slots, and complementing fixed slots. No extra words are accepted by the extension.

In particular after padding and $H$, each output on the old layers depends on at most $a$ old edge names. An old edge is recoverable from at most $b$ new names by decoding its $X$ copy. The encoded image of the old source need not be the zero word for the [marked product bound](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads). That lemma uses recovery on allowed images, with exact rejection outside. Its common forward and recovery tables apply to both layers here.

For the [graph scales](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md), let $`B_0`$ grow so every set of at most $`aB_0`$ edges contains a forest retaining at least a $`1-1/(64ab)`$ fraction. Then for a constant $`c_{a,b}\gt0`$ and all sufficiently large $n$,

```math
c_{a,b}n\le D+\frac{bM}{B_0}\log_2 w
\le R+\frac{bM}{B_0}\log_2 w .
\qquad (2)
```

Here is the [schedule argument](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/rereads.md#a-quantitative-transfer) with the enlarged address charged. Append ignored reads of skipped coordinates once. Mark the at most $`bM`$ names used for old edge recovery. Split the read sequence after each $`B_0`$ new marks, attaching the trailing reads to the last group. Give each coordinate to the block of its first occurrence. Record the states at the internal boundaries and the joint values of all names used outside their first block. A product taking the coordinates owned by each block from any accepted word of one record class is accepted. All rereads agree and every block reproduces its prescribed transition. This covers the image by at most $`2^D w^{bM/B_0}`$ products. Each part has at most $`B_0`$ marks. The marked product bound requires at least $`2^{c_{a,b}n}`$ products, proving (2).

The polynomial-time construction allows $`B_0=\lfloor n^{1/(512ab)}/a\rfloor`$, and the existence construction allows $`B_0=\lfloor\lambda n/(2a)\rfloor`$ for a positive constant $`\lambda`$. Thus sublinear distinct rereads force the respective widths $`2^{\Omega_{a,b}(m^{1/(512ab)})}`$ and $`2^{\Omega_{a,b}(m)}`$. At polynomial width and polynomial padding, $`D=\Omega_{a,b}(m)`$ even if almost every read beyond the first lands on a small group of flags.

### Upper costs and a more precise count

At identity use the [cycle schedule](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/rereads.md#width-scales-and-upper-bounds). Traverse the cycle, checking equality of the incident bits after removing offsets, with one accumulated flag per shore. Read each chord at each end and retain the first cycle bit for closure. Take exclusive OR of the two tests and require a nonzero word. Verify a second copy beside each first read and check all fixed bits, using one inspection per additional coordinate. This uses $`R=M-2n`$ repeats and constant width. By the [arbitrary-copy bound](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/aliases.md), every polynomial-width schedule at identity needs at least $`M-2n-O(n\log\log n/\log n)`$ repeats on the printable graph. Thus the minimum leading term is $`\lceil n/2\rceil`$. For any given $H$ evaluate each requested coordinate by its inverse row. This takes $`O_b(d)`$ reads and constant width.

More precisely the [essential support characterization](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/supports.md) applies to the two actual encoded address layers. For each output take its essential old left labels and essential old right labels separately, treating the shores as disjoint. Let $`G_s`$ be the minimum number of bags of at most $s$ labels containing every such support in some bag. For $`s=\lfloor\log_2 w\rfloor`$ above a constant and at most a sufficiently small multiple of $`B_0`$, optimal total repeats are $`\Theta_{a,b}(sG_s)`$. Indeed the interval argument uses just uniqueness of words given the decoder marks, at most three exceptions per layer and bounded forward supports. Conversely candidate labels from incident decoded edges let one test both whole layers by comparing every supplied coordinate to its predicted bit. Exclude the **known image of the source** with one additional running equality flag, since a face address need not be zero at that image. This accounts for the only change to that argument.

## Costs and verification

Computing the four ports, locating a tile, evaluating the constant table and handling the exterior take $`O(m)`$ bounded fan-in gates and $`O(m\log(m+1))`$ printed bits for these unary descriptions. For general circuits of total gate count $g$ use $`O(g+m)`$ gates, including a constant number of copies for mutuality. Shifts, comparisons, clamping at tile edges and the boundary rule have linear cost. Encoding or decoding (1) uses $`O(m)`$ bit operations. Given a face, three calls to the labeller test fullness and recover the sign. Printing both directions of the change of names costs $`O_{a,b}(d\log(d+1))`$ bits. A fixed schedule with explicit transitions costs $`O((d+R)(\log(d+1)+w\log(w+1)))`$ bits. None of this prints the exponential grid.

[Patch.lean](Patch.lean) checks the four positive-side tables and their sign reversals as bit masks, and proves the projection and half arithmetic. Bit $`x+17y`$ represents the lattice vertex $`(x,y)`$. The two masks for labels one and two are disjoint and in range, with the prescribed rim. Shifts by $`0,1,17`$ and $`18,17,1`$ align the two counterclockwise triples at each cell. The site mask excludes the top row and rightmost column. The only positive hit is bit 92 for the lower triangle and there is no negative hit. Swapping the masks reverses sign. [tiles.py](tiles.py) independently constructs the rectangles by the lift formula, compares the eight masks, and checks all 27 allowed words and 534 compatible ordered seams for each filling. The interpretation of masks, routing and width arguments remain by hand, including the cited graph lemmas. There is no independent review credit. On Lean 4.19.0 `all_four` reports `propext`, and `project` also reports `Classical.choice` and `Quot.sound`.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads
python3 -B "$p/tiles.py"
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Patch.lean")
node graph/github_math.cjs "$p/center.md"
```

All full faces of the hard family lie on the left, so the description's common half is constant. The resource lower bound concerns recognizing arbitrary proposed addresses. It gives no necessity result for an unrestricted separator.
