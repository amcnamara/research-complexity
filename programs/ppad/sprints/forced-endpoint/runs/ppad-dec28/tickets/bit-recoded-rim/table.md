# A constant-width scan from any placement meeting 26 comparisons

Use the [signed routing and filling](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) and [truthful rim convention](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell/windows.md#fixed-observations-on-the-rim). This is about recognizing full triangles in that representation. There is no colour promise needed here.

## Inputs and cost

Take a valid-source graph on $m$-bit vertices, $`N=2^{m-1}`$, $`A=48N`$. The board is the integer right triangle of side $`128N`$. Use the real square corner $`(X,Y)`$ with $`m+6`$ bits per field and selector $o$ for the half with vertices at offsets $`(o,o),(1-o,o),(o,1-o)`$. Include the entire address. Number the 72 sites on the maximum-norm shell of radius nine about this corner from zero starting at $`(-9,-9)`$ and going east first, counterclockwise. Bits $`2r,2r+1`$ test labels one and two respectively at site $r$, with both set for outside.

Choose one set $S$ of bit positions for all addresses and selectors. Only the selected true values are appended in index order. There are no centre labels or extra coordinates. Charge the fixed radius and 144-bit selection table in the description. Repeating that metadata in each word adds its full length to $`d=2(m+6)+1+|S|`$ and is harmless. Apply a fixed bijection $H$ of the whole word cube fixing zero and preserving the first bit. Each forward and inverse output reads at most $a$ and $b$ named bits respectively, for constants $a,b$. A position may be used arbitrarily often by these maps.

After seeing the description and change, choose **one** deterministic sequence of physical positions and transitions, the same for every word. Correctness is exact on legal addresses with all supplied observations true. Wrongly labelled words carry no obligation. Allow a width $w$ transition table at each step. With $F$ extra reads beyond first visits, printing order and transitions costs $`O((d+F)(\log(d+1)+w\log(w+1)))`$ bits. For fixed graph locality $K$ the proposal tables, label circuit including the constant shifts, and both changes cost $`O_{K,a,b}(m\log(m+1))`$ bits using [the circuit count](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#cost-and-consequences) and explicit row supports and tables.

## Interior comparisons

Use the rows of [the literal table](Cover.lean), numbered 0 through 25. If $S$ meets every row, there is a constant-width scan without repeats for every graph and every such $H$. Here is the proof.

A tile starts at $`(A+16i,1+16j)`$. Only a single active side on a nonzero diagonal tile gives a full triangle. The four possible triples of corner offsets and selector in bottom, right, top, left order $`(B,R,T,L)`$ are

```math
(7,0,0),\quad (15,7,1),\quad (7,15,1),\quad (0,7,0).
```

The signs in that order are $`+,-,+,-`$. Handle $`N=1`$ by a finite table. For $`N\ge2`$ require one of these triples $`(u,v,o)`$ and

```math
X=A+16i+u,\quad Y=1+16j+v,\quad i\equiv j\pmod4,\quad
48N\le X\lt 80N,\quad 0\le Y\lt 40N.
```

The low six and top four bits of each field and the selector suffice, including the carry for $T$. Every full address passes. The entire shell clears the left boundary and hypotenuse since $`X+Y\le120N-2`$.

For $`Y\ge9`$ these residues force $`Y\ge16`$ and $`j\ge0`$. Use the [three by three enumeration](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell/windows.md#a-test-on-the-positions-alone) with empty tiles beyond the array. The fictitious edge $`-1\to0`$ gives the source its bottom entry. Its horizontal part is below this shell. Seams agree by the filling rule. For $`i=j`$ the 1,298 patterns come from picking a partial matching of nonloop local turns, then absent or either remote end for each unmatched row and column. For $`i\ne j`$ the three-index intervals have a gap since $`|i-j|\ge4`$. Allow every local turn. An unmatched row can only pass through toward the far side from its start, or be absent. Similarly an unmatched column can only pass through from the far side relative to its end, or be absent. This gives $`2^6+9\cdot2^4+18\cdot2^2+6=286`$ patterns per order, all negative for membership. As in [the earlier sixteen-bit example](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell/exchange.md#why-sixteen-bits-tolerate-changes-of-names), a separation of five represents every such gap.

For each type form the full 144-bit words for these patterns. A yes word comes from the specified side alone at the middle. Take all bitwise differences between a yes and a no for the same type.

| Type | Distinct yes words | Distinct differences |
|---|---:|---:|
| $B$ | 9 | 461 |
| $R$ | 6 | 280 |
| $T$ | 6 | 280 |
| $L$ | 9 | 461 |

The inclusion-minimal supports in the union are exactly the 26 rows. [The enumeration](cover.py) computes them, checks every difference contains a row and compares the result with the Lean data. Thus looking up the projected yes words suffices on this region.

## Bottom boundary without comparing long coordinates

For $`Y\lt9`$ the possible heights in type order are $`1,8,0,8`$. All are no cases. For $B$ and $T$ every yes word misses a whole row of ones among positions forced on by outside markers. For $R$ and $L$ that argument fails for three yes words each.

At height eight, $`j=0`$ and $`i\equiv0\pmod4`$. Every observed point above the base has absolute height from one through seventeen. That entire strip belongs to the **closed** bottom tile row, including its top seam. Only the route $`0\to d_0`$ for $`d_0\gt0`$ can visit this row. The known source has no nonloop incoming edge, all other ordinary routes have both ends above the row, and seams agree. Thus the four possible port words in columns $h$ are

```math
\begin{aligned}
h=0 &\quad (1,-1,0,0)\\[0pt]
0\lt h\lt d_0 &\quad (0,-1,0,1)\\[0pt]
h=d_0 &\quad (0,0,-1,1)\\[0pt]
\text{elsewhere} &\quad (0,0,0,0).
\end{aligned}
```

Use label one through horizontal coordinate $`A+7`$ and two thereafter on the base, and outside below it. At $`i=0`$ the two destinations $`d_0=1,2`$ represent every case, since only columns $`-1,0,1`$ can occur. This gives two distinct words for $R$ and one for $L$. At $`i\ge4`$ the base label is always two in the window. Use $`i=4`$ and $`2\le d_0\le6`$ to represent destinations before, within and after the three columns. This gives four distinct words for each type. [The replay](cover.py) uses [the original filling](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/tiles.py) for these eleven words and checks every difference from a yes word contains a row. It also matches the far sets against the ordered enumeration restricted at the base.

Thus no recognition of the source address or of $`Y\lt9`$ is needed. Read the union of inverse supports of the selected observations and the at most 21 filter bits. This takes at most $`b(|S|+21)`$ distinct physical positions. Apply the filter and projected yes lookup. Ignore any remaining positions if the entire word must be scanned. This gives constant width and zero repeats with arbitrary forward occurrences. The sign, if wanted, follows from the type.

## Minimum for these comparisons

The first sixteen rows are disjoint pairs. An example meeting all rows with one bit per pair is

```math
\{9,12,33,37,39,42,63,69,77,80,101,104,106,113,131,137\}.
```

Among choices of one per pair, rows 16, 17, 22 and 23 force $`9,137,33,113`$ respectively. Rows 18 and 19 leave $`(69,77)`$ or $`(70,74)`$. Rows 20 and 21 each forbid one of eight choices on disjoint triples of pairs. The last two rows are then met. Four pairs remain free, giving $`2\cdot7^2\cdot2^4=1568`$ optimal placements. For whole sites project by $`r=\lfloor j/2\rfloor`$ on bit indices $j$. After deleting redundant supersets there are twelve independent edges and two disjoint paths of length two centred at 19 and 53. Thus fourteen sites (28 bits) suffice and are necessary for these comparisons, with $`2^{12}`$ choices.

[Cover.lean](Cover.lean) proves disjointness, the bit minimum for the given table, separation under the difference premise and the union bound for inverse supports. The finite enumeration, routing, bottom words and scan implementation are separate arguments. A comparison lower bound by itself does not establish a scan lower bound, since the scan also receives the full address.
