# A fixed local machine with a short common preparation

Write $`M=|Y|\ge 1`$, $`h=\log_2 M`$ for a catalogue of binary words of positive length $N$. There is **one deterministic finite transition function** for every such experiment. From a common initial binary string of length $`O(1+h+\log N)`$, depending only on $`N,Y`$, it provides equal-duration accepting paths on $Y$ in time

```math
O\big(N(1+h+\log N)\big).
```

Every legal iterated timed assembly against a common supplied reference gives the **entire supplied history** on a word of $Y$. With this same preparation that conclusion holds separately for every nonempty subset of $Y$ used as the supply. The machine in this proof accepts *everything* at length $N$. The distinction is between forcing positive histories to fit together and proving membership from first principles.

## Experiment

Use the [timed rules](../tape-window-joint/closure.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156` and [prefix convention](../tape-window-prefix/prefix.md) at `fe4311c77ac8d2d051f729d66e88a174732f4759` with just the following preparation. Work starts with the advice in consecutive cells from zero and zeros elsewhere. Both heads start at zero and the initial state is fixed. All spacing and delimiters count. No size or head location is a free parameter. Preparation is existential, with no charge or algorithm assumed for finding it. Charge **every** subsequent step, including pauses, the first observation, and the one final decision.

The semi-infinite binary work tape permits a unit move or stay and a write to the scanned cell. The separate one-way input permits a pause or advance with persistent end marker. Only state, current input symbol and scanned bit determine the transition. A splice chooses one donor at each absolute time, taking reads as well as actions. Require legal replay from the common start on a single input. At changes of donor the two public ports agree with the reference in state, time, positions and exposed input symbol. In the original rule successive visits to a cell by different donors also need the transferred bit to occur there on the reference at some cut between visits. Either type of reference restriction alone will suffice here, always retaining actual legal replay. References and donors are supplied paths, including earlier assemblies when iterating.

## A common modulus

Call a prefix live if it extends to a word of $Y$. Interpret a binary prefix as a nonnegative integer, most significant digit first. Equal lengths are essential. Put

```math
K=N^2M^2,\qquad L=4(K+1),\qquad b=1+\lceil\log_2(L+1)\rceil .
```

For every length from one to $N$ take the product of the positive differences of the values of all unordered pairs of distinct live prefixes at that length. Multiply over lengths to obtain $D$, using one for an empty product. There are at most $`NM^2`$ factors, each at most $`2^N`$. Thus $`1\le D\le 2^K`$.

Some integer $`2\le m\le L`$ fails to divide $D$. Indeed each binomial coefficient in row $L$ divides the least common multiple of the integers from one to $L$. For a prime $p$ count multiples of its successive powers in the three factorials for $`\binom{L}{i}`$. Each power contributes zero or one to the valuation, and only powers at most $L$ contribute. This proves the divisibility. The largest coefficient is at least $`2^L/(L+1)\gt 2^K`$, since $`L+1\le 2^{L/2}`$ for these $L$. If every candidate divided $D$, so would the least common multiple.

No factor of $D$ is divisible by the chosen $m$. Hence the binary residue is injective on live prefixes **at each length simultaneously**. Composite moduli are allowed. The proof makes no assertion about a collision with a prefix outside the set. We have $`b=O(1+h+\log N)=O(N)`$ and $`2m\lt 2^b`$.

## Paid operations

Use $b$ logical cells, each with a fixed number of tracks. The preparation contains endpoint flags, the modulus in little-endian order and zeros for the initial residue and scratch. A fixed set of phases runs these operations.

1. Read up to $b$ bits in a left-to-right pass, advancing exactly once on each real bit. Store in input order with a validity flag. On reaching the marker, pad the remaining positions with invalid zeros. At the right end test whether the input is now exhausted, including the exact multiple case. Keep the input stationary through the remainder of the batch. The pair consists of the $b$ bits of the old residue and the $b$ bits of this block.
2. For each of the $`2b`$ pair coordinates, make a full **measured scan** reading the whole pair unchanged, left to right. During every microstep of that scan the selected bit is present in the state, in disjoint states for zero and one. Use a single position flag and a track choice. A preparatory sweep reads the flagged bit, a return carries it back and the ensuing measured scan carries it past every cell. Move the flag right by one during a separate pass, resetting at the left end for the second track. Use fixed-length traversals independent of the selected bit. Entry, exit and motion between physical cells preserve the tag throughout the measurement.
3. For each position of the block in order fetch its bit and validity by another flag sweep. For old residue $p$ and fetched bit $e$, form $`v=2p+e`$ by shifting low to high, storing both $v$ and a trial subtraction $`v-m`$ modulo $`2^b`$ in scratch. The previous digit, current digit, incoming borrow and bit need only constant control. Keep the final borrow. On a return sweep retain $p$ for an invalid bit, choose $v$ on borrow for a valid bit and the difference otherwise. Since $`0\le v\lt 2m\lt 2^b`$, this computes the required residue. All three choices use exactly the same moves and time. Advance the position flag and repeat. Clear or overwrite scratch on fixed sweeps.
4. If the marker was reached, halt with one acceptance there. Otherwise begin the next batch at the left endpoint.

Flags can be laid down, propagated to a neighbor, reset and removed by a constant number of traversals per operation. No phase needs the integer $b$ in control. Each logical cell is a fixed-size binary block, with a zero block for blank. From its first bit scan the block into finite control, rewrite in place and move to the first bit of the requested neighbor or of this block. The stays can pad these finitely many cases to one constant duration. Advance input only on the last microstep of a consuming operation. Keep the measured tag even in the internal states of the simulation. The first and last endpoints prevent any move past the left boundary. This realizes a single binary local function, including on unrelated recurrences of the same observation. Unused entries may be completed arbitrarily.

All branches depending on data use synchronized traversals. By induction on batches, at each fixed length the times, both head trajectories and measured intervals are common on **all** inputs of that length for this preparation. Arbitrarily long stalls count and expose the real current symbol. Nothing assumes that a stall refreshes a symbol. The cost is

```math
O\big(\lceil N/b\rceil b^2\big)=O(Nb)
```

on $`O(b)`$ physical work cells. Using just one real bit per batch with the same scans also works in $`O(Nb^2)`$ time. Batching amortizes the scans. It needs no free table of prefix transitions.

## Why an entire history survives

A legal replay from this start is the unique deterministic run on its assembled word $z$. All supplied paths consume $N$ bits and halt at the marker. The common input schedule gives the same length for $z$. Prefixes through the advance exposing the first difference have identical histories, as in the parent, excluding the newly exposed symbol until observed.

Fix a batch. Its pair on $z$ occurs on some supplied path, by either of the next arguments.

* **Control switches.** Use one reference for this batch. If its pair is equal, take that path. Otherwise choose a differing coordinate. On the corresponding measured scan the state on $z$ differs from the reference at every internal cut. No donor change is possible there. The one donor for the scan reads every physical pair bit at the same time and position as the replay. Thus its pair agrees. This uses no reference rule on work transfers.
* **Cell transfers.** Instead drop the common control reference, retaining a single reference on the links between successive visits to the same cell during this list of scans. Choose a physical pair bit differing from that reference, unless it already witnesses the pair. From its first measured read through its last, both the replay and the reference preserve that bit. Different donors on successive visits there are impossible, even with intervening preparation passes. One donor supplies all its measured reads. At these reads the control tag agrees with the replay in turn for every coordinate. This again gives the whole pair. Use identity rewrites on pair tracks during this period, also in the binary simulation.

In either proof a new reference can be chosen in each batch and at each iteration. Let the assembled prefix through the previous batch be live, initially the empty prefix. The witness donor has the same residue for its prefix of that length. Both prefixes are live, hence identical. The block agrees including all real bits. The extended prefix is therefore live. In the last batch the entire assembled word belongs to the supply, since the witness itself has that word. Determinism gives every step and work configuration of its original history. This proves exact closure by induction on any finite sequence of assemblies. In particular the proof also works for a smaller supply, since injectivity restricts to it.

## More than one control reference

Here we use legal replay without any reference requirement on work transfers.

* For at most $s$ changes of the active reference within a batch, repeat the whole list of measured scans $`s+1`$ times while the pair is immutable. One list has no internal change. This multiplies the time bound by at most $`O(s+1)`$. A fixed $s$ uses finite control, and for $`s=b`$ another flag track implements the repetition. Count changes in the ordered sequence of references used at switches, even across gaps.
* For any **fixed** $`r\ge1`$, permit arbitrary interleaving among up to $r$ supplied references per batch. Use ordered $r$-tuples of pair coordinates, allowing repetitions. Carry the chosen tuple of bits through its measured scan. If the pair differs from every reference, choose one distinguishing coordinate per reference and pad the tuple. No reference agrees with the state anywhere inside that scan. The same witness proof works. Nested flags on $r$ tracks enumerate all tuples. Fetching the bits and measuring take $`O_r(b)`$ per tuple, including the moves for the flags. Time is $`O_r(Nb^r)`$, space $`O_r(b)`$. The machine can depend on the fixed cap $r$.

These guarantees allow the references to depend on the assembled history. A restriction to a common word across the whole experiment would be stronger than needed.
