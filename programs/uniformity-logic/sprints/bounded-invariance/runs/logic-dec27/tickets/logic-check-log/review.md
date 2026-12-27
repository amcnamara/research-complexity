# Three logarithmic head-distance claims

I checked the SYNTAX handback at `67d8475a9213b4ebd6daa32dff8320f42f3defee`. Let $`h(m)=\lceil\log_2(m+2)\rceil`$. The verdicts concern the automaton questions only.

| Assigned assertion | Verdict |
|---|---|
| A single algorithm given the description, positive integer coefficient and unary bound, with the cap checked on each proposed word | **Confirmed.** Polynomial time in the bound per fixed description and coefficient. |
| Existence at any length with the cap checked on the accepting word, coefficient one | **Confirmed undecidable.** A verified accepting prefix permits a sufficiently long suffix. |
| Ordinary nonemptiness under an all-word distance promise with any fixed rational $`\alpha\gt1`$ | **Confirmed undecidable.** Even a malformed input must pass enough checks before the separation can grow. |

**Prior exposure.** I already knew the opening interval search and used relative intervals in my earlier all-word unit-logarithm review. I also reviewed the path, checked square-root, fixed-power and squared-logarithm constructions. I knew the row interface, padding, timers, marker and EOF techniques, and had seen mentions of related variants. I did not recall reading the linked proofs of both undecidability claims. The overlap is substantial, especially for the first assertion.

**Frozen test.** I looked for incompatible reads after forgetting part of the tape, confusion between actual length and the unary bound, and a last or clipped move outside the cap. For the global questions I tested the point at which a suffix becomes legal and tried to force early growth with a false copy, a premature maximal counter and a truncated row. I also checked the bit cost as the coefficient approaches one.

## 1. One length and one consistent word

