# Two clocks with a hidden exchange

At success $2/3$ on each input, **one** whole observation suffices for the colour and **two** are necessary and sufficient for the full endpoint. Both tasks take $`\Theta(m)`$ adaptive map bits and $`\Theta(m\log m)`$ printed bits. These are comparisons on the same family, including the same layout information. The moving rows will also test the cost of routing probes along hidden dependencies.

Use the [endpoint conventions](../../../../../../CONTROL.md). Both maps have public arities and tables on at most two distinct named positions per output. Count all occurrences even if ignored, with joint cap two per position. The names are hidden. One map-bit probe sees one chosen bit of either map on **any** word. A whole observation sees both maps on the same chosen word. The print model charges each inspected bit of the $`N=2m(6+2\ell)`$ bits, with $`\ell=\lceil\log_2(m+1)\rceil`$. These are three separate models. Include preparation in depth, take the maximum over inputs and tapes, and allow arbitrary computation and independent coins.

## Positions and equations

Take a power of two $`k\ge32`$, and put

```math
L=2k+1,\qquad r_i=2i(L+1-i),\qquad
C=\sum_{i=1}^L r_i=\frac{L(L+1)(L+2)}3,\qquad
b=k^2,\qquad m=2C+2b .
```

Use two copies of the [clock rows](../bit-surviving-uses/clock.md) at `70fcb15b8319ca670a2e53c895a9419b2a990be0`, called active and dormant. A site in either copy has level $`1\le i\le L`$ and column $`1\le j\le r_i`$. All padding outputs are zero in both maps. The active site $`(k+2,1)`$ has physical label one. The padding includes label two.

For each clock, on link $i$ from level $i$ to $i+1$, let $`p=\min(r_i,r_{i+1})`$ and let $\pi$ advance by one cyclically on the first $p$ columns. For $`1\le j\le p`$, the $S$ output at $`(i+1,j)`$ copies $`(i,j)`$ and the $P$ output at $`(i,j)`$ copies $`(i+1,\pi(j))`$. If one side has $e$ extra columns, its output at $p+j$ copies column $p-e+j$ from the other side, in the direction of the other outputs of that link on the larger side. For each $`i\ge2`$, replace the first $S$ copy on link $i$ by AND with an additional spare input at level $i-1$. On the dormant first link alone, also replace the first $S$ copy by AND with position two. At level one the active $S$ outputs are one and the dormant $S$ outputs zero. Both final levels have $P$ outputs zero.

Use the first spare occurrence in logical column order. In fact $`r_{i-1}+r_{i+1}=2r_i-4`$ with boundary widths zero. When the larger neighbour has width $`B\gt r_i`$, its double reads occupy the last $`B-r_i`$ positions, disjoint from the first $`2r_i-4-B`$ read toward the smaller neighbour. When both fit, each uses positions at most once. Each level thus has four spare occurrences before the ANDs and supplies at most one. Label two supplies one additional occurrence. All binary tables are symmetric, so sorting by physical label preserves the table.

## What is hidden

For each level $`i\in I=\{k/2,\ldots,k\}`$, reserve the aligned block of $2b$ labels starting at $`2b(i-k/2+1)`$. Assign these bijectively to columns $`J=\{2,\ldots,b+1\}`$ in the two clocks on level $i$. These columns are in the copy cores on both adjacent links since $`r_{k/2-1}\gt b+1`$. On even levels the first half is active, the second dormant. On odd levels use **any** division into halves. Permutations within halves are arbitrary on all these levels. Fix all remaining labels publicly, using the remaining space in increasing order while respecting positions one and two. The block layout and which sites are public are fixed by width. None of the public output records reveal the permutations through their tables.

Let $D$ be the $`d=k/4`$ odd members of $I$. Either leave the description intact or choose **one** $`i\in D`$ and **any** $`a,c\in J`$. Exchange the two names in the active $S$ output at $`(i+1,a)`$ and the dormant $S$ output at $`(i+1,c)`$. This preserves all occurrence counts. It leaves the public data unchanged.

## Exactly the promised edges

On a mutual pair $`x\to y`$ write $X,Y$ for the tail and head bits on the two sides of a link. The ordinary comparisons are

```math
Y_j\le X_j=Y_{\pi(j)} .
```

Going around the cycle forces equality throughout. Extras copy the common value. The ANDs require that a one on a link after the first have a one on the preceding tail level. The dormant first link is forced zero by the padding bit since $x=P(y)$. Inductively all dormant links before the exchange are zero.

At an exchange, the two exceptions to the comparisons now read across cycles. A one on the active cycle propagates up to column $a$, hence to dormant column $`\pi(c)`$, and from there through all dormant columns up to $c$. But the first dormant AND on that link has zero enable, since the preceding tail level is already zero. A dormant one would propagate to $c$ and then to active column $`\pi(a)`$, also impossible. This is [joined](Join.lean). Thus both links are entirely zero, including the original equalities at the exchanged copies. Subsequent links can only be zero. With no exchange the dormant clock is zero throughout.

Let $`v_t`$ have ones exactly on active levels through $t$. The last tail level is zero, the first head level is prescribed, and every other head level equals the preceding tail level. The ANDs make the active tail a prefix. Conversely every consecutive pair of prefixes obeys the equations precisely up to the indicated cutoff. Hence the complete edge set is

