# What must reach the other side of a streaming reduction?

**Claim.** A short YES catalogue forces the same run to retain a large interval at the middle and subsequently revisit it. Even an output begun at the end marker must meet this bound. We first prove a width and distance statement. It uses one cut and gives only a sublinear distance at the thresholds of interest.

## Model

All logarithms are binary. Write $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$ for fixed rational $`1/2\lt\mu\lt1`$. Let $`Y_j(u)`$ contain the increasing binary order tables of functions on $`j`$ bits with at most $`u`$ gates. Binary AND and OR and unary NOT each cost one. Fan-out, inputs, constants and choosing the output wire are free. Put $`A=Y_n(S)`$. For the target use $`M=2^m`$, $`B=Y_m(s)`$ with integer $`s\ge0`$, or just an arbitrary subset $`B`$ of the length-$`M`$ words. If constants are unavailable, propagate them through gates and build a constant final output from one variable and its negation using two gates. This preserves the sets exactly at thresholds at least two and positive arity.

A deterministic transducer $`F`$ halts on **all** length-$`N`$ words with exactly $`M`$ output bits and

```math
x\in A\quad\Longleftrightarrow\quad F(x)\in B .
```

It has finite control of size $`q`$, a separate one-way raw input with pauses and persistent end marker, one initially blank work tape with alphabet $`\Gamma`$ of size $`a\ge2`$, and an append-only output. A step sees the current state, input and work symbols, writes the old work cell, moves at most one cell, advances the input by zero or one, and emits zero to a fixed $`c`$ bits. There is no clock or feedback from the output, even its length. Internal counters cost storage. The work tape can be the integer line or a half-line with a detectable wall at its initial head. Charge all steps including output after the marker. A silent final scan with stationary work head may consume unread bits, changing neither output nor work moves. Cut just after consuming the indicated number of bits, before inspecting the next bit.

Set $`K=|F(A)|`$ and $`h=\log K`$. We only need the image actually used. The general upper estimate is

```math
h\le\log|B|\le\min\{M,(s+1)\log(m+s+2)+O(s+1)\} \qquad (1)
```

