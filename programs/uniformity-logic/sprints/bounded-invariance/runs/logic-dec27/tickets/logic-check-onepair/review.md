# CHECK · Three heads with one coincidence bit

**Confirmed under [syntax](../../../../../../OBLIGATIONS.md) for the following statements.**
The source is [logic-syntax-onepair](https://github.com/amcnamara/research-complexity/blob/8aeb821de214fe4e3efe2eea55194881427ecb65/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair/onepair.md)
at `8aeb821de214fe4e3efe2eea55194881427ecb65`. I compared all seven pinned files
including the result record with `git show`.

Fix a deterministic finite control with three named heads on one immutable
binary word of length $`m\ge0`$. Positions zero and $`m+1`$ are the markers.
All start at zero. A step observes only the state, scanned symbols and
equality of positions of heads 1 and 2. Each head stays or advances one
simultaneously, clipped at the right marker. There is no auxiliary storage.
Charge the largest minus smallest position at **every** configuration
including markers, halts, rejection and loops. Write $`G(m)`$ for the maximum
over those cuts on all words of length $m$, and put

```math
C(m)=\lceil\log_2(m+2)\rceil .
```

| Statement | Verdict |
|---|---|
| A fixed control attains logarithmic growth with additive constant error under the zero-allowance cap. | Confirmed. The basic construction satisfies $`C(m)-10\le G(m)\le C(m)`$. |
| Global emptiness and finiteness of the supremum of the span on descriptions promised $`G(m)\le C(m)+b`$ for every length, with any fixed integer $`b\ge0`$. | Both undecidable, even for total controls accepting at most one word and ignoring the second head's symbol. The reduction uses zero allowance. |
| Acceptance of some word through a supplied unary bound under that promise. | Confirmed by uniform deterministic reachability, polynomial per fixed description including input reading. |

**Prior exposure.** I reviewed the program’s path and clock encodings, two-head gap and rate questions, three-head nonsensing unit-logarithm theorem, successor, spectrum and order counting claims. This includes marker replacement and finite window reachability and is substantial related exposure. The earlier three-head pin included sensing and end-test files in its hash verification and I have seen program summaries. My earlier verdict was limited to nonsensing. I do not recall independently verifying this precise one-pair claim.

My frozen challenge was to obtain a new span on a shorter, possibly malformed
prefix, find a hidden extra observation or a second accepted completion,
and try to splice incompatible words in the bounded test. I count consumed
leader bits, so arrival at the right marker on the last move is already
charged. The argument below does not require any theorem for nonsensing
machines.

## Checking a scan without a midpoint

Write $`t,p,l`$ for the three physical positions in name order. In a scan
the interval $`[t,l)`$ holds a row of $`d=l-t\ge6`$ bits, initially with
$`p=t`$. The current leader bit must equal the complement of the sign
used at the front. A mismatch or missing bit rejects before the tick.
On an edit the substituted sign determines **both** the height change and
this complement. The tape is never written.

Treat one as plus and zero as minus. A strict row has all nonempty prefix
and suffix sums positive. Suppose the edited first row is the strict
row $y$, with partial sums $`S_i`$. An unedited scan takes the original
row for $y$. The first $d$ ticks read the old interval, inserting the
complement of $y$ by checking fresh leader bits. After that the verified
complement reaches the front with all edits switched off. The proposed
heights are

```math
H_i=S_i,\qquad H_{d+i}=S_d-S_i,\qquad 0\le i\le d.
```

These lie between zero and $d$, and only the two outer endpoints have
height zero. Induction through the proposed ticks thus justifies the first
return at $`2d`$, leaving $y$ in the interval. The controller never tests $d$.

At tick boundaries the finite register is $`c=\min(3,H)`$ and
$`p-t=\max(0,H-3)`$. On plus, moving all three heads preserves the gap
between the first two. Increment $c$ if possible, otherwise advance
$p$ once more. On minus, coincidence means the register supplies the
whole height, so all move and $c$ decreases. Without coincidence move
only $t,l$ and leave $`c=3`$. A minus at zero rejects. An extra move
of $p$ starts behind the new $l$ because the previous gap was at most
$`d-3`$. This also covers the intermediate cut when the leader has just
arrived at the right marker. Throughout, $`t\le p\le l`$. Return is
detected by $`c=0`$ and restores $`p=t`$. No symbol at $p$ is needed.

## The last sibling test

A guard requires all prefixes and suffixes of length at least three
to have sum at least three. On a strict scan these are exactly the
tests $`c=3`$ at ticks 3 through $`2d-3`$. Ignore the first two ticks
and commit each later sample three ticks after collecting it, including
the sample due on the return. The last three samples are discarded.

The root is all plus. If a row passes, let $r$ be its leading plus
count. Its children flip position $j$ (one-based) in increasing order
from 3 through $`\min(r,d-2)`$. Every affected prefix and suffix had
sum at least three and loses two, so each child is strict. The new
minus is first and erasing it identifies the parent. Every passing
nonroot starts and ends with three pluses. Erasure preserves the guard
and the removed position is legal in the resulting parent. Thus every
passing row belongs to this finite tree.

A strict row starts and ends with at least two pluses. A child can move
its first minus right by one exactly when a plus follows and **at least
three signs remain** after that minus in the row. For a root child the
length condition is the limit $`j\lt d-2`$. For a nonroot parent we
have $`r\le d-4`$. The next sign is plus exactly when $`j\lt r`$, in
which case there is ample space.

I checked this test on the actual stream $`x\bar x`$ in
[Turns.lean](Turns.lean). If $x$ has $u$ sign changes, the stream has
$`2u+1`$. The clipped count at six recognizes the root by one change.
For a child write $`x=({+})^{n+1}({-})v({+})({+})`$. Observe at most three signs
after the first minus. Require the first to be plus. When the count is
five also require the next two to be plus. Indeed five changes with a
singleton first negative run means there is only one minus in $x$.
Otherwise a later minus already distinguishes the longer case.
The verified condition is exactly that $v$ starts with plus. In the
dangerous case of empty $v$, the third observed sign comes from the
complement and is minus.

The first child edit flips position three. The sibling edit restores
the first minus to plus and changes the next sign to minus. Erasure
restores just the first minus. All finish within the original row,
using a bounded initial count or a search with one further step.
Induct on subtree height. After the entry scans a leaf is
complete. At a passing row the first edit enters child one. On completion
of each child its row alone determines the next sibling or the erasure
back to the parent. Erasure marks that parent complete, avoiding re-entry.
Each child subtree is visited once in order. At root completion the row
is all plus again. This proves finite traversal and reset without storing
ancestors.

## First-hit lengths and the all-word cap

Let $`a_n=2^{-n}\binom{n}{\lfloor n/2\rfloor}`$. This is the fraction
of rows with nonnegative prefix sums. For $`k\ge n/2`$ pluses, reflecting
the initial part through the first hit of minus one sends each bad row to
one with $`k+1`$ pluses. Reflect through the first hit of plus one for the
inverse. Summing the differences telescopes. The useful two-sided bounds are

```math
\frac1{2(n+1)}\le a_n^2\le\frac1{n+1}.
```

For even indices the multiplier from $`2s`$ to $`2s+2`$ on the square is
$`(2s+1)^2/(2s+2)^2`$, between $`s/(s+1)`$ and $`(2s+1)/(2s+3)`$.
The lower induction gives $`a_{2s}^2\ge1/(4s)`$ starting at $`s=1`$.
The upper induction starts at zero. Use $`a_{2s+1}=a_{2s+2}`$
and check zero separately.

Let $I$ count internal nodes and $N$ all visits to distinct nodes at
width $d$. Padding a middle word of length $`d-6`$ with three pluses
at each end gives a passing row whenever both middle tests, nonnegative
prefixes and nonnegative suffixes, hold. Their probabilities multiply
to a lower bound on the intersection. Indeed both are increasing, so
induction conditioning on one bit adds a nonnegative term, one quarter
of the product of the two conditional probability differences. Thus
$`I\ge 2^d/(128(d-5))`$. Conversely every visited row is strict.
The prefix test on its first half and the suffix test on its disjoint
second half are necessary. The upper estimate on $`a_n`$ applied to
the two halves gives $`N\le2\cdot2^d/d`$.

There are 64 entry scans and one completion scan per node. Each nonroot
is entered by one edit, including lateral moves, and each internal node
gets one erasure from its final child. Hence the leader consumes exactly

```math
B_d=2d\big(65N+(N-1)+I\big),\qquad 2^d\le B_d\le268\cdot2^d
```

bits before expansion. Extra instructions moving only $p$ consume none.

Move off the left marker together. Require 64 ones in lockstep and six
more with the leader alone. On shorter inputs this charges at most
$`\max(0,m-64)`$ during initialization. In particular the empty word
reaches the right marker with span zero. In the basic clock a single
checked one after each full traversal creates the next width. The
least lengths for attaining these widths are

```math
L_6=70,\qquad L_{d+1}=L_d+B_d+1 .
```

Each demanded leader bit has a fresh position and all subsequent reads agree
by the scan proof. Conversely an altered bit or truncation cannot bypass
a demand. Only the expansions can increase the span after initialization.
The arriving instruction reads the previous symbols, so every achieved
span persists as a witnessed maximum on extensions, including when the
shortest prefix ends precisely on arrival.

[Cost.lean](Cost.lean) checks the inequalities from the two node bounds
and the ceiling arithmetic from these length bounds. In particular
$`L_d\le269\cdot2^d`$, and $`C(m)=1+\lfloor\log_2(m+1)\rfloor`$.
On $`L_d\le m\lt L_{d+1}`$ the maximum is $d$. The lower delay pays
for every increase even at a power of two, while
$`m+1\le L_{d+1}\lt2^{d+10}`$ gives $`C(m)\le d+10`$.
Below 70 the ceiling is at most seven and any positive initialization
span requires at least 65 bits. This gives the claimed explicit slack.

## Both global questions

I used the [mandatory construction](https://github.com/amcnamara/research-complexity/blob/8aeb821de214fe4e3efe2eea55194881427ecb65/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair/global.md)
for both reductions. Take the standard undecidable
[blank-tape halting problem](https://www.cs.toronto.edu/~sacook/csc463h/notes/comp.pdf#page=7).
A deterministic source has a single halt and starts at the left end of a
semi-infinite blank tape. A two-sided tape can be folded onto two tracks
by pairing cells $`i,-i-1`$ for $`i\ge0`$, switching tracks at the fold
and retaining the active track in the finite state. The left edge is
fixed. Complete nonhalting instructions deterministically.

Use a fixed injective code of length $w$ starting with one for each
cell including its symbol, possible state and head, and a separate
moving token. A row begins with a single zero. The finite control
tracks $d$ modulo $w$. After a traversal, ordinary expansion is compulsory
except at $`d=1+kw`$ for positive $k$. There it must validate the source.

**Alignment.** At the root, the trailer sees exactly $d$ ones before
reaching the already checked new header. Check the initial row in
lockstep against them, with all cells blank and both head and token
at cell one. For each later proposal consume paired headers. At trailer
offsets $`1+iw`$ the old cell starts are one for $`0\le i\lt k`$ and the
new header is zero at $`i=k`$. Thus the first zero at such a boundary
fixes the end. Zeros inside cells have no effect on the stop test.
At every step require the leader bit to exist. An incomplete cell or
early right marker rejects. Neither a width register nor a second
coincidence is used.

**Which bits can succeed.** On each pair of rows check the old head,
state, symbol and deterministic action. The symbol at every other
cell copies. The new head and state follow the indicated movement,
which can be verified with a one-cell delay and fixed neighbor buffers.
Respect the left boundary, reject a move outside the represented
interval and flush the final check at the row end. Check movement of
the token one cell right. At source time $s$ it is in cell $`s+1`$ and
the source head is no farther right. Thus every required step through
time $`k-1`$ fits. The last token is recognized by keeping the token
bit of the most recently completed cell. The injective code and fixed
origin force a unique completed proposal even if some incorrect bits
are rejected only on the delayed check.

Test halt **before** testing for the last token. Accept on halt exactly
when the leader sees the right marker after a fully checked row.
Otherwise a halt rejects any continuation. This includes both time
zero and a halt on the last tested configuration. With $`k=1`$ there
is only the initial configuration before the halt or reset decision.

**Reset.** On reaching the last token without halt require a reset row
$`0\,1^{d-1}`$ by the same paired-boundary test. Now the trailer and
head 2 are together on its zero. Move just those two once. Check two
further ones, moving only the leader once per one. The widths after
these moves are $`d-1,d,d+1`$, and the new interval is all ones.
A missing second one cannot create the new width. Update the residue
once. In this phase all paired reads moved the three heads together.
The only new peak came after the whole preceding traversal, so even
failed checks obey the same zero-allowance cap. Every scan on finite
input consumes leader bits, apart from bounded finite work and the
isolated extra moves. Consequently all runs terminate.

[Reset.lean](Reset.lean) verifies both stop indices, the reset and
uniqueness given a forced schedule of successful bits and an end check.
The schedule follows here from the required initial prefix, deterministic
scan appends, uniquely determined completed rows, and mandatory expansions
and resets. There is no choice of terminal length once a halt is found.

| Source | Accepted language | Span over all words |
|---|---|---|
| Halts at time $s$ | One word ending at the completed halting row at the first tested width with $`k-1\ge s`$ | Bounded by that width. Every other attempt rejects by then. |
| Never halts | Empty | Unbounded. Every finite number of traversals, checks and expansions has a consistent input prefix. |

The tested values of $k$ are unbounded. The conversion of each finite
source table into these checks is effective. A decision for either
global property on the promised descriptions would decide source
halting, reversing the answer for emptiness. The same construction
belongs to every fixed allowance $`b\ge0`$.

## Unary inspection

For each length $m$ through the given bound, including zero, keep a
vertex for the state, the three **named absolute** positions and all
symbols of their closed interval. Prescribe the markers at their actual
coordinates. Equality of the sensed pair is determined by the positions.
Evaluate a step including clipping, retain all overlap, and fill a new
maximum with either bit or the prescribed right marker. If a proposed
span exceeds $`D=C(m)+b`$, discard the edge. This cannot discard any
actual run of a promised machine.

The least and greatest positions are nondecreasing. If a coordinate
occurs in two records, it occurs in every intervening one. Adjacent
overlap agreement therefore suffices for a common word even on a path
formed by merging vertices from different prefixes.
[Replay.lean](Replay.lean) proves simultaneous realization of the records
with arbitrary allowed symbols at each coordinate. The stated transition
tests then realize every edge on that word. The converse follows by
recording an actual run. Test the initial and all reachable configurations
for acceptance, including the destinations of terminal moves. Revisiting
a vertex adds no new reachability.

For $q$ states, choose a minimum, a span $g$, a named order and a middle
offset. There are at most $`2^{g+1}`$ fillings per placement and two
successors per vertex. Summing over $`0\le g\le D`$ gives

```math
O\big(q(m+2)(D+1)2^D\big)
```

vertices. For fixed $b$, $`2^D\le 2^{b+1}(m+2)`$. Position arithmetic,
interval copying and comparisons cost polynomial bit time, even with
linear scans of the visited list. One algorithm reads the unary bound,
computes the ceiling by integer bit length, and sums the searches
through that bound. Its time is polynomial per fixed promised description.
This reasoning permits loops and uses no global stopping test.

## Comparisons and verification limits

[Ibarra and Tran, section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata)
distinguish undecidability of finite synchronization on unrestricted
one-way two-head descriptions from testing a supplied constant.
[Holzer, Kutrib and Malcher, Theorem 21](https://arxiv.org/pdf/0906.3051#page=8)
discuss global emptiness with at least three sensing heads. Here a
single specified pair suffices repeatedly, with the span promise on
all inputs. For the ballot estimates compare
[Zhao, Proposition 3.2](https://arxiv.org/pdf/0908.4442#page=4) and
[Hackl et al., Corollary 4.2](https://arxiv.org/pdf/1503.08790#page=24).
The quantitative check above uses elementary bounds.

I searched program records, the local and public semantic index and
academic links for sensing, synchronization and bidirectional ballots.
I checked references and citations under the synchronization conference
and journal DOIs, the survey and both ballot papers under arXiv and
published identifiers, and `10.1587/e81-d_11_1308`. The local snapshots
cover S2AG CS v2 of 2026-11-10 with citing coverage from 2020, arXiv
through 2026-12-25 and Crossref links from 2026-07. Several identifiers
had no resolved citation record, and local and DOI vectors were stale.
Priority remains open.

[fixtures.py](fixtures.py) uses right-moving source examples halting at
zero, one or two steps, or continuing. It tests the mandatory phase after
a verified root at one through five cells. Of 3,215 suffix cases, 12
accepted, 3,083 rejected and 120 reached a reset, including extensions
with unused bits. The script checks every proper prefix and single-bit
substitution, insertion and deletion of each reference suffix. It also
checks 26,016 move choices at 3,252 interval records through length four,
including all named placements and clipped moves. Its independent
parent-count calculation gives first-hit lengths 70, 2,447 and 6,144
at widths six through eight, and 1,438,455 at width seventeen.
The pinned [scan test](https://github.com/amcnamara/research-complexity/blob/8aeb821de214fe4e3efe2eea55194881427ecb65/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair/check.py)
replayed widths six through seventeen with 2,785,908 post-initialization
leader bits and 978,249 extra moves.

I ran Lean 4.19.0 with `import Std` at trust zero and warnings as errors.
The pinned [Scan.lean](https://github.com/amcnamara/research-complexity/blob/8aeb821de214fe4e3efe2eea55194881427ecb65/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair/Scan.lean) and
[Delay.lean](https://github.com/amcnamara/research-complexity/blob/8aeb821de214fe4e3efe2eea55194881427ecb65/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair/Delay.lean) check sign and queue facts,
individual physical ticks and a separate moment bound for the delay.
The four review files check the specified lemmas above. Printed dependencies
are contained in `propext`, `Classical.choice` and `Quot.sound`.
`ForcedHistory.unique` has no axiom dependencies. The finite control
construction, traversal induction, count of actual visits, connection to
the source computation, all-word reduction and reachability complexity
remain hand arguments. No verdict is given on other sensing models or
stronger claims.

Replay from the repository root with

```sh
set -eo pipefail
cd lean
d=../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-onepair
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair
rev=8aeb821de214fe4e3efe2eea55194881427ecb65
python3 -B "$d/fixtures.py"
for f in Turns Cost Reset Replay
do
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "$d/$f.lean"
done
for f in Scan Delay
do
  git show "$rev:$p/$f.lean" | "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin
done
git show "$rev:$p/check.py" | python3 -B -
```
