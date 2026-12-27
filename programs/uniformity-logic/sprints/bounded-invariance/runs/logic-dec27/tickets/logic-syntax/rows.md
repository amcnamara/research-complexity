# Two heads can compare growing rows with a fixed transition per row

**SYNTAX, obligation `syntax`.** The square-root reduction in the
[opening argument](../../../../../../TWO-HEADS.md) survives the following
audit. Use `programs/uniformity-logic/TWO-HEADS.md`, `BASELINE.md` and
`heads.py` at `799d9e9d8cf77f11fb5fb9f94508e085781276d3` for the original
statements and controls. This is a candidate proof with an executable check.
Independent review remains open. The all-input assertion below is an extension
with its own proof obligation.

## Model and compiler

Positions on a binary string of length $`\ell`$ are $0$ (left marker),
$`1,\ldots,\ell`$ and $`\ell+1`$ (right marker). Both heads start at zero.
One deterministic instruction reads the two current symbols and keeps or
advances each head by one, simultaneously. An advance at the right marker
stays there. Terminal states halt. A repeated configuration on one fixed word
means rejection. Charge absolute distance at every configuration, including
markers and halting. The path evaluator checks the cap on that word. The
automaton has no counter, position oracle or head coincidence test.

Use a fixed nondeterministic machine $M$ on empty input, finitely many
independently scanned tapes, a finite alphabet with blank, heads initially
at zero and one simultaneous read, write and unit move (or stay) per step.
Time counts transitions. Acceptance permits stopping at an accepting
configuration. Use exactly the source's legal transitions, omitting outgoing
transitions at forced halts. The construction also works if a run is determined
by its state sequence as in Chen and Flum. There is no conversion to a
one-tape clock. For a one-sided convention retain dummy negative positions,
copy a permanent origin mark, initialize any boundary symbols at zero, and
test the prescribed behavior at the origin in the transition rule. A
forbidden left move fails there, a clamped move becomes stay. Split actions
by the finite tuple of boundary flags if needed. This costs no source steps.

Use two-sided tapes below. At time $i$ list positions $`-i,\ldots,i`$ in
order, followed by one delimiter. Each cell carries the tuple of symbols, a
mask of tape heads there and a common tag. A tag is either a whole transition
(source, read tuple, write tuple, move tuple, target), or STOP carrying an
accepting state. The state is the source of the tag, taking the state of a
STOP tag as its source. Assign the delimiter code zero and enumerate the
cells injectively with codes $1$ through $N$. Use $`b=\lceil\log_2(N+1)\rceil`$
bits per block, with $`b\ge 1`$ even for a degenerate alphabet. A machine with
no tags can be compiled directly to rejection. No code depends on the bound.

A row is validated the first time it passes the leading head. Require a
single tag, each head exactly once, and the prescribed read symbol at
each marked tape for a transition tag. A finite seen mask rejects duplicates
and missing marks. If multiple tracks have heads at one position, check
each. Validate STOP as an accepting state. The leader first reads exactly
the initial cell and delimiter, checking the initial state, contents and
heads. The trailer waits at the first bit. At every completed row including
this one, STOP requires the leader at the right marker. A transition instead
requires another row. Reject unused codes, unexpected delimiters and every
partial block. For immediate acceptance the initial cell carries STOP.

## A scan that needs no row counter

Write $`D_i=b(2i+2)`$. After validating row $i$, the trailer is at its
beginning and the leader just past its delimiter. Retain its tag $`\tau`$.
Both positions refer to the same immutable word. To advance a pair do the
following, also applying the row checks above to every new cell.

1. Read the first new cell with the leader alone. Check its tag has source
   the target of $`\tau`$. Save it as the pending cell. Initialize the two
   old neighbors to exterior blanks with no marks.
2. Read one old and one new block together, bit for bit. The new block
   must be a cell. If the old block is a cell, it supplies the missing right
   neighbor for the pending check. Check, shift the window by one old cell,
   make the new cell pending and repeat.
3. When the old block is the delimiter, its mate must be the extra right
   cell. Use a blank right neighbor to check the pending cell, then check
   the extra right cell using the last old cell and two exterior blanks.
   Require the new delimiter with the leader alone. End the new row check.
   The trailer now points at the start of that new row.

For the pending position $p$ on tape $j$, compare its new symbol to the write
of $`\tau`$ if the center was marked and to the old center symbol otherwise.
Its mark must be exactly the old mark at $`p-d_j`$ where $`d_j`$ is that tape's
move in $`\tau`$. This includes both outside positions. A head can move onto
an exterior blank, but the current step cannot write there. All tests use
finite registers for this $M$. In particular the old delimiter determines
when to flush the window. There is no search for the next delimiter or
reliance on a future cell beyond the end of the row.

Inductively, the first row is fixed except for a legal tag. If a row has
$m$ cells, the next consumes $1+m+1$ cells and a delimiter. Its state,
symbols and each head position are the unique update under **one**
transition of the previous row. The old scan cannot substitute another tag
because it sees the very bits just validated by the leader. Conversely every
actual step gives precisely those checks. The exterior of every represented
configuration is blank and unmarked by the speed limit. Thus an accepted
word decodes to a genuine finite accepting run and every such run has an
encoding. This includes time zero. If a convention requires both heads at
EOF, drain only the trailer after checking STOP and leader EOF. This never
increases the gap.

## Exact bounds and the original checked variant

At completion of row zero the separation is $2b$. During a pair it starts
at $`D_i`$, rises by $b$, stays fixed in the tandem loop, and rises by $b$
again. Thus the peak through row $t$ on a valid run is $`D_t=2b(t+1)`$,
including the last delimiter and marker. Its bit length is

