# CHECK · Two orders and the cost of hiding one comparison

**Verdicts under [symmetry](../../../../../../OBLIGATIONS.md).**
These concern only the statements assigned for [logic-synth-orders](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/result.md).
I checked the complete parent pin at `1c40eff9c4cafd828760b547b0fee358d5b69715`
against `git show`.

| Claim | Verdict | Decisive point |
|---|---|---|
| Exact indexed histories, absence at other sizes and the prescribed swap | Confirmed | Both projections include whole cell symbols. Every point is ordered against all others on its side. |
| Inclusive unary translations in both directions | Confirmed | The arbitrary-sentence direction delays acceptance to a strictly increasing clock independent of the guessed permutations. |
| Binary count of ordered disagreeing pairs and exact and inclusive decisions with the first comparison hidden | Confirmed | The two ends of each partial path segment stay paired. A single count on a fixed path determines both orientations. |

On a nonempty carrier of size $n$ write $`L_i,S_i`$ for strict comparison
and genuine directed immediate successor in order $i$. Hold the first pair
fixed. Each second order determines its successor anew. The language has
equality and two reusable names, with no other predicates, constants or
arithmetic. The first two verdicts use all four symbols and ordinary
first-order logic. The last removes $`L_1`$ and allows fixed integer counting
thresholds.

**Exposure at freeze.** I have reviewed this program’s flagged-path and head questions, row and clock encodings, three-name successor, two-variable spectrum and indexed history counting claims, and the three-head logarithmic implication. I have seen program summaries during those checks. This is substantial prior exposure to related encoding, counting and fixed-structure symmetry arguments. I do not recall checking this exact two-order pair of statements before this assignment.

I froze two main attempts to falsify the statements. Could rearranging
indistinguishable points or misaligning rows give an extra true order?
Could two partial path systems look the same to the counting algorithm
yet require different completions? Both attacks work against weakened
conditions below. I found no such failure with the stated conditions.

## Recovering histories without labels

The machine $M$ has a positive fixed number of two-sided tapes, initially blank
with heads at zero. A joint transition tests all scanned symbols, changes
state, writes and moves each head by at most one simultaneously. Designated
halts are terminal. Count choices by table index through an accepting stop.

### What the two names can force

I checked [the block construction](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/blocks.md)
by fixing the transition sequence first and asking which point pairs could
still change order. There are $q$ automaton transitions, each recording
source, side (front or rear), cell and target. For $`q\gt0`$ set

```math
b=\min\{j\ge1:2^j\ge q\},\qquad K=7+3b.
```

An empty event table can use a contradiction with any positive $K$.
An initially accepting machine still has a stop cell even if it has no
outgoing machine transition.

At a point $x$ detect a reversal by $`\exists y\,(S_1(x,y)\land S_2(y,x))`$.
A block start sees reversals two and four steps ahead on the first path.
The reversal pattern on its $K$ points has exactly offsets $`2,4`$ and
$`7+3j`$ for set bits $j$ of the zero-based transition index, starting
with bit zero. A unary test after a
fixed number of steps rebinds the other name at each step. Crucially, a
test for an unmarked offset walks to a point and tests negation **there**.
A missing destination fails. A side test can walk back fewer than $K$
steps to a start and inspect its code. In a conjunction about two points,
each unary test shadows the other name only within that test. No distant
pair of endpoints has to be retained.

The common first point starts a front block with initial source.
In the first order each start has a full code, excludes interior starts
and either continues at distance $K$ with matching control state or ends
with a final state. Thus there is a unique partition. In the second order
the same points are starts. Full runs of the specified side, no interior
starts, and the next-start conditions force alternating blocks from front
through rear. Each front start must pair with a rear start of the same cell.
A partial last block fails in either order.

For any two points on one side the second comparison reverses their first
comparison exactly for an adjacent marked pair. Hence the entire list
on each side is forced. It is the first list with those disjoint internal
pairs exchanged. Interleave the two lists in the forced runs of $K$.
This proves uniqueness even if every cell is identical. Conversely this
recipe realizes equal cell projections. It introduces no reversed
adjacency across a first-order block boundary, since a block's first and
last points stay first and last inside it. The last possible mark is
$`K-3`$. The only marks two apart are at offsets 2 and 4 in one block,
so the intended starts are recovered exactly. The first front block
starts with the same two points in both orders. Exchanging them in
order two violates common firstness.

In [blocks.py](blocks.py) I used a one-state control with four loops,
one per side and binary symbol. Of 640 balanced six-event words starting
on the front, 80 had equal projections and passed the construction.
Every first swap failed. For three identical front symbols followed by
three identical rear symbols I permuted the six points at offset 6 in
all 720 ways. Omitting comparisons involving that offset allows 36
realizations of this trace. Keeping them leaves one. All 3,003 individual
transpositions of its 78 points destroyed or changed the decoded trace.

