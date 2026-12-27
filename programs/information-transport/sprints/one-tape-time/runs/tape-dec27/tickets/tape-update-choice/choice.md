# Local coins can replace exponentially many edits

**UPDATE · counterexample to the proposed probability bound.** A fixed local machine can answer on **every array** using $`O(d)`$ distinct changed cells on **every path**, with one-sided error exponentially small in $d$. Every path halts. Its expensive operation is making fresh choices while scanning unchanged cells. Neither a distribution on the initial tape nor repeated coin tosses at a small set of work positions can do the same.

## Setting and quantitative answer

There are $`2^d`$ rows, each a string of $`d\ge1`$ bits. For an array $A$, supply one common preparation consisting of the work tape, head position and state before the first bit of the query. It may depend arbitrarily on $A$ and $d$. The machine must answer whether $`z=A[i]`$ on every input $`i\,z`$, with both fields of length $d$. Use one head moving at most one work cell per step, a fixed finite alphabet and finite control, a separate one-way pausable input with permanent end marker and one bit at halt. The local rule sees the state and current symbols. It can use a fresh independent fair coin. No reset, time observation or absolute coordinate is available.

Count by $E$ the number of distinct cells whose symbols change at least once after the cut through the decision. Restorations count, multiple changes at one cell count once, and writes of the current symbol are free. Count by $B$ all visits at which the two local actions differ, whichever action occurs.

For every **fixed** $`k\ge1`$ there is a machine with $`O(k)`$ states over a common constant alphabet and a deterministic preparation for each array. On every path

```math
E=O(d+k^2),\qquad B=O_k(d\,2^{13\lceil d/k\rceil}).
\qquad (1)
```

It never accepts a mismatch. On every positive query its acceptance probability is at least

```math
1-k\,2^{-\lfloor d/k\rfloor-k-2}\ \ge\ 7/8 .
\qquad (2)
```

In particular take $`k=1`$. For **any** fixed $`c_M\gt0`$, eventually every path has $`E\le 2^{c_M d}`$, so the probability of accepting within this budget is at least $`1-2^{-d-3}`$ on every positive. No exceptional arrays or addresses are necessary.

## How a scan selects a physical divider

First solve one stage with $a$ address bits and $`2^a`$ consecutive child records. In the single-stage case $`a=d`$ and each child contains one row. Each child carries its literal number in $a$ bits, in increasing order from zero. Between each pair of consecutive children put one divider. Their depths are defined by bisecting the ordered list recursively. The divider splitting the whole list in half has depth one, the two splitting those halves have depth two, and so on. The last dividers have depth $a$. The depth is represented physically by a run of $`6h`$ identical marks for a divider at depth $h$, followed by a terminator. There are separate writable flag cells at the dividers and at two outer guards.

Maintain an interval of whole children strictly between flags for the left and right boundaries. To draw a divider, sweep right from the left boundary. At each internal divider toss one coin per mark, succeeding if all are heads. On a tail scan past the remaining marks. Take the **first** success. If the sweep ends without success, walk back and try again with fresh coins. No divider or child cell is changed during this search. The full machine limits the number of sweeps, as specified below. Analyze the uncut draw first.

Suppose the interval consists of the children below a genuine node of the bisection and contains at least two children. Let its middle divider be at depth $h$. Its success probability in an isolated test is $`p=2^{-6h}`$. At relative depth $j$ there are $`2^j`$ descendants, each of probability $`p\,2^{-6j}`$. In a single sweep the probability of a nonmiddle winner is therefore at most

```math
p\sum_{j\ge1}2^{-5j}=p/31 .
```

The probability of **some** winner is at least $p$. One can presample the middle test even when an earlier success stops the sweep. Conditional on reaching a successful sweep, the wrong-divider probability is at most $`1/31\lt1/16`$. The same holds for the first successful sweep under repetition, by summing over preceding failed sweeps. This proof permits scan-order bias. The expected number of sweeps is at most $`1/p\le 2^{6a}`$. Even a malformed nonempty interval of dividers has a success probability at least $`2^{-6a}`$ per sweep.

