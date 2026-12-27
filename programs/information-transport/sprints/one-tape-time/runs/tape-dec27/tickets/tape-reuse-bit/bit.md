# A single late bit forces nearly quadratic movement

**REUSE · candidate.** For even $`m\ge2`$ and $`x,y\in\{0,1\}^m`$, let

```math
\pi_0(i)=i,\quad
\pi_1(i)=2(i\bmod(m/2))+\lfloor 2i/m\rfloor,\quad
I_b(x,y)=\bigoplus_{i=0}^{m-1}x_i y_{\pi_b(i)}.
```

Both maps are permutations. The second sends the two halves in order to the even and odd positions. The input is $`1^m0\,x\,y\,b`$ with one final selector bit. Accept exactly the well-formed inputs with $`I_b=1`$. Reject all malformed inputs.

Use fixed deterministic finite control, one initially blank two-way work tape with a fixed finite alphabet, and a separate one-way input that may pause and has a permanent endmarker. A step reads the two current symbols, may update the scanned work cell and moves each head by at most one. No position query, clock, length advice, reset or intermediate answer. Count unit work-head displacements $`M_b`$ from just after advancing past the header delimiter through the answer at halt, including all computation on the marker. Even arbitrary common preparation depending on $`m`$ is allowed before this cut. Both continuations have the same length.

Use binary logs. Put $`d=\lceil\log m\rceil`$ and $`L=\lceil\log(2d)\rceil`$. For every such exact decider and every sufficiently large **even** $`m`$,

```math
\Pr_{x,y}\left[\max(M_0,M_1)\lt a_M\frac{m^2}{dL}\right]\le 2^{-\Omega(m/d)} \qquad (1)
```

for a fixed $`a_M\gt0`$, on independent uniform data words. This implies the requested $`m^2/\log^2 m`$ scale on powers of two. One actual run pays the charge. No requirement to return both inner products is imposed.

Normalize any early answer by retaining it in the control and draining to the marker without work motion. This does not change $`M_b`$. A step advancing past a bit cannot first inspect the next one. Hence both histories through the advance past $`y`$ coincide, including all input stalls before that advance. The newly exposed selector is excluded from the configuration at this cut.

## Routing the two matchings

Assign labels $`A_i`$ to positions of $`x`$ and $`B_j`$ to positions of $`y`$. These labels may be arbitrary and depend on both words. Put

```math
F_b=\#\{i:A_i\ne B_{\pi_b(i)}\},\qquad
R=\#\{j:0\le j\lt m/2,\ A_{2j}\ne A_{2j+1}\}.
```

If each first-word label occurs at most $`m/2`$ times, then

```math
F_0+F_1+R\ \ge\ \frac{m}{4d}. \qquad (2)
```

Start at a uniform first-word index $`i`$. Go along matching one to $`\pi_1(i)`$ in the second word and back along matching zero to the same index in the first. Replace its low bit by a fresh fair bit $`z`$. Each step on first-word indices is

```math
i\ \longmapsto\ 2(i\bmod(m/2))+z=(2i+z)\bmod m.
```

Uniformity is preserved, since each target has two equally weighted incoming choices of predecessor, with its low bit fixed. The two matching comparisons encounter different labels with probabilities $`F_1/m`$ and $`F_0/m`$. Replacement changes the label with probability $`R/m`$, because the pre-replacement index is uniform and each bad pair flips with probability one half.

After $`d`$ steps from $`i`$ the index is $`(2^d i+u)\bmod m`$ with $`u`$ uniform on $`[0,2^d)`$. Every target has conditional probability at least $`2^{-d}\ge1/(2m)`$. For powers of two it is exactly uniform independent of the start. At least $`m/2`$ targets differ in label from the start, so the endpoint labels differ with probability at least $`1/4`$. The expected number of changes along the route is $`d(F_0+F_1+R)/m`$, proving (2). This is the binary shuffle-exchange route with a generalized de Bruijn transition at other even lengths. The two matchings by themselves allow labels constant on permutation cycles. The extra pairs in $`R`$ use the physical input order.

