# A reversible probability bound at very small error

**UPDATE · candidate hand proof.** Keep the blank one-head model and prescribed word $X$ of [tape-update-rewrites](../tape-update-rewrites/rewrites.md) at `605d92b8b1945a8719f9a3c55f83373006c5dfaa`. Use $`S=n^2`$, $`N=2^n`$, independent fresh fair coins, almost sure halting and one answer. Let $W$ count transitions that alter a work symbol, including repeated changes. There is no movement or time cap. Let $`\eta_n`$ be the largest acceptance probability on a NO word at this length.

For each fixed machine there are constants $`a_M\gt0`$ and $`C_M`$ such that, for large $n$,

```math
\Pr_X[\text{accept and } W\le a_M N/n^2]
\le 2^{-2n}+2^{C_M n^3\log_2 n}\eta_n.
\qquad (1)
```

Thus if $`\eta_n\le2^{-n^4}`$ and $X$ has acceptance probability at least $`2/3`$, the probability of accepting **and** making more changes than this bound is at least $`2/3-o(1)`$, and $`\mathbb E_X W=\Omega_M(N/n^2)`$. All probabilities on the left are on one fixed input. The proof works for a machine that accepts this single word with high probability and meets the NO bound, independent of what happens on the other YES inputs.

## What must be preserved

Use the [unchanged-visit argument](../tape-update-rewrites/visits.md) at the same revision. Recall three facts.

* The prescribed word has distinct factors at all starts for length $`L=3b`$ where $`b=2^{\lceil\log_2 n\rceil}`$. The unique column toggling on both successive row increments fixes the phase. The aligned row fixes the location. There are at most $`2^H`$ YES words for an integer $`H=O(n^2\log n)`$, by circuit descriptions.
* Cut the path just after every $L$ advances starting at initialization, ignoring any short final remainder. A clean unit contains no change. Its footprint includes both cuts and the intervening positions. Drain after an early answer in extra states. Give every transition one independent fair bit, ignored on deterministic and draining steps. Thus a path with a specified string of $m$ tosses ending at normalized halt has mass $`2^{-m}`$.
* Swapping read-only arcs with equal respective endpoint positions, states and held letters is legal when their work region stays unchanged between the visits. This includes terminal pauses. Any disjoint such pairs consuming at least $L$ bits per arc give distinct words for all choices of swaps, by the first affected slot.

A legal new path alone is insufficient for (1). We must move an entire set of accepting paths to a **single** false word without losing mass to a many-to-one map. We will do this separately for each of a bounded number of descriptions.

## Discarding exceptionally long successful blank scans

The [older blank-walk normalization](../tape-update-rewrites/blanks.md) may insert and delete cycles, changing the probability of the path. Instead we keep the actual coin segments.

Consider an ordinary held bit on a homogeneous blank line. Stop successfully on advancing with no work change. Kill at a change, including a simultaneous one. Until a stop the control has $Q$ states, counting normalized halt and drain conventions. Position is irrelevant on this line. From any state from which success is possible there is a simple route to success in at most $Q$ steps. Its probability is at least $`p=2^{-Q}`$. Otherwise success probability is zero. In each successive block of $Q$ steps, surviving without a stop while still capable of success therefore has conditional probability at most $`1-p`$.

Let $T$ be time through the advance on success. For a fixed $`\lambda\gt0`$ with $`(1-p)2^{\lambda Q}\lt1`$,

```math
\mathbb E[2^{\lambda T}\mathbf1_{\text{success}}]
\le\sum_{j\ge0}2^{(j+1)\lambda Q}(1-p)^j
=:F_M .
```

The expectation counts only successful finite histories. Starting on any real tape, retain a segment only if it reads nothing but blanks and makes no change through that advance. Up to the first contrary observation its behavior agrees with the homogeneous walk, so the same bound applies conditionally at any starting cut. By iterating this estimate over $L$ advances, the exponential moment on a clean unit reading only blanks is at most $`F_M^L`$. A nonexistent unit contributes zero. Use

```math
K=\left\lceil (L\log_2 F_M+3n)/\lambda\right\rceil=O_M(n).
```

A union bound over at most $N$ units loses at most $`2^{-2n}`$ probability. On every remaining path every such blank unit lasts at most $K$ steps. This estimate precedes any conditioning on acceptance or any classification using future work positions. Long pauses that read nonblank symbols remain unrestricted.

## Finding many separated pairs on each path

Consider a remaining finite accepting path. Build the ordered tree from the preceding ticket with this new value of $K$. Put each cell at distance at most $K$ from any changed site in its own leaf, and take the remaining nonempty intervals as leaves. Split the list recursively in halves. The leaf count $J$ and height $D$ satisfy

```math
J\le2(2K+1)W+1,\qquad D=\lceil\log_2 J\rceil.
```

This tree depends on the path. Its recoverability after swapping is essential. Charge at most $W$ units containing a change to their own changes. Assign the others to their smallest containing node by their entire footprint. We use two kinds of selection.

**Interior blank units.** Use all units assigned to nonsingleton leaves. They read only blanks and last at most $K$ steps. Classify by entry and exit states and **exact** signed displacement. There are at most $`Q^2(2K+1)`$ classes on the entire path. Exchange two members of one class using their full original toss strings. All reads after translation to the receiving start are blank because every position within $K$ of that start is never changed and was initially blank. The final work position is correct by equality of displacements. The unit starts at a cut just before the first observation of its first bit and ends immediately after its last advance. It never needs the letter after it. These swaps do not require equal entry letters.