## Certifying a proposal without marking the other samples

Put $`s=a+k+2`$. Read this digit of the address into a fixed scratch area at the start of the stage, using one prepared slot per bit. Leave the rest of the input paused. Start with the outer guards active. Use at most $`2s`$ attempts in the stage.

1. If a split is needed, draw a divider. Mark this one proposal. A mark changes neither its test nor the set of internal dividers.
2. Make $`2s`$ more independent draws from the **same interval**. On each draw inspect only whether its winner bears the proposal flag. Carry that one bit back to scratch and tally it there. Do not mark a witness to a vote.
3. On at most $s$ matches, clear the proposal and try again with the same interval and digit position. On more than $s$ matches, use the next stored bit. For zero make the proposal the new right boundary, retaining the left. For one make it the new left boundary, retaining the right. Clear the displaced flag. Move the scratch cursor to the next bit.

If a split is still needed but no divider remains, report stage failure. After $a$ accepted splits require a unique remaining child and check its literal number against the **entire** stored digit. A missing child, extra child, wrong number or exhausted budget gives stage failure. A zero-length digit just selects the only child. On stage failure drain and reject. After all stages compare the unique chosen row with $z$ in order and answer at the marker.

Passing a stage guarantees the correct child regardless of the intervening random choices. This gives one-sided soundness, including paths that accepted a wrong split. On correct splits the successive subintervals are exactly those determined by the bits read so far.

## Reliability and finite limits

Analyze first without a sweep limit. Up to the first mistaken split, call a draw bad if it misses the actual middle. Given the past at the start of any such draw, its probability of being bad is at most $`1/16`$. For any $`2s`$ opportunities with this conditional bound, the probability that at least $s$ are bad is at most

```math
\binom{2s}{s}16^{-s}\le 4^{-s}.
\qquad (3)
```

For each fixed subset of $s$ positions multiply the conditional bounds and then take the union. Trials stopped early can be padded with never-bad outcomes. Apply this to proposals only while the interval is genuine, stopping the count at the first mistaken split, and to each fresh batch of votes begun in a genuine interval.

If fewer than $s$ votes in a batch are bad, the vote accepts exactly when the proposal is the middle. Outside the $`2s`$ possible vote failures and one proposal-count failure, all splits are correct and there are enough good proposals to finish. Indeed an unfinished stage with $`2s`$ attempts would have more than $s$ good proposals, although only $`a\lt s`$ splits were needed. Thus failure probability so far is at most $`(2s+1)4^{-s}`$.

Limit **all** sweeps together within the stage to $`2^{12s}`$, using a $`12s`$-bit scratch counter with an overflow flag. Even if an earlier mistake has produced a different interval, a draw either detects no divider in one sweep or has mean at most $`2^{6a}`$ sweeps. The expected total in the uncut stage is at most $`2s(2s+1)2^{6a}`$. By Markov's inequality the chance the cap interferes is at most $`4^{-s}`$, using $`2s(2s+1)\le 2^{4s}`$ and $`a\le s`$. Couple up to that cap. The stage fails with probability at most

```math
(2s+2)4^{-s}\le 2^{-s}\qquad (s\ge3).
```

Each sweep uses at most $`6a\,2^a`$ binary choice opportunities, regardless of how often the default action occurs. This uniform cap includes **all** failures and verifications. Deterministic motion between sweeps does not consume coins.

## Local implementation and the state budget

Split the address into $k$ successive digits with lengths $`a_j`$ differing by at most one. Nest the stages in physical order. Inside each child record place the entire next stage for that address prefix, or the literal value for a leaf. Only one chain of stages is used. A stage has an anchor, scratch, a left guard, alternating children and dividers, and a right guard. Its child header and the copy of the child's literal number precede the child's body. All searches use the same head moving one cell at a time.

Here are details of the finite-control implementation.