## Short records on wide tiles

Write $`q`$ for the state count after normalization and $`g\ge1`$ for a number of bits sufficient for a work symbol. Take

```math
W=\lfloor m/(64g)\rfloor,\qquad c=\lfloor\epsilon m/(dL)\rfloor
```

for a small constant $`\epsilon\gt0`$. Tile the work tape into intervals of $`W`$ cells, with each of the $`W`$ possible offsets relative to the common initial head. A unit move crosses a tile boundary at exactly one offset. At a given offset, label each data bit by the tile containing the work head **before the step advancing past that bit**. No storage location for the bit is assumed. A changed pair counted by $`R`$ needs a crossing between the two old head positions. These time intervals are disjoint. They include moves on paused input and the move of the earlier advance. Thus $`R`$ is at most the crossing count on either continuation.

Fix $`b`$. For paths with at most $`c`$ crossings at a given offset, record the offset, answer and the sequence of crossings through halt. At each save the direction, post-step state, number of ordinary input symbols consumed since the start cut in total, and symbol exposed after the step, possibly the marker. A visit ends with the crossing step, and there is a last visit through halt. Its consumed interval is known since the path drains. Counts are weakly increasing. Even counting a header when starting from blank, the number of ordinary symbols is at most $`4m`$. Thus there are at most

```math
U=2W(c+1)(6q)^c\binom{4m+c}{c} \qquad (3)
```

records over **all** offsets. Indeed for $`j\le c`$ crossings the counts have $`\binom{4m+j}{j}`$ choices. Directions determine all tile entries and landing cells. There is no record of elapsed times. For fixed $`\epsilon`$, using $`\binom{4m+c}{c}\le(e(4m+c)/c)^c`$ and $`\log(dL)/L\to1`$ gives

```math
\limsup_{m\to\infty}\frac{d}{m}\log U\le\epsilon.
```

Take for instance $`\epsilon=1/1024`$. Eventually $`\log U\le m/(512d)`$ and $`c\le m/(16d)`$. The ordered count is where $`\log\log m`$ enters the movement denominator.

### One extra snapshot only on a concentrated first word

The record fixes all labels. If some tile owns **more than** $`m/2`$ first-word advances, it is unique. Split this one tile's label into before and after the advance past $`x`$. The step of that advance belongs to the earlier part. Save that tile's contents at the cut, at most $`gW`$ bits. Make the cut a visit boundary even if another tile is active there. Save state, head offset in the current tile and newly exposed input symbol, at most $`3qW`$ choices. The cursor is fixed at this cut. Its order among crossings is determined by consumed counts, except that we can explicitly save which gap or simultaneous crossing contains it, at most $`2c+2`$ choices. A mark concurrent with a crossing takes the snapshot **after** the old cell is written.

All first-word bits of this tile now have partners in other labels even when they return to the same physical tile. At least $`m/2`$ matched pairs split. This branch spends a linear number of snapshot bits only where there is a linear split. On all other paths use (3) alone. A routine snapshot on every path would be too expensive at the scale in (2).

## Pasting and the signed rectangle

For a fixed record (augmented in the concentrated case), choose one realizing path independently for each label, retaining the same choice on every visit with that label. Include choices for visits with no data. Use the prescribed data bits from these paths and the fixed header and selector. These choices give a path returning the recorded answer.

Indeed a visit that advances over $`[i,j)`$ can see only these symbols and possibly symbol $`j`$. That symbol agrees by the recorded boundary or permanent marker. This also covers a chain of empty visits at one paused symbol. Each tile initially agrees with its donor. Only the current tile changes, including the last write before a crossing. Repeated visits to that tile see exactly the previous writes of their own donor. The sole possible change of donor on a tile has the common snapshot at the cut after $`x`$, even if the head is elsewhere. Controls, cursor and head positions match at all boundaries. Concatenating the visits proves the claim without a duration assumption. A mixed path need have no speed guarantee.

