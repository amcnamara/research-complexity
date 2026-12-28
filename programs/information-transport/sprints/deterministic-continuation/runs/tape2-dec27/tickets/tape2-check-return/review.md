# Can the work head leave every edited field behind?

**Both specifications confirmed.** I checked [the construction through (1)](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#L5-L88) and [the archive](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md) of `tape2-motion-budget` at `673770eb290987bfbacc62fc8c4970fff38cffc5`. Fix the original full-domain exact deterministic decider $M$, the rational exponent $`0\lt\mu\lt1/8`$, a constant power of two $`p\ge1`$ and either constant-gate convention. Each row below gives one fixed decider $L$ for all sufficiently large lengths, plantings and covered inputs. Write $`k=Q^2`$ and $`m=k/p`$.

| Coverage of a genuine negative following the zero half | Width $K$ | Unit work moves from marker arrival through halt |
|---|---|---|
| At most $`33Z`$ arbitrary changed suffix bits from some planting | $`k2^{\lceil\log_2 n\rceil}`$ | $`T_M(z)+O(K(B+P_M(z)))`$ or fewer |
| Changes confined to at most $`\lceil33Z/Q\rceil`$ whole rows of some planting | $k$ | $`T_M(z)+O(K(B+P_M(z)))`$ or fewer |

In **both** versions, every nonzero suffix $w$ following $`F=0^B`$ gives exactly $`P_L(w)=6B/p`$ and $`B/p`$ changed sites relative to the actual cut tape. Each changes once after arrival. No other later change is within distance strictly less than $m$ of the set. At each such site $v$, its left edge $`\{v-1,v\}`$ has zero crossings strictly after that change through halt. On every nonzero planting the entire post-arrival phase takes $`O(BZ)`$ **steps**, including holds. No bound on time before the cut, or verdict on later refinements, optimality or reductions is part of this check.

**Prior exposure.** This session reviewed last-bit retention, intervals, choices, joint motion, shared negatives, tradeoff, guards, families, density, persistence, common edits, menus and the simultaneous draw. I knew the planting, lookup, motion, replay, coding and layout arguments and had seen reports, titles and the beginning of an affine recovery note. I froze that exposure and my adverse tests before opening the return evidence. I tested a last-position one, a wrong length prediction, partial groups, corrupted first occurrences, loss of a candidate at the change of width and very long original computations.

## Tape state at the two cuts

In the assignment $`N=2^n`$, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$, $`Z=S\lceil\log_2 S\rceil`$, $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$ and $`q=\log_2 Q`$. Thus $`2^{-18} Z\lt k\le 2^{-16} Z`$, and eventually $`p\mid k\mid K\mid B`$. All these widths are powers of two, with $`K=O_\mu(2^{\mu n}n^2)`$. Hardwire only the rules and finitely many initial exceptions. Integer powers and roots suffice for the floor at rational exponent.

At a power-of-two count $U$ of initial zeros, hold the last zero and prepare for a possible length $`2U`$. Earlier completed all-zero trials can be reconstructed from their lengths. The new array and the complete rebased work image of $M$ after advancing off those $U$ zeros are prepared **before** advancing the held symbol. This requires no lookahead. Simulate $M$ from blank for the finite prefix with the prescribed draining convention. Copy its whole finite used interval, with its head as origin, onto two sign tracks on the right extension. Save its control and mark zero. Empty cells away from that image remain blank. Repeated sweeps, clearing obsolete images and returning to the first slot are all charged to preparation.

Suppose $`U=B`$. Put $`h=K/k`$. The layout from the first data slot to the sentinel consists of $`B/K`$ groups. A group has $h$ repetitions of data, guard, small scratch, guard, each of length $m$, then wide scratch and guard each of length $`K/p`$. A separate initial scratch ends a guard before the first data. Tags designate roles and boundaries inside the fixed tape alphabet. Since $p$ is fixed, a constant number of tracks per cell can hold a constant multiple of the corresponding logical batch even in packed form.

Advance the first $`p-1`$ bits of a field without moving the work head. Hold the last bit, write the full field once and walk right, advancing the input on landing at the next data site or sentinel. A flag **at departure** suffices. This works unchanged for $`p=1`$. The only new power in this trial is at the very last bit. A one there prevents doubling even when all previous bits were zero. Thus on the required nonzero suffixes the total displacement count is

```math
\frac{B}{K}\left(4hm+2K/p\right)=6B/p .
```

All $`B/p`$ data slots now differ, even for all-zero packed groups, because unset is a distinct symbol. Every other cell is unchanged. The comparison is against the machine's own cut after its real preparation.

An early marker leaves the slot count, completed fields and possibly a partial field in control. The array size records the predicted zero prefix. A completed all-zero trial triggers doubling while its final zero is still held, so a marker immediately afterwards represents a known zero string. A real symbol beyond a full trial can be held while copying the prefix and stored fields for ordinary decision. Earlier small cases can use direct storage. These branches permit exact treatment of every length and malformed input.

## Why changing a candidate does not lose a bit

For fixed low argument $x$, every candidate coordinate map on the high address is binary affine. Multiplication by powers of $x$ and reduction modulo a fixed monic polynomial are linear in the coefficient bits. Fixed padding or a fixed selector contributes at most an offset. Try all $Q$ monic binary moduli of degree $q$, including reducible ones. This includes every actual polynomial-basis representation. The high bits are grouped in the stated fixed order. Even trying both directions, the orders of the bounded number of coefficient groups and ordinary end padding uses at most $`O_\mu(Q\,\mathrm{poly}(n))`$ candidates. No modulus or seed is supplied.

Exact agreement with **any** such candidate is a safe acceptance test. For fixed candidate and array the arithmetic costs $`\mathrm{poly}_\mu(n)`$ gates by convolution and fixed reduction. For the array lookup split the $k$ entries into rows of length $d$, the largest power of two at most $`\lceil\log_2 S\rceil/2`$. Decode the two parts of the index by shared trees. Form all subset ORs of the low indicators by adding one element at a time, then gate the selected wire per high row and OR the results. As in the [earlier lookup check](https://github.com/amcnamara/research-complexity/blob/2d17cb287ce806907a81627fb8c9f51b7ea3a472/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-menus/review.md), this costs at most $`4k/d+O(2^d+d+n)\le S/4096+o(S)`$. The selector AND and two paid constants fit. These circuits use only the allowed Boolean gates. In particular the all-zero table cannot be a covered negative.

Use block length $g$ and error allowance $r$ respectively equal to $`1,33Z`$ or $`Q,\lceil33Z/Q\rceil`$. In both cases $`r(g+n)=O(K)`$. For the exact trial use $`r=0`$ and width $k$.

For one candidate store an observed bit or unknown for each coordinate, plus literal blocks in disjoint conflicting pairs. A conflict consists of two positions at the same coordinate with unequal bits outside the current exclusions. Exclude **both** whole blocks, keeping their indices and contents, counting a self-pair once. The remaining positions agree with the table. Every possible repair set of size at most $r$ must meet each pair, so a candidate with $`r+1`$ disjoint pairs can be rejected permanently. The record may contain up to $`2r`$ blocks. There is no assumption that the first observed bit was correct or that the greedy deletions minimize the set of errors.

Keep the last good source record and the next literal batch untouched during extension. If ordinary extension conflicts, retain all existing pairs of that candidate and resolve at least one new conflict. On elimination start the next candidate with no pairs, still reading from the last good source. For each trial coordinate query occurrences of zero and one separately, always looking for actual positions.

* Scan old literal blocks and the new tail directly, excluding current trial holes.
* In the old implicit part remove the union of old and trial holes. This leaves $`O(1+r)`$ intervals. For each eligible old table coordinate intersect its address condition with the new one on each interval. Two positive answers yield actual conflicting blocks. With no conflict these queries determine every entry of the new partial table. To store any newly excluded block, recover its letters individually from the untouched source.

For an interval $`[a,b)`$ and common low argument $x$, the high index lies in

```math
\left[\left\lceil\frac{a-x}{Q}\right\rceil,
      \left\lceil\frac{b-x}{Q}\right\rceil\right).
```

My independent search removes a singleton at the left if the lower endpoint is odd and one at the right if the exclusive upper endpoint is odd. Halve the aligned remainder and repeat, stopping on emptiness. This yields at most $`2n+1`$ dyadic pieces, including any final singleton in rescaled coordinates. On each piece the fixed high bits leave simultaneous binary affine constraints on the free bits. Row reduction either supplies a genuine witness or rules out the piece, even with dependent or zero equations. This costs polynomial time and space in $n$ per piece, independent of how far back the witness lies. [Intervals.lean](Intervals.lean) verifies the cover and the first-witness search given correct aligned tests.

A full rebuild search has at most $`O(K^3)`$ combinations of trial coordinate, old coordinate and interval. Merging the hole descriptions by repeated selection and checking the literal part both fit in $`O(K^3\,\mathrm{poly}_\mu(n))`$. Even allowing $`O(K^2\,\mathrm{poly}_\mu(n))`$ per combination for tape indexing and moving registers gives $`O(K^5\,\mathrm{poly}_\mu(n))`$ steps per search. A slow call adds a new conflict, finishes after such an addition or introduces a candidate. Retaining prior pairs bounds total searches by $`O_\mu(Q(r+1)\mathrm{poly}(n))`$. With the single restart and any terminal fit checks the slow bill is at most

```math
O_\mu(K^7\,\mathrm{poly}(n))=o(B)
```

since $`7\mu\lt1`$. Records and local registers occupy $`O(K)`$ cells. The same estimates with $k$ apply to the exact phase.

## Spending time before the last crossing

First walk from the sentinel back to the initial scratch without writing. For a group, move the record to the destination scratch on its right **before any data edit in that group**. Use a fixed number of tracks for the source record, provisional record and literal data. A round trip per packed field suffices. For the first data transfer turn at a stop flag in the departure scratch and go right to the first live slot. Replace it by a distinct retired symbol while retaining the packed value in control. Carry that value to the right. On each further return turn at the rightmost retired tag, then go right to the next live field. End flags determine the end of a group. A source or destination cursor is writable only in scratch.

After editing site $v$ the head never again goes below $v$. In particular a return from $`v+1`$ to $v$ is possible. It uses the **right** edge. Once a new field is edited the lower limit increases. Local updating, source copying for later groups and final simulation to the right all respect this limit. The only non-data changes are in scratch or the right extension, with at least $m$ guards separating those sites from the data. This proves the individual edit and strict distance conditions, including when a later crossing concerns a field edited much earlier.

For an ordinary batch of width $W$, either $k$ or $K$, the local processing time must really be $`O(W^2)`$ to pay the advertised totals. Use the [row buffer scheme](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#L65-L73) on groups of $Q$ consecutive chunks. At fixed $x$, collect one letter per chunk and the provisional table row of $Q$ entries. A cursor per chunk, served flags and a destination pointer suffice. Transfer costs $`O(QW)`$ per row using constant payloads and no long moving counter on those shuttles. Within a buffer of $`O(Q)`$ cells even a complete row scan with polynomial-size registers per lookup costs $`O_\mu(Q^2\,\mathrm{poly}(n))`$ per row. Allow $`O_\mu(W\,\mathrm{poly}(n))`$ setup per row. Across $`W/Q`$ rows the total is

```math
O_\mu\left(W^2+WQ\,\mathrm{poly}(n)+
  (W^2/Q)\,\mathrm{poly}(n)\right)=O_\mu(W^2).
```

Here $`W\ge Q^2`$ and $Q$ grows exponentially. Known exclusions are in the old prefix, so a conflict-free extension streams the whole fresh batch. For regeneration, reverse the transfers and overwrite each exception at its literal location. Any unknown entry used provisionally is at an excluded position. A sorted list with one current index avoids a new scan per regenerated bit. Even $`O_\mu(K^2\,\mathrm{poly}(n))`$ extra per excluded block over the entire regeneration fits the slow bill.

**Exact phase.** A small group costs $`O(k^2)`$ for transfer and processing, with an extra $`O(kK)`$ once per large group to cross the intervening wide area. The initial walk is linear. An actual planting has a surviving exact candidate and the machine accepts immediately after the last batch. Its entire time after marker arrival, including holds, is bounded by

```math
O\left(B+(B/k)k^2+(B/K)kK\right)+o(B)=O(BZ).
```

**Single change of width.** If exact candidates run out, the record for the prefix before the failed small batch has already moved to that batch's destination, together with the literal batch. Copy both right to wide scratch before changing any remaining fields of this large group. Transfer its remaining fields in increasing order as above. There may be none. The assembled literal tail begins at a row boundary and has length at most $K$. Restart the candidates once at the positive allowance. Continue in whole wide groups. The change costs $`O(K^2)`$ in movement, and ordinary transfers and updates across all these groups take $`O(BK)`$ steps in total. This also covers $`K=k`$.

A genuine covered negative cannot take exact acceptance. The actual model with its repair set survives the restart and all later extensions. If even this wider search fails on an uncovered word, copy the exact old record and failed literal batch to fresh right-hand space, carry the remaining fields there in order, and reconstruct and decide on right-hand tracks. This has no required time bound. It preserves every edit and left-edge guarantee on arbitrary nonzero suffixes.

## Charging the given machine on the same negative

Place the completed archive next to the saved folded head using $`O(K^2)`$ movements, absorbed by $`O(BK)`$. Virtual cell $a$ relative to the cut head is on its sign track at physical offset $`|a|`$. Zero has a single representation. The virtual tape contents themselves never slide. Place the archive, regenerated letters, pointers and scratch on separate tracks in a window of $`O(K)`$ sites extending rightward from the current folded head.

Maintain the actual simulated control, sign and current suffix letter. Use the old letter and scanned virtual work symbol to determine the next transition, writing on that same track. On a work move slide only the auxiliary window one site by a sweep and return to its new left end. A virtual move toward or away from zero changes the folded offset by one. The sign in control and the origin flag handle the two choices at zero. No step explores to the left of the folded origin. On an input advance fetch the next letter from the window or regenerate the next batch. If both heads move, commit the work transition using the **old** letter before serving the new one. An input hold keeps the letter unchanged.

Induction now gives the exact configuration of $M$ after each simulated transition, starting at its actual zero-half cut. The virtual input advances $B$ times and the work head moves $`P_M(z)`$ times before virtual arrival. Pointer walks and slides take $`O(K)`$ per event. Between events a repetition of the finite control and scanned work symbol with both heads stationary would loop, so those stays cost only $`O_M(B+P_M(z))`$ steps. Batch regeneration costs $`O(BK)`$ altogether. No search for the far end of the original prepared image is made after the cut.

When the simulated input reaches the marker, abandon the auxiliary tracks **in place**. The physical head is at the correct folded site. Each remaining transition of $M$ now requires one unit work move for a move and none for a stay. In particular an arbitrarily large terminal trajectory incurs exactly $`T_M(z)`$ moves, with no walk back to the retired fields. The additive terms above give (1) with coefficient one on that trajectory. This checks movement on the negative separately from elapsed time on the planting.

## Verification and limits

* [Intervals.lean](Intervals.lean) proves `price`, `exact_cover` and `search`. Lean 4.19.0 with trust zero reports `propext` and `Quot.sound` for `price` and also `Classical.choice` for the other two. Dyadic feasibility by linear algebra and its running time are hand arguments.
* [query.py](query.py) independently uses equation rows and tests against direct enumeration. It checked 11,313 finite intervals and 126,976 paired affine systems, with witnesses for 16,784 systems. For 360 single-bit and 360 whole-row cases it corrupted the very first block and compared the complete set of returned coordinate and bit pairs to that of a literal prefix. There were 434 model changes, 580 partial tails and 715 cases with actual conflicts. Every returned witness was outside the trial holes.
* [route.py](route.py) checked 4,092 packed reads, including premature markers, all-zero doubling and overrun cases. The transfer harness selected the switch, abstracted record computation and routed finite tokens with local stop, end and cursor tags. Across 522 schedules it checked 10,290 field changes, including 189 empty switch tails and 6,951 turns at the last retired field. The head never went below the latest changed data position. The move count for these shuttles measures just the diagnostic routes.
* I reran the pinned [archive](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.py) and [motion](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/motion.py) tests, including 12,000 affine tests, 348 routes and 2,048 folded runs with 47,628 terminal moves. The schedule routine in [costs.py](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/costs.py) checked 72 cases. The pinned [Archive](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/Archive.lean) survival and recovery lemmas reported `propext`, `Classical.choice` and `Quot.sound`. In [Motion](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/Motion.lean) the same holds except `noFuture` and `absorb` use only `propext` and `Quot.sound`. The literal machine compilation, tape invariants at phase boundaries and full asymptotic transfer have been checked by hand.

**Comparison.** The [earlier affine test](https://github.com/amcnamara/research-complexity/blob/648257313f76e2c995a4ccec645a713a9b1e6581/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/defer.md) uses joint coordinate images and the [tag scheme](https://github.com/amcnamara/research-complexity/blob/08994c15f8b1b38bd3c442e80165803f933e709b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/tags.md) changes models during prediction. Here the previous model must still reproduce actual prefix data after leaving the original sites, including the values of removed blocks. The [two-track tape fold](https://courses.cs.cornell.edu/cs4820/2022sp/handouts/turingm.pdf#page=11) is standard. Placing the origin on a cell and retaining its sign convention makes the exact last movement count explicit. [Pighizzini, Theorem 5](https://arxiv.org/pdf/0905.1271#page=10) gives a one-way nondeterministic simulation using crossing sequences. It does not supply deterministic resumption from this individual saved configuration.

After freezing I searched the program, local and public indices for one-tape movement, folding and coding and checked primary statements. Academic coverage included S2AG CS v2 of 2026-11-10, arXiv 316 with changes through 2026-12-25 and Crossref to arXiv of 2026-07. Searches for `0905.1271` and `10.25596/jalc-2009-107` each showed twelve S2AG citations and no indexed references. The MCSP journal identifier `10.1007/s00224-022-10113-9` showed nine citations and 41 references. The STACS identifier `10.4230/LIPIcs.STACS.2021.23` did not resolve there. Coverage is incomplete. No priority conclusion follows.

## Reproduction from the checkout root

```sh
set -eo pipefail
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-check-return
p=673770eb290987bfbacc62fc8c4970fff38cffc5
a=$p:$r/tickets/tape2-motion-budget
run_return_check () {
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$@")
}
run_return_check "$PWD/$d/Intervals.lean"
for f in Archive.lean Motion.lean; do
  git show "$a/$f" | run_return_check --stdin
done
python3 -B "$d/query.py"
python3 -B "$d/route.py"
for f in archive.py motion.py; do
  git show "$a/$f" | python3 -B -
done
git show "$a/costs.py" | sed '/^def views/,$d' | { cat; echo 'schedules()'; } | python3 -B -
node graph/github_math.cjs "$d/review.md"
```