where the gate bound applies to the circuit target. For that bound prune a circuit of $`v\gt0`$ gates to its output cone and choose one consumer pin per non-output gate. The chosen incidences form a tree toward the root. Its two child slots per node take at most $`4^v`$ codes in preorder. Gate types cost a factor $`3^v`$. At most $`v+1`$ pins remain to be filled from named nodes, inputs or constants. Sum over $`v\le s`$ including the wire case. This is [Li, ordered width v3, Proposition 1](https://rstation.ai/problems/computer_science/papers/2/v3). In particular $`\log|A|\le S\log S+O(S)=o(N)`$.

## An identity with freedom in the last quarter

The [8 November 2026 v3 text](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) of Hongmin Li's *Tight Ordered Width for Exponential-Threshold MCSP*, §1 and Lemma 5 through (10), has precisely this basis, floor threshold, full Boolean domain and an identity for each fixed order. Its log order is at least $`S\log S-O_\mu(S\log n)`$. Only the matrix would be needed here, without assuming that a pausable machine is a strictly layered program. Here is a direct binary-order version with additional quantifiers. It includes the elementary packing needed for its proof.

Put $`L=N/4`$. Reserve any integer $`0\le U\le S/3`$ for a free last quarter, and set $`u=S-U-5`$. There is a set $`I`$ of length-$`L`$ words for which

```math
\begin{aligned}
\log |I| &\ge (S-2U)\log S-O_\mu(S\log n),\\[0pt]
fffz &\in A && (f\in I,\ z\in Y_{n-2}(U)),\\[0pt]
ffgz &\notin A && (f,g\in I,\ f\ne g,\ z\in\{0,1\}^{L}).
\end{aligned} \qquad (2)
```

Here juxtaposition concatenates quarters. In particular **any** tail can go in a forbidden cross. The diagonal only requires easy tails.

To prove this, take $`D=Y_{n-2}(u)`$. Every diagonal has a circuit from $`f`$ and $`z`$ by a selector using the AND of the top two address bits, its negation, two ANDs and an OR. These five gates fit exactly.

For completeness, $`\log|D|\ge u\log u-O_\mu(u\log n)`$. Set

```math
b=\lceil\log n\rceil,\quad R=2^{\lfloor\log u\rfloor-2b},\quad
G=\lfloor u/R\rfloor-4n,\quad d=\lfloor\log u\rfloor-8b .
```

Eventually $`R=\Theta(u/n^2)`$, $`G=\Theta(n^2)`$ and $`d\sim\mu n`$. Use $`\log R`$ bits for the row and $`\lceil\log(Gd)\rceil`$ bits for the column, together at most $`n-2`$. Ignore spare bits. In each row choose arbitrary values on $`G`$ disjoint groups of $`d`$ columns, zero elsewhere. Precompute all row and used column tests with at most $`2n(R+Gd)`$ gates. For each group prepare the indicator for every subset by ORs of column tests, at cost at most $`Gd2^d`$. For each row OR the $`G`$ chosen indicators, mask by that row, then OR over the rows. This last part uses at most $`RG+R`$ gates. Since $`Gd2^d=O(u/n^5)`$, the savings $`u-RG\ge4nR`$ cover all overhead eventually. The $`RGd`$ choices of bits are independently visible at actual addresses and $`RG\ge u-(4n+1)R`$, proving the estimate.

Join distinct $`f,g\in D`$ when either orientation admits **some** last quarter giving an easy mixed word $`ffgz`$. Choose one such witness per edge. The word recovers the endpoints from its first and third quarters, so there are at most $`|A|`$ edges even after this existential quantifier. Retaining vertices earlier than every neighbor in a uniform random ordering gives an independent set of expected size $`\sum_f 1/(1+\deg f)\ge |D|^2/(|D|+2|A|)`$ by Cauchy–Schwarz. Since $`|D|\le |A|`$, this proves (2) by (1) on the source and the lower estimate on $`D`$. This adapts Li's conflict graph. There is no assumed procedure to find the witnesses.

## How many of these diagonals can cross cheaply?

Pick any allowed tail $`z_f`$ for each row. For the run on $`fffz_f`$ center the work coordinates at the head at the middle input cut. Let $`P_f`$ and $`R_f`$ be the intervals visited up to and from the cut, including the cut position in both. They are intervals because head motion is local. Set $`w_f=|P_f\cap R_f|`$. This measures previously reached cells actually reached again, including the shared endpoint. Let $`C`$ be the number of different internal cut configurations on these rows, without output contents or cursor.

For any integer $`r\ge1`$,

```math
\#\{ f\in I:w_f\le r\}
\ \le\ K\,\min\bigg\{C,\ 8q\sum_{j=1}^r j a^j\bigg\}
\ \le\ K\,\min\{C,16qr a^r\} . \qquad (3)
```

In particular $`K C\ge|I|`$. For the local count, give the complete final YES word, the cut state, the length $`j`$ and position of zero within the intersection, the old contents there, and three flags. Two flags say whether the old interval ends at each corresponding endpoint. A third says whether the wall is at the left endpoint. On the line the last flag is constant. On the half-line the old interval includes the wall.

Suppose two rows $`f,g`$ match. Start with the prefix $`ff`$ and continue on $`g z_g`$. This follows the continuation of $`g`$ in translated work coordinates. Every old symbol it can encounter inside the recorded interval agrees. On any side where that continuation goes further, the old interval ended there on both runs, so further initial symbols are blank. The wall, if encountered, agrees. New writes and head moves therefore agree by induction. The same replay is immediate for identical full internal configurations.

Let $`e_f,e_g`$ count bits already emitted at the cut. If $`y`$ is the common final word, the cross emits

```math
y[0:e_f]\,y[e_g:M],\qquad \text{of length }M+e_f-e_g.
```

A different length would violate total fixed length even on a NO word. Thus $`e_f=e_g`$, the cross produces $`y\in B`$, and (2) forces $`f=g`$. The record is injective. Summing its possible lengths proves (3). Encoding the whole final YES word once avoids any factor of $`M+1`$ for possible prefix lengths. This argument would need revision for a readable output cursor.

For example take $`U=0`$. Then for fixed control and alphabet, if $`h=o(S\log S)`$, there is a run with

```math
w_f\log a\ \ge\ S\log S-h-O_\mu(S\log n).
```

Indeed if the maximum exceeds $`S\log S`$ the conclusion already holds, and otherwise its logarithm costs $`O(n)`$. The same argument with (2) holds for general $`U`$ with $`S-2U`$ in the leading coefficient of $`\log S`$. One such run must have reached at least $`w_f`$ cells before the cut and moved at least $`w_f-1`$ times afterwards. The information bound on $`C`$ is a worst-case width bound over rows. The span bound does not count how many cells changed symbol or how much entropy belongs to each visited cell.

In fact, restrict (3) to diagonals with $`e_f\le e`$ for any fixed $`0\le e\le M`$. Replace $`K`$ there by the number $`K_e`$ of different length-$`e`$ prefixes of $`F(A)`$, at most $`\min(K,2^e)`$. Use just that prefix as label. On a collision, unequal lengths remain impossible, and at equal lengths the prefix suffices to reproduce the second row's complete word. Thus even a huge final catalogue cannot compensate for too little emission **by the cut** unless the tape carries the difference.

## Adverse controls

* **Same output prefix.** An empty output prefix can accompany every stored first half. A machine can buffer the entire input, then start producing bits. Erasing the tape field from the comparison would incorrectly identify such rows. A fixed number of late bits also fits (3).
* **Many rows to one word.** On equality of two halves with a known midpoint, store the first half, rewind, compare during the second half and emit one bit. This takes linear time, $`K=1`$, and the large revisited interval is real. Equivalently use a unary header to supply the midpoint without advice. A full table output can be delayed by replacing either bit by a fixed YES or NO codeword and charging its length.
* **One run with many cuts.** With header $`1^j0`$ followed by $`k\ge3`$ alternating copies of a $`j`$-bit word and its reversal, store one block between markers and sweep it back and forth. Pause the input at turns, reject partial or inconsistent blocks and return one late bit. The first and last blocks each determine the word, so every cut between them has an identity of size $`2^j`$. The same cells are used throughout $`O(kj+j)`$ steps. Adding an independent $`j`$-step charge at every such cut would be false. See the [opening control](../tape-reuse/alternation.md).
* **Input domain.** For an equality-grid promise alone one can transport the comparison result. The rectangle argument used only the stated crosses. A larger time bound based on mixing many continuations needs soundness on every resulting hybrid.

Thus an interval of order $`S\log S`$ suffices to evade the single-cut exclusion when the image is small. Since this is $`o(N)`$, (3) alone does not rule out linear total time. A substantial time exclusion must charge something else.
