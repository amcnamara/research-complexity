# How much agreement of local actions can accepting paths satisfy?

This test strengthens the original **accepting-path** question in another direction. It keeps the [parent rules](../tape-window-joint/closure.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156`, including a single reference and the requirement that a change between visits to one work cell match its reference bit at some cut between those visits. Here the work contents evolve during timed passes. Matching at some cut can be weaker than matching immediately before a read.

**Result.** For any nonempty catalogue $Y$ at length $N$ with $`h=\log_2|Y|`$, the same order $`O(N(1+h)/\log(2+h))`$ is possible even when every two selected steps with equal

```math
(\text{absolute time},\ \text{work position},\ \text{cursor},\ \text{state},\ \text{input symbol},\ \text{work bit})
```

must have equal local actions. The selector also agrees on equal whole configurations with the scanned input, without a clock. Requiring both equalities does not make these actions functions of the state and two scanned symbols alone. If time is omitted from the displayed tuple while retaining both head positions, a one-bit version costs $`O(N(1+h))`$. The relation is still fixed finite local nondeterminism, with the same binary tape and output conventions as in [the basic result](prefix.md). These tables constrain **selection**. Time and coordinates do not become primitive observations of the relation.

Only the designated accepting words must be supplied. Other inputs may have unsound branches. The supplied paths are prefix-consistent, closed under every required common-reference splice, and hence stable under iteration. This result and the all-input construction in [the basic result](prefix.md) have different guarantees.

## Changing a prefix code one bit at a time on the tape

Put $`W=128(1+\lceil h\rceil)`$, $`c=\lfloor\log_2 W\rfloor`$. Split the input into consecutive chunks of $c$ bits with the last possibly shorter. Write $`x_i`$ for chunk $i$ of $x$. Keep a $W$-bit vector, initially all zero. At layer $i$ update by coordinatewise addition modulo two,

```math
p_i(x)=p_{i-1}(x)\oplus v_i(x_i).
```

The increment for a chunk is shared by all paths reading it at this layer. The choice of tables below is for the experiment. No table has to be computed by the local machine.

For each ordered pair $`x,r\in Y`$ whose prefixes through layer $i$ differ, maintain a set $`D_i(x,r)`$ of at least $`W/8`$ coordinates where their two vectors differ. This set is for the proof only.

1. If $`x_i\ne r_i`$, take all differing coordinates on which $`v_i(r_i)`$ is zero. Require at least $`W/8`$ such coordinates.
2. If $`x_i=r_i`$ and the earlier prefixes differ, carry forward the previous set unchanged. Adding the same vector preserves each difference.
3. For every pair whose earlier prefixes differ, require at least one member of $`D_{i-1}(x,r)`$ on which $`v_i(r_i)`$ is zero, regardless of whether this layer's chunks agree.

These requirements are simultaneous. Fix all previous layers, and choose at the current layer independent fair vectors for distinct chunk values. For a pair in rule 1, conditional on the past, each coordinate qualifies independently with probability one quarter. For the resulting count $Z$,

```math
\Pr[Z\lt W/8]\le 2^{W/8}\mathbb E[2^{-Z}]
   =2^{W/8}(7/8)^W\le e^{-W/32}.
```

The last inequality uses $`\ln 2\lt3/4`$ and $`\ln(7/8)\le-1/8`$. For rule 3 the failure probability is at most $`2^{-W/8}`$. The sum of these bounds times $`|Y|^2`$ is below one. Fix a successful layer and continue. This avoids any factor for the number of layers, including when the input is much longer than the catalogue size. In particular the labels distinguish distinct prefixes of equal length at the chunk boundaries. That injectivity by itself will not suffice for the proof.

## A causal timed update with only the specified action agreements

Place the core of $W$ cells between sentinels $`m=W+c+1`$ and $`m+W+1`$, leaving room for excursions on either side. Walk from zero to $m$ with input held. Traverse the core once per chunk, reversing direction each time. Denote the chunk length by $b$ and its binary value, high bit first, by $s$. At the departure sentinel do the following.

* For each of the $b$ bits step one cell farther out into the departure margin. Copy the bit there on a stay. If it is one, make an additional trip outward and back of distance $`2^{b-1-j}`$ each way for bit index $`j=0,\ldots,b-1`$, preserving the cells. On the next outward step to a fresh slot advance to the next input bit if there is one in the chunk. Hold the last bit. After its copy and possible trip, walk back $b$ steps to the departure sentinel. This phase takes $`3b+2s`$ steps. At the advance into the next slot no read of the newly exposed symbol has occurred.
* Cross the core in $`W+1`$ steps, adding the chosen increment to the scanned bits in physical coordinate order. Read and write each core cell just once. A cell of traversal rank $l$, starting at zero, is visited at relative time $`3b+2s+1+l`$.
* From the arrival sentinel go out on its exterior side by $`2^c-s`$ cells and return, preserving everything there. On one stationary step advance the input past the held bit. The cost of this row is $`3b+W+2+2^{c+1}`$. On the marker accept in one last step.

Use distinct states for setup, beginning a chunk, copying, the extra trip in each direction, resuming acquisition, returning to the departure sentinel, crossing, the two compensation legs, finishing a chunk and halting. The resumption state can start the return for the last bit. Only the actual moves, stays, scanned symbols and updates are local actions. All paths use the same finite relation, independently of the numerical parameters. The space is $`O(W)`$ and the time is $`O(W+\lceil N/c\rceil W+N)`$, as claimed.

We can specify these schedules on every input by extending the increment tables arbitrarily to missing chunks. Only $Y$ supplies donors. The schedules satisfy the two action agreements.

* During acquisition the cursor identifies the bit and the layer. Positions and phases locate the bit's copy and both ends of its possible trip. No unseen bit affects an action. The cursor stays on the last bit throughout the core crossing and compensation. The row start time is data-independent. At a core visit, time and position recover $s$ from the visit formula, hence the entire increment and its relevant coordinate. On the outward compensation leg subtract the distance already traveled from the current time to recover the arrival time at that sentinel, which also determines $s$. Other actions are fixed by the positions, phase and scanned symbols.
* Alternatively the whole configuration, including cursor, recovers the same information without time. The copied bits remain in the departure margin throughout the crossing and compensation. Each leg is monotone and direction is distinguished by the phase. The preceding input need never be recovered from hidden history.

Thus a legal replay on any word follows its specified schedule step by step. Indeed the absolute time, port and scanned bit agree with the supplying step, and the schedule on the assembled input has the same local action for that tuple. This induction starts from the common blank configuration. All paths of the same length have the same duration. It remains to show the assembled word is one of the donors.

With one-bit chunks take $c=1$ throughout the schedule. The held bit itself supplies $s$, so even time is unnecessary for agreement at equal positions, state and scanned symbols. The cost becomes $`O(NW)`$.

## Why ownership persists across updates

Fix reference $r$ and assembled word $z$. Say a row is changed if $`z_i\ne r_i`$. Because every donor visit to a given core cell is timed by that row's chunk, all the supplying donors in row $i$ have chunk $`z_i`$. In a changed row the reference visits each core cell at a different time, so no internal donor switch can occur. A single donor supplies the entire core crossing there.

If there is no changed row then $z=r$. Otherwise let $k$ be the first changed row and let $x$ supply it. Its incoming vector must equal $`p_{k-1}(r)`$, since the legal replay has followed the reference chunks up to then and the sweep reads each old bit before updating it. Prefix separation gives $`x_{\lt k}=r_{\lt k}`$, where the subscript denotes chunks strictly before $k$. Thus $x$ agrees with $z$ through row $k$. Every coordinate in $`D_k(x,r)`$ has owner $x$ on this row.

Inductively suppose $x$ agrees with $z$ through row $i$ and owns every coordinate in $`D_i(x,r)`$ there. At each such coordinate the bit just written by $x$ differs from the reference bit after its row $i$ visit. We need to protect the **whole gap** from the assembled write through the next assembled read.

* At the first end of the gap, if row $i$ was changed, rule 1 on increments means the reference did not change that coordinate there. If the row was unchanged, the visit times coincide. In both cases there is no chance to match an earlier reference value after the assembled write.
* If row $`i+1`$ is unchanged, the next visit times also coincide. There is no intervening visit by the reference anywhere else, since all excursions are outside the core. A change of owner on any member of $`D_i(x,r)`$ would violate the reference cell rule. Thus $x$ supplies at least one cell at the new row, has chunk $`z_{i+1}=r_{i+1}`$ and retains the entire set by rule 2 on increments.
* If row $`i+1`$ is changed, choose a coordinate of $`D_i(x,r)`$ by rule 3. The reference leaves that coordinate unchanged at its next visit. Even if this visit occurs before the assembled read, the gap offers no matching reference bit. Thus $x$ still supplies this coordinate. The new row is changed, so $x$ supplies the entire row, agrees with $`z_{i+1}`$ and owns all of $`D_{i+1}(x,r)`$.

This proves $z=x$. The response on the marker and the entire trace are canonical by local action agreement with the clock and positions. Every splice therefore returns one of the paths actually used, including the reference as a possible provider. Induction gives closure at any finite number of iterations. In particular any subset of this accepting supply is itself closed.

## Why merely having distinct prefix names can fail

For this test use two core cells and one-bit chunks. Write coordinate one first. Take

```math
d=00001,\qquad r=01000,\qquad e=10000 .
```

For input zero use increment `00` on every row. For one use respectively `01`, `10`, `00`, `00` and `11` on the five rows. Every layer separates all distinct live prefixes. At the end of row two the vectors on $d,r,e$ are respectively `00`, `10` and `01`. They stay that way through row four.

Nevertheless the trace of `00000` has a compatible accepting assembly with reference $r$. Use $d$ through the first two rows. On each of the last three rows take the first core cell from $e$ and the second from $r$. These reads see zeros and preserve them. Keep the third row's exterior steps on $d$, including entry to row four. On the fourth row use $d$ on the right exterior and $r$ on the left. Use $r$ outside the core on the last row and for acceptance. The first cell was visited earlier in row two on $d$ than on the reference. Its gap before row three therefore contains a cut when the reference still had zero. This permits the transfer to $e$ even though the reference has one by the next visit. The external holds and other handoffs are covered in the finite replay. The chosen increments violate rule 1 on the pair $`(d,r)`$ at row two. This is an example of an invalid choice of tables for the strengthened construction.

## Evidence

[Carry.lean](Carry.lean) checks the owner induction in `PrefixCarry.propagate` with the first changed row given. A live coordinate is a member of $`D_i(x,r)`$, a safe one is unchanged by the next reference increment. The hypotheses are the initial ownership, uniformity of a changed row, existence of a surviving coordinate, impossibility of the indicated owner changes, and persistence of live coordinates on an aligned row with this donor. Those hypotheses are proved above by hand. Run `lean -t 0 -DwarningAsError=true PATH/Carry.lean` from `lean/`. On Lean 4.19.0 the axiom report lists `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B carry.py`. [The check](carry.py) uses the elementary step types from [paths.py](paths.py). It verifies both action agreements on the finite supplies. For widths 16 and 32 it finds masks satisfying the three conditions on six words apiece. These small widths are tested directly, outside the sufficient probabilistic estimate. It checks 384 candidate and reference pairs using necessary core conditions. It allows every reference value attainable in the gap, drops the margin constraints, and even relaxes the joint choice among indistinguishable whole-row providers after checking eligibility. No outside word survives. The unprotected example is a full 60-step replay including every public port and every successive cell transfer, with one transfer needing the earlier value.
