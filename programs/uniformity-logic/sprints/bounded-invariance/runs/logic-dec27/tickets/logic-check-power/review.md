# A fixed two-head verifier for each power

**Confirmed for the assigned forward construction.** For each fixed integer $`d\ge 2`$ and finite machine description $M$, the verifier is independent of the unary bound. Its maximum distance $g$ on **every** binary word of length $`\ell`$ satisfies $`g^d\le\ell`$. For each legal accepting stop at transition time $t$ the length is exactly $`G(t)`$ and the peak is $`2b(t+1)`$. Conversely every accepted word encodes such a stop. The inclusive bound is exact even at zero.

I checked the [CLOCK construction](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/clock.md#inputs-and-the-row-interface) at `1adb9660b57cfce23be8cfee0a02012f03d060d9` under `clock`, using the [SYNTAX row interface](https://github.com/amcnamara/research-complexity/blob/8fbddf57e266da9570d301865d710ef3ff69ec3d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.md#model-and-compiler) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`. The default review pin covers the CLOCK handback. This verdict concerns the forward construction, its lengths, its distance and its cutoff only. It leaves the reverse compiler, other cap criteria and priority unassessed.

**Prior exposure.** I previously checked the flagged paths, the earlier square-root history reduction with a cap checked on a proposed witness, and the all-word logarithmic gap. I knew the row comparison and bit motion ideas, interval search, startup discussion of padding and program summaries. I had seen CLOCK mentioned in run receipts. I did not recall a proof of this exact statement. The overlap on histories and motion matters for interpreting independence.

**Frozen challenge.** A long accepting encoding can hide an unsafe first separating move on a shorter rejection. I tried cutting the input in each kind of move, forging early counter resets, deleting a complete cycle and combining parts of different legal machine steps. Before source disclosure I recorded a base-width counter using one marker per track, with the large outer count in finite control, and a separate proof using the last half of the completed groups. That counter idea coincides with the source. The prefix estimate, marker check and two-tape controls below are my independent checks.

## One transition and one word

Use the finite rule table on the given tapes. A source step reads all scanned symbols together, writes to the old head positions and changes each position by at most one. Use exactly legal stops and outgoing transitions. In particular a forced halt has no outgoing transition. A nonforced accepting state can offer a legal stop as well as legal continuations. If no tag exists, an immediate rejector with a positive block size suffices.

After $i$ transitions every visited position belongs to $`[-i,i]`$. A row lists each position once and then a delimiter, hence has $`r=2(i+1)`$ blocks. Track each tape's symbol and head flag. Store a **single joint rule** in the tag repeated at every cell, or a legal STOP with the current state. Each tape must have exactly one head and its read symbol must match the rule. The initial row has one all-blank cell with every head there, the initial state and a delimiter. Check it with the leader while the trailer waits. The row code is finite. Reserve a data code for the delimiter, give different cells different codes, and reject unused codes. Call the fixed data width $`b_0\ge1`$.

When the heads compare a validated row and its successor, let the leader first read the new leftmost cell. Read one new cell for each old block in parallel through the old delimiter. The latter pairs with the new rightmost cell. Read the new delimiter with the leader alone. Thus a successful step adds exactly two blocks. There is no scan for a guessed endpoint. The old row is immutable. At the end the trailer points to the first bit of the new row.

For a new cell at position $p$, keep it pending until the old right neighbor is known. For each tape with move $u$, its new head flag must equal the old flag at $`p-u`$. The new symbol is the prescribed write if the old flag at $p$ was set and the old symbol otherwise. Check this from the three old neighbors with blank, unmarked exterior cells. The final two tests use the last old cell and exterior blanks, so even a head arriving at a new extreme cannot write there on that same step. Require the new tag's state to be the old rule's target. Recheck the whole row's tag, marks and reads as above. A finite window, tag and seen mask suffice. For a one-sided tape the permanent origin flag in the imported interface permits the exact source convention for a forbidden or clamped left move.

These checks force a single legal update on all tapes. Each legal update also satisfies them. The trailer later sees precisely the data and choices validated by the leader. Nondeterminism resides in the word, with deterministic verification. A legal STOP fixes the last logical row. The physical end test is deferred until **all** its copies have passed.

## Why the clock cannot be shortened

Let $`k=d-2`$, $`b=b_0+k`$ and $`C=(16b)^d`$. Each block has its data followed by $k$ marker bits, including the delimiter. Both heads leave the left marker together and check exactly $C$ zeros together. Count these bits and later the $C$ cycles by finite control. This order of construction avoids any need to encode the number $C$ in a block whose width defines $C$.

In each first copy, each track marks just column zero. In an ordinary copy the heads move together through the old delimiter, comparing all data including the tag and requiring a simultaneous new delimiter. This preserves the width and the entire machine configuration. Each subsequent copy begins with the trailer at the start of the preceding copy and the leader immediately after it.

The mask saved from the old delimiter gives the digits equal to $`r-1`$. Select the least digit absent from that mask, if any. Lower digits reset to the first column, higher digits copy, and the selected track starts with zero and then copies the previous old bit. The selected track has a zero at the old delimiter, so the shift loses no mark. It may **land** on the delimiter. If all tracks ended there, reset all digits and increase the cycle count, or finish the group if already in the last cycle. These operations use a first-column flag, fixed masks and a one-column delay. The verifier uses no column number. For $`k=0`$ the mask is empty and every cycle takes one copy.

An independent count follows by induction on the tracks. The lowest track goes through exactly $r$ positions once for each fixed setting of the higher tracks and cycle. Its reset carries to the higher tracks exactly when it was on the delimiter. Removing that track therefore collapses each run of $r$ successive copies to one higher-track setting. At zero tracks exactly $C$ settings remain. Hence the count is $`Cr^k`$. Every required setting can be realized by placing its marks in the designated columns. Early changes of width, altered data, or missing cycles cannot authorize growth. In particular an early EOF during a STOP group is a rejection.

At a group boundary only a non-STOP row may grow. Require every marker track in the first new copy to start at column zero and reset the cycle count. A STOP group requires immediate EOF. Thus erasing the repeated copies and markers of any accepted word gives a legal accepting computation. Conversely, expand every row of a legal accepting computation by that unique schedule, preceded by the zero header and followed immediately by the right marker. This proves both directions including a stop at the initial state.

## A bound that holds at every attempted bit

Write $s$ for the number of **complete** groups preceding the group currently being attempted. This includes the old group when starting growth. At the boundary either index gives a safe estimate. Let $m$ count actual word bits crossed by the leader, excluding both markers. After the header we have

```math
P_s=C+Cb\sum_{j=1}^{s}(2j)^{d-1}\le m\le\ell,
\qquad g\le 2b(s+1).
```

Here $g$ denotes the current distance. Before the first copy the header was read synchronously with zero distance. The first copy can separate the heads by at most $`2b`$. For $`s\ge1`$ the preceding group leaves distance $`2bs`$. A growth attempt adds at most $b$ at the left and at most $b$ for the final delimiter. During every paired read the gap remains fixed. No further growth is possible until all copies of this group validate. This proves the two inequalities by induction on completed groups. They require no credit from the unfinished group.

In particular the verifier checks for a required bit before each advance and can halt in place on failure. A partial block cannot exceed its movement allowance. The move from the last bit to the right marker counts that bit once. If the right marker is already scanned there is no request for another input bit past it. Optional draining of the trailer after acceptance can only decrease distance. The left marker, empty input, header failure, wrong code, premature EOF and extra suffix all obey the bound. Finite internal tests can be unrolled with no stationary cycle. Each successful block read advances the leader, so repetition cannot extend a run.

For $`s=0`$, $`(2b)^d\le C`$. For $`s\ge1`$, put $`h=\lceil s/2\rceil`$. Each of the last $h$ summands has $`2j\ge h`$. Hence

```math
\sum_{j=1}^{s}(2j)^{d-1}\ge h^d,\qquad
g^d\le (2b(s+1))^d\le (16bh)^d=Ch^d\le P_s .
```

The [source estimate](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/clock.md#length-and-distance-including-rejecting-prefixes) also works with its own indexing. During growth from old index $i$, only groups strictly before $i$ are credited and the largest possible separation is $`2b(i+2)\le8b(i+1)`$. Factoring the difference of powers bounds $`j^d-(j-1)^d`$ by $`dj^{d-1}`$, and $`d\le 2^{d-1}`$ for every allowed $d$. Summing pays for $`(16bi)^d`$, sufficient for $`i\ge1`$. The header handles index zero.

On a valid run the first copy of each new group takes both full leader-only blocks. The first row also takes two full blocks. Consequently the largest gap is exactly $`2b(t+1)`$ at the completion of the first copy of the last group, including when $`t=0`$.

## Exact unary cutoff

Each width $r$ costs $`br\cdot Cr^{d-2}=Cb r^{d-1}`$ bits. There are $`t+1`$ groups and no padding after the last group. Thus

```math
\begin{aligned}
G(t)&= C+Cb\sum_{s=1}^{t+1}(2s)^{d-1},\\[0pt]
G(n+1)-G(n)&=Cb(2n+4)^{d-1}\gt0,\\[0pt]
G(n)&\le (C+Cb\,2^{d-1})(n+1)^d.
\end{aligned}
```

Let $S$ be the legal accepting times. The accepted lengths are exactly $`\{G(t):t\in S\}`$. Strict increase gives an accepted word of length at most $`G(n)`$ exactly when some $`t\in S`$ satisfies $`t\le n`$. This includes empty $S$ and $`G(0)=C+Cb\,2^{d-1}`$. For fixed $`(M,d)`$ one can sum the fixed powers over $`n+1`$ indices and write the result in unary in polynomial time. Neither head nor the description receives $n$.

## Verification record

**Formal scope.** I replayed the exact [Counter.lean](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/Counter.lean) and [Clock.lean](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/Clock.lean) from the pin. `InterleavedCounter.exact_copies` assumes the validated digit relation. `InterleavedClock.paid_lag` assumes a consumed prefix and a local movement bound. Its cutoff transfer assumes the length spectrum. The printed dependencies used at most `propext` and `Quot.sound`.

My [Prefix.lean](Prefix.lean) proves `PowerCheck.last_bit` and `PowerCheck.shift_iff` for the delimiter test and the one-bit delay on a validated old track. The latter equivalence covers all new bit patterns, including missing or doubled marks. The printed dependencies were `propext`, `Classical.choice` and `Quot.sound`. `PowerCheck.completed_groups` proves the last-half estimate above from the two schedule inequalities with $`p=d-1`$ and uses only `propext` and `Quot.sound`. All files passed Lean 4.19.0 at trust zero. The construction of the finite control, row semantics, schedule invariants and correspondence with machine runs are hand proofs.

**Independent finite controls.** [controls.py](controls.py) generates histories directly and checks them with a separate streaming comparison. The two-tape source permits an immediate stop or two steps. The first step writes to coincident coordinates and sends the heads in opposite directions. In the second step the two reads are at different positions, and the final state forces a stop. There are four two-step histories. Combining one tape's update from one rule with the other tape's update from another gives a false step even when all data copies agree and each head occurs once.

| Check | Result |
|---|---|
| Every next mask sequence for widths two and four with zero through two tracks, from every legal digit vector | 4,234 comparisons agreed with independent enumeration |
| Four powers from two through five | 20 valid histories passed and 1,864 hostile inputs rejected |
| A reduced cubic example | All 898 proper prefixes and all 898 single-bit changes rejected, included in the preceding count |
| Full quadratic header and cycles | 45 additional right-marker cuts gave the exact predicted peaks |

The quadratic case uses $`b_0=b=7`$, $`C=12544`$, $`G(0)=188160`$ and $`G(2)=1066240`$. The higher powers use a header and cycle count of two **only for the finite controls**. They test carries, complete-cycle deletion or duplication, changes of tag, misplaced boundary heads, stopping too soon and extra data after a forced stop. No full-scale bound is inferred from these shortened tests. The driver batches bit moves within a block, including a partial final block. It records positions externally for the measurements. The checker only receives the bits and end tests.

From the repository root, replay with

```sh
base=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
dir="$base/logic-check-power"
rev=1adb9660b57cfce23be8cfee0a02012f03d060d9
python3 -B "$dir/controls.py"
node graph/github_math.cjs "$dir/review.md"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$dir/Prefix.lean")
for source in Counter.lean Clock.lean
do
  git show "$rev:$base/logic-clock/$source" |
    (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
done
```

**Comparison.** Holzer, Kutrib and Malcher, [Multi-Head Finite Automata, Example 9](https://arxiv.org/pdf/0906.3051#page=5) ([EPTCS 1, 2009](https://doi.org/10.4204/eptcs.1.9)), use two one-way heads to compare adjacent configurations of a deterministic single-tape computation. Their setup allows normalizations that change time. The present test retains the original simultaneous transitions, zero-step acceptance, an exact length map and a distance guarantee on rejections. I checked the local program index for two-head histories and both citation directions for the preprint and DOI. The S2AG CS snapshot of 2026-11-10 restricts citing years to 2020 onward and returned no outgoing references for this record. The arXiv metadata window ran through 2026-12-25. This comparison does not establish priority.