Suppose $`F`$ pairs split under the labels used. Color labels independently left or right, and fix a coloring separating $`t\ge F/2`$ pairs by expectation. All left projections from realizing data can be combined with all right projections. The resulting rectangle is monochromatic on well-formed inputs. The crossing terms of $`I_b`$ are the dot product of $`t`$ bits on each side in matching order, even when the sides contain both kinds of data. All remaining terms are internal to one side.

Let $`P,Q`$ be the sets of crossing endpoint patterns on the two sides. Choose one full projection extending each pattern on its side. Constancy of the answer implies $`(-1)^{u\cdot v}=\alpha(u)\beta(v)`$ on $`P\times Q`$ for suitable signs, absorbing the constant and internal terms. For nonempty sets,

```math
|P||Q|^2\le\sum_{u\in\{0,1\}^t}
\left(\sum_{v\in Q}(-1)^{u\cdot v}\beta(v)\right)^2
=2^t|Q|.
```

To get the equality, terms with distinct $`v,v'`$ cancel under flipping a differing coordinate of $`u`$. Therefore $`|P||Q|\le 2^t`$. Even allowing all other bits freely, this record covers at most $`2^{2m-t}`$ data pairs.

## One exceptional set and one paid run

Exclude the data admitting a record with at most $`c`$ crossings that either concentrates the first word as above or has $`F_b\ge m/(16d)`$ with the unmodified labels. The union bound over selectors, answers and offsets gives mass at most

```math
2U\left((2c+2)3qW\,2^{gW-m/4}+2^{-m/(32d)}\right)
=2^{-\Omega(m/d)}. \qquad (4)
```

Here the exponent in the concentrated term uses the split after adding the snapshot. The exceptional event counts data, so the choice of offset, path and selector can depend on the data.

For any remaining pair consider both continuations and fix **one common offset**. If both crossing counts were at most $`c`$, the common advance labels would have no concentrated first-word tile. We would have $`F_0,F_1\lt m/(16d)`$ and $`R\le c\le m/(16d)`$, contradicting (2). For each offset at least one continuation therefore has more than $`c`$ crossings. Sum over offsets. Each move on its own path is counted exactly once, giving

```math
2\max(M_0,M_1)\ge M_0+M_1\ge W(c+1).
```

This proves (1), for example with $`a_M=\epsilon/(256g)`$. If one writes the two costs as a common preparation $`P_*`$ plus separate continuations, the larger continuation costs at least $`W(c+1)/2-P_*`$. The theorem leaves open where the machine chooses to pay.

There are also many accepting witnesses. A uniform $`x`$ invariant under the shuffle has probability at most $`2^{1-m/2}`$ because the only fixed points are zero and $`m-1`$ and all other cycles have length at least two. Outside that event the two linear forms in $`y`$ are nonzero and distinct, hence jointly uniform. On at least $`(1-2^{1-m/2})/4`$ of the data both answers are one. Subtracting (4) leaves a fraction at least $`1/4-o(1)`$ with an actual accepting continuation paying the bound.

## What one guess avoids

The record estimate (4) also holds for sound local branching from one common start. A return must certify a correct bit, and paths may abort. Ordinary nondeterministic recognition may use just its accepting paths as certificates for one. The statistical count covers every realizing path, since a pasted path can use the indicated local choices.

For two returning paths on the same data suppose their configurations at first arrival past $`y`$ agree, excluding the unseen selector. Use the cheaper prefix for both continuations. The work tape, head and control are identical there, and neither path gets longer in movement. Now their data labels agree at every fixed offset. The proof forces the same maximum lower bound. For branching from blank, include the header and charge all moves. Thus even paying for guesses, both answers cannot be cheap **at one common configuration** on typical data. Unrestricted guesses may choose two different configurations. The [linear controls](controls.md) realize exactly this escape.
