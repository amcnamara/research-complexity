# What a trusted annulus reveals about a proposed face

**SYMMETRY · candidate for [structure and alternative](../../../../../../OBLIGATIONS.md).** On the spaced example of [bit-face-reads](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md), an exact promise about neighbouring labels changes the answer. Measure distance from the lower corner of the proposed square in the maximum norm, omit the three proposed vertices, and supply every label at distances $`r\lt t\le R`$. With $`R\ge2`$ and $`0\le r\lt R`$ there is a constant-width read-once test up to exclusion radius eight on the original rim. At **nine** the raw address and trusted labels require linearly many distinct repeats at polynomial width. This transition is at **seventeen** for the centred filling on the same graph, when the outer radius is large enough. For an empty annulus both fillings require linear repeats in raw names.

The easy tests survive every bounded-locality relabelling of the promised word. The hard statement survives every such change if there are only sublinearly many trusted extra bits and no absolute coordinate copies. With more trusted data the choice of names matters. The arguments concern membership of a proposed triangle on one family, with no necessity claim for computing a common colour.

## Exact data and cost convention

Let $m$ be the number of bits per vertex, $`N=2^{m-1}`$, $`A=48N`$, $`L=128N`$. Use the integer triangle $`x,y\ge0`$, $`x+y\le L`$, with unit cells and northwest-to-southeast diagonals, including lower half squares along the sloping edge. The initial base label is one through $`A+7`$ inclusive, then two. The remainder of the boundary above the base has label zero. Use address $`(X,Y,o)`$ with two unsigned coordinates of $`m+6`$ bits each and the geometric selector. The first letter of the word is the high bit of $X$, literally $`[X\ge L/2]`$. At selector zero the ordered vertices relative to $`(X,Y)`$ are $`(0,0),(1,0),(0,1)`$, at one they are $`(1,1),(0,1),(1,0)`$. A full triangle has all three labels and has positive sign for cyclic order $`0,1,2`$, negative otherwise.

The basic promise is a legal triangle address with **correct** supplied data. Outside the board use a separate symbol. Use two bits per label, encoding zero as 00 and the outside symbol as 11. Positions have fixed offsets, so no site address need be included. Withhold the three triangle labels at every radius. For a fixed layout one may give a fixed blank 00 in the slots removed for the three vertices, or omit them and pad the shorter orientation list with blanks. Count all such slots. The integer radii satisfy $`0\le r\le R`$ with $R$ polynomially bounded in $m$. A list of legal offsets, the circuit, the instance and the radius are public before designing the scan. No sign, membership flag or centre labels are supplied. No correctness requirement is made on a lying list. There is no free probe of a computed label.

Take any fixed deterministic sequence of bit names, chosen with all the preceding information. States and transitions can depend on the step. Write $w$ for maximum width, $D$ for the number of distinct names read at least twice and $F$ for total reads beyond the first at each name, summed over names. All names including copies, blanks and helpers are charged. Any skipped bit can also be read once and ignored. Use base-two logs. The default has no added padding. Allow a bijection $H$ on the word cube fixing zero and its first letter with forward and inverse rows on at most $a,b$ inputs respectively, fixed independently of size. The promise and answer are transported together. Tables for both maps cost $`O_{a,b}(d\log(d+1))`$ bits at total length $d$. Explicit transition tables take $`O((d+F)(\log(d+1)+w\log(w+1)))`$ bits. Claims about zero repeats mean a single common order for both orientations, both outputs and all promises at that size.

## The fixed family and the whole set of full faces