* At a single stage, a failed draw sweep can return left to scratch by scanning for the anchor. On success, walk back along the tested marks to the divider's flag. For a proposal set the flag, for a vote read it. Return to scratch. Each new sweep first finds the active left boundary and tests only the dividers strictly before the active right boundary. The proposal is distinct from those boundaries. After a vote decision, carry the required action from scratch and make ordinary passes to find the proposal and displaced flag. No coin is required for locating a marked site.
* Slots, counters, tally and cursors are on delimited tracks of total length $`O(s)`$. For instance give the attempts $`2s`$ unary slots. For each batch use $`2s`$ vote slots and a row of tally slots with a fixed sign at the majority threshold. They can be cleared and reused. The sweep counter is binary with unit-step carries. Lengths, including the limit, are represented in the preparation. One bit or a finite set of action flags suffices while traveling from one field to another.
* Check the final child number by marking progress on this one copy and on the scratch digit. Shuttle a bit at a time between their first unused slots. The remaining child can be found again from the left boundary. This uses at most $a$ extra changed sites in the child. No other child number is changed. The query input has not moved during the search. At the next stage consume the next digit only. At a leaf a single mismatch bit suffices for the comparison with $z$.
* For several stages, tag every structural header, including the anchors, by its stage. A header has an opening bracket, $k$ slots with a single distinguished slot, a closing bracket and a type. No other bracket symbols occur. To test the current stage, count down its zero-based number from the first slot, inspect the resulting slot and count back up on the return to the opening bracket. This restores the stage number. Preserve only the test bit, desired direction and a finite phase. On a miss continue the scan in the original direction beyond the opening bracket. A match permits reading the type and the adjacent fields. Thus returns to the anchor and forward searches can ignore the headers of all nested stages. In particular, passing a different stage's divider has **no** random transition. This level test uses $`O(k)`$ states and constant alphabet, as in [the earlier deterministic tree](../tape-update-address/tree.md#finding-the-correct-header-with-finite-control). The stage number is the only state component of growing range.

Outside the scratch and final number, at most one divider flag per attempt changes, plus the two guards. This counts even rejected proposals and displaced flags. There are $`O(s)`$ changed cells per stage. Summing gives (1), since $`\sum_j a_j=d`$ and $`\max_j a_j=\lceil d/k\rceil`$. The conditional failure bounds sum to at most $`k\,2^{-\lfloor d/k\rfloor-k-2}`$. This proves (2). For fixed $k$ the layout has size $`O_k(d2^d)`$, since there are at most $`2^d`$ child records at any one stage, each with $`O_k(d)`$ local overhead. Travel can be large. Even charging a full layout traversal per sweep and polynomially many more per digit gives a bound $`2^{(1+12/k)d}\,\mathrm{poly}_k(d)`$ on steps for fixed $k$.

## Zero error if the hard cap on changes is relaxed

For one stage keep the digit stored until a child passes the literal check. On failure walk over the layout, restore the trial flags and counters and start another independent trial. No physical reset is used. The only consumed input is still the stored address. Each trial finishes and succeeds with probability at least $`1-2^{-d-3}`$. Hence this version halts almost surely with zero error, has expected $`O(d)`$ distinct changes and uses only $`O(d)`$ changes with probability at least $`1-2^{-d-3}`$. The expectation follows by bounding the union of changed sites by the sum of trial costs. A rare series of failures can change many sites. The bounded-error machine already has the stronger per-path cost guarantee.

## Why the deterministic compression breaks

Across a cut the arriving state and fixed input letter can specify **a distribution** over the first fresh event. They no longer specify its location. Here a proposal from the same left boundary can mark every divider in the interval with positive probability. More importantly, winning probabilities can identify the middle of each newly delimited interval with high reliability. Skipping all rare successes as individually negligible would destroy this behavior after repeated scans. The power comes from actually traveling to and tossing coins at many distinct candidate sites. A distribution on tapes chosen before the input cannot supply that operation with deterministic local transitions.
