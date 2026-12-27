# The cost of one preparation independent of the catalogue

For the [same positive experiment](proof.md), require **the same deterministic run on each word in every two-word catalogue containing it**. In particular this is required of a single fixed local machine starting blank. Equal duration on a pair now forces equal duration on the full cube at length $N$. No soundness on any outside input is assumed. Then the optimal universal time, even if the upper bound must serve every nonempty catalogue, is

```math
\Theta\left(\frac{N^2}{1+\log_2 N}\right).
```

The lower bound allows any fixed common starting tape depending only on $N$. The upper bound starts blank with no length parameter. The difference from [the padded family](../tape-window-prefix/result.md) at `fe4311c77ac8d2d051f729d66e88a174732f4759` is the requirement to serve **every pair** at one length. A particular family can have a fast implementation.

## Lower bound from one substitution

All words accept. Study their $`2^N`$ unique paths together only for analysis. Let $T$ be the common time. Take $N$ sufficiently large and assume $`T\le N^2`$ since otherwise the bound holds. Adapt the [one-slot record](../tape-window-prefix/sharpness.md) from the same revision, with

```math
H=\lfloor N/2\rfloor,\qquad w=\lfloor H/8\rfloor .
```

On each path tile the tape into intervals of $w$ cells, padding beyond the left boundary. Pick a translate with at most $`X\le T/w`$ crossings between consecutive departure cells, by averaging over the $w$ translates. A step belongs to its departure tile. Number its local part by dividing the number of earlier input consumptions in this tile by $H$ and rounding down. Count an advance on a real bit as one consumption. All stalls count as steps. A tile and a part specify a slot. There are at most $`F\le N/H`$ changes of part summed over tiles, counting between consecutive uses of each tile. The total number of visits, meaning maximal intervals of consecutive steps in one slot, is at most $`1+X+F`$.

Record each used slot with its translate, tile, part, number of visits $v$, and flags for whether it has an earlier or later part. Record both public ports of every visit, including absolute times, state, head positions and currently exposed input symbol. Record the $w$ tape bits of the tile before the first visit if there is an earlier part, and after the last visit if there is a later part. The consumed set $J$ is fixed by these records, via the endpoint cursors, with $`j=|J|\le H`$.

Take two distinct words having a common such record. **Use just these two words as the catalogue.** Into the first path, acting as reference, insert all visits of the second specified by this record. The absolute ports agree. On any stalled symbol trace forward to its advance or to the marker. A donor change preserves the cursor and exposed symbol, so the replay reads exactly the second word on $J$ and the first elsewhere. The donor starts with the right tile by the snapshot or common preparation. There is no other use of that tile between substituted visits. Every donor write is in the tile, and the last snapshot restores the reference if the tile is needed again. Thus whenever successive visits to a cell have different donors the value agrees with the reference at an intervening entry or exit cut. This is a permitted assembly even with both reference rules. The argument also covers visits at the initial or final step.

The resulting word must be one of the pair. Consequently among **all** words with that record any two agree on $J$ or on its complement. If two differ on $J$ then they agree on the complement, and every third differs on $J$ from at least one of those two. So the entire record class fixes one projection or the other. Unlike in an argument using distance, the fixed side can be the complement. Its size is at least $j$ either way. The uniform mass of words having the record is at most $`2^{-j}`$.

For a fixed control bound, fields for the header and each port pair can be padded to $`C(1+\lceil\log_2 N\rceil)`$ bits each, with $C$ constant. Every count, time and position has size at most $`O(N^2+1)`$, including signed translated indices. The header specifies the number of pairs and the number $a$ of snapshots. This gives a prefix-free code with length

```math
D=C(1+\lceil\log_2 N\rceil)(1+v)+aw .
```

By the mass bound, the probability of seeing *any* slot with $`j\gt D`$ is at most $`\sum 2^{-D-1}\le 1/2`$ over the code. On a remaining word sum over slots, using at most two snapshots per part change and at most as many slots as visits. This gives

```math
N\le 2C(1+\lceil\log_2 N\rceil)(1+T/w+F)+2wF .
```

Since $`2wF\le N/4`$, $`F=O(1)`$ and $`w=\Theta(N)`$, the lower bound follows. The choice of translate can depend on the entire run. No conditioning on a revealed transcript is used. A bound on movements alone would need a separate cap on time to price its fields.