Use exactly the [batched proposals](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#local-proposals), with growth parameter $h$ and $`p=h^2`$. To make the dependencies explicit, level $j$ for $`1\le j\le\lfloor h/3\rfloor`$ has $`n_j=2^{h-2j}`$ indices per shore. Use the [printable cycle plus matching](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md#polynomial-time-generation-independently-of-the-two-locality-bounds), with diagonal and cyclic shift edges. The bits $x$ concatenate the edge data. Correct each edge at row $i$ by XOR with $`[i=1]`$. At every vertex compare each other corrected incidence with the diagonal. Group consecutive indices in batches of $`2^j`$, both shores. Write $Q$ for every batch passing on at least one shore, $C$ for every batch passing on both. Connectedness makes $C$ equivalent to corrected constancy separately in each level.

Use the vertex fields $`(c,x,z,g,s,e)`$ of the pinned construction. The first letter $c$ is the colour, $z$ are flags, $g$ is a spacing bit, $s$ has $`p-2`$ bits and $e$ is the last bit. Both proposals copy $`c,x,g,s`$. Put one flag per requirement that $c$ and each spare bit are zero, that each bit of $x$ is zero or $`g=1`$, and for each pair of tests on opposite shores of a batch. Require their OR when $`e=0`$ and their AND otherwise. The successor flips $e$, writing zero on each passing flag and complementing each failing one. The predecessor copies the flags and sends the last bit to zero at one, and at zero to the XOR of the first two diagonal bits of the first level.

Consequently mutuality forces passing and zero flags. Conversely these suffice, since $C$ makes that XOR one. The only possible nontrivial edges are between

```math
T=2^{|z|+p}x+2^{p-1}g,\qquad J=T+1,\qquad g=1\ \text{or}\ x=0.
```

There is a forward edge under $Q$ and a return edge under $C$. At the origin $`P(0)=0`$, $`S(0)=1`$ and $`P(1)=0`$. At $`g=1`$ the pair is regular, with three possible local pictures. They are empty, one-way, or a two-cycle. Even a batch pattern using different shores in different batches is included. These proposals use at most six inputs per row and $`O(\sum_j n_j2^j+h^2)=O(2^h)`$ flags, giving $`m=\Theta(2^h)`$.

Keep the [routing, balanced filling and source entry](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/center.md#boundary-and-routes). A tile for column $i$ and row $j$ starts at $`(A+16i,1+16j)`$. Route horizontally then vertically. At a one-sided tile use either the [rim](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile) or the [centred filling](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/center.md#route-the-last-crossing-to-a-fixed-triangle), fixed throughout the grid. For a regular pair with $`Q\land\neg C`$ the full sites relative to $`(A+16T,16T)`$, including the strip offset in the second coordinate, are as follows.

| Filling | Negative at $T$, triple $`(X_{\rm rel},Y_{\rm rel},o)`$ | Positive at $J$ |
|---|---|---|
| Rim | $`(15,8,1)`$ | $`(23,17,0)`$ |
| Centred | $`(7,6,0)`$ | $`(23,22,0)`$ |

The origin pair has only the indicated $J$ face, because of the balancing bottom entry at zero. These are all full faces. Empty tiles, balanced turns and the base strip have none by the cited fillings. The inverse vertex is $`\lfloor(X-A)/16\rfloor`$, and the half equals its first letter. All these answers are blue. There are genuine no addresses, including opposite orientations, unoccupied squares and all regular two-cycles.

The labeller locates the tile and evaluates a constant number of copies of the two proposals and mutuality checks, comparisons on binary coordinates, and fixed tables. Thus each proposal pair and the general label circuit cost $`O(m\log(m+1))`$ printed bits including wiring, with $`O(m)`$ bounded fan-in gates. The label circuit need not have constant row size in the address. Evaluating all supplied labels separately costs $`O((R+1)^2 m)`$ gates, with a logarithmic wiring factor in the print. The grid itself is implicit.

## Exact shell test

Let $S$ be the union of supplied distances. For the annulus it is the integer interval from $`r+1`$ through $R$. There is another natural convention measuring distance from the nearest of the three proposed vertices. Here is the complete table for either convention. Each entry lists exactly the positive distances having a nonzero one-way label outside the three vertices. At **every** listed distance some permitted site distinguishes the one-way picture from the cycle as well.

| Filling and type | From square corner | From nearest proposed vertex |
|---|---:|---:|
| Rim $T$ | 2–9 | 1–8 |
| Rim $J$ | 1–9 | 1–9 |
| Centred $T$ | 1–17 | 1–16 |
| Centred $J$ | 1–20 | 1–20 |

Call a type visible if $S$ meets its entry. Both types must be visible for the easy test. In particular an annulus consisting of corner distance one alone misses the upper rim type, despite withholding just three specific labels within that shell and its interior.

Here is a finite way to reproduce the table. In the pair square $`[0,32]\times[1,33]`$ place a right exit, a left-to-top turn and a bottom entry at tiles $`(0,0),(1,0),(1,1)`$ respectively. For the cycle also use a left exit at $`(1,1)`$, a right-to-bottom turn at $`(0,1)`$ and a top entry at $`(0,0)`$. In both pictures all other tiles are empty. Build the two lists of points where the one-way value is nonzero and where it differs from the cycle. Remove the three direct labels. Take the union of the distance bits for each list. [patterns.py](patterns.py) reconstructs all four lists for the two fillings from the pinned tile code and compares them with [Rings.lean](Rings.lean). The latter computes the masks in the Lean kernel. Bit $t$ records a corner distance and bit $`32+t`$ a nearest-vertex distance. All distances here are below 32. The first masks give the table. The second cover the indicated intervals, so two sites on the same shell always suffice.

**Why false locations cannot pass.** For each visible type choose two such sites, a nonzero witness and a difference witness, and require their exact one-way values. Require the stated selector and require $`(X-A,Y)`$ to match that type's offsets modulo 128. Indeed every possible pair origin is translated by a multiple of 128 in each direction for sufficiently large $h$. The nonzero witness has relative coordinates $`(u,v)\in[0,32]\times[1,33]`$. Its second coordinate modulo 128 rules out the base. An outside marker cannot equal the required label. Every other nonzero label lies in a translated pair square. Both coordinates inside such a square are uniquely determined by these residues. Thus the proposed face is at the exact displacement of its type in **that same square**. The second witness rules out the cycle. The two types have different residues.

Handle the two candidate sites in the origin pair by comparing the entire supplied word to the two known legal encodings in parallel. Reject the negative candidate there and accept the positive one. No other proposed location near the base can pass the residue and nonzero tests. Conversely every regular yes face displays its two fixed witness labels by the spacing. This argument works even when the other supplied labels are extremely numerous.

After $H$, the constant number of needed bits for both tests use only a constant number of inverse inputs. Take their union and store those bits when reading the word once. Run the two comparisons against the known **encoded** origin words in that same order. This uses constant width for fixed $b$ with no repeats. The comparison also works with additional fully trusted data such as true absolute coordinates or a promised zero suffix, since both exception words remain unique.

## What a boundary sum can decide

For corner distance $`t\ge2`$, none of the three withheld labels lies on the square contour. On a contour inside the board, sum oriented crossings of $`1\to2`$ minus $`2\to1`$ counterclockwise. Interior edges cancel in pairs. A triangle contributes its sign if full and zero otherwise, by its three labels. Hence the sum is the signed count of enclosed full faces. On a regular pair there are no other pairs nearby, for any polynomial outer radius. The last shell with nonzero sum is as follows.

| Filling | About $T$ | About $J$ |
|---|---:|---:|
| Rim | 9 | 8 |
| Centred | 16 | 15 |

These numbers follow by taking the first radius whose closed square contains **all three** vertices of the other full triangle and subtracting one. Thus an original $J$ face at shell nine has zero winding, just like an empty location, while the individual labels distinguish them. This is also a test of the ordering of the two operations, aggregating labels and removing central data.

When both types have an available contour before cancellation, one can use these signed values in place of the two local witnesses. Require the correct sign and the same low residues. Each counted site must lie in a pair square whose origin translation agrees with the predicted one, since the coordinate error is bounded by the contour radius plus the diameter of the two possible sites, less than 128. The other full site cannot be inside at these radii. Exclude the two origin candidates as before, and use a separate outside marker for incomplete contours. This reads a constant number of labels in total. Conversely beyond cancellation even a list of truthful signed totals is the same on occupied and empty regular locations. The hidden argument uses just this coincidence when only these totals are supplied.

The table does not posit a universal cutoff for arbitrary circuits or arbitrary placements. It concerns these fixed regular pairs in a succinct triangle.
