# How much time can remain after a late choice?

**SCALE · candidate for [scale](../../../../../../OBLIGATIONS.md).** The conditional comparison can start at the cut itself. If $`P=NP`$, one exact machine without length advice has the following bound **simultaneously at all cuts** of every sufficiently long valid input.

```math
T_M(x,L)\le C_S(L+1) S(n)^d,\qquad 0\le L\le N=2^n . \qquad (1)
```

Here $`T_M(x,L)`$ counts **all** steps after advancing past the first $`N-L`$ symbols and before any inspection of the next symbol, through halt. At $`L=N`$ start at initialization. At $`L=0`$ the next symbol is the marker. Choose the degree $d$ before the schedule. The machine and $`C_S`$ may depend on the schedule. The machine pays for its preparation. This strengthens the [raw input total-time comparison](https://github.com/amcnamara/research-complexity/blob/70ce45d308271e8df691a2b348e722b7b9a6ea70/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale/simulation.md) as a test of lower bounds. It does not bound the suffix cost of an arbitrary fast decider.

For instance, a necessary trip of length $N$ **after** a suffix of length $`L=2^{\lfloor n/2\rfloor}`$ begins, for all exact machines at arbitrarily small fixed rational exponents, would already contradict (1). Choose $`\mu`$ with $`d\mu\lt1/2`$. Charging that trip anywhere in the run would give no such contradiction. A lower bound assuming at most $`AN`$ earlier moves for fixed $A$ would first need to show that the simulator meets that cap.

## Exact scope and two unconditional controls

The raw input is the truth table in increasing binary address order. YES means circuit size at most $`S(n)`$ over binary AND and OR, unary NOT, free primary inputs, unrestricted fan-out and free choice of output. Constants start free. Propagating them removes all constants for a nonconstant output. Constant functions cost one with charged constant gates, or at most two using a variable and its negation for $`n\ge1`$. Thus the three decisions agree at $`S\ge2`$. Check the actual convention separately at small lengths. No adjustment to the threshold or fan-in is used.

One fixed finite control and alphabet, one blank two-way work tape on the integer line, one pausable forward input, permanent endmarker and one verdict. A transition may rewrite the scanned work cell and move each head at most one. No advice, reset, oracle, position signal or clock. The only input lengths accepted as well formed here are powers of two with $`n\ge1`$. A different convention for the first few lengths can be installed in finite control. The total-time statement is on well-formed lengths, including NO words.

Use either of these schedules, with finitely many early exceptions allowed.

* $`S=\lfloor N^\mu\rfloor`$ for each fixed rational $`0\lt\mu\lt1`$. For $`\mu=a/b`$ use the largest integer $z$ with $`z^b\le2^{an}`$. Start with $`2^{\lfloor an/b\rfloor}\le z\lt2^{1+\lfloor an/b\rfloor}`$, then binary search. The powers take $`O_{a,b}(n+1)`$ bits and the work is polynomial in $n$, including on one tape. At $`n=3`$ and $`\mu=4/5`$ the answer is five, rounding the exponent first gives four. The [earlier rounding test](https://github.com/amcnamara/research-complexity/blob/174382ba87511dcbbcfd02eee3099dca327f1ef5/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale/rounding.md) treats the language difference. No divisibility restriction is needed here.
* Any integer schedule computable in binary from unary $n$ in schedule-specific polynomial time, eventually $`256n\lceil\log_2 n\rceil\le S(n)\le n^2`$. This includes $`n^2`$. Mere pointwise choice in the interval gives no algorithm for finding the threshold from the raw word.

Fix a positive integer $`b_0`$ and put $`h=\lfloor b_0\log_2 S\rfloor`$, computed by the bit length of $`S^{b_0}`$. Two more properties hold, even **without** the premise if total time is unrestricted.

1. At every cut strictly past halfway no cell left of the work head at that cut is ever scanned again on that length. At most $`O(S\log(S+2)+2^h)`$ cells at or to its right are nonblank at the cut. In particular with $`b_0=1`$ the head can leave essentially the whole linear copy behind. This counts potentially useful **old** cells. It puts no such bound on repeated visits or new scratch cells.
2. For $`0\le L\le h`$ the remaining time is $`O((L+1)2^L)`$, including the marker. One last bit can be handled in constant time. Each fixed $`b_0`$ works at all sufficiently large lengths. Under the premise the same machine can have (1), with $d$ allowed to depend on $`b_0`$. Use $`b_0=1`$ for both the small record and the basic scale test.

The first claim concerns cells relative to the actual head, including the possibility of a displaced head. The machine can retain a full earlier copy. Nothing forces it to clean up after the answer.

## Local computation with a movable record

Use a prefix representative as in [McKay, Murray and Williams, STOC 2019, §§4–5, Theorems 1.2–1.3](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=8). For a proposed row length $`2^j`$ and size $`s=S(j)`$, store a legal circuit agreeing with the observed prefix, or a flag meaning no such circuit exists. Start with any legal circuit. Given $i$ observed bits, representative $C$ and new bit $v$, seek a legal $D$ such that

```math
D(i)=v,\qquad \forall u\lt i,\quad D(u)=C(u).
```

These conditions are exactly extension of the observed prefix. Any new representative will do. If there is none, the flag persists **within this row only**. At row end the live flag is the answer. For an unconditional finite procedure enumerate all descriptions and test the addresses. Exponential work here is allowed only for the unconditional controls.

For (1), a fixed predicate asks whether a description with a specified initial string has a completion satisfying this test. Pad its input to $`\Theta(s\log(s+2))`$ bits, include numerical $`j,s,i`$ and check sizes before looping. There is one existential description, one universal $j$-bit address and fixed polynomial-time syntax and evaluation. Under the premise this fixed predicate has deterministic polynomial time. Determine one representative bit by bit. All calls, unpacking, simulation and cleanup cost at most $`O(s^r)`$ for some fixed $r$. In particular $`j\le s`$ eventually. The threshold formula plays no part in this operation. Simulate any fixed number of virtual tapes by head marks on a constant number of tracks and sweeps across the local used region, giving at most quadratic overhead in the local time. Fold signed offsets to the right. Clear work tracks on return. Only the record of $`O(s\log(s+2))`$ symbols need remain.

Store the record starting at the next free copy cell. While pausing on a fresh bit, compute the new record on tracks to the right, append the actual bit to the raw track and shift the record one cell right with a sweep. Finish all work, including the shift and any required table setup below, **before** advancing the input. Keep the head at the new record start on that advance. Bookkeeping for the row, length and address is included. The copy is never needed during an ordinary update.

## Unknown length and all cuts on the same run

Finish every row of candidate length $`2^j`$ before advancing off its last bit. A marker there gives the answer immediately. A marker between powers rejects. If a real bit appears instead of the expected marker, pause on it. Restore the old raw tail if needed, form $`S(j+1)`$, rewind on the work tape and process the old copy as the first half of a **fresh** row for $`2^{j+1}`$. Carry the record right along the copy during this replay, preserving the raw track. Process the held bit and resume. The earlier flag cannot be reused because both the gate budget and the number of inputs can change. Small initial rows can be buffered until the rule applies. This construction halts also between powers.

For the moment include any short table setup in the fixed polynomial per ordinary update. Threshold construction and cleaning its work area cost a schedule-specific polynomial in $j$ once per row, even if its degree varies. It occurs on the first bit past the preceding power, outside the strictly late updates of the new row. Over all rows up to $n$ that sum is $`o(N)`$. The other costs are bounded by

```math
O_S\left(\sum_{j=1}^{n}2^j(1+S(j))^r\right)=O_S(N S(n)^{2r}).
```

For exponential schedules use monotonicity beyond the finite exceptions. For the historical range use $`S(j)\le j^2\le S(n)^2`$ eventually for $`j\le n`$, allowing a constant for the initial rows. Thus one $`B=C_S S(n)^d`$ pays a total of $`NB`$ and bounds each individual update starting strictly past halfway, including the marker. Enlarge $`r,d`$ for the fixed table rule. At $`L\ge N/2`$ charge the total, at $`L\lt N/2`$ sum the remaining ordinary updates and the marker. In both cases the bound is at most $`2(L+1)B`$. The potentially expensive first replay belongs to the **earlier** case. No worst-case small per-bit delay is asserted for that step.

## The final small table

At $`N-h`$ observed bits, during the update that consumes the last of those bits, use the saved representative to try all $`2^h`$ possible tails, each on a temporary copy. Use the true $h$ updates and save the verdict in lexicographic order. The dead flag gives an all-zero table. For large $n$ this preparation is strictly past halfway. Moving between the record and its table, preserving the record and cleaning temporary tracks adds only polynomial cost in $S$ for fixed $`b_0`$ under the premise. Without it the enumeration still finishes. Store the result contiguously at the next free cell, with a start flag and a portable count of the remaining height on another track. Leave no debris to the right.

At remaining height $k$ the head is at the first cell of the selected subtable of $`2^k`$ bits. For input zero stay at that base, for one advance by $`2^{k-1}`$ work cells. Carry an $`O(k)`$-cell binary countdown and the new height along to the right, shifting and decrementing by sweeps at each unit move. Work costs $`O(k(1+2^{k-1}))`$ for this bit, with no excursion left of the base. Advance the input only when at the chosen base with the shortened counter. Sum these costs for $`k=L,\ldots,1`$. At height zero the scanned leaf gives the answer if the marker arrives.

There is no return trip to append each of these bits. The leaf offset is exactly the binary integer of the omitted $h$ bits, leading zeros included via $h$. If an extra real symbol arrives, mark the leaf and recover its offset from the start flag by a sweep with a portable counter. Store $h$ and row metadata at the table start on a separate track. The counter can grow as needed. Restore the missing raw bits from the offset, clear the table and start the next row as above. This restoration costs a fixed polynomial in $S$ and belongs to the longer input. At cuts through the table walk, unselected cells behind the head cannot be needed unless there is a longer row. This proves both unconditional properties and completes (1).

## Source and verification boundaries

[CHMY, STACS 2021, Theorem 1, Lemmas 10 and 17 and Corollary 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf) give the published comparison on a separate one-way input. The [full report, Appendix A, Theorem 47](https://eccc.weizmann.ac.il/report/2020/103/download/#page=22) chooses the exponent after the polynomial. I checked indexed text of that proof, the proceedings and the STOC author copy. The live [revision 1](https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/#page=23) served a maintenance page and the [journal text](https://doi.org/10.1007/s00224-022-10113-9) was unavailable. See the [prior edition comparison](https://github.com/amcnamara/research-complexity/blob/b7f8017e96dd62e703c252133cd1362bafb4a104/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth/comparison.md). The per-cut schedule, raw replay and terminal lookup here are deductions. No convention about free length or exact rounding is attributed to the papers.

[Suffix.lean](Suffix.lean) checks representative extension, persistence of failure, the two-case cost inequality with explicit timing hypotheses, the offset injection and the lookup sum. With Lean 4.19.0 and warnings fatal, `dead` reports no axioms. The other printed declarations use `propext` and `Quot.sound`. [replay.py](replay.py) uses the [sprint enumerator](https://github.com/amcnamara/research-complexity/blob/a2a6b660ca90a9db67585173b0baaceae44d5789/programs/information-transport/sprints/deterministic-continuation/control.py). It tests all 131,071 strings of lengths zero through 16 at toy budgets $`S(j)=j`$, 32,767 tail offsets through height 14 and 24 exact root cases. Across the complete word trials there are 18,870 occurrences of a rejected old row with a feasible new prefix. This tests logical outcomes. Physical transition counts require the separate argument above. The tape construction, conditional complexity and asymptotic estimates are hand arguments pending independent review. Priority is open.

```sh
dir=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale
python3 -B "$dir/replay.py"
here="$PWD/$dir"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Suffix.lean")
```
