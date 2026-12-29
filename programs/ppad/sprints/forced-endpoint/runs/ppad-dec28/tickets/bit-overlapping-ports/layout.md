# Permutations printed in a signed box labeller

## Scale and geometry

Keep the [earlier problem and length convention](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/result.md#problem-and-length). All logarithms are binary. Use integers $s$ tending to infinity and put

```math
 \begin{aligned}
 j&=2^s,\quad n=2^j,\quad t=2^n,\quad R=2^{j^2},\quad S=36,\quad J=t/(2R),\\[0pt]
 e&=j-2s,\quad m=2^e,\quad k=j+2s-1,\quad a=2^{32}j,\\[0pt]
 L&=am=2^{32}n/j,\quad P=m^k,\quad W=tS .
 \end{aligned}
```

Here $`a,m,k,L`$ describe the [permutation layers](inspection.md#the-two-blocks). Number the $L$ rows by $`i\in[L]`$, first by band, then by position within it. Regard a word $`f(i)`$ as an integer in $`[P]`$, first letter most significant. For all sufficiently large $s$,

```math
 \begin{aligned}
 \log P&=j^2-j-4s^2+2s,\qquad
 \log(LP)=j^2-4s^2+s+32,\\[0pt]
 LP&\le R/64,\qquad L\mid J .
 \end{aligned}
```

Take the $`2W`$ by $W$ board of unit cells, diagonals southwest to northeast. Count **boxes** by $`(x,y)`$ with $`-t\le x\lt t`$ and $`0\le y\lt t`$. The lower left vertex is $`((t+x)S,yS)`$. The literal right half has $`x\ge0`$. As before, all exterior labels are $`2`$ except $`0,1`$ at $`(W-1,0),(W,0)`$.

Fix either decision bit $b$. In addition to the two permutation blocks, use two offsets $`u,z\in[P]`$. Let $`D=4+u`$ and $`v=u\mathbin{\oplus} z`$, with bitwise XOR on the $`\log P`$ bits. Each pair $`(D,v)`$ arises once.

## Directed paths

Use the [fixed inlet and unit port tiles](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#vertex-labels-and-all-faces). Each horizontal or vertical neighbor step crosses the common edge between its offsets $`17,18`$ in increasing coordinate order. The receiving box sees $`01`$ in counterclockwise order, the sending box sees $`10`$. Draw only the following paths.

* The inlet is the rectangle of the two boxes $`(-1,0),(0,0)`$. It has the prescribed binary edge at the bottom and one exit from the top of its left box. Continue up column $`-1`$, starting at row one. At $`y=2+v`$ turn horizontally and stop at column $D$ for $`b=1`$ or $`-D`$ for $`b=0`$.
* For $`0\le h\lt J/L`$ and $`i\in[L]`$ let
```math
 c=f(i)\mathbin{\oplus} v,\qquad
 y=2RLh+R/4+8(iP+c).
```
  Join the following boxes by consecutive straight segments.
```math
 (-D,y),\quad (-1,y),\quad (-1,y+1),\quad (D,y+1).
```
  For $`b=1`$ run forward, for $`b=0`$ run backward.
* In box $`(2,0)`$ set the local vertices $`(16,16),(17,17)`$ to $`0,1`$ respectively and all other vertices to $`2`$. All remaining unused boxes are blank.

The inlet ends below row $`R/4`$. Each repeated group lies within rows $`2RLh+R/4`$ to $`2RLh+3R/8`$ and the last group ends below $t$. Its paths occupy disjoint row pairs and every column is strictly internal. A used ordinary side has the opposite current at its neighbor. No edge needs a crossing tile. The fixed inlet rectangle can be removed as in the [four-port convention](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/greedy.md#application-to-the-stretched-layout), leaving one known unit of inward current. For every remaining shared side one vertex at offset $`17`$ determines its current. A blank side has label $`2`$ at this vertex.

**What depends on the indices.** A change in any letter of $`f(i)`$ moves both terminals and both bends of that path and of all its repetitions. With offsets fixed, even the *set of charged boxes* recovers $f$. Read the $y$ positions of the left terminals of the first group, subtract the start and divide by eight, then separate $i$ from $c$ and undo the XOR. For fixed values of either permutation block, changing the other changes this set. There is no bank of indices dedicated to the turns.

## Charges, votes and supply

On a full face use sign $`+1`$ for cyclic order $`012`$ counterclockwise and $`-1`$ otherwise. Summing $`[01]-[10]`$ on the oriented triangle boundary gives this signed contribution and gives zero on every other triangle. Opposite edge traversals cancel. The result for a box is the sum of its inward port currents. The board total is one.

In a one-port tile all vertices except the binary port are $`2`$. Exactly one face is full and has the port sign. Two-port tiles and the inlet have no full face. For clarity, carry the last binary label around the perimeter counterclockwise, assign the carried values to the adjacent interior layer by projection, and fill the rest of the interior with zero. At corners both possible projections agree. A boundary cell meeting a $`2`$ has no change of the carried binary value across its boundary edge, or is a corner cell. All other vertices away from the boundary are binary. This is the two-port fill of the cited construction. The separate pair has precisely the two full triangles sharing the marked diagonal. They cancel in that box.

The $J$ paths each give one positive terminal in half $b$ and one negative terminal in half $`1-b`$. The inlet gives one extra positive in half $b$. All nonzero charges agree in each half. Every box with a full face covers itself except the pair. Its right-hand half has a terminal in the first group at distance at most $R$ in the maximum norm, for either direction. Thus the radius and side promises hold with $`R=2^{(\log\log t)^2}\lt t`$.

For right total $d$ the left total is $`1-d`$. A vote is the right-half indicator XOR the negative-sign indicator, so vote excess for one is $`2d-1`$. Here $`d=J+1`$ or $`-J`$ according as $`b=1`$ or $`0`$. Every port terminal votes for $b$. The pair gives one vote for each bit, hence

```math
 T=2J+3,\qquad V_b=2J+2,\qquad V_{1-b}=1,\qquad
 \mu=1-\frac{2}{2J+3}.
```

Since $`\log J=n-j^2-1`$ and $`N=\Theta(nj)`$ below, this retains every fixed relative margin below one, the earlier inverse polynomial schedule and even deficit at most $`2^{-N^\alpha}`$ for each fixed $`0\lt\alpha\lt1`$ eventually. Neither face of the pair may be omitted. Supply **any** full face, including the dissenting one.

## One membership query per label

For an interior vertex, choose the incident box by taking both coordinate floors after division by $`36`$. This agrees with either tile on a shared side. Use the fixed exterior override first. Inlet and pair locations require only the public dimensions, $b$ and offsets. For the repeated groups reduce the box row modulo $`2RL`$. Check the interval starting at $`R/4`$ of length $`8LP`$. The low three bits select the local row, which must be zero or one. The next $`\log P`$ bits give a possible $c$, followed by $`\log L`$ bits for $i$. This is exact since $`8LP`$ divides $`R/4`$. Make the single test

```math
 [f(i)=c\mathbin{\oplus}v].
```

If it fails the box is blank. On success the local row, column comparisons with $`-D,-1,D`$ and orientation give the path state. The one bit enables the **whole** pattern including its endpoints and turns. The chosen vertex label follows from the tile table, so its ternary alphabet causes no extra loss in the [membership record](inspection.md#adaptive-reads-of-both-kinds).

## Gate and header accounting

Use the [indexed binary format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). The two constant wires and $I$ ordered coordinate wires precede the gates, with low bits first. Let $`\ell`$ denote bit length. Charge

```math
 \begin{aligned}
 I&=\ell(2W)+\ell(W)=2n+13,\qquad
 \lambda=\lceil\log(I+g+2)\rceil,\\[0pt]
 A&=2(\ell(S)+\ell(t)+\ell(R))+3+(I+1),\\[0pt]
 N&=A+I+g+2+g(4+2\lambda)+2\lambda .
 \end{aligned}
```

Here $A$ includes the three length-prefixed numbers and the supplied cell and triangle. Both wire counts in the circuit header are unary with separators. Every gate has four table bits and two full indices. The last term pays for both labeller output indices. Two outputs encode $`2`$ when the high bit is one and the low bit otherwise.

A fixed order independent of data suffices. Print $b$ and the offset bits as constant gates with the two input indices zero. The remaining variation outside the supply is confined to both index fields of the permutation gates.

1. Divide each coordinate by $`36`$ in one pass. At each digit a seven-bit input gives the next six-bit remainder and quotient digit. Even a sum of products for all outputs uses less than $`2^{13}`$ binary gates per digit. A fixed number of full-width operations suffices. Subtract to form the two endpoint columns relative to $t$, compare the column with these two, $`t-1,t,t+2`$, and compare the row with zero and $`2+v`$. Check the exterior if needed. Fewer than $`64`$ additions, subtractions, equalities or order comparisons of width at most $`n+8`$ suffice. A ripple operation needs fewer than $`64`$ gates per digit. The other address operations use shifts, equality or XOR on $`O(j^2)`$ bits. One fixed finite truth table on the tile state and two remainders covers all ordinary, inlet and pair labels. It can be printed as a fixed sum of products independent of $s$.
2. Decode the initial row into $L$ indicators and each word field into $m$ indicators. Each binary prefix tree with $r$ leaves costs $`O(r)`$ gates, including copies into consecutive banks. Start the banks and step outputs at wire numbers divisible by $m$, with fewer than $m$ padding gates per alignment. Thus all these costs, including the final OR, are $`O(L+km)=o(n)`$.
3. Print the $`kL`$ two-input AND gates of the [layer recurrence](inspection.md#the-two-blocks) in step order, contiguous within each band. Input one indexes the preceding band of states from the previous step, or the initial row bank. Input two indexes the current field's indicators. In each case just the low $e$ bits of the wire number are variable. Both references are to strictly earlier wires. Their high bits, all gate positions and the output positions are public. No copies of the permutations occur elsewhere.

Consequently for sufficiently large $s$,

```math
 \begin{aligned}
 kL&\le g\le kL+2^{22}n,\qquad \lambda=j+O(1),\\[0pt]
 6\cdot2^{30}n(j+31)&\le N\le 2^{52}nj,\qquad N=\Theta(nj).
 \end{aligned}
```

The constant allowance covers the long-coordinate work above, the fixed tile table and all lower order gates. In particular $`\log R/\log N\to\infty`$. The formulas are uniform and the writer need never expand the board. If the header is read at cost $A$, then $g$ is uniquely determined by $N$ and the geometry because the exact length strictly increases in $g$.

## Physical and binary checks

[geometry.py](geometry.py) uses the pinned [tile generator](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and walks all the small paths independently of the printed formula. It checks every triangle of each used tile, every contacting edge including blank neighbors, signed sums, the margin and coverage. The instance with $`m=k=L=2`$, $`a=1`$, $`R=512`$, $`J=4`$ gives 128 distinct boards and 1,408 eligible supplies across both directions and all shifts. The finite geometry tests use smaller scales than the asymptotic proof.

[printed.py](printed.py) builds and decodes eight full binary prints with actual variable references, coordinate division, tile labels, counts and a fixed neutral supply. Each has 45,941 gates, index width 16 and length 1,699,987. Across them 37,864 vertex evaluations match the drawings, including shared sides. Varying either complete permutation block on this control changes exactly the designated index positions across the variants. [budget.py](budget.py) checks integer inequalities on seven large parameters using lengths alone. These programs check the examples. The scalable gate bounds and geometric argument are hand proofs.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports
python3 -B "$ticket/geometry.py"
python3 -B "$ticket/printed.py"
python3 -B "$ticket/budget.py"
```
