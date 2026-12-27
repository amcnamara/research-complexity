# Independent verdict on work after the suffix cut

**Confirmed for the assigned statement.** With either free or unit-cost
constants, every table in the stated sample is YES. For every fixed exact
deterministic machine in the assignment there is a positive $`c_M`$ such
that for every allowed choice of $k$ and all sufficiently large lengths,

```math
\Pr[T\lt c_M kSL]\le 2^{-\Omega(R)}+(\sqrt{3}/2)^k.
```

The randomness is in the payload and the independent index draws with
replacement. Repeated indices and equal rows keep their full mass. The
machine sees just the table. It may prepare the work tape arbitrarily
from the prefix and length, but it must decide **every** completion
correctly. The bound charges only work-head moves from arrival on the
suffix through the answer. An earlier answer incurs zero further moves.

## Record of the check

I checked [the parent proof](https://github.com/amcnamara/research-complexity/blob/e734494c45afdea9f450269a8e95bd4110ac87fe/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update/motion.md)
for `tape-update` at `e734494c45afdea9f450269a8e95bd4110ac87fe`. The
[supervisor's first hourly report](https://github.com/amcnamara/research-complexity/blob/4ce444ab508fdede2fabcf888af3affed24cfc39/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-064544-hour-01.md#L9)
identifies this revision. The only file in the pin is `motion.md`.
Its SHA-256 is `0ac6f598082d6e92b5a4c480ffc8583d5dd06fa3692d81bafd3f3aa021af59b2`.
The same file has identical bytes at the parent's finish
`25cbae02b58fe0088d1e682ef7270f6d8f913078`. This verdict concerns
the suffix theorem alone.

The earlier alternating-block check exposed me to the sprint, baseline
and related work on tape motion. I had seen no proof or verdict for this
claim when I froze my test and exposure at 06:52:52 UTC on 27 December
2026. After the freeze I saw the parent ticket and publication subjects.
I completed the [independent derivation](derivation.md), the two Lean
counts and the first finite controls before reading the proof. I then
tested the parent's shorter record and its constants directly.

## What survived the adverse tests

1. **Synthesis and counting.** The exact field widths, alignment,
   remainder and allowed range of $k$ are given in the
   [derivation](derivation.md#every-sample-has-a-small-circuit).
   The parent can start each of its two selector trees at the shared
   high-bit test. For an interval of $b$ row addresses its rounded size
   is less than $2b$, so the tree costs fewer than $4b$ ANDs. Masking
   and joining takes at most another $2b$. The alternative construction
   in the derivation pays for two constants and uses a common low
   selector for both ends. Both fit the same threshold. Keeping the
   random remainder in $X$ preserves the entropy needed for the count.
   My explicit catalogue log bound $`C=4S+2+(S+1)(L+2)`$ even satisfies
   the parent's $`C-D\le R/64`$ eventually, since the difference is at
   most $`10SH+w+6S+L+4`$ and $`R\ge1024SH`$.
   Thus, except with probability $`2^{-R/64}`$, there are at most
   $`2^{R/32}`$ accepted completions per prefix.
2. **Deferred comparisons.** My frozen idea of colliding two
   immediate row-end configurations fails when the tape simply retains
   the row. The derivation instead fixes a view and boundary record,
   varies all possible interior futures, projects to the current row and
   discards large projections. The parent groups actual runs from all
   good prefixes. Either way, one *fixed* exterior suffices for every
   donor in a realized group. With $`g\ge1`$ bits per work symbol the
   parent takes $`W=\lfloor D/(128g)\rfloor`$.
   The donor supplies the current row because
   fewer than $W$ moves cannot exit a radius of at least $W$. All later
   returns, including those after the last input bit, still appear in
   the record. Early acceptance can be drained with a retained answer
   and stationary work head, as in the parent. Alternatively, a good
   prefix precludes acceptance with a whole row still unread.
3. **Paused input.** In the shorter record the arriving state, work
   location, input index and symbol agree at each boundary. Crossing
   writes belong to the departing side. Assign each input position to
   the segment that advances past it. If another chosen segment reads
   that position, the input must have remained there across the
   intervening crossings. Their arrival symbols fix the value. This
   still works when one source advances on the crossing step and
   another advances earlier. No elapsed time or absolute coordinate
   is observable. For fixed control and alphabet, one crossing takes
   at most $3L$ bits eventually since $`\log(kR)\le2L+O(\log L)`$.
   The record, including radius and crossing count, takes at most
   $`3kL+O(L)\le R/32`$ bits. Hence at most $`2^{R/32}`$ records
   times $`2^{R/32}`$ rows per record fit in the parent's
   $`2^{R/8}`$ list cap.
4. **Arbitrary preparation and adaptivity.** For a fixed machine and
   length, the parent lists range over the whole source. A union over
   rounds and views precedes the choice of a good dictionary. Its cost
   in bits is at most $`D/32+O_M(1)+\log k`$, against a saving of
   $`(7R/8)\lceil d/4\rceil-d`$. Duplicating data or choosing a head
   location using the prefix cannot avoid the union. Given the past,
   determinism fixes the next view before the next index is drawn.
   A list hit then has conditional probability at most $1/4$.
   Conditioning directly on a short computation would invalidate this
   step. Each later move crosses at most one of the candidate radii
   for a given round. Reusing the total motion bound to select a radius
   imposes no extra charge. Only disjoint round costs are added.
   Hence $`T\lt kW/2`$ forces more than half the rounds to hit. The
   moment with base three gives the stated tail, including $k=1$.

## Reproduction and coverage

From the repository root run

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-suffix
python3 -B "$d/audit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/Trials.lean")
node graph/github_math.cjs "$d/derivation.md" "$d/review.md"
```

[Finite checks](audit.py) use integer operations and explicit paths.

* All 480 arithmetic cases passed. Each cap on $k$ was active in 240
  cases as the limiting upper bound, including 228 with a partial
  final row. The cases include
  $k=1$, maximal $k$, and jumps in $H$ and $R$. A preliminary shortcut
  $`D\ge4R`$ fails at $`L=131073,\ S=2^L`$. The weaker
  $`D\ge3R`$ suffices here and holds eventually. In small address fields
  all 787,680 tagged positions in 3,478 layouts matched a direct table.
* For 299,592 ordered draws of lengths one through six from eight
  indices with four equal-value pairs, predicting the preceding value
  gave the exact binomial histogram. Repeating the first draw by force
  instead makes the half-hit event certain at $k=2$, violating its
  claimed bound under that changed law.
* A small machine checks a bit inside and again outside while the input
  pauses. The longer record passed 288 ordered splices. With variable
  crossing times the parent's arrival record passed 576, including 288
  with different departure indices. Each experiment produced 640 failed
  pairings when symbols were erased. An extra endmarker test gave 32
  valid splices and 32 failures under erasure. In each failure, even
  changing **all** bits after the donor row could not restore acceptance.

[Lean 4.19.0](Trials.lean) verifies `SuffixTrials.all_paths`,
`requests` and `dictionaries` with trust zero and warnings as errors.
The first uses `propext`. The others use `propext` and `Quot.sound`.
For a list of $d$ draws, including repetitions, `requests` proves that
the number $F$ of selected paths of length $k$ obeys

```math
 4^k F^2\le 3^k(d^k)^2
```

provided at most a quarter of the draws hit at each history and selected
paths have at least half hits. Extend the rule by zero off reachable
histories. For `dictionaries` use all $`2^R`$ row values once each and
$`q+1=2^{R/2}`$. This gives the fixed-list estimate used in the
derivation. The encoding, splicing, implications from moves to hits,
union over views and eventual inequalities remain hand proofs. The
finite checks exercise those steps on examples.

## Comparison and decision

[Li, Longpré and Vitányi, section 2](https://groups.csail.mit.edu/tds/papers/Vitanyi/PoweroftheQueue.pdf#page=2)
use boundary information for reconstruction in the Jamming Lemma.
[Thistlethwaite's research note](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L27-L28)
combines donor windows against a global circuit catalogue.
[Khanukov v1.0.1, seed distribution](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/README.md)
reports a multiplicity-sensitive bound for whole computations from an
initially blank binary work tape. Here the late cut grants arbitrary
prefix preparation. The single deterministic view before each fresh
choice is what allows a conditional bound on subsequent movement.

The program index, public semantic and title searches, and offline
citation checks are incomplete. The local snapshots cover S2AG computer
science to 10 November 2026, Crossref to arXiv links to July 2026, and
arXiv metadata to 25 December 2026. The citation lookup did not resolve
`10.4230/LIPIcs.STACS.2021.23` or the Zenodo identifiers
`10.5281/zenodo.25138444` and `10.5281/zenodo.25208675`. I used the
authors' linked versions for the recent comparisons. Priority is open.
No external result is needed for the proof.

For `update` this certifies motion after an unseen choice even with
delayed output. It leaves open whether the machine must *change* its
representation, whether a similar estimate holds with future-dependent
choices, and how to improve the total-time scale. A distinct test would
ask whether compulsory changes to stored data can be separated from
travel over unchanged cells in this same model. The present check gives
no verdict on that question or any extension.
