# CHECK · Progressions and peak distance on a shared binary word

I checked the three assigned statements from [logic-clock-sparse](https://github.com/amcnamara/research-complexity/blob/2597dedbab83460f6cd6ebb380bb8bba0bf2fde6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse/sparse.md) under [clock](../../../../../../OBLIGATIONS.md). The 25 parent files and result record matched the hashes of the complete pin at `2597dedbab83460f6cd6ebb380bb8bba0bf2fde6` when read by `git show`.

| Statement | Verdict | Decisive check |
|---|---|---|
| For fixed rational $`0\lt\alpha\lt1`$, every infinite eligible length set contains a progression | **Confirmed** | Two equal first-arrival records permit repetition on one immutable word. |
| For fixed rational $`\alpha\gt1`$, a halting machine obeys the cap on every input and has infinite progression-free support | **Confirmed** | The previous completed width pays for the next attempted width, even on a wrong or missing bit. |
| For every fixed integer $`k\ge0`$, subtract $k$ from every prefix peak down to zero in one step per original step | **Confirmed** | The two queues work. I also verified a different construction by iterating a single saved symbol. |

Both named heads start at zero, on the left marker. At each step a deterministic finite table reads the state and two symbols, then both heads stay or advance one, clipped at the right marker $`m+1`$. Only accepting halts accept. Measure absolute distance initially and after each step through a halt. For binary length $`m\ge0`$ write

```math
L(m)=\lceil\log_2(m+2)\rceil=1+\lfloor\log_2(m+1)\rfloor.
```

The first claim needs just one accepting word per eligible length with peak $`d\le\alpha L(m)`$. The second bounds every run of the constructed machine. The third has no logarithmic hypothesis.

**Exposure.** The [freeze](../../results/logic-check-sparse.json) records earlier work on paths, two-head bounds, gaps, clocks, indexed histories, rates, spectra, successor, three heads, sensing, orders and graph counts. There is direct overlap. In [my earlier logarithmic review, section 3](https://github.com/amcnamara/research-complexity/blob/e8e6903d1d2bc786d2eb31193c692715eb3b83b3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-log/review.md#3-a-cap-on-all-inputs-for-each-rational-above-one) I proposed the one-sided header, laps and growth used in the second construction. I knew the window method as well. The new tests concern actual replay with missing bits, a separate indexing of the stream and independent simulation of all moves. This is a check with prior exposure.

## Below one · erasing one bit can invalidate a replay

On an eligible word, if neither head reaches the right marker through the halt, every extension reproduces the run. This includes a halt on entry to the last binary cell. The bound is nondecreasing, so the lengths already include a progression of step one.

Otherwise stop just after the first arrival of either head at $`r+1`$, before the symbol there is read. Use $`d\le r\le m`$. Unit moves force every such arrival. If the range is empty, $`m\lt d`$ already. Record the state, the leading name with a fixed tie convention, and the bits from the rear head up to but excluding this fresh cell. The length $g$ of this string gives the gap. Its left end is at least one. Even at the last cut the right marker is still outside the record.

To compare two visits translate their fresh positions to the same origin. The recorded bits and the next symbol supply **both** reads until the next first arrival. No head can return to anything discarded. The same motions, including any stays, ties and changes of leader, carry over. No clipping occurs in a segment consuming binary cells. When the fresh symbol is the marker, the entire remaining computation uses the stored bits and that marker with the same clipping. A terminal move counts in either case.

For equal records at $`r\lt s`$, cut after $r$ and $s$ bits to obtain $xuy$. Each traversal of $u$ returns to the same record before seeing the next bit. The rear can still be inside $x$ after the first pass. Equality includes the entire surviving suffix, so another traversal is consistent with the bits already placed. Even with $y$ empty, insert the copies before the only right marker. Thus $`xu^{j+1}y`$ accepts at the original peak for every $`j\ge0`$. Its length is $`m+j(s-r)`$, and every such length is eligible.

For $Q$ states there are fewer than $`4Q2^d`$ records by summing $`2Q2^g`$ over $`0\le g\le d`$. If there is no progression, the $`m-d+1`$ cuts when present must all differ. In either case

```math
m\le d+4Q2^d,\qquad
m+1\le(4Q+1)2^d,\qquad
L(m)\le d+L(4Q).
```

The middle step uses $`d+1\le2^d`$. For $`\alpha=a/b`$ with $`0\lt a\lt b`$, eligibility gives $`(b-a)L(m)\le bL(4Q)`$. Only finitely many lengths remain. This reasoning places no restriction on rejected words.

**Adverse test.** For any gap $`g\ge1`$ and omitted zero-based index $`j\lt g`$, put $`p=j+1`$. Start the word with $p$ zeros, then for $`0\le i\lt g`$ set $`w_{i+p}=w_i\mathbin{\oplus}[i=j]`$. Open gap $g$ after leaving the left marker, then slide both heads. Require a rear zero on the last step of each period $p$, accepting at a leader end marker on a period boundary. The cuts after $g$ and $`g+p`$ bits differ only at the omitted index. The first check reads $`w_j=0`$. Repeating the final $p$ bits makes the next check read $`w_{j+p}=1`$ and reject.

[seams.py](seams.py) reproduced all 136 such failures through gap 16, including 120 overlaps. Full records allowed all 502 positive sliding tests with 247 overlaps, plus eight cases with two changes of leader. It also tested the empty record, a halt before the marker and the exact first eligible length 127 for peak four at multiplier one half.

## Above one · charging the gap before it grows

In the [pinned timer](https://github.com/amcnamara/research-complexity/blob/2597dedbab83460f6cd6ebb380bb8bba0bf2fde6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse/bounds.md#above-one-with-a-promise) choose $`r\ge3`$ with $`r+1\le\alpha r`$, possible since $`\alpha\gt1`$. Put $`s=r+1`$ and $`D=2^r`$. These constants belong to a single finite control.

After a synchronous header of $D$ zeros, the leader alone reads an end flag and $r$ zero bits. A row of width $i$ has $i$ blocks of $s$ bits each. Only the last block is flagged. The digits and the bits within each digit are low first. The invariant after validating a row puts the trailer on its first bit and the leader just past its last bit.

* For a normal successor, copy the flags and propagate a carry starting at one, discarding the final carry. Stop the paired scan on the **old** last block. This checks exactly the next value modulo $`D^i`$ and restores the invariant.
* Starting at zero, the first occurrence of the maximal value completes one lap, and each subsequent maximum is exactly $`D^i`$ rows later. Count the maxima of the new rows up to $D$. The initial zero is never maximal. Thus there are $`D^{i+1}`$ rows in the group, counting the initial row once.
* Only after the $D$-th maximum may the leader see the right marker and accept. A continuation must begin with the next zero row. The paired part requires all flags and digits zero for exactly the old width. The leader alone then reads one flagged zero block. The resulting first row of the next width has already been consumed.

The control stores the phase, position within a block, old end flag, carry, a maximality bit and a bounded count of laps. It never stores $i$. Every incorrect or missing symbol rejects in place except for the designated successful end test. Every nonterminal stationary check is followed by an advancing step or a halt. The leader advances on every consuming step, so no finite input loops.

Write $`F_0=D`$ for the header alone. The complete accepting lengths are

```math
F_h=D+s\sum_{i=1}^{h} iD^{i+1},\qquad h\ge1.
```

Each legal input is forced up to its chosen stop, and every such stop is realized by the listed rows. To enter width $`h+1`$ the word already contains $`F_h\ge D^{h+1}`$ bits, by the header for zero and the last summand otherwise. The paired part cannot increase the gap. The leader alone can add at most one block, including a last move onto the right marker. Thus even on an unsuccessful attempt

```math
g\le s(h+1)\le\alpha r(h+1)\le\alpha L(m).
```

During the header the gap is zero. In particular a bogus end flag cannot induce a search for a later delimiter. This gives the all-input claim.

Successive differences $`F_{h+1}-F_h=s(h+1)D^{h+2}`$ exceed $h$. For any alleged progression of positive step $p$, take its term of index $`F_p`$. That term is at least $`F_p`$, so the next possible stop is more than $p$ away. This excludes a progression even if the header alone were added. [Width.lean](Width.lean) verifies the arithmetic from the width invariant, including this exclusion.

**Independent test.** [truncations.py](truncations.py) computes each bit directly by division of its offset. The row serial number within the group supplies the low $`ri`$ payload bits. At every first arrival I gave the published controller the end marker, then tested the wrong bit and the correct bit separately. An immediate stationary rejection after a first error rules out every suffix at that point. This also tests the header where both heads see the replacement.

| Digit bits | Widths completed | Last length | Last peak |
|---|---:|---:|---:|
| 3 | 3 | 53,512 | 12 |
| 4 | 2 | 42,256 | 10 |
| 5 | 2 | 399,392 | 12 |
| 8 | 1 | 590,080 | 9 |

All 1,085,244 end tests and 1,085,240 first errors agreed. The test also required the entire length payment before each new peak.

## Removing a fixed amount from the prefix peak

I first tried placing each real head as far as $k$ toward the current leader. That description would need a rule for when to stop catching up. Equal scanned symbols give no test of equal positions. The [pinned construction](https://github.com/amcnamara/research-complexity/blob/2597dedbab83460f6cd6ebb380bb8bba0bf2fde6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse/cache.md) avoids that dependence.

Write $`x,y`$ for virtual positions and $`a,b`$ for the lengths of the two queues of capacity $k$. Use conceptual positions $`X=x+a`$ and $`Y=y+b`$ on a tape extended by repetitions of the right marker. The actual heads are clipped there. A queue stores the interval from the virtual position up to but excluding the conceptual position. Its front, or the scanned letter when empty, always gives the correct virtual read.

Normalize a virtual request on the right marker to a stay. Matching effective moves request those same moves physically. For a lone virtual move request both physical advances if the stationary queue has room. Otherwise keep its head still and advance the moving head physically only if its queue is empty. Append the scanned symbol on a physical request, even when clipped, then remove the front on a virtual advance. A removal always has a symbol available. A full queue only appends when also consuming. Each net update is a single finite table entry, including on the move into a halt.

A positive increment of $`X-Y`$ requires the first queue empty and the second full. Just afterwards $`X-Y=x-y-k`$. Interchange head names for the other sign. Starting at zero this bounds the conceptual absolute gap by $`\max(0,d-k)`$ at every point of a prefix with virtual peak $d$. Clipping can only decrease the gap. Each real head is between zero and $k$ ahead of its own virtual head, so the difference of the two offsets has magnitude at most $k$. Apply this at a configuration attaining $d$ to get the matching lower bound on the real peak.

### Independent finite table

[Slot.lean](Slot.lean) uses one slot for **both** heads with nine possible values, empty or one of four symbols saved for either name. A saved head is one step ahead, clipped, and its stored letter is the virtual read. On a lone effective virtual move use these rules.

| Slot before the step | Physical requests | New slot |
|---|---|---|
| Empty | Both advance | Save the stationary head’s scanned letter |
| Moving head | Both stay | Empty |
| Stationary head | Only the mover advances | Unchanged |

When both advance, advance both and refresh any occupied slot from its physical scan. When neither advances keep everything. No operation detects a crossing. Here a lone mover consumes its own saved letter before any new prefetch.

The Lean table takes only the state and scanned letters. `Sparse.one` checks the two positions, slot contents, state and prefix peak for one stage. `Sparse.simulate` iterates the table $k$ times. Reading the nested product is one transition of the compiled finite control. At every step index the running or terminal status, including the terminal Boolean, is identical and the peak is $`\max(0,d-k)`$. A halted run is held constant only to index the theorem after its first halt. Thus the first halts coincide and an infinite run remains infinite. Zero stages give the original table. Finiteness follows by taking a product with nine values per stage. The ordinary marked tape satisfies the theorem’s right-marker assumption.

[prefixes.py](prefixes.py) closes the reachable pairs of simulations under all four joint requests, even allowing arbitrary request changes between steps. For all binary words through length five and $`0\le k\le4`$ it checked 57,359 states and 229,436 transitions, including 52,792 with a clipped request in the parent. Revisits cover arbitrarily long continuations within this finite test. Physical positions differed on 76,388 transitions, yet reads and prefix peaks always agreed. For example, with capacity one on a long zero word, advance only the first head twice and then only the second. The virtual gap falls from two to one. The real gap stays at one, as does its peak. The assertion is about prefix maxima.

## Prior results, scope and replay

[Ibarra and Tran, section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata) distinguish the existence of a constant synchronization bound from verification of a supplied constant, over all inputs. The first claim here uses an input-dependent cap on individual accepting words. The third preserves the step index even when there is no constant bound on separation.

[Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051#page=5) compare successive configurations with two heads. [Bertoni and Goldwurm, Proposition 8](https://www.numdam.org/item/ITA_1993__27_2_135_0.pdf#page=14) give an exact census construction for one-way deterministic two-head automata. Neither comparison supplies the all-input logarithmic estimate needed during malformed attempts.

I checked the program and semantic indexes, title records, the primary statements and available references and citations under the synchronization conference and journal identifiers, the survey preprint and DOI, and related bounded-queue work. The local snapshots were S2AG CS v2 dated 10 November 2026 with citing papers from 2020, arXiv 316 updated through 25 December 2026 and July 2026 Crossref links. Historical and DOI vectors were stale. Several reference lists were empty and title search missed the census paper. I used its journal text. Priority stays open.

The three verdicts leave the external coefficient $`\alpha=1`$ question untouched. They make no claim about the other constructions in the pin, general source clocks or decision lower bounds.

Run from the checkout root at the published revision. The two Python comparisons check the imported parent files by hash.

```sh
set -e
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
p=$d/logic-clock-sparse
t=$d/logic-check-sparse
git diff --exit-code 2597dedbab83460f6cd6ebb380bb8bba0bf2fde6 -- "$p" "$d/../results/logic-clock-sparse.json"
python3 -B "$p/timer.py"
python3 -B "$p/cache.py"
python3 -B "$t/seams.py"
python3 -B "$t/truncations.py"
python3 -B "$t/prefixes.py"
(
  cd lean
  for f in "$p/Prefix" "$p/Cache" "$t/Width" "$t/Slot"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$f.lean"
  done
)
node graph/github_math.cjs "$p/bounds.md" "$p/cache.md" "$p/scope.md" "$t/review.md"
```

The pinned controls passed, including 197 repeated accepting records and 1,048,560 simulated prefixes. The parent Lean files cover abstract replay, suffix and cutoff arithmetic, queue lengths and clipping. Lean 4.19.0 reports `propext` and `Quot.sound` for `Width.cap` and `Width.noProgression`, plus `Classical.choice` for `Sparse.one` and `Sparse.simulate`. The reduction from runs to records, the timer parsing and all-input width invariant, and the parent’s two-queue symbol invariant are hand arguments. The Python checks have the finite scopes given above.
