# Why merging rows can change the full square count

CLOCK · [Digit rule and column algorithm](schedules.md) · [Scalar checks](rows.py) · [Growing examples](live.py) · [Lean proof](Separate.lean)

**Three different tests have different quantifiers.** Uniformly averaging specified rows changes the final scalar, even with the true free boundaries. Any partition preserving each row's one-step extension count has exponentially many classes, even on rows that occur in full squares. Finally, keeping every joint count at a cut by a linear factorization takes exponential dimension in either direction. Only the first test compares the fully summed scalar.

## The two boundary weights

Use (1)–(2) of [the schedule calculation](schedules.md#what-is-counted). Given adjacent digit rows $u,v$, let $`R_{uv}`$ count the choices of their interface, including its multiplier and all $w+1$ carries. For a fixed pair the prefix differences

```math
s_j=\sum_{i=1}^j(pu_i-qv_i),\qquad 0\le j\le w
```

are the changes from the first carry. The number of choices is $`\max(0,4-\max_j s_j+\min_j s_j)`$, including the zero prefix. Sum over $D$ and $N$ to get $R$. This is the [original transfer](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#counting-the-free-fields).

Let $`F(u)=(\mathbf1^{\mathsf T}R)_u`$ and $`G(u)=(R\mathbf1)_u`$. These sum the upper and lower neighbours respectively. At width $`w\ge3`$, write $`V(u)=(R^{w-2}\mathbf1)_u`$. Then

```math
Z_w=\sum_u F(u)V(u),\qquad A_w=2\cdot4^{w+1}Z_w. \qquad (9)
```

For a fixed letter $a$ of the row under consideration, a four-by-four matrix indexed by consecutive carries $i,j$ has entry one exactly when the adjacent digit exists. Test $`(qa+j-i)/p`$ for an incoming interface or $`(pa+i-j)/q`$ for an outgoing one, requiring an integer from one to six. The neighbour digit is then unique. Multiply matrices from left to right, starting with four ones and summing the four final entries. Do this separately for each multiplier before adding. Thus a single boundary weight takes polynomial bit time despite the number of different weights.

## The actual scalar after uniform averaging

For a partition of the second row, the uniform projection replaces the contribution of block $B$ in (9) by

```math
\frac1{|B|}\left(\sum_{u\in B} F(u)\right)\left(\sum_{u\in B} V(u)\right). \qquad (10)
```

This is exactly what happens when one retains only total incoming weight per class and spreads it evenly before continuing. A single such replacement tests the proposed local identity with **all other rows summed exactly**. Repeating the projection at every internal row is a different test.

**Small squares.** Sides one and two have no internal row. At side three $V=G$. In the following table juxtaposition denotes a digit word.

| Word | Incoming $F$ | Outgoing $G$ |
|---|---:|---:|
| $112$ | 148 | 155 |
| $121$ | 154 | 165 |
| $211$ | 148 | 155 |

This histogram alone loses $40$ in (10). Including all histograms, with both signs of discrepancy allowed, the net loss in $`Z_3=222474`$ is $222$, so the actual digit count falls by $`222\cdot512=113664`$. Grouping by total alone loses $`18351581/1050`$ before the terminal factor. At side four $1122$ and $1212$ also have identical endpoints. Their triples $`(F,G,V)`$ are $`(298,580,12602)`$ and $`(388,634,17509)`$. Against $`Z_4=383958060`$ the following are the exact losses, still before the positive terminal factor.

| Data retained | Average once on row two | Average at both internal rows |
|---|---:|---:|
| Both endpoint digits and the total | $4666148$ | $`1118482058/45`$ |
| Both endpoint digits and the histogram | $691119$ | $2764495$ |

These are tests on the full summation. At fixed width the constant terminal factor multiplies every error by the same amount. At graph sizes with at least one legal history the graph count changes as well.

**A local replacement fails at all large widths.** Fix a run of fourteen columns with an even number of columns to its left. On row two identify the alternatives

```math
U=(12)^7,\qquad W=1^7 2^7. \qquad (11)
```

Keep the outside digits identical and leave other substrings alone. This preserves the histogram, the total, every cumulative sum outside the block, and arbitrarily long fixed endpoint words by placing the block in the interior. It even preserves the first and last digit of the block. The projection can act on any nonempty collection of disjoint such sites at once, averaging independently at each chosen site where the word is $U$ or $W$.

* Both blocks have total $21$. Only $N$ can enter either from the first row since $`2\cdot14-21\gt3`$. Only $D$ can leave either. These are necessary tests on a substring by telescoping with its two carries.
* No $W$ can be followed by two rows. Over its seven ones the next total is at most $17$, ruling out $N$ after that since $`3\cdot7-17\gt3`$. Over its seven twos the next total is at least $25$, ruling out $D$ since $`2\cdot25-6\cdot7\gt3`$. Thus $V$ vanishes on any alternative containing $W$.
* For incoming $N$ the matrices at one and two, in increasing carry order, are

```math
B=\begin{pmatrix}1&1&1&1\\[0pt]1&1&1&1\\[0pt]1&1&1&1\\[0pt]0&1&1&1\end{pmatrix},
\qquad
J=\begin{pmatrix}1&0&0&0\\[0pt]1&1&0&0\\[0pt]1&1&1&0\\[0pt]1&1&1&1\end{pmatrix}.
```

The minimum entry of $`(BJ)^7`$ is $854569$. The maximum entry of $`B^7J^7`$ is $348540$. Direct multiplication even gives $`(BJ)^7\gt10B^7J^7`$ entry by entry. Hence in every class allowing a choice the option using $U$ at every site has the largest $F$, strictly if it is positive, by nonnegativity of all surrounding matrices. Only this option can contribute to (9). Averaging can only decrease that contribution. With $m$ active sites the projected contribution is at most $`(11/20)^m`$ times the true contribution in that class by multiplying the entrywise bounds.

There is strict loss somewhere. Take the prefix of length $w of $`1212\ldots`$ on row two. The lift below gives $`F V\gt0`$ there. This proves a strict scalar discrepancy for every width accommodating the chosen sites. It uses one particular averaging rule. A partition that drops rows with no continuation can avoid this test. The next obstruction survives such pruning.

## Rows that extend at every height

Take any concatenation of $12$ and $21$, optionally ending with a single one. Put it at any row of the square. Its cumulative digits $`P_i`$ equal $`3i/2`$ at even positions and either nearest integer at odd positions. Assign this row slope $3/2$. Extend slopes forwards by doubling below three and dividing by three otherwise, backwards by tripling below two and halving otherwise. All slopes lie in $`[1,6]`$. Use prefixes $`\lfloor ix+1/2\rfloor`$ at every other slope $x$. The digit differences are legal. Away from the chosen row, both carry differences $`pP_i-qP'_i`$ lie strictly between $-2$ and $2$ by the rounding error range $`(-1/2,1/2]`$.

When present, the predecessor of slope $3/2$ has slope $9/2$. The incoming carries are zero at even positions and either $2$ or $-1$ at odd positions. The successor has slope three and the outgoing carries are zero or $`\pm1`$. Thus the row occurs in a full decoration, including when it is first or last. One can also prescribe its immediate successor to be the digitwise double. Use zero carries for that step. If another row follows, take all ones there by division and use carries $`2P_i-3i\in\{-1,0,1\}`$. Continue with the ordinary rounding from slope one. This proves both lifts with no machine restriction beyond the separate history factor.

## Exponentially many distinct one-step weights

For $`k\ge1`$ set $w=24k$ and use the $`2^k`$ words

```math
(12)^k\, X_1\cdots X_k\, (12)^{9k},\qquad
X_i\in\{1212,2112\}. \qquad (12)
```

Every pair has total three. The words share all even prefix sums, lie within a half unit of the same linear prefix function, and have identical ends of length at least $2k$. Each occurs at every height by the lift. I claim the $`2^k`$ values of $F$ are pairwise different, and so are the $`2^k`$ values of $G$ separately.

Only $N$ can enter since the total is $`3w/2\lt 2w-3`$. Only $D$ can leave since $`3w-3\gt3w/2`$. The incoming matrices are $B,J$ as above. The outgoing matrices at one and two are

```math
K=\begin{pmatrix}1&1&0&0\\[0pt]1&1&1&0\\[0pt]1&1&1&1\\[0pt]1&1&1&1\end{pmatrix},\qquad B.
```

A row vector just after $B$ has form $`(x,y,y,y)`$. Store the pair as a column. For $G$ sample after the final digit $2$ of each block. For $F$ sample just **before** that final digit. In the latter case prepend the preceding digit $2$ and omit the final digit $2$ in each multiplication. The columns below give the exact maps on the pair and the final functional. They follow by multiplying the four-state matrices, including the one remaining $J$ for $F$.

```math
\begin{array}{c|c|c|c|c}
 &1212&2112&12&\text{readout}\\[0pt]\hline
G&\begin{pmatrix}22&117\\[0pt]26&139\end{pmatrix}
 &\begin{pmatrix}35&100\\[0pt]40&115\end{pmatrix}
 &\begin{pmatrix}2&9\\[0pt]2&11\end{pmatrix}&(1,3)\\[0pt]
F&\begin{pmatrix}9&80\\[0pt]10&89\end{pmatrix}
 &\begin{pmatrix}3&56\\[0pt]4&75\end{pmatrix}
 &\begin{pmatrix}1&8\\[0pt]1&9\end{pmatrix}&(1,9)
\end{array} \qquad (13)
```

Start with the four ones. The initial run gives a common positive pair bounded coordinatewise by $`4^{2k}=16^k`$. Each four-digit map increases the maximum by at most $256$. Their images of positive pairs are disjoint for the two choices within each test. For $G$ compare the ratio of the new first coordinate to the second with $6/7$ and for $F$ with $4/5$. The first block gives a smaller ratio for $G$ and a larger ratio for $F$. Each map has nonzero determinant, so the pair decodes all $k$ choices backwards. Before the long tail both coordinates are in $`[1,16^{3k}]`$.

**Why summing the carries still separates.** Suppose unequal pairs give the same final scalar. The two-digit map is invertible, so at the end the difference has opposite strict signs. Orient it as $`(-a,b)`$ with $`a,b\gt0`$ integers. One inverse step keeps this sign pattern. For $G$ the new absolute first difference is $`(11a+9b)/4`$, for $F$ it is $`9a+8b`$. Each three steps therefore increase this difference by a factor greater than $16$. The $9k$ inverse steps force a difference greater than $`16^{3k}`$ before the tail, impossible. This proves the claim including both free carry sums.

In particular, a partition retaining equal sums of transition weights into every target class must split these rows, since summing the classes gives $G$. Reversing the transfer gives the same obstruction from $F$. Even a layer-dependent scheme preserving each individual one-step continuation at the penultimate row faces all the words (12), and the positive terminal factor is common. Compare [Lombardy and Sakarovitch, Proposition 3.5, pp. 201–202](https://fi.episciences.org/9972/pdf#page=7) for weighted congruences and [Proposition 3.8 and Remark 3.14](https://fi.episciences.org/9972/pdf#page=9) for futures and the distinction between a quotient and a smallest realization of a series. A count of partition classes does not bound the cost of manipulating them implicitly.

## Full joint tables at a cut

Here the requirement is to preserve the joint count for **every pair** of interface values, summing all other variables. A factorization $`T_{uv}=\sum_{i=1}^d L_{ui}Q_{iv}`$ over the reals, even with signed entries, needs $`d\ge\mathop{\mathrm{rank}}\nolimits T`$. This is the elementary matrix rank bound, as in [Oseledets, equation (2.1), p. 2297](https://doi.org/10.1137/090752286). We exhibit diagonal submatrices after including both exterior weights.

**Rows.** Let $w=4m$. Use all $`\binom{2m}{m}`$ words with $m$ copies each of $12$ and $21$ as pairs, in arbitrary order. Take these as the upper row and their doubles as the lower row on any consecutive levels. A matched pair has weight four by constant carries and only $D$ is possible by the totals. For distinct words there is at least one pair position differing each way. In the transfer from the first word to the double of the second, prefix differences attain both $2$ and $-2$, exceeding the allowed range of three. Thus the minor of $R$ is four times the identity. The full table multiplies it on the left and right by positive diagonal entries from the exterior rows, by the doubled lift. It also includes the positive terminal factor. Its rank is at least $`2^{w/2}/(w/2+1)`$. Appending fixed pairs at either end preserves the minor if endpoint words are desired.

**Columns.** Even for one fixed schedule the analogous carry table can have exponential rank. Use the [floor construction](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix) starting at slope one. Double at or below three, divide by three otherwise. With floor prefixes the carries on every doubling row are in $`\{-1,0\}`$. Add an independent constant bit to the entire carry row on each doubling except the last three doublings. This preserves every equation, including the open ends. If there are $l$ doublings, it gives $`2^{\max(0,l-3)}`$ choices. Bounded slopes yield $`l=(1-\log_6 2)(w-1)+O(1)`$ by multiplying the ratios.

At an arbitrary column take the vectors of left and right carries for these choices. Matching vectors on the two sides admit the original column of digits, and both exterior weights are positive by the construction. Mix vectors from different choices and take the **last** row where the bits differ. In the suffix below that step the differences $`\Delta`$ between any proposed digits and the original ones satisfy $`p\Delta_i=q\Delta_{i+1}`$. If that suffix has $a$ doublings and $b$ divisions then $`2^a\Delta_{\rm first}=3^b\Delta_{\rm last}`$, with $`a\ge3`$. Hence $`\Delta_{\rm last}`$ is divisible by eight and has magnitude at most five. All suffix differences vanish. At the differing step one now needs twice an integer to be $`\pm1`$, impossible. This is a positive diagonal minor of the claimed order after summing exterior columns too, including when one side is empty.

Neither rank requirement is forced by a single unconditioned scalar. In particular the column argument fixes a schedule, and rank need not persist after summing different schedules.

## Verification

Run `python3 -B rows.py` and `python3 -B live.py` here. The first script sweeps rows with mixed words, summing the two multiplier choices separately. It checks the prefix formula through side three, agrees with [the independent column sweep](schedules.py) through five, and reproduces the projections and the matrices of (11). The second script checks (13) on the two basis vectors and compares both readouts with direct four-state multiplication for every choice through $k=8$. It tests every placement at $k=2$, the row minor through order $252$ and every column through side fifteen, reaching a minor of order $64$.

[Separate.lean](Separate.lean) proves injectivity of the two scalar encodings from the maps in (13) for every $k$ and every positive initial pair with the specified bound. It reads the choice list in reverse block order. Run from the repository root with Lean 4.19.0.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Separate.lean")
```

`ClockRows.separate` uses only `propext`, `Classical.choice` and `Quot.sound`. Reduction to the pair maps, simultaneous lifts, averaging discrepancies and rank bounds are hand proofs with the stated finite checks. Independent review and priority remain open.