### Where uniqueness enters the machine simulation

In [the trace](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) a symbol includes tape contents,
head bits, origin, both moving markers, the four row boundary flags and
the row tag. The tag gives the **indexed** transition or the unique stop for
an accepting state. Only the side and the event automaton's own states
are excluded from projection equality.

The front first supplies a top row. Each subsequent group supplies a new
front row paired column by column with an old rear row. A final rear row
supplies the stop. This is an effective regular check. Row flags and the
phase delimit the groups. Finite control checks constant row fields,
unique origin and heads, and initial, border and stop conditions. It
holds the unmatched half of a pair and a bounded window of paired cells.
A one-column delay suffices for both directions of each move, using
missing neighbors at the two ends. The same old tag controls every tape.
Read and write checks are made at old heads, other cells copy, and new
head bits use the old neighbor at the specified displacement. Thus there
is a deterministic event automaton with no empty moves.

Write $A$ for the initial front row, $Z$ for the last rear row and
$`(X_i,Y_i)`$ for the old and new rows in group $i$. Equal projections give

```math
A\,Y_1\cdots Y_t=X_1\cdots X_t\,Z .
```

In either decomposition the first right flag forces the first cut.
Cancel the common row and repeat. This gives one linked history,
including equality $`A=Z`$ with no groups. The matching end flags within
a group force common width. The argument works with adjacent identical
rows or duplicate actions. [Rows.lean](Rows.lean) proves this parsing
and the uniqueness of the group list from the front rows.

Write $w$ for the common width. Initially both moving markers coincide
with the origin $p$. They move
outward one column per group. A marker cannot disappear, since reaching
its corresponding edge on a nonbottom row is forbidden. The stop has
both at their respective edges. At time $t$ the left and right equations
give $`p-t=0`$ and $`p+t=w-1`$, hence $`p=t`$ and $`w=2t+1`$.
At time zero the row is a singleton. No real head can leave the represented
interval in these $t$ steps. Extending the tapes by blanks therefore
recovers the original machine semantics.

Conversely the indexed history fixes all fields, the trace, and the
deterministic control run. Each of the $`t+1`$ rows occurs on both sides.
For any fixed first order the number of true second orders is consequently

```math
\begin{cases}
H_M(t) & n=P_M(t)=2K(t+1)(2t+1),\quad t\ge0,\\[0pt]
0 & \text{off the image},
\end{cases}
```

where $`H_M(t)`$ is the exact accepting history count. The stop contributes
no extra choice. In the two-tape test the heads move in opposite directions
then return. Duplicate entries at both steps give four histories whose
fields coincide after removing indices. Exactly four of 16 independent
pairings match with indices retained.

## Inclusive bounds and uniformity

Every true order has the indicated false neighbor. Any disagreement
includes a true order. The forward bound for a unary horizon $u$ is
$`P_M(u)`$, since the increment is $`2K(4u+5)\gt0`$. Nested unary loops
write the bound in $`O_M((u+1)^2)`$ steps. Even horizons between image
sizes include exactly the times whose images are at most the horizon.
Below $`2K`$ there is no witness.

For the reverse translation fix **any** sentence of the four-symbol
fragment. At size $j$ use the canonical first order. Two permutations
of these same points suffice by relabelling. A blank machine can guess
their lists, reject malformed lists, form the induced successors and
evaluate the sentence twice. Reject sizes zero and one. For example,
unary lists of ranks need quadratic space, and repeated complete scans
for membership, uniqueness and each atomic comparison take polynomial
time. A recursive evaluation multiplies the time bound by at most a
polynomial at each fixed syntactic level. This gives an effective polynomial
upper bound for every completed guess and evaluation for the fixed sentence.

It would be unsafe to accept as soon as an arbitrarily fast evaluation
finishes. Write $j$ unary marks on the data and timer tapes in parallel.
The first delimiter, the marks, the far delimiter with a return move,
the return across the marks and a final stay take $`2j+3`$ steps. A local
timer emits once per $`j+2`$ incoming signals. It moves across $`j+1`$
edges then holds at the destination, reverses direction and emits. A
finite joint instruction passes a pulse to the next tape in that same
step. After $s$ steps the number of outputs of $d$ cascaded timers is
$`\lfloor s/(j+2)^d\rfloor`$. Choose $`d\ge1`$ large enough to dominate
the evaluator bound strictly for every $j$, absorbing its coefficient
since $`j+2\ge2`$. Keep the evaluator result until the first final pulse.