In [the pinned window argument](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/windows.md#a-finite-path-must-use-one-word), fix $`0\le m\le n`$ and put $`K=\min(m+1,c h(m))`$. Start in the initial state with both positions zero and just the left marker visible. A vertex stores the state, both named positions and the closed interval between them in tape order. Markers at zero and $`m+1`$ are forced. All other positions are binary.

Apply the instruction on the two current symbols. Compute both destinations simultaneously with clipping. Discard a destination with gap above $K$ **before** testing acceptance. Retain the overlap, appending a new bit or the prescribed right marker only if the maximum position increases. When both heads enter the same new position this is one choice. Terminal vertices have no successors.

My consistency check assigns each position its symbol when the larger position first reaches it. That frontier advances in unit steps. A retained symbol is never reassigned, and a forgotten position is now behind both heads forever. This also covers a tie followed by a change of leader, and a simultaneous advance from a tie with empty overlap. Complete any untouched suffix to length $m$. The deterministic run on that single word follows the path. A repeated configuration could only repeat the subsequent behavior, hence cannot lead to a new accepting halt. Conversely any qualifying run projects to a path. Ordinary graph visitation is sound even if the machine allows stationary state changes. For $`m=0`$ the only extension is the right marker.

With $q$ states, grouping vertices by leading position, distance and orientation gives

```math
V_m\le 2q(m+2)\sum_{j=0}^{K}2^{j+1}
\le 8q(m+2)2^K,\qquad 2^K\le (2(m+1))^c .
```

There are at most two outgoing edges per vertex. Positions, interval copies, state lookup and even a linear scan of stored vertices cost at most polynomial time per fixed $`(A,c)`$. The same deterministic routine computes $h$ by taking the bit length of $`m+1`$, forms $K$ and searches all $`n+1`$ lengths. No exponent independent of $c$ is required.

**Distinguishing case.** A control accepting only length six reaches separation four and then reunites the heads before accepting. At coefficient one it fails because $`h(6)=3`$. Applying $`h(7)=4`$ to every length through seven, or testing just the final separation, would report a false positive.

## 2. A cap on one accepted word

Use [the suffix construction](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/windows.md#two-ways-bounded-tests-can-be-easy) and [the adjacent row scan](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.md#model-and-compiler). Deterministic blank-input acceptance is undecidable. A finite initialization can write any fixed input before simulating its machine, with a designated accepting stop on halting. This reduction has no time-preservation requirement.

At source time $i$ the row stores positions $`-i,\ldots,i`$ and a delimiter. Its $`2i+2`$ blocks use $b$ bits each. The first row is the initial configuration with a legal rule or accepting stop. Require one common tag and the right read symbols at the unique marks. For a step the leader reads one new left cell, both heads read pairs through the **old** delimiter, then the leader reads the new delimiter. The old delimiter pairs with the new rightmost cell. Checking the middle cell with its two neighbors and one pending new cell enforces exactly the writes at the old heads and the moves of the marked positions. Flush using exterior blanks. The same rule sets the target state. The trailer reaches the start of the very row just validated by the leader. No part of the suffix can change a validated old row.

Replace immediate EOF at a validated accepting STOP with the following operation. Hold the leader still while the trailer reads that last row through its delimiter. This brings it to the leader by the row layout alone. Move the two together to the right marker and accept. No coincidence test is involved. The peak on a prefix through a legal stop at time $t$ is $`g=2b(t+1)`$, including the initial row when $`t=0`$. Catch-up decreases the gap, and suffix traversal has zero gap.

If the source accepts, append $`2^g`$ arbitrary bits to the finite history. The resulting length $m$ satisfies $`h(m)\ge g`$. This is one qualifying word, regardless of what happens on its shorter prefixes. Conversely any accepted word must already have passed every history check through a legal stop before the suffix was permitted. A decision procedure for existence at coefficient one would therefore decide blank-input acceptance. No computable length bound is needed in the reduction.

## 3. A cap on all inputs for each rational above one

The [delayed construction](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/comparison.md#delaying-a-growth-step-for-any-larger-coefficient) uses the same source steps with a new physical clock. Write $`\alpha=a/d`$ with positive integers $`a\gt d`$. Fix the payload width $b$ first. Choose a positive integer $r$ with $`(a-d)r\gt db`$, for example $`r=db+1`$. Then the block width $`s=b+r`$ satisfies $`ar\gt ds`$. The $r$ extra bits of **every** block, including the delimiter, supply one digit in radix $`2^r`$.

**Control and soundness.** A synchronous zero header precedes the initial two-block row with zero counter. A validated STOP must now see immediate EOF. On a continuing row the control remembers whether all digits were maximal. It learns this by scanning the previous row, before inspecting any proposed successor.

- Below maximum, read paired blocks in lockstep through the old delimiter. Demand identical payloads and increment the digits least significant first, starting with carry one and ending with carry zero. The delimiter participates in the carry.
- At maximum, demand the verified source step from part 2 with two extra blocks and every new digit zero. An early delimiter or terminal marker cannot supply more unpaired moves. Reject on a missing bit, wrong payload, unused code or inconsistent digit.

For width $w$ the digit string starts at zero and runs through $`2^{rw}-1`$ in unit increments. Thus a nonfinal row takes exactly $`2^{rw}`$ copies, and a STOP takes just its first copy. Erasing the clock and repeated rows gives a legal accepting computation. Conversely every finite accepting computation expands to such a word. The block registers, control flags and header chain are fixed before the run. The reduction never needs to know whether or when the source stops.

**All-word bound.** Set

```math
W=\left\lceil\frac{2ar}{ar-ds}\right\rceil,\qquad
E=\left\lceil\frac{dsW}{a}\right\rceil,\qquad P=2^E.
```

All are effective constants, possibly enormous. Check $P$ zero bits synchronously. Any failure there occurs at gap zero. At any attempt at width $w$ the current gap $g$ is at most $sw$. This includes the first row and every incomplete expansion. From a preceding validated width $`w-2`$ only two blocks can be read by the leader alone. The old delimiter ends the paired reads. Incomplete paired reads preserve distance, and a missing symbol rejects in place. A move onto the right marker counts exactly the last bit. There is no attempt to extend a malformed new row by seeking its delimiter.

For $`w\le W`$ the word already contains the whole header, giving $`dsw\le aE`$. For $`w\gt W`$ it already contains at least $`2^{r(w-2)}`$ bits from the preceding completed group. Rearranging $`(ar-ds)w\ge2ar`$ gives $`dsw\le ar(w-2)`$. Thus in either case

```math
2^{dg}\le(m+2)^a,\qquad g\le\alpha h(m).
```

The argument covers the partial block where rejection occurs and the accepting move. It uses only the completed prefix. Neither the finite transition table nor the length of the header depends on the source halting time. All scans either advance or perform finitely many local checks. Hence every output satisfies the promise whether or not the source accepts. An algorithm for nonemptiness on promised descriptions would decide blank-input acceptance. This proof gives no verdict on how to test the promise.

**Independent check of the rate.** Before reading this handback I recorded a variant with one-sided rows, the end flag on the last cell, and width increasing by one. There are $`D=2^r`$ laps of a full $w$-digit enumeration, with the lap in finite control. A synchronous $D$-bit header covers the first cell. Paired growth clears the old end flag and appends just one new cell with the end flag. Adjacent tape updates use the same finite pending-cell test at the right boundary. Before an attempt at the next width, at least $`D^{w+1}`$ bits have already passed, so $`s(w+1)\le\alpha r(w+1)`$ suffices. The extra fixed lap count and the source's larger header are two ways to cover the first growth. The proof of the pinned construction above uses its own two-block growth and header.

## Verification and limits

**Lean.** I replayed [Window.lean](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/Window.lean) at the pin. `TwoHeadWindow.path_iff` proves single-word realization for well-formed bounded views, monotone unit steps and a supplied transition relation. Its overlap lemma covers coincident heads and changes of leader. It does not implement graph search or count vertices.

In [Rate.lean](Rate.lean), `DelayRate.ceil_spec` bounds the integer ceiling and `choose` supplies a digit width for every rational coefficient above one. `all_stops` proves the power comparison and rounded bound under the local gap and completed-prefix hypotheses. Its exponent is $E$ in the small-width case and $`r(w-2)`$ otherwise. `suffix` checks the separate extension estimate. Both files passed Lean 4.19.0 with trust zero. Printed dependencies were subsets of `propext`, `Classical.choice` and `Quot.sound`. The automata, timing of the checks, assignment of the local hypotheses to actual executions, computational cost and undecidability reductions are hand proofs.

**Independent controls.** [counts.py](counts.py) sums over fresh bits, accounting for every unread completion on an early halt. It collapses stationary chains before recursing on a moving edge. On 164 machines it matched 41,820 full-word simulations through length seven in 7,216 exact-count comparisons over all integer caps from zero to $`m+1`$. Cases include the length-six trap, a conflict that would be missed by dropping interior bits, a leader change and a halt on the separating move. A control accepting the prefix `0000` first has eligible extensions at length seven under the unit coefficient.

[delayed.py](delayed.py) combines the physical counter and a fixed source that writes, moves left, writes and returns right before stopping. It uses $`\alpha=4`$, $`b=4`$, $`r=2`$, $`W=8`$ and $`P=4096`$. The two continuing rows require 16 and 256 copies. The complete 10,468-bit word reached gap 36. The check rejected 243 altered words including changes repeated consistently across an entire group. All 72 partial-growth cuts gave the expected peak. A separate 150 exact-integer comparisons covered threshold neighbors for five coefficients down to $`1000001/1000000`$. Those arithmetic tests do not materialize the large machines.

I also replayed [windows.py](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/windows.py) with [its specified opening dependency](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/heads.py), [delay.py](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/delay.py) and [rows.py](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.py) from their Git objects. All passed. From the repository root the new checks run with

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-log
python3 -B "$dir/counts.py"
python3 -B "$dir/delayed.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$dir/Rate.lean")
node graph/github_math.cjs "$dir/review.md"
```

**Comparison.** Holzer, Kutrib and Malcher, [Example 9](https://arxiv.org/pdf/0906.3051#page=5), use two one-way heads to verify adjacent configurations. Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006), [section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata), distinguish finite synchronization and checking a given constant. Here we require nonemptiness under a specified growing all-word envelope, or existence of an individual eligible word. I checked the program and academic indexes under logarithmic distance and synchronized multi-head automata, alongside this session's primary-text and bidirectional citation checks. The local S2AG CS snapshot dated 2026-11-10 limits citing years to 2020 onward and returned no outgoing references for either record. The arXiv metadata window ran through 2026-12-25. I draw no conclusion on priority, the first-visit theorem, shared searches across lengths, or transfers to logical fragments.