```math
v_t\longrightarrow v_{t+1}\quad(0\le t\lt T),\qquad
T=L\ \text{intact},\qquad T=i\ \text{after exchange}.
```

We have $P(0)=0$, and zero has its required outgoing edge. There is just one further endpoint. It is red in the intact case and blue after any exchange. Isolates do not count.

Every active output in the eligible even blocks and every one of its original inputs moves on the intact path after trimming $`u\le k/8`$ steps at both ends. These $`n=bd=\Theta(m)`$ outputs are each sensitive to the allowed exchange with **every** dormant partner in their block. By the [trimmed interval argument](../bit-surviving-uses/face.md#restrict-the-tables-as-well-as-the-names) they survive even the refined deletion through round $u$. After an exchange the active levels from $k/4$ through $3k/8$ still contribute $`\Theta(m)`$ moving sites in that interval. Sites beyond the new sink need no longer move.

## A single observation can test the colour

Set all even levels in the query word to the public active indicator. At every odd hidden position the $P$ reply now tells which clock owns it, since that row always copies in its own clock from the next even level. These replies recover **all** active sets, irrespective of the exchange.

In the same query, put an arbitrary mask on the odd blocks. For each $`i\in D`$ compare the sum of $S$ replies on the active block at $i+1$ with the sum of the queried mask on the now known active labels at $i$. The sums agree exactly unless the exchanged inputs have different mask values, in which case they differ by one at the cut. Return blue on any discrepancy.

For the tie, put $`Q=2b=2^q`$ and take the mask at each odd block to be the binary inner product of its $q$-bit offset with the same uniform $q$-bit string. Return blue on the zero string. Otherwise, if the sums agreed everywhere, return red with probability $`M/(2Q)`$, where

```math
M=\left\lceil \frac{4Q^2}{3(Q-1)}\right\rceil,\qquad
M\le 2Q,\qquad 3(Q-2)M\le4Q^2\le3(Q-1)M .
```

The interval from $`4Q^2/(3(Q-1))`$ to $`4Q^2/(3(Q-2))`$ has length greater than one. See [dyadicTie](Observation.lean). On an intact description the red probability is $`(Q-1)M/(2Q^2)\ge2/3`$. For any fixed pair of exchanged names exactly half the strings separate them because their difference over the binary field is nonzero. Hence an erroneous red answer has probability $`(Q-2)M/(4Q^2)\le1/3`$. The test uses at most $`2q+1`$ independent fair bits. Zero observations cannot distinguish a fixed intact input and its exchange.

For the entire sink, use the first observation to learn the active sets. With a second observation query their indicator. The same sum comparisons now detect **every** exchange and identify the cut level. This is exact. Reading just the odd $P$ blocks and the active even $S$ blocks costs $`3n`$ map bits total. The queries require no access to the two-input gates or other hidden labels.

## Why a single observation loses the full name

Use a fixed distribution on blue descriptions. Choose independent uniform permutations of each odd block mixing both clocks, independent uniform permutations within each even half, a uniform cut in $D$ and independent uniform columns $a,c$ in $J$. Any deterministic observer has just one fixed query word, since all public rows have identical data across the law. At a fixed cut the two exchanged labels are a uniform ordered pair of distinct elements of a block of size $Q$. If $h$ labels have mask one, the chance to see a change from the intact replies is

```math
\frac{2h(Q-h)}{Q(Q-1)}\le \frac{Q}{2(Q-1)} .
```

For each fixed labelling the answer on unchanged replies is just one word. The $d$ possible sink words are distinct. Thus the **unconditional** success contributed by unchanged replies is at most $1/d$, even if some cuts are much more likely than others to go undetected. See [splitBound and oneGuess](Observation.lean). Together the two contributions are at most $`Q/(2(Q-1))+1/d\lt2/3`$ for $`k\ge32`$. The same average bound holds for unlimited independent coins by fixing the tape before the input. This proves the two-observation lower bound for full recovery. The blue-only distribution says nothing against guessing blue.

## Printed and map-bit lower bounds

Use a second fixed law. Assign the even Hamming weight offsets in each odd block to the active half, with independent uniform permutations within every half. With probability $1/2$ stay intact. Otherwise choose uniformly one of the $nq$ exchanges given by an active name and a flip of one of its $q$ low digits. The other endpoint of the flip is dormant in the same block. For each intact labelling the two changed printed digits per exchange are disjoint from those of every other exchange. A changed digit specifies its record and the bit to flip, determining both names. Every map-bit probe or single-name membership query on **any** word can touch at most $q$ exchanges because only the two selected records differ.

At depth $t$ follow the intact transcript after fixing the tape and labelling. Untouched edits have identical replies by induction. The average error is therefore at least

```math
\frac12\max\{0,1-t/(nq)\}\quad\text{in print},\qquad
\frac12\max\{0,1-t/n\}\quad\text{by map bits}.
```

This includes a wrong intact answer and survives averaging over labellings and coins. Full recovery implies colour recovery. Reading the full print suffices with free computation. Together with the direct upper bounds this proves the stated orders.

The laws have different uses. In particular a parity mask separates **every** digit flip, so using only those flips for the full-name whole lower bound would fail. All constructions can be padded to intermediate widths with public unused zero outputs, keeping the largest fitting scale, since doubling $k$ multiplies $m$ by a bounded factor. All costs include any added high digits in the print.