Thus the only possible acceptance time for that guessed size is

```math
T(j)=2j+3+(j+2)^d .
```

An endless size guess cannot accept. [Timers.lean](Timers.lean) checks
the pulse recurrence and that both maps preserve and reflect the inclusive
order. A physical simulation checked 28,794 ticks, including the empty
mark interval. On horizon $n$ write $`T(n)`$ by a fixed number of nested
loops in polynomial time for this description. Neither output description
depends on the horizon. No degree of an external inspector has to be
computed.

## Hiding the first comparison

I checked [the direct count](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/counts.md) without assuming
a weighted counting oracle. With the visible second order fixed to natural
ranks, count first paths satisfying the input sentence $`\theta`$.
This gives exactly the desired number $a$ of true
second orders on one fixed first path. Indeed, listing the points of the
first path by their ranks in the second order is a permutation. Its inverse
recovers the second order in first-path coordinates. This bijection also
works at a single point. For one common input the requested binary answer is

```math
2a(n!-a).
```

Choose one true and one false order independently, then orient the pair.
No factorial for choosing the input belongs here. Adjacent exchanges alone
would count only a subset of the pairs.

### Local information and contacts

Normalize to lower counting thresholds and Booleans, taking any nonpositive
lower threshold as true. Give each closed
quantified subformula a common truth bit. Each other quantified occurrence
has at most one free name, so its bits at a point form a finite colour.
At a threshold body, proper quantified occurrences are read at their free
arguments or from the common bits. This handles shadowing, unused names,
zero thresholds and diagonal arguments. A closed count can use any
anchor since the carrier is nonempty. Check it against the common bit at
every anchor.

Guess the total populations of colours. At the current rank subtract the
previous populations and the current point to obtain later populations.
A profile records the point's colour, the two visible neighbor colours
or absences, and each foreign neighbor's colour and location or absence.
Locations are immediately or farther to either side. They determine all
coincidences with visible neighbors. A foreign predecessor and successor
cannot be the same point.

One way to reconstruct the complete pair counts is to start all earlier
and later bins as remote with no foreign role. Transfer each visible
neighbor to its adjacent bin. Then transfer each foreign contact **from
its actual bin** to that bin with the foreign direction set. Enforce
colour agreement and reject negative counts. An edge common to both
paths in either orientation now counts once with both roles present.
Include the diagonal separately. These counts suffice for every body.
On realized profiles, induction on nesting forces all truth bits uniquely.
Require the outer Boolean value to be true. Guessing profiles introduces
no extra multiplicity when all their promises are checked.

### Which partial paths can be merged

At a cut in visible order take the directed path segments induced on the
processed points. Retain the last visible profile, populations and common
bits. For each segment keep the **ordered pair** of endpoint profiles,
with flags indicating the most recent visible point, and count segments
of each such key. A singleton can carry both flags. If the most recent
point is internal it has no foreign slot left.

Insert the next rank, checking its visible predecessor and the preceding
profile's visible successor. Enforce absences at the ends. Each promised
earlier foreign neighbor attaches at this step. An earlier predecessor
supplies a tail and an earlier successor a head. Check both endpoints
of each edge, with the old flag deciding immediacy. Never spend an absent
slot. Two attachments must use different pieces, since using one twice
creates a cycle. Join the chosen pieces through the new point, keep
the remaining endpoints and refresh the flags. A missed immediate promise
can never be filled later. Finish with the correct populations and one
segment with both outer slots declared absent. Every other foreign slot
has then been verified by an actual edge.

For fixed inserted profile, eligibility and the resulting state depend
only on the chosen keys. With multiplicities $`m_a,m_b`$ the two-role
factor is $`m_a(m_b-\mathbf1_{\{a=b\}})`$. A single attachment contributes
its multiplicity. With no attachment the factor is one. [Joins.lean](Joins.lean)
proves the grouping identity even with an arbitrary weight for each
ordered pair of keys. A completed path induces a unique concrete prefix
system at each cut, hence a unique sequence of attachment choices.
Conversely the final slot and connectivity tests give a spanning path.
These two directions justify aggregation without ordering the components.

**A failure if the ends are counted separately.** Use one colour and visible
ranks zero through six. Consider the following first paths, cut before
inserting rank five.

| Complete path | Induced directed segments on ranks zero through four |
|---|---|
| `0 3 1 4 6 2 5` | `0 3 1 4` and `2` |
| `0 3 1 5 2 4 6` | `0 3 1` and `2 4` |