**Other nodes.** Fix a depth. For each node at that depth with assigned units to consider, split time into epochs at changes inside the node interval. A visit is a maximal stretch of configurations in the interval in a single epoch. Each assigned unit touches the pivot, the last site of the left child or the only cell in a singleton. As in the [selection proof](../tape-update-rewrites/visits.md#a-pivot-within-an-interval), take the entire visit between its first and last configurations for one or two assigned units. For three or more use successive disjoint triples, discarding a short remainder. In each triple take the arc between the **first** pivot hits in the first and third units. It contains the middle unit. Each chosen cut is the first hit of this pivot since reaching that cut's input offset, including the configuration immediately after the preceding advance. Indeed each unit starts immediately after an advance or at initialization.

These arcs are time disjoint within a depth and there are at least one fifth as many as the assigned units being counted there. Classify by node, local epoch, arc kind (whole visit or pivot), and the two records of position, state and held letter. There are at most $`2(15Q)^2`$ classes per node and epoch, since both positions belong to a set of at most five cells. A pair within one class can be swapped without translation. The total number of node epochs over all depths is at most $`2J-1+(D+1)W`$.

**Separation.** In either selection, take just the odd arcs in chronological order before pairing. Do this within the whole blank selection, or within the entire chosen depth before classifying. There are now at least $L$ advances in the original unchanged gap between any two retained slots. Match disjoint pairs greedily inside each class. Put $`P=H+1`$. If a selection has fewer than $P$ pairs after this thinning then it had at most $`2(g+2P)`$ arcs before thinning for $g$ classes, since at most one retained slot per class is unpaired.

If neither the blank selection nor any one depth provides $P$ pairs, summing these bounds gives

```math
\begin{aligned}
\lfloor N/L\rfloor
&\le W+2(Q^2(2K+1)+2P)\\[0pt]
&\quad +10\left(2(15Q)^2(2J-1+(D+1)W)+2(D+1)P\right).
\end{aligned}
```

For $`W\le N`$ the right side is $`O_M(n(W+1)+nP)`$. Since $`L=\Theta(n)`$ and $`P=O(n^2\log n)`$, this fails whenever $`W\le a_M N/n^2`$ for a sufficiently small positive constant $`a_M`$ and sufficiently large $n$. Fix any one successful selection of $P$ pairs on each such path, breaking ties deterministically.

## A finite description and a fixed false word

For each pair record the two slots by their **original input offsets** at both ends, and the kind and spatial node number when applicable. List the pairs in a fixed order. Input offsets count bits consumed. Use a fixed numbering of the ordered tree once its leaves are known. Since $`J=O_M(nN)`$, this takes $`O_M(n)`$ bits per pair. No coordinates, times, local epoch numbers, transition counts or states are sent.

Partition the retained accepting paths with small $W$ according to this description. There are at most $`2^{O_M(nP)}`$ classes. For one nonempty class the $`2^P`$ swap masks yield the **same family of words** across all paths in the class, since the original bits and the paired input offsets are fixed. All words have length $N$, and their distinction uses the first differing slot as above. At most $`2^H`$ are YES. Fix one mask giving a NO word for the entire class. This choice is existential.

## Inverting the permutation of tosses

For each path in this class permute its actual toss segments by the fixed mask and keep every intervening segment. On the selected false word the resulting choices execute the same steps within each segment, up to translation in the blank case. In particular the reconstructed path ends at normalized halt and uses exactly the original number of tosses. To see that this operation is one-to-one, start with the description, the fixed mask and the resulting stopped toss string.

1. The target trajectory is determined by its word and tosses. Recover the new input offsets of every slot using the permuted lengths and the unchanged gaps. Every actual change occurs outside the slots at the original work position. These changes have the same order, regardless of the time shifts. They identify **the same ordered tree**, even if individual coordinates are arbitrarily large.
2. In the blank selection the cuts are just the cuts immediately after the specified numbers of advances, using initialization at zero. Permuting equal-length unit words preserves these cuts as input cuts.
3. In the other selection, a whole-visit slot is still a maximal visit of its node in one local epoch. The donor stays inside without changes. The original entrance and departure transitions, when present, are outside the arc and still bound it, whether by leaving the interval or by a change in it. Locate the first advancing step of this slot using its new input offset. Take the unique maximal visit containing this step, using both of its endpoint configurations. This determines the arc including its leading and trailing pauses.
4. For a pivot slot recover each cut by the first hit of the recorded pivot since reaching its new input offset. At the left end the segment from the preceding advance to this cut was in the unchanged gap, or the initial prefix. The spacing of the slots ensures this even after the swaps. At the right end the segment from the last advance was in the incoming donor arc. It still ends at the first such hit. An immediate hit at the configuration following the advance is allowed.

Thus the segment boundaries in the target sequence are unambiguous, and inverting the permutation recovers the source toss string. There is no requirement that the target path choose these slots if the selection algorithm were rerun on it.

The stopped toss strings on one fixed target word are prefix free. Within one description their total mass is at least the original mass mapped into them, by injectivity and equality of lengths. That original mass is therefore at most $`\eta_n`$. Sum over descriptions and add back the discarded blank tail to prove (1).

The argument also preserves a prescribed step cap on the paths being compared, since even the numbers of pauses are preserved in total. For a cap through the original verdict, use the normalized bound with at most $N$ additional drain steps. No such cap is used in (1).