## A blank deterministic implementation

The [timed sweep idea](../tape-window-joint/closure.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156` encodes a chunk by its starting delay. Here the delay must be generated by actual local transitions. Both the waiting and the compensating counter run **at the chunk**, which avoids transporting its bits individually across the tape.

Copy the input in order to consecutive logical cells with endpoint marks. Keep that copy immutable. On reaching the end marker stop advancing input. On spare tracks compute a unary segment of length

```math
k=\max(1,\lfloor(\log_2 N)/2\rfloor)
```

at the left. For example, begin with an active mark at every real cell, then repeatedly keep only the even numbered active marks by left-to-right passes, counting from one. Detect whether any survived each pass. There are exactly $`\lfloor\log_2 N\rfloor`$ nonempty halvings. Append one unary mark at the left for each second success, ensuring at least one in the end. Return passes and finding the first free unary position cost $`O(N(1+\log N))`$ in total. A one-cell extension for a right sentinel suffices for these scans.

Use the unary segment to mark a moving window of $k$ consecutive positions on a separate track, initially starting at the left. Process successive disjoint chunks of $k$ bits in order, padding the last on spare cells beyond the end with zeros. Detect the last chunk by the end of the real copy. In each round do the following.

1. At the window, copy its digits in order and their complements onto two local counter tracks. Take the first digit as least significant. For value $u$ the two numbers are $u$ and $`2^k-1-u`$.
2. Delay locally for $u$ iterations. Then walk to the left endpoint, make one measured forward sweep reading the **entire real copy**, and return from the right to the marked window.
3. Run the complementary delay for $`2^k-1-u`$ iterations. If this is the last window, answer once with acceptance. Otherwise advance the window by $k$ and repeat.

Here are implementation details for the fixed-control timing.

* Start each delay with a fixed full zero test, returning to the start. Each nonzero iteration decrements from low to high with a borrow, tests the new value for zero along the way and returns to the start. Never exit a sweep early. Use equal-length steps for the two counters, including branch and turnaround, with fixed entry and exit overheads. Each iteration takes the same positive $`c(k)=O(k)`$ physical steps. Hence every round starts at a common time for this length and chunk number. The measured sweep starts at a data-independent base time plus $`c(k)u`$.
* To move the marked window, give each of its $k$ cells one unused flag. During each shift consume one unused flag and shift the whole segment with its flags one cell right. Sweep with a one-cell buffer, extending onto a blank track as needed, and return. A sweep detects whether flags remain. Reset them on completion. This takes $`O(k^2)`$ time. Neither the copy nor its end flag moves. In the last window the padded region has length less than $k$.
* Use distinct measurement states, never reused outside the measured sweep. Compile each fixed-track cell to a constant-size binary block as in [the prepared construction](proof.md). During measurement include the microstep number in control. Within a sweep the work position and state together determine the offset. Indeed the logical cell index increases strictly from one logical step to the next, and at a given microstep the physical offset from the cell start is fixed. Endpoint operations may use separate phases. Include all reads of the copy inside the measured interval.

Thus the prescribed round costs $`O(N+k2^k+k^2)=O(N)`$. With $`\lceil N/k\rceil`$ rounds this proves the upper time bound, including the initial computation. Every movement, zero test and pause is charged. The only parameters in the machine are constant track and phase conventions.

In a legal assembly the deterministic run on the assembled word has this same round schedule. If the word differs from the common reference, choose a differing chunk. At any internal cut of its measured sweep, matching the reference state and work position would place the reference in the same round, same sweep and same offset. Its delay would be equal, contradicting the differing chunk. No donor switch can occur inside that sweep. The whole copy is therefore read from a single supplied word during the sweep. To see this last point, a donor at every measured step has the same measurement phase and head position as the replay, and the copy was finalized at the marker. This proves membership in the supply and hence exact history closure, also on iteration. It works for every nonempty subset under the common-reference rule.

The lower bound relies on universality over pairs for **one shared deterministic process**. It does not apply to a machine chosen separately for each catalogue, a selector whose earlier choices depend on the catalogue, or a single target at each length. The prepared construction changes precisely this quantifier through its initial bits.
