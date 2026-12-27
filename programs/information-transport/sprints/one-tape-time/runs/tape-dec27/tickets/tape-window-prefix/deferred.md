# All catalogue-dependent choices can wait for the marker

**Strengthening of the [three-bank construction](prefix.md).** One might object that a length-specific layout already selects something before any input has been read. There is a second implementation. The entire input phase is a fixed deterministic copy on every word of every length. The time order stays $`O(N(1+h)/\log(2+h))`$ with the same closure under common-reference splicing. It uses $`O(N)`$ work cells. This time the reference port must include the phase of the finite control, as allowed in the parent.

For every positive length choose any nonempty catalogue $`Y_N`$. Put $`h=\log_2|Y_N|`$. One fixed finite local nondeterministic relation supplies the following paths across lengths. Its choice of branch on the marker is allowed to depend on the current configuration. For an arbitrary sequence of catalogues that selection function need not have a finite description. In particular it is not an advice-free deterministic machine.

## Copy and layout

Take one initial step right from zero, holding the input. For each bit pass over three cells, moving right each step. Preserve a blank flag, write the bit and preserve a blank label cell. Advance input only on the third step. Each word of length $N$ reaches the marker at time and work position $`3N+1`$. Two histories through arrival on their first differing symbol agree even if one symbol is the marker. The only output is still to come.

On the marker the cursor gives $N$ to the whole-configuration selector. Choose

```math
W=\max(2,\lceil\log_2(|Y_N|+1)\rceil),\qquad
g=\lceil N/W\rceil,\qquad c=\lfloor\log_2 W\rfloor .
```

Group the triples in their original order into groups of $W$. After the final real bit all unvisited cells are zero, giving both the padding of the last group and a dummy group $`g+1`$. Process groups from $g$ down to one. The logical transition is now the suffix version of the free trie in the first construction. Label every distinct live suffix at a group boundary by a separate $W$-bit string and allow one dead label. The empty suffix has label zero. Prepending the current data group determines the next label. At group one write the answer in its first bit. At the padded end the true group length is fixed by $N$. The selector needs the old label, the current data group and the layer. All these reads use information already copied or written.

For group $i$ use the two adjacent groups $i$ and $`i+1`$ as a single frame. The turn positions are

```math
L_i=3(i-1)W,\qquad R_i=3(i+1)W+1,\qquad d=R_i-L_i=6W+1.
```

Frame cells lie strictly between these positions. The new label goes in the third cell of each triple of group $i$. The old label was just written in group $`i+1`$, or is initially zero there. Move to $`R_g`$ from the marker arrival position. Repeat the following operations.

1. Walk left from $`R_i`$ to $`L_i`$. On the last move set the first flag of group $i$ to one. Walk right to $`R_i`$, writing the new label in the designated cells and preserving all other cells.
2. Split the $`6W`$ frame bits into six consecutive runs of $W$ bits, each partitioned into chunks of at most $c$. Clear a unary counter of $`q=6\lceil W/c\rceil`$ cells immediately **right** of $`R_i`$ by walking out to $`R_i+q+1`$ and back. The overwritten cells only belong to discarded groups or blank space. At the beginning of each of the $q$ passes do the same walk to mark the first zero. Preserve the counter otherwise.
3. For the pass of chunk value $s$, take an excursion $`1+s`$ cells right and back with a single stay to turn. Cross the frame from right to left, then immediately return to the right in a **distinct phase**, reading and preserving every cell in both directions. Finish with a second rightward excursion of $`W-s`$ cells and a single stay at its turn. This makes the duration data-independent.
4. For $`i\gt1`$ move left by $`3W`$ to $`R_{i-1}`$, preserving all cells. Otherwise move to cell three, read its bit and halt with that decision.

The selector can use the same action at equal whole configurations even without a clock. After activating a group, its first flag is the leftmost one among flag positions. No counter reaches a pending group's flags. The full tape and the cursor thus identify the group. Before activation in the preparation walk, use the preceding active group, or the absence of any flag on the very first walk. The counter identifies the pass. Excursion lengths follow from the frame. Use distinct states for copy, preparation, proposal, counter operations, excursions, measured crossing, return, transfer and termination, with separate directions and a flag for locating the first zero. All such phase choices are from a fixed finite set.

## Closure and cost

On the measured crossing a cell's visit time within the pass again determines its chunk value. Switching inside a pass whose delay differs from that of the reference would require agreement at the same work position and time in the **measured** phase. The return cannot supply such a port. The unchanged frame therefore equals a donor's whole frame by the argument in [the proof of closure](prefix.md). This includes the two groups of data, flags and labels. In particular it enforces the correct label update. A later frame uses the same label bits on the overlap. All earlier writes in this group, the clearing of stale margin bits, the times of the turns and the movements between groups are determined by these updates and the input. As in the forward construction this proves equality of histories, hence iterated closure.

The usual test is at one length. If one also permits mixed-length donors at common absolute times with defined steps, every step after arrival on the marker must come from a donor of exactly the assembled length, by its cursor and marker. Any change there also requires a reference at that length. With no change there, that whole portion comes from a single donor and reads every copied bit. The copy phase is deterministic for every length. The same closure follows with these public ports.

The time to reach $`R_g`$ from the start is exactly $`R_g`$. With $P$ including the counting walk and $B$ the cost at one group excluding transfer, the time is

```math
\begin{aligned}
P&=2(q+1)+2(W+1)+2+2d,\\[0pt]
B&=2d+2(q+1)+qP,\\[0pt]
T&=R_g+gB+3W(g-1)+(R_1-3)+1.
\end{aligned}
```

This has the stated order. The additional writing and reading of the copy is fully charged. No answer is required at an intermediate cut.

[deferred.py](deferred.py) implements these paths and calls the exact splice check from [checks.py](checks.py). It uses the step types in [paths.py](paths.py). The extension to mixed lengths is by hand. The finite splicing test uses one length at a time, while the complete-configuration and input history tests share their dictionaries across lengths.
