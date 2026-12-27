# Bounded inspection and global invariance with two heads

**SYNTAX handback.** The original checked square-root and logarithmic
statements survive this audit. The last two rows of the table are separate
candidate results for fresh review. All rows use the identical binary
two-head conventions of the [row compiler](rows.md). A global disagreement
means a flag-enabled accepting word at **some** length.

| Distance rule | Inspection through a unary bound | Global question |
|---|---|---|
| Check $`c\lceil\sqrt{\ell+1}\rceil`$ per proposed word | [Equivalent to p-optimality for TAUT](rows.md), using the stated Chen and Flum results | Undecidable by the same history encoding |
| Check $`c\lceil\log_2(\ell+2)\rceil`$ per proposed word | [Polynomial per fixed description](windows.md) | Undecidable already at $`c=1`$ by permitting a suffix |
| Every run obeys $`\lceil\log_2(\ell+2)\rceil`$ | Polynomial per fixed description | [Decidable by finite synchronization](gap.md) |
| Every run obeys $`\alpha\lceil\log_2(\ell+2)\rceil`$ for fixed rational $`\alpha\gt 1`$ | Polynomial per fixed description | Undecidable even with the promise, by the delayed rows below |

The two checked problems are total. In the last two rows the restriction
includes all rejected inputs and every prefix of an infinite run. The
bounded algorithm may simply use any fixed integer at least $`\alpha`$ in
the [window search](windows.md). On promised inputs this loses no word.
For the logical control, global order-invariance for two-variable first-order
sentences is decidable by [Bednarczyk and Grange, Theorem 3.7](https://lmcs.episciences.org/15442/pdf#page=8),
so the first failure size can be computed when it exists and infinity
returned otherwise. See the [comparison and quantifiers](windows.md#two-ways-bounded-tests-can-be-easy).
No complexity class separation or effective inspection exponent for the
square-root case follows.

## Why the all-input promise changes the comparison

At coefficient one the [short first-visit argument](gap.md) yields a
constant bound whenever the promise holds. One can also **decide compliance**
with this explicit envelope on arbitrary descriptions. Dovetail the
following two searches.

1. Enumerate words and check their runs through halting or a repeated
   configuration. Report a violation if one occurs.
2. Search for a constant upper bound using the relative graph of
   [the gap argument](gap.md#summation-and-global-inspection). Once a
   bound $k$ is certified, only lengths below $`2^k`$ still need direct
   inspection because at all larger lengths the envelope covers $k$.

If a violation exists the first search finds one. If none exists the
second terminates. The same reasoning works for a prescribed nonnegative
additive integer constant. The statement with an *unspecified* additive
constant gives a different promise, equivalent to finite synchronization.
Membership in the latter class is undecidable even over bits. For a
direct check, use [the original compiler](rows.md) on a deterministic
source that accepts whenever it halts. If it halts after $t$ steps, no
word can get past checking the row at time $t$, so all gaps are bounded.
If it runs forever, supply each successive genuine prefix with a legal
outgoing tag in the last row. The gap reaches $`2b(t+1)`$ on the prefix
through time $t$ before rejection at EOF. This is the growing-history
method of Ibarra and Tran in the present binary convention.

## Delaying a growth step for any larger coefficient

Fix rational $`\alpha\gt 1`$. Reduce acceptance of a deterministic machine
on blank input, with accepting halts. Let $b$ be the payload code width in
[the growing-row construction](rows.md#model-and-compiler). Choose a
positive integer $r$ with $`(\alpha-1)r\gt b`$. Each physical block consists
of its $b$ payload bits and $r$ digit bits, so its width is $`s=b+r`$.
Even a delimiter carries a digit. The logical row of source time $i$ has
$`w=2i+2`$ blocks. Its digits in scanning order, least significant first,
give a base-$`2^r`$ counter.

Use a fixed initial run of zero bits of length $P$, specified below. Both
heads check and skip it together. Read the initial logical row as before
with the leader alone, requiring counter zero. Thereafter maintain the
trailer at the start of the most recently checked physical row, the
leader just past its delimiter. Remember the payload tag and whether all
digits are maximal, computed as the leader read that row.

* On an accepting STOP payload require immediate EOF. Such a payload
  can first appear only in the initial row or at a genuine source step,
  with counter zero.
* On a transition payload below the maximum counter compare a new row
  in lockstep, including the delimiter. Require identical payloads at
  every position, and the unique increment on the digits with initial
  carry one and final carry zero. The old delimiter determines the extent
  of the comparison. Do not search forward for a delimiter. The lag
  stays at $sw$.
* Only on a maximal counter and a transition payload apply the
  [one-step row comparison](rows.md#a-scan-that-needs-no-row-counter).
  Strip the counter digits in the finite control, checking that every new
  digit is zero. The old delimiter is paired with the right extension.
  The extra leading block and the new delimiter are read by the leader
  alone. Lag rises by at most $2s$.

The flag for maximal digits belongs to the entire **old** row and was
checked before choosing a mode. A hostile proposed increment cannot
change the mode by presenting an early maximal digit. All registers have
fixed finite domains. The fixed prefix can be checked by a finite chain
of states. Early ends, inconsistent copies and malformed codes reject.
Induction gives exactly $`2^{rw}`$ physical rows for each nonfinal logical
row before its growth step, and one row for a final STOP. Conversely every
accepting computation has that encoding. Its length at time $t$ is

```math
P+s\sum_{i=0}^{t-1}(2i+2)2^{r(2i+2)}+s(2t+2).
```

This is exponential in $t$. It supports the **global** comparison only.
It cannot replace the quadratic unary size map in the original reduction.

## The cap is paid before a malformed row can exceed it

Set

```math
W=\left\lceil\frac{2\alpha r}{\alpha r-s}\right\rceil,\qquad
P=2^{\lceil sW/\alpha\rceil}.
```

While checking the prefix the gap is zero. During any attempted physical
row of width $w$, including the first row after expansion, the gap never
exceeds $sw$, even during an incomplete block. If $`w\le W`$, the completed
prefix gives $`sw\le\alpha\log_2 P`$. If $`w\gt W`$, the procedure already
finished all $`2^{r(w-2)}`$ copies of the preceding logical row before
starting width $w$. Thus on a word of length $`\ell`$,

```math
\alpha\log_2(\ell+2)\ge \alpha r(w-2)\ge sw .
```

These estimates include reaching the right marker by the last head move.
A truncated alleged growth uses at most the same two unpaired blocks.
An attacker cannot force any extra leader motion by omitting, duplicating
or extending a row. Consequently the compiled description satisfies even
the unrounded inequality on **all** inputs, irrespective of whether the
source accepts. No cap check or external clock is used in the automaton.

The flagged evaluator disagrees under two labellings somewhere exactly
when the source accepts. Global invariance is therefore undecidable under
each of these promises. Compliance itself is also undecidable at such a
coefficient. In a separate construction replace the final EOF requirement
by freezing the trailer and advancing the leader alone to the end. A
genuine accepting prefix then allows arbitrary suffixes, with linear
growth of the gap and eventual violation. Without a genuine accepting
prefix this mode is unreachable and every input still meets the bound.
This modification is only for the compliance reduction.

## Replay and scope of verification

* [delay.py](delay.py) isolates the clock and growth schedule, using a
  one-bit cell or delimiter payload, $`r=2`$, $`\alpha=2`$, $`W=8`$ and $`P=4096`$.
  The first two logical widths use 16 and 256 copies. The width-six
  final row brings the total to 7,282 bits with peak 18. The driver checks
  the cap at each bit against the length already consumed. It rejects 827
  hostile variants including skipped counts, premature expansion,
  mid-block EOF and duplication of each row, and checks 84 rational
  inequalities including $`\alpha=101/100`$. Run `python3 -B delay.py` here.
  This control checks the delay mechanism. [rows.py](rows.py) separately
  checks source updates and the exact undelayed bound.
* [Replay.lean](Replay.lean) supplements [gap.md](gap.md).
  `LagReplay.translate` splices a suffix when two relative windows agree.
  `LagReplay.short` assumes two forward unit-step streams, a duration
  strictly less than their initial separation, agreement on the required
  trailer prefix and the current leader bit. It produces a single tape
  preserving the entire old prefix through the leader and all symbols
  and control steps of the short trace. One may truncate beyond the last
  queried bit. These are input identities. [Avoid.lean](Avoid.lean) checks
  the adaptive count and [Window.lean](Window.lean) checks the original
  reachability invariant. Use the repository's Lean 4.19.0 in `lean/`
  with `lake env lean` on each file. The two replay statements report
  `propext` and `Quot.sound`. The relative graph, weighted gain argument,
  estimates, compiler and reductions remain hand proofs.

## Evidence and priority

The checked setting is the original [two-head candidate](../../../../../../TWO-HEADS.md)
at `799d9e9d8cf77f11fb5fb9f94508e085781276d3`. The [row audit](rows.md)
at `8fbddf57e266da9570d301865d710ef3ff69ec3d` gives the source versions,
compiler and exact simultaneous lag including an all-input square-root
extension. The [bounded search](windows.md) at
`d82e3f1942a550a52b7d4d6df2f439d3c0711b50` records the logical comparison.
The [first-visit bound](gap.md) and its [counting lemma](Avoid.lean)
are at `a3ef78dd12b500630796057d67db81d1af000d20`. The later replay
lemmas here supplement the verification coverage of that revision.

The historical starting points are [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5)
and [Ibarra and Tran, section 7](https://doi.org/10.1016/j.tcs.2012.04.006).
The latter considers constant synchronization of multi-head automata.
Here the known envelope grows with the word length. The [theorem on
large distances](gap.md) counts actual binary window bits, and the delayed
rows price the payload overhead against a prescribed coefficient.

For attribution, local program and paper searches included two reading
heads, synchronized multi-head automata and the semantic paper index.
Academic title and citation checks used arXiv 316 with changes through
2026-12-25, S2AG CS v2 from 2026-11-10 and Crossref to arXiv from July
2026. Searches used both arXiv and publication identifiers for the
two-head survey and the Zeume–Harwath paper, and the TCS DOI for
synchronization. In the local S2AG results only one later paper and no
references were returned for that TCS seed. Searches also compared
one-way sublogarithmic space, bounded delay and weak synchronization.
Neither the metadata nor the selected source checks are comprehensive.
Priority is unresolved.

**Next review.** Check the original reduction and bounded algorithm
against their own statements. Separately challenge the prefix-dependent
forbidden blocks and last-tie argument in [gap.md](gap.md), then the
old-row overflow test here. The global threshold does not establish a
lower bound for bounded inspection above the logarithmic regime.
