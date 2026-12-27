# Paying for every preview access

Use [the inside-block format](../tape-reuse-inside/inside.md#law-and-charged-resource) at `2b05000a47210cfb7eb73ad6ca3ec81c5f86c821`. Put $`p=k^2`$, $`m=kp`$. The sources $`X`$ are $`5m`$ fair independent bits in bundles $`z_{i,j}(v)`$, $`0\le j\le4`$, at vertices $`v=(a,c)`$ modulo $`k`$. Targets $`Y`$ are $`m`$ more such bits $`y_i(v)`$. In each block, after the first $`q=\lfloor\lambda p\rfloor`$ complete bundles, the selector $`b_i`$ is revealed. Finish all bundles and then the target array, both in row-major order. The $`k`$ selectors are jointly uniform and independent of the data and preview.

For $`j=0,1`$ put $`V_j(a,c)=(a+2c+j,c)`$, $`H_j(a,c)=(a,c+2a+j)`$. With $`T_0`$ the identity, $`T_{1+j}=V_j`$, $`T_{3+j}=H_j`$, $`J_0=\{0,1,2\}`$, $`J_1=\{0,3,4\}`$, write

```math
Q_i(e)=\bigoplus_v\bigoplus_{j\in J_e} z_{i,j}(v)y_i(T_jv),\qquad
Q=\bigoplus_i Q_i(b_i).
```

The work configuration at the delimiter is free to prepare. The bounds below count **all steps of use**, including locating a cell and returning, on the one work tape. A prepared array occupies a contiguous segment starting at home with a fixed number of tracks per cell. Marks specifying size, lane types and the selector site cost zero mutual information at fixed size. This permits arbitrary fixed $`\lambda`$ without computing its digits inside the machine. Only the prescribed input law is needed.

## Aligned copies from one array

From $`Y`$ alone prepare one work cell per source bundle containing the five bits $`y_i(T_jv)`$ in port order. Add a cell for each selector and an empty cell for each target, with type marks. One sweep consumes the actual input in order. Maintain both candidate block parities in finite control, reading the five source bits against the local tuple. Retain the actual selector when it appears, choose the corresponding parity at block end, and add it to a single running XOR. Pass the target cells with the input. Halt with one answer at the marker. This is exact in $`O(m)`$ steps. The identity track recovers $`Y`$ and the whole configuration is deterministic given $`Y`$, so $`I(P;Y)=m`$ bits.

Conversely one may use just $`X`$. At each target cell prepare the two coefficients

```math
x_i^e(w)=\bigoplus_{j\in J_e}z_{i,j}(T_j^{-1}w).
```

Skip the bundles on marked cells, remember $`b_i`$, and accumulate $`x_i^{b_i}(w)y_i(w)`$ in target order. This also takes $`O(m)`$ and uses at most $`2m`$ bits of information. It has $`I(P;Y)=0`$, so allowing a source part requires a cost accounting for that part too.

For $`0\lt \eta\le1/2`$ a target preview can toss a flag independent of all data and selectors, reveal the full aligned array with probability $`2\eta`$, and otherwise supply no data. On erasure give a fair answer. Every run costs $`O(m)`$, success is $`1/2+\eta`$, and the mutual information is exactly $`2\eta m`$. The activation probability matters for any coefficient in a necessity bound.

## One joint bit changes the layout

A preview made jointly from $`X,Y`$ can give just the bit

```math
C=\bigoplus_i Q_i(0)=\bigoplus_{i,w}x_i^0(w)y_i(w).
```

Indeed put $`F_i=Q_i(0)\oplus Q_i(1)`$. Then $`Q=C\oplus\bigoplus_i b_iF_i`$. The identity terms vanish in $`F_i`$. We compute all corrections in $`O(kpk)=O(p^2)`$ total steps, even at $`\lambda=1`$. Only the current selector and the running parity, initialized from $`C`$, need to persist in control across the target pass.

Use target coordinates $`(d,r)`$ with $`d`$ the row minus the column and $`r`$ the row. At a source $`(a,c)`$ let $`s=a+c`$. For each $`j=0,1`$ let $`t=s+j`$. In these coordinates the two destinations are

```math
V_j(a,c)\longmapsto(t,\,2t-j-a),\qquad
H_j(a,c)\longmapsto(-t,\,a). \qquad (1)
```

Make one group of $`k`$ cells for each index $`0,\ldots,\lfloor k/2\rfloor`$. Group $`\min(t,k-t)`$ holds the lanes for both $`t`$ and $`-t`$ using representatives $`0\le t\lt k`$. Use one active lane at zero and also at $`k/2`$ when $`k`$ is even. Each lane has one initially zero accumulator per row for the target with that difference. The two destinations in (1) are in the same group. Consecutive cyclic residues lie in the same or neighboring groups, including wrap. Each group has endpoint flags and fixed instructions identifying where to step and which lane to use for successor, predecessor and sign change. There are only finitely many such local instructions.

### Reading bundles

Store independent flags for each active residue $`t`$ and each $`j`$. On the $`V_j`$ track start at $`2t-j`$ modulo $`k`$, on the $`H_j`$ track at zero. For the current $`s`$ read all five bits into control. Ignore port zero. Visit the group for $`s`$ with $`j=0`$ and that for $`s+1`$ with $`j=1`$. In each visit add the two port bits to the accumulators in lanes $`t`$ and $`-t`$ at the two respective flags. Rotate the first flag one cell backwards and the second one forwards, cyclically, on their own tracks. Coincident writes use XOR in succession. A constant number of local sweeps suffices, including endpoint wrap.

Within each input row $`s`$ visits every residue once. For each fixed $`j`$ so does $`t`$. Thus at row $`a`$ the flags have exactly the positions in (1), irrespective of the column of the visit. As the four maps are permutations, each target accumulator has received exactly its four contributions by the end. The selector can be read right after its marked bundle. For $`q\gt 0`$ a fixed mark in lane $`s`$ at the pre-update $`H_0`$ flag for bundle $`q-1`$ is encountered exactly there. It is independent of the port values. If $`q=0`$ read the selector first.

### Reading targets and charging travel

At target $`(a,c)`$ use $`d=a-c`$. For each lane $`d`$ a separate read flag starts at zero and advances once per input row. It points to row $`a`$ on the visit. Add the accumulator times the input target times the stored selector to the running answer. Each lane is visited once per row, now in decreasing cyclic order.

Both streams start their row at residue $`a`$. A temporary mark in that starting lane detects return after a full cycle, using successor in the first stream and predecessor in the second. Move the start one successor after each completed row. Return of the start to zero ends the stream. Distinct lanes within a single group keep distinct marks. All instructions involve only constant-size flags, moves between adjacent cells, and finite control. One visit or group change costs $`O(k)`$ steps, including any wrap of a local flag. Switching streams and moving to the next block cost at most $`O(p)`$ per block. Use adjacent block arrays or reset the flags for reuse. There is no simultaneous access to two distant cells. The answer is returned only at halt.

The prepared geometry occupies $`O(m)`$ cells and depends only on size and format. For cutoffs computable in polynomial time in $`\log(k+2)`$ it can also be made after the cut with counters moving on scratch tracks. For each of $`O(p)`$ cells per block, elementary binary arithmetic and moving the counter band by one cell take polynomial time in $`\log(k+2)`$ and hence $`O(k)`$ steps. The same asymptotic bound holds given just the bit and size. This prices the layout, leaving the joint bit itself as the preview.

## Noise and information

Instead give $`C'=C\oplus N`$ for an independent bit $`N`$ of probability $`e=1/2-\eta`$ of one. Do not give $`N`$. The final answer differs from $`Q`$ exactly when $`N=1`$, on every data and selector input. With $`h_2`$ binary entropy in bits, the entire information cost is

```math
I(P;X,Y)=H(C')-h_2(e)\le 1-h_2(e). \qquad (2)
```

The coefficient array $`x^0`$ is uniform because of its independent identity terms. Conditional on any nonzero $`Y`$, $`C`$ is fair. Conditional on $`X`$ with $`x^0\ne0`$ it is also fair. Thus $`\Pr[C=1]=(1-2^{-m})/2`$, and (2) tends to $`1-h_2(e)`$. Both $`I(P;X)`$ and $`I(P;Y)`$ are at most $`2^{-m}(1-h_2(e))`$, since the corresponding exceptional event has probability $`2^{-m}`$. A preview restricted to one array cannot compute this bit from the preparation inputs alone.

## Checks

[Diagonal.lean](Diagonal.lean) checks (1), sign folding and cyclic adjacency. Run `python3 -B formal.py` with the pinned sibling mathlib. [diagonal.py](diagonal.py) compares the aligned and folded routes on all 11,370 source-target basis pairs for sides two through six. It checks 452 dense cases with insertion marks through side 33, both signs and self-inverse residues, and 1,616 selector vector and noise cases. The indexed simulation checks the schedules and accumulator contents. The one-head implementation and information calculation are hand proofs.
