# Two possible messages in total and one accepted message

**Second control for [scale](../../../../../../OBLIGATIONS.md).** This strengthens the image restriction and separates deterministic access from guessing. For every nonempty input length $N$, a fixed linear-time producer has **two** distinct outputs over the entire domain, even including rejections. A fixed linear-time consumer accepts one of them and no other word of that length. The composite decision has the following costs in the [same one-work-tape model](image.md#machines-and-tags).

* Every exact deterministic machine needs $`\Omega(N\log N)`$ work-head moves on all but a $`2^{-\Omega(N)}`$ fraction of the specified positive inputs at every sufficiently large length. A matching deterministic time upper bound holds on all inputs.
* There are one-work-tape nondeterministic recognizers for the decision and for its complement with linear time on **every path**. The selected answer can be checked by guessing one position. On the hard slice the answer only uses a single designated bit and the length.

The lower bound uses a fixed machine correct across lengths, starting blank without a length announcement. The [first control](image.md) uses only same-length soundness and also catches nondeterministic acceptance. The resources separating the two statements matter.

## The two stages

For positive $N$ put $`p(N)=\lfloor\log_2 N\rfloor\bmod 2`$. Starting at the first raw bit, read pairs $0b$ and push their data bits until a one in the tag position terminates this list. This one is the delimiter. Let $j$ be the number of immediately following ones, stopping at the first zero or the marker. Ignore any remaining bits. Select the $`(j+1)`$-st last data bit. If no delimiter occurs or there are too few data bits, select the first raw bit as a default. Denote the result by $`b(z)`$ on nonempty input $z$. Define

```math
F(z)=0^{N-1}b(z),\qquad
D(y)=1\ \Longleftrightarrow\ y=0^{|y|-1}p(|y|) \quad (|y|\ge1).
```

Send the empty word to itself and accept it. At each positive length the all-zero and all-one raw inputs attain the two respective outputs. Consequently the log of one plus the positive image size is exactly one at **all** lengths. Among nonempty words, one bit given in advance for that length would specify the choice completely.

The producer can save the default in control, move right on a zero tag and write on the following data bit. At the delimiter it stays on top. On each subsequent one it pops by a single step left, saturating at the blank bottom. At a zero or the marker it can read the selected bit or detect bottom. Enter a permanent tail mode on a zero or detected underflow, keeping the result in control. Without a delimiter the default applies even on a partial pair. Emit zeros on every input step except the first, then the selected bit at the marker for a nonempty input.

To delay everything until the marker, record one mark per input step at its old work cell. While ignoring the tail move right on each bit, also on the first attempted pop at an already empty bottom. Thus the rightward pushes, leftward pops and rightward tail spend a bounded number of steps at each cell per phase. The delimiter and one incomplete pair cost at most a constant extra. Counts in a fixed alphabet suffice. Return to home and sweep the marked interval. Skip one mark, emit one zero for every other mark and finally the saved bit if any mark existed. There are no gaps between visited old cells. This pays $O(N+1)$ including travel, even when the final movement ends on a fresh cell.

The consumer checks all but the last bit for zeros with one bit of lookbehind. Count all bits with a binary counter at home. Scan through the low ones on each increment and return to the low end. The total number of carry positions in $N$ increments from zero is at most $`\sum_{i\ge1}\lfloor N/2^i\rfloor\le N`$. At the marker find the parity of the top occupied digit's index in $`O(\log(N+2))`$ steps. This includes initialization and one final answer with no supplied length. The consumer's logarithmic space and the [moving interval simulation](image.md#upper-bound-and-late-output) give the upper bound for the composition. The same direct decision works for the delayed variant.

## A common prefix with two uses

Put $`m=\lfloor N/3\rfloor`$ and take $`N\ge12`$. For $`x\in\{0,1\}^m`$ let $`u_x=0x_1\cdots 0x_m`$. On the hard distribution use uniform independent bits for $x$ and the **same** suffix for all $x$, with $`c=p(N)`$,

```math
z_x=u_x\,0c\,1\,0^{N-2m-3}.
```

All these inputs are accepted. More generally, for fixed $`c\in\{0,1\}`$, the regular set

```math
R_c=(00\mid 01)^*\,0c\,1\,0^*
```

always selects $c$. Every accepted length in this set has $`p(N)=c`$. Such lengths contain no infinite arithmetic progression with positive step. Indeed every such progression meets every sufficiently large dyadic interval $`[2^k,2^{k+1})`$, including both parities of $k$.

On the other hand, from the cut immediately after $`u_x`$ one can instead give, for **any** $`1\le i\le m`$, the suffix

```math
1\,1^{m-i}0^{N-2m-1-(m-i)} .
```

It selects $`x_i`$. The exponent is nonnegative by the choice of $m$. The resulting length is still $N$. For two different prefixes pick a position where they differ. Their answers on this common continuation are different. The original deterministic machine therefore has at least $`2^m`$ distinct internal configurations at the cut on the easy suffix distribution, before seeing the next bit. This is where determinism matters. The computation cannot keep a different configuration on the easy continuation.

## Which tiles can advance the input?

Fix an exact deterministic decider. Normalize an early answer by a stationary drain through the marker, keeping the answer. For a chosen $c$, take its product with the finite-state recognizer of $`R_c`$, updated **only** on input advances. Require both to accept. This leaves the work path unchanged. Use the original decider for the distinct-configuration assertion above. The product merely certifies the regular restriction on the paths to be spliced.

For a work edge on one side of home, record the list of all crossings in order. At each crossing save its direction, the state of the product **after** the step and the then-current input symbol, possibly the permanent marker. Each entry has at most $`A=6q`$ possibilities for $q$ normalized product states. The record omits the cursor and the time.

**Duplication lemma.** On an accepting run in the regular restriction, two edges on the same side of home with equal records cannot enclose a strip on which even one input bit is advanced. Charge each advance to the old work cell, including a step leaving the strip.

To see this, orient outwards and call the nearer edge $a$ and the farther edge $b$. A cut at either edge gives alternating inside and outside visits beginning inside, with each crossing step assigned to its departure side. Include a terminal arrival even if there are no further steps. Denote the original accepting run by $P$. Start with $Q=P$. Suppose $Q$ still agrees with $P$ on the inside histories at $a$ and its crossing list there. Form a new run using

* the inside visits of $P$ at $b$, and
* the outside visits of $Q$ at $a$, translated so their first exterior cell adjoins $b$.

The two lists fit by the equal crossing records, including the ending side by parity of the crossing count. Home, and a wall if present, stay on the inner side. Each side follows its own local history starting from blanks. The departure cell is the only cell that a crossing can rewrite. The global input is obtained by concatenating the bits **consumed** in these visits. Their boundary symbols agree even through zero-advance visits, as in the [exchange proof](image.md#the-exchange). Thus the product accepts the resulting word. The input fragments can be reordered. No claim that a fixed contiguous input substring has been repeated is required.

Let $I_a,I_b$ count the advances assigned to the respective inside regions of $P$, and put $`d=I_b-I_a`$. The inside histories and the crossing list at $a$ are retained from $P$ because $a$ lies strictly inside the outer cut at $b$. In particular the new length is

```math
I_b+(|Q|_{\mathrm{in}}-I_a)=|Q|_{\mathrm{in}}+d ,
```

where $`|Q|_{\mathrm{in}}`$ denotes the input length of $Q$. We may repeat with this new run as $Q$. If $d$ were positive, the product would accept an infinite arithmetic progression of lengths in $`R_c`$. This proves the lemma. The proof uses no time bound on the new runs.

### A quantitative consequence

Take the work tiles of [the first argument](image.md#a-rectangle-bound-at-any-one-cut) of width $w$ and choose a shift giving at most $`V=1+\lfloor D_0/w\rfloor`$ visits on a run with at most $`D_0\le N^2`$ moves. Say a tile is active if a step assigned to it advances the input anywhere on this run. Away from home assign an active tile its inward edge, the edge separating it from the next tile toward home.

On either side all these edge lists are distinct. For two such edges the entire nearer tile lies between them and contributes an advance. At most $`V/h`$ tile boundaries have more than $h$ crossings, since the sum of crossings is at most $V-1$. The others give at most $`\sum_{i=1}^h A^i\le 2A^h`$ nonempty lists per side. Thus the number of active tiles satisfies

```math
B\le 2+V/h+4A^h . \qquad (3)
```

The first term allows the initial and clipped tiles. This counts where the input **advances**, allowing arbitrary visits elsewhere with the same input bit still visible.

## Recovering the deterministic cut configuration

Encode the shift, the ordered prefix visits through the cut after $`u_x`$, the state and work position at the cut, each visited tile's activity flag and the state, work location, cursor and current symbol at visit boundaries. Split the cut visit as needed. Take one snapshot at the cut for each active tile visited in the prefix. With $`g=\lceil\log_2\max(2,|\Gamma|)\rceil`$, these records need at most

```math
C(V+1)\log_2(N+2)+gwB \qquad (4)
```

bits for a machine constant $C$. The work positions are bounded by $`N^2`$ relative to home. Use a visit count and fixed-width fields. Activity may depend on the future, which is harmless for counting.

Every other prefix tile has **no** input advances, so its contents at the cut are determined by the record. Start it blank. On each visit replay the deterministic local transitions from the recorded entry using the same stationary input symbol, until crossing out. These visits are complete because the step ending the prefix is an advance. A tile merely entered at the cut gets no new step. Finite durations need neither to be bounded nor supplied for this uniqueness argument. Unvisited cells are blank. Together with the snapshots this determines the original decider's full configuration before inspecting the suffix. Counting the product's extra state can only enlarge the record.

Set $`w=\lceil\sqrt N\rceil`$, $`h=\lfloor\log_A(N)/4\rfloor`$ and $`D_0=\lfloor\eta N\log_2 N\rfloor`$. As in [the rectangle estimate](image.md#applying-the-bound), (4) is at most $`(4g\log_2 A+o(1))\eta N+o(N)`$. Choose $`\eta\gt0`$ small enough to make (4) at most $N/6$ eventually, uniformly for the two product controls. Distinct configurations force distinct records. The fast fraction of the original $`2^m`$ positive words is at most $`2^{N/6-m}=2^{-\Omega(N)}`$. This identifies physical moves on a single run without obliging the machine to return a selected bit or expose its stored prefix.

In general the argument needs a regular restriction with no infinite progression in its accepted lengths, many accepted prefixes with different possible continuations in the **whole** language at the same cut, and a common deterministic configuration per prefix. No length-changing inference is justified from correctness only on powers of two. In fact for this control one supplied bit $`p(N)`$ suffices for a linear decision. Giving it free also defeats the duplication argument.

## A guessing machine avoids the charge

Nondeterministically mark at most one data bit while reading the pairs and save its value in control. Count the total length, the number of complete pairs, the number of pairs strictly after the marked one, and the run of ones **after** the delimiter. Use four binary tracks with low ends at the same home cell. Update the applicable counters sequentially on each bit with input paused if needed. All increments together with the returns cost $O(N+1)$ by the carry bound, including on invalid guesses. Marker comparisons, including the parity of the high index, take $`O(\log(N+2))`$ time.

* With a mark require a delimiter and exactly $j$ later pairs in the data list. Then the saved value is exactly the selected bit.
* Without a mark require a missing delimiter or at least as many following ones as complete pairs. Use the saved first raw bit. Handle the empty input separately.

Exactly one choice of mark or default is valid. On that choice accept for equality with $`p(N)`$, or for inequality in the complementary recognizer. All invalid paths reject in either machine. This even permits unambiguous recognition of both polarities. The guessing path on the easy suffix may store only its last push, whereas other suffixes call for different earlier guesses. A sound accepting path alone does not have to preserve all $m$ alternatives.