The past profile lists agree pointwise. The two multisets of starts and
ends agree separately, including the flags. In the second prefix rank
five can bridge the unflagged tail to head two. In the first prefix that
tail is point two itself. Joining it back to two would close a cycle.
The flagged tail four requires a farther neighbor. Each concrete prefix
has one completion consistent with these past profiles, with different
profiles at five. The paired keys distinguish them.

[profiles.py](profiles.py) compares complete suffix-profile multisets
for all permutations through size seven. It checked 4,380 mergers with
one colour and 1,025 with a bit recording a descending foreign step.
The weaker summaries produced mismatches in both runs. A separate nested
threshold test counts red points that equal the anchor, share a visible
edge immediately to its right in either foreign direction, or are earlier
and remote on both paths. A point is red when its foreign successor is
visibly earlier. The test requires at least two qualifying anchors, each
with at least two such red points. The bin reconstruction matched direct
evaluation through size seven, and the product matched 533,417 explicit
ordered pair comparisons through size six.

### Bit cost

All profile and key sets are finite and effective from the sentence.
The population and histogram dimensions are fixed for that sentence,
with entries at most $n$. Thus the state space and number of transitions
are polynomial in $n$ per sentence. Every concrete prefix has a description
by its point profiles, partial successor map and initial guesses. Their
number, including incomplete guesses, is at most $`2^{O_\theta(n\log(n+1))}`$.
Nonnegative accumulations, transition factors, factorial and pair product
therefore use $`O_\theta(n\log(n+1))`$ bits. Ordinary integer arithmetic and
writing the binary answer have polynomial cost. Positivity decides exact
disagreement. Testing every positive size through the inclusive bound
costs another polynomial factor. This is one deterministic procedure.

## Scope, comparisons and replay

[Manuel, MFCS 2010, Theorem 4(a)](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11)
concerns labelled texts and global satisfiability. The order matching is
visible in [his thesis, Theorem 5.4.6(a), clause (3a)](https://devmanuel.github.io/papers/thesis.pdf#page=79).
The exact unlabelled multiplicity here requires controlling every auxiliary
point and binding both copies of every transition index. The proof above
does not depend on the earlier decidability argument discussed in
[Figueira, footnote 1](https://arxiv.org/pdf/1204.2495v3#page=1).

For single evaluations compare [Kuang et al., v1, Corollary 4.3](https://arxiv.org/pdf/2508.11515v1#page=18)
and [Tóth et al., v1, section 6 and Corollary 4](https://arxiv.org/pdf/2608.10877v1#page=36).
The segment method is prior work. For the intended successor semantics use
[strict intermediates as in Tóth et al., Definition 11](https://arxiv.org/pdf/2608.10877v1#page=32).
A literal reflexive comparison in both places of the intervening-point
test in [Kuang et al., Definitions 2.1–2.2](https://arxiv.org/pdf/2508.11515v1#page=4)
would let the source itself intervene. The direct count above uses the
promised paths.

I checked shared program records, historical and public semantic search,
and local citation and reference records for the MFCS DOI
`10.1007/978-3-642-15155-2_45` and arXiv identifiers `1204.2495`,
`2508.11515` and `2608.10877`. The index used S2AG CS v2 of 2026-11-10
with citing coverage from 2020, arXiv through 2026-12-25 and Crossref
links from 2026-07. Empty reference lists, stale vectors and possible
later editions leave priority open.

**Coverage.** I replayed the pinned `blocks.py`, `rows.py`, `counts.py` and
[the parent's Ranks.lean](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/Ranks.lean).
The parent verifies header detection and uniqueness given the side
pattern and within-side ordering. The review adds the three Lean files
below. In Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`,
`RowCheck.synchronize` and `RowCheck.unique` report `propext`.
The two parent lemmas and `UnaryTiming.forward` and `backward` report
`propext` and `Quot.sound`. The width, pulse and segment count lemmas
also report `Classical.choice`. The scripts are finite checks on fixtures,
including a four-loop automaton and a single nested counting sentence.
The syntax expansion, machine simulation, derivation of marker recurrences,
profile sufficiency and bit complexity remain hand arguments.

Replay from the checkout with the local Mathlib package cache available.

```sh
set -eo pipefail
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
d=../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders
python3 -B "$d/blocks.py"
python3 -B "$d/profiles.py"
for f in Rows Timers Joins
do
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "$d/$f.lean"
done
rev=1c40eff9c4cafd828760b547b0fee358d5b69715
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders
for f in blocks rows counts
do
  git show "$rev:$p/$f.py" | python3 -B -
done
git show "$rev:$p/Ranks.lean" | "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin
```

I found no missing step in the assigned statements. Neither a time lower
bound nor an answer about general inspectors follows here. The verdict
does not cover global decidability, elimination of counting quantifiers,
universal counting hardness or inputs with additional shared relations.
