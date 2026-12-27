# Movement for a shifted inner product with the shift given last

## Verdict

**Confirmed** for the assigned deterministic claim (1) in
[the pinned proof](https://github.com/amcnamara/research-complexity/blob/66feaea06711f989cff0f27d391d348948f075df/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-late/late.md#candidate-theorem).
I used the default parent pin at `66feaea06711f989cff0f27d391d348948f075df`.
All 11 digests, including the parent result, matched the published
revision. The obligation is `reuse`.

For every fixed exact deterministic decider in the stated model,
there are $`a,d\gt0`$ such that for every sufficiently large $m$,

```math
 \Pr_{x,y}\left[\forall k\in\{1,\ldots,m\},\ M_{(k)}\ge amk\right]
 \ge 1-2^{-dm}.
```

The data words are independent uniform $m$-bit strings. The ranks
include all $m$ shifts with multiplicity. The cost counts **unit work
moves** starting just after the header delimiter, including work
on the marker, through the one answer at halt. Preprocessing during
the header is free. The length is unavailable and the input cannot
rewind. Correctness is exact, with rejection required on malformed
words. I reviewed no other claim about this language or machine.

## Independent test and exposure

The linked parent is `tape-reuse-late` in `tape-dec27`. On 27 December
2026 at 08:32:20 UTC I froze an adverse test and my prior exposure.
I had checked the alternating-block, suffix, ordering and source
deadline statements here and had seen program records and supervisor
summaries. I knew related counting, splicing and parity arguments.
I did not recall a proof or precise verdict for the present claim.

I tried to break the simultaneous quantifier. The cheap shifts might
vary with the two data words, share long computations, have strongly
dependent answers, or all lie in a proper subgroup of the cyclic
group. A union over lists of shifts would be too costly. I also tested
early halting, preprocessing on the header, movement without input
advances, pauses without movement, unconsumed input bits, work at the
marker and the absence of a clock.

I wrote the [direct proof](proof.md), [two Lean checks](Matching.lean)
and [independent controls](controls.py) before opening the parent's
evidence. The proof uses the common prefix through the first arrival
at the final bit of the second word. It records one full run, including
work after that prefix. For each fixed record it either compresses
the first word using the configuration just after its last advance,
or bounds the number of compatible pairs by a signed matching matrix.
Only the order, offset and one actual shift need to be counted in
addition to the record. The argument permits a different witnessing
shift for each pair. It gives $`d=1/32`$ for sufficiently large $m$,
with $a$ specified in the proof.

## Comparison with the pinned proof

The parent uses windows of bounded capacity. My proof uses a separate
compression bound for tiles owning many first-word bits. The following
checks use the parent's notation and only its deterministic case.

**Cuts.** For fixed $m$ there are well-formed completions with different
answers, so a decision before crossing the header delimiter is
impossible. The configuration there can depend on $m$ but is common
to all the data and shifts. The parent drains any unread input after
a decision while freezing the work tape, head and answer. A fixed
additional control state for each answer suffices. This gives exactly
the same displacement count. Even if the original computation stops
on the last bit of $y$, the normalized transition past that bit cannot
observe the selector. There is one history through this advance for
all shifts on the same data. The symbol newly exposed by the advance
is allowed to vary between shifts. It plays no role in assigning
data positions to windows.

**Windows.** For a fixed offset, each tile starts a new window just
after every $h$ local data advances. A step that both marks and crosses
belongs to the old tile and window. The saved contents are those of
the old tile after the write. Direction fixes the destination cell
on a crossing. A mark without a crossing records the new offset
within the tile. Between a departure and the next arrival no other
tile can write that tile's cells. At an event the next symbol and
cursor are both saved. This covers holds that expose the same future
bit in several visits, including visits consuming nothing. A final
visit in the normalized run reaches the marker. These facts justify
the independent substitutions through the decision for fixed shift
and record. No two shifts need to have the same record.

**Counting.** On the resulting product the answer is constant. For
two parts with $t$ matching edges between them, take one extension
of each projection, fix the remaining parts, and add the four answers
from two choices on each side modulo two. Terms involving at most one
of those parts cancel. The two translated projection sets then span
orthogonal subspaces in dimension $t$. Their sizes multiply to at
most $`2^t`$. Endpoint sets for different pairs of parts are disjoint
because the edges form a matching. Multiplying the bounds therefore
counts an enclosing set, even when the projections of one part onto
different neighbors are dependent. With $F$ separated edges this
gives data mass at most $`2^{-F}`$.

For $`c=\lfloor\beta m\rfloor`$ crossings and width
$`w=\lfloor\alpha h\rfloor`$, put $`b=\lfloor2m/h\rfloor`$ and
$`r=c+b`$. There are at most $b$ marks. The five event types, control
and three possible front symbols give at most $`15q`$ choices per
event for $q$ states. Each mark adds at most $`wg^w`$ choices for
alphabet bound $g$. The monotone cursor list gives the binomial
term in (4), including repeats. The offset, answer and list length
are paid once. The bound is uniform because for
$`H\ge\max(2/\alpha,2/\beta)`$ and $`H\le h\le m`$ one has
$`\beta m/2\le r\le 2\beta m`$ for large $m$, and $`bw\le2\alpha m`$.
In the log count divided by $m$, the mark contribution is bounded by
$`2\alpha(1+\log_2 g)`$ and the event and cursor contribution by
$`2\beta\log_2(15qe(1+10/\beta))`$. Both can be made arbitrarily
small. The remaining cost tends to zero uniformly. Thus the parent's
$`2^{m/4}`$ record ceiling holds. For $`F\ge m/2`$ this leaves
an exceptional fraction at most $`m^2 2^{-m/4}`$ after summing over
shift and capacity. Offsets and both answers were already included.

**Getting every rank.** For small orders the prefix configuration
bound in the parent is valid even with a nonblank post-header tape.
A run making at most $L$ moves can change only $`2L+1`$ cells.
At the cut after $x$ the unseen input has yet to affect the control.
For a fixed shift, configuration and answer the compatible prefixes
and continuations form a monochromatic rectangle of size at most
$`2^m`$. Taking $`L=\lfloor\lambda m\rfloor`$ with
$`2\lambda\log_2 g\lt1`$ absorbs the union over configurations,
shifts and answers in a second exponentially small exception.

Select the $k$ least costly shifts with arbitrary tie breaking and
set $`h=\lfloor k/4\rfloor`$. If $`h\lt H`$, the linear estimate gives
the claimed rank bound since $`k\lt4H`$. Otherwise at each offset
the common labels allow at most $h$ intact partners per first-word
position over all the selected shifts. Hence at most $`mh\le mk/4`$
edges are intact. At least half the shifts have at least $`m/2`$
separated pairs. Each of these pays more than $c$ crossings at this
offset. Summing over offsets charges each actual move once, even if
the expensive shifts vary with the offset. In particular,

```math
 kM_{(k)}\ge \sum_{s\ \mathrm{selected}}M_s\ge wkc/2
 \ge (\alpha\beta/64)\,mk^2 .
```

Here $`h\ge k/8`$, $`w\ge\alpha h/2`$ and $`c\ge\beta m/2`$.
The two exceptional sets were fixed before the choice of ranks or
shifts. Thus one can take
$`a=\min\{\lambda/(4H),\alpha\beta/64\}`$ in the parent argument
and a single positive $d$ smaller than both decay rates, absorbing
the polynomial factors. This establishes (1) on a common set of pairs.
Determinism and lack of advance information about the selector are essential for
the common labels in this proof.

## What was checked in Lean

The following are finite statements used in the independent proof.
Both compiled on Lean 4.19.0 with trust zero and fatal warnings, and
both report only `propext`, `Classical.choice` and `Quot.sound`.

* `LateMatching.oneShift` takes an arbitrary finite set of distinct
  shifts and an arbitrary set of $m-1$ marked positions. Its map
  from a shift and a marked position to a first-word position is
  injective separately in each argument. For this problem the map
  is $`(s,j)\mapsto(j-s)\bmod m`$, so both injections hold at every
  modulus. The sets can be represented in the type of residues modulo
  $m$. Under the light case of the proof and the summed switch budget
  the lemma produces a shift with both $`Rt_s\le m`$ and at least
  $`m/8`$ separated matches. It charges the two violations directly
  in a single sum.
* `LateMatching.rectangle` allows a sign on each row and column of
  the Boolean inner product matrix. On any two projection sets where
  their product agrees with every entry, it bounds the product of
  set sizes by $`2^r`$, with $r$ the number of retained matches.
  `orthogonal` proves the column cancellation by toggling one bit.
  `energy` sums the resulting squares. The recorded answer and
  interactions within each side supply the row and column signs.

The machine semantics, common prefix, transcript construction and
replay, compression, choice of a cut of the tiles, counting constants
and final exponential estimate are hand arguments.

### Parent checks

I ran the pinned [Late.lean](https://github.com/amcnamara/research-complexity/blob/66feaea06711f989cff0f27d391d348948f075df/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-late/Late.lean) and
[Parity.lean](https://github.com/amcnamara/research-complexity/blob/66feaea06711f989cff0f27d391d348948f075df/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-late/Parity.lean) directly from the designated revision.
With one history, `LateShift.intact_sum` gives the common label
count. For the aggregation step a unit displacement is represented
by the unique offset at which that move crosses. `charge_once`,
`aggregate` and `one_run` verify the sum and the resulting cost
on a real run under the per-offset price hypothesis. These checks
reported `propext` and `Quot.sound`. `ShiftParity.rectangle`
bounds the product of two sets of distinct projections when the
answer is constant up to row and column terms. The parity checks
also use `Classical.choice`. The physical tape replay and the
uniform exceptional-set estimate are separate mathematical steps.

For [count.py](https://github.com/amcnamara/research-complexity/blob/66feaea06711f989cff0f27d391d348948f075df/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-late/count.py) I ran the ownership, translated
projection, product and offset checks. The counts were 4,360
partitions, 32,906 translated projections, 140,346 product and
shift cases, and 4,900 offset tables. I skipped the test involving
a choice of two histories. No extension beyond the assigned
deterministic claim is part of the verdict.

## What was tested on small instances

The Python controls have no external dependencies. Each test length
uses a separate finite machine. Its control can encode that length
and small relative distances. It writes the first and second words
on two tracks of the same tape, validates the suffix and computes
one shifted parity by moving on the end marker. A fixed marking
stands for tape preparation during the header. The control can
reject on a zero first word. With an all-ones first word it can
also reject on even second-word parity while still on the last bit.
Both shortcuts reject every malformed continuation. A bit-dependent
extra pause makes elapsed time vary between compatible visits.

* For $`m=2,3,4,5`$, all 6,368 well-formed runs agreed with direct
  parity. All 9,520 malformed test cases rejected. The runs with a
  nonzero first word included 122,630 movements while the input was
  stationary and 128 final bits reached without advancing past them.
* For every width from one through $m$ and every offset, I grouped
  runs by the record, including the last bit but omitting elapsed
  time. The records determined all the marked positions' owners.
  In each group the product of the counts of distinct local patterns
  equaled the number of pairs. There were 1,852 groups with at least
  two independently variable tiles and 15,008 groups with unequal
  running times. Summing switches over offsets always gave the exact
  movement count.
* For $`m=6,8,9`$ I enumerated all partitions of first-word positions,
  and for $`m=12`$ tested selected periodic and consecutive partitions.
  The tally includes all nonempty shift subsets, 11,907,366 choices
  in total. For each of the 19,357 choices with fewer than $`m/4`$
  heavy positions, the second-word tiles were chosen to maximize
  internal matches separately at each position. All passed the total
  separation bound and at least a quarter of the shifts had at least
  $`m/8`$ separated matches. Of these cases, 12,183 included some
  heavy positions.
* For $`0\le r\le4`$, all 65,814 column subsets passed the signed
  matrix bound, with equality in 373 cases. XOR by one row index
  translates any class of proportional rows to the class containing
  the zero row, so testing that class suffices.

### A missing symbol really would matter

Let $`m=2`$, $`x=(1,a)`$, $`y=(b,1)`$ and $`s=0`$. Pause on the
first bit of $y$ and cross, retaining $`a\oplus b`$ in control.
After crossing, $b$ is still visible, so the rest of a fixed-length
machine can recover $a$ and handle arbitrary continuations. On the
two diagonal choices the answer is zero and the state, direction
and cursor agree. Combining the first word of one with the second
of the other gives answer one. The current symbol distinguishes
the two crossings. This is a control for a faulty transcript. It
does not require a special tape format in the theorem.

## Replay

Use Lean 4.19.0 with mathlib at
`c44e0c8ee63ca166450922a373c7409c5d26b00b` and the corresponding
dependencies built. From the repository root, with `LEAN_PATH`
pointing to the built libraries, run

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-late
python3 -B "$d/controls.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "../$d/Matching.lean")
node graph/github_math.cjs "$d/proof.md" "$d/review.md"
```

For the parent checks use the following commands from the repository
root. The filter removes only the call to the two-history test.

```sh
set -eo pipefail
rev=66feaea06711f989cff0f27d391d348948f075df
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-late
for module in Late Parity
do
  git show "$rev:$parent/$module.lean" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin)
done
git show "$rev:$parent/count.py" | sed '/^    print("two-entry profile pairs"/d' | python3 -B -
```

## Prior results and scope

[Krause, Savický and Wegener, ECCC TR99-011, Lemma 5 and Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8)
use a cyclically shifted inner product with a binary shift field. They
exploit matched pairs split by a variable ordering and a bound for
the inner product matrix to treat approximation by ordered binary
decision diagrams. This is close to the parity step here. The
present assignment charges movement on an adaptive tape with the
shift given in unary at the end, for all the order statistics on
one data pair. [Maass, Transactions of the AMS 292 (1985), Theorem 2.1](https://igi-web.tugraz.at/PDF/25.pdf#page=6)
gives a quadratic deterministic one-work-tape lower bound with a
separate one-way input for polydromes. Its language and worst-case
time guarantee differ from this pairwise distributional statement.

I checked the program index, semantic and title searches and public
primary sources. The local citation snapshot covers S2AG computer
science as of 10 November 2026, citing years from 2020, and Crossref
to arXiv links from July 2026. The arXiv metadata window extends
through 25 December 2026. The [ICALP version](https://doi.org/10.1007/3-540-48523-6_46)
resolved locally with three citing records and no reference list.
The [1984 conference record](https://doi.org/10.1145/800057.808706)
had twelve citing records and no reference list. The Maass journal
identifier `10.2307/2000238` did not resolve in the local citation
snapshot. I do not assume equivalent statements across these
editions. One broad abstract query exhausted its memory
limit. I reran targeted title and identifier queries. The comparisons
refer to the versions linked above. Priority remains open.