```math
F_M(t)=b\sum_{i=0}^t(2i+2)=b(t+1)(t+2),\qquad
F_M(t+1)-F_M(t)=2b(t+2)>0 .
```

Consequently $`D_t\le 2b\lceil\sqrt{F_M(t)+1}\rceil`$. In particular the
original $`c=10b`$ works. Checking a cap only rejects additional runs. At
bound $`L=F_M(n)`$, acceptance for some $`\ell\le L`$ is equivalent to a
source acceptance within $n$ steps. The first possible excess row costs
$2b(n+2)$ more bits. There is no spare padding or early termination in
a successful parse.

**Separate strengthening for review.** This specific simultaneous schedule
actually obeys $`2b\lceil\sqrt{\ell+1}\rceil`$ on **every** input, including
malformed ones. Before completing the first row the gap is at most $2b$.
Entering a comparison with row $i$ already entails
$`\ell\ge b(i+1)(i+2)`$. The scheduled reads allow a peak of at most
$2b(i+2)$ even if the new row is bad. Since $`\ell+1\gt (i+1)^2`$, the cap
covers the peak. No oversized row can induce a delimiter search. This
proves the hard direction also for an all-input square-root promise,
even with the constant withheld. The reverse implication for the promise
uses the ordinary uncapped simulation on descriptions, correct for all
promised inputs. This claim is separate from the original checked theorem.

## Why the quantifiers match

Pairing vertices on a directed path gives the flag and any desired comparison
word. Assign consecutive names within each pair in the desired order.
Changing just the first pair of names from $`1,2`$ to $`2,1`$ disables a true
answer. Conversely a disagreement requires a true answer and hence an
accepted word. Use zero on all malformed structures, including odd sizes.
This is the [path argument](../../../../../../BASELINE.md) with word cutoff
$L$ and vertex cutoff $2(1+L)$. It needs no bound on the density of witnesses.

* [Chen and Flum, A Parameterized Halting Problem](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31)
  (2012 author text, pp. 5–6 and Theorem 34, p. 31) take a **yes** answer
  to mean that the shortest accepting run exceeds $n$, including infinity.
  Complement our existential answer. Their uniform XP permits an arbitrary
  exponent function of description length. A finite maximum over the
  finitely many descriptions of each length suffices. Compute the compiler
  once per input machine and write a quadratic unary bound for that fixed
  machine. Neither the inspection polynomial nor its degree is an input to
  the reduction. Handle any finite exceptional small bounds directly.
  Theorem 34 equates this membership with polynomial-time optimal proof
  translation for TAUT.
* For the other direction use [Chen and Flum, On optimal proof systems and
  logics for PTIME](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5)
  (2010 author text, Definition 6, equation (4), Theorem 7). A p-optimal
  system gives one model checker polynomial per fixed sentence. Check a
  sentence and its negation on the empty-relation structure at the bound
  and take the disjunction for bounded invariance. Complement for existence.
  To obtain the sentence, the ordered path evaluator tests degrees and
  complete traversal, reads comparisons, and simulates at most
  $`\lvert Q\rvert(\ell+2)^2+1`$ configurations including the terminal check.
  The integer ceiling and distance test are polynomial time. The effective
  ordered PTIME to LFP construction applies with a known clock for this
  **evaluator**. Concretely, index polynomially many times and tape cells by
  fixed-length ordered tuples and inductively define the symbol, state and
  head relations from the previous time using the finite transition table.
  Encode states and symbols by positive relations for each value so that
  updates use only positive previous facts. Handle bounded small structures
  separately. Tuple arities and the digraph sentence depend only on
  $`(A,c)`$. This construction requires no clock for the inspector.

The published equivalences are external inputs. The resource calculation
here is a hand deduction. There is no resolution of whether the inspector
or a p-optimal system exists.

## Adverse controls and attribution

Run `python3 -B rows.py` in this directory. [The code](rows.py) instantiates
the finite control with two-sided tapes. Only the driver keeps input indices
and measures the gap. It emits a program over fixed-width reads, with bounded
registers that can be expanded to finite states. It does not enumerate that
transition table. The controls made 12,957 calls in the substitution and
adverse tests.

| Steps | Bits | Peak in bits | Witness |
|---|---|---|---|
| 0 | 16 | 16 | Initial STOP |
| 1 | 48 | 32 | Move opposite ways, then STOP |
| 2 | 96 | 48 | Write on the left or on the right and move outward again |

In the last example the heads start the second step at $-1$ and $1$.
Of the two legal actions one writes $`(1,0)`$ and enters state $a$, the
other writes $`(0,1)`$ and enters $b$. A test choosing independently at
each mark could permit two ones. Both the mixed tags and the uniform tag
with two writes fail. Another rule requires a one at the remote right mark
and is rejected on zero. The tests include every prefix, every one-block
replacement in these four words, and a six-block splice of a twelve-block
history. For a separate three-bit code the only accepting step is stationary.
Every word through the six-bit time-zero budget fails. Of all $`8^4`$
four-block continuations of its initial row exactly one passes. Finite
tests supplement the argument. They do not establish the general compiler.

[Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5)
(EPTCS 1, 2009) already compare consecutive configurations with two heads.
Their displayed history argument uses a normalized deterministic single-tape
machine. The repeated joint rule, fixed growing widths, exact cutoff and
all-input estimate are the points checked here. [Ibarra and Tran, section 7](https://doi.org/10.1016/j.tcs.2012.04.006)
(TCS 449, 2012, author text Theorems 14 and 16) already use a growing history
in the study of finite synchronization. Their questions concern all runs and
constant distances. Priority for the bounded comparison remains open.
