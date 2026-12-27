# Logarithmic distance permits bounded inspection even when global invariance is undecidable

This is the small-cap part of `syntax`. Use the [same head conventions](rows.md)
and the binary comparison word of the [original candidate](../../../../../../TWO-HEADS.md).
The first result audits the original argument. The improvements and the global
nontranslation are separate candidate deductions awaiting review.

## A finite path must use one word

Fix a description $`(A,c)`$ with finite state set $Q$ and positive integer $c$.
For each word length $`\ell`$ from zero through the unary bound $L$, put

```math
C_\ell=\min\{\ell+1,c\lceil\log_2(\ell+2)\rceil\}.
```

A vertex consists of the state, the two **named** positions $`i,j`$ and the
symbols in increasing position order on the closed interval
$`[u,h]=[\min(i,j),\max(i,j)]`$. Require $`0\le u\le h\le\ell+1`$ and
$`h-u\le C_\ell`$. Endpoints of the tape are the prescribed markers. Every
other position carries one bit. Initially both heads are on the left marker.

Use the actual instruction on the two named symbols. Halt states have no
outgoing edges. Clip advances at the right marker. Discard a destination
outside the cap **before** admitting even an accepting state. Retain the
intersection of the old and new intervals verbatim. If $h$ increases, assign
the new rightmost symbol, using either bit at an internal position or the
right marker at $`\ell+1`$. There is at most one new position. This works
also for simultaneous movement from coincident heads with empty overlap.

Both endpoints are nondecreasing even when the identity of the leader
changes. If a position is visible at two times, it stays visible between
them. Intersection agreement therefore gives it a single symbol along the
entire finite path. Fill unvisited places arbitrarily subject to the markers.
Induction on instructions now gives that exact execution on one word.
Conversely projecting any eligible execution onto the intervals gives a
graph path. A stationary cycle on a fixed word cannot subsequently reach
acceptance. Ordinary deterministic reachability, visiting each vertex once,
therefore tests existence even for nonhalting automata. Label disagreement
on the flagged path through $2(1+L)$ is equivalent to a positive test by
[the flag argument](rows.md#why-the-quantifiers-match).

## Cost and a shared search across lengths

The opening bound $`\lvert Q\rvert(\ell+2)^2 2^{C_\ell+1}`$ suffices.
A tighter vertex count groups by $h$, distance $d$, and which head leads.
There are at most two orientations including ties and at most $`2^{d+1}`$
contents per interval. Thus

```math
V_\ell\le 2\lvert Q\rvert(\ell+2)\sum_{d=0}^{C_\ell}2^{d+1}
\le 8\lvert Q\rvert(\ell+2)2^{C_\ell},
\qquad 2^{C_\ell}\le 2^c(\ell+2)^c .
```

Each vertex gives at most two edges. Even linear scans of a visited list
at each insertion, charging binary positions, comparison of intervals and
lookup of the finite table, take polynomial time per fixed description.
Summing over $L+1$ lengths preserves this property. The algorithm is a
single procedure and can compute its own bound here. The full inspection
question does not require such an effective exponent.

**Separate refinement.** One can avoid the outer factor for the number of
lengths in the vertex count. Run a single graph up to $`h=L+1`$, recording
also the greatest separation attained so far. When extending the tape
after position $h$ choose a bit if $`h\lt L`$, or the right marker to fix
the length as $`\ell=h`$. Once the right marker appears it stays visible
and prevents extension. Until that point use $`C_L`$ as a provisional cap.
At the first right marker test the recorded peak, **including the new
move**, against $`C_\ell`$ for the chosen length, and apply that cap thereafter.
A halt before the right marker can take length $L$, since the rest of the
word is unread and the cap is nondecreasing. Every path thus has an actual
length and the same consistency proof applies. Each legal fixed word
induces such choices. In the preceding count replace $`\ell+2`$ by $L+2$.
Allowing either a bit or a right marker at the last visible position
at most doubles the content count. The peak has at most $`C_L+1`$ choices,
giving at most $`16\lvert Q\rvert(L+2)(C_L+1)2^{C_L}`$ vertices.

**Separate promise observation.** If every input run is promised
logarithmic separation with an unspecified constant, omit the cap and
search only the reachable part at each fixed length. Every finite path,
including one ending at a rejecting state, is realized by a word. All
reachable intervals therefore obey the unknown bound. The enumeration
halts even off the promise, with polynomial time guaranteed per promised
description. A restriction just on accepting runs would not justify that
argument. For instance a machine can keep one head still, scan every bit
with the other and always reject. The uncapped graph then reaches all
$`2^\ell`$ contents at the right marker.

## Two ways bounded tests can be easy

[Zeume and Harwath, Theorem 6.1](https://arxiv.org/pdf/1604.05843v1#page=23)
(2016 preprint) decide global order-invariance of two-variable first-order
logic over finite structures. [Bednarczyk and Grange, Theorem 3.7](https://lmcs.episciences.org/15442/pdf#page=8)
(LMCS 21(1), 2025) prove coNExpTime-completeness in the varying formula.
Use that decision on a sentence with one auxiliary order. If it is globally
invariant, all bounds pass. Otherwise enumerate finite structures by size,
testing all orders on each **same** structure, until finding the first
failure size. This finite preprocessing depends only on the sentence.
Comparison with the unary bound takes linear time. This argument uses the
global theorem on all finite structures, with no restriction to a path class.

**Separate obstruction.** Even with $`c=1`$, the checked logarithmic
automata have undecidable global invariance. Reduce empty-input acceptance
of a deterministic machine. In the [growing-row compiler](rows.md), after
validating the final accepting row allow any binary suffix instead of
requiring immediate EOF. The trailer can read the already validated final
row through its delimiter while the leader waits. Both then scan the suffix
together. The peak for a valid prefix of time $t$ is still $`D_t=2b(t+1)`$.
For example $`2^{D_t}`$ suffix bits suffice to satisfy the logarithmic cap.
Any accepted word must still have a genuine accepting prefix, since the
suffix privilege starts only after the final row has passed all checks.
By the flag, a disagreement at *some* size exists precisely when the
machine accepts. This argument makes no polynomial claim for the padded
length. It says nothing against the bounded algorithm above.

In particular there is no computable bound in the description on the
first disagreement whenever one exists. Such a bound and bounded inspection
would decide the global question. Nor can one effectively map each description
to a single two-variable sentence preserving the existence of a disagreement
over all sizes. A translation allowed to change the sentence with $L$
would be a different question.

## Verification coverage

The [Lean file](Window.lean) proves `TwoHeadWindow.interval_property`,
`oneWord` and `path_iff`. The last theorem equates pairwise overlap and
local transitions with the existence of one legal tape fitting every view
and realizing those transitions. It assumes bounded well-formed views and
nondecreasing unit moves. The step relation is arbitrary and may be
specialized to the clipped transition table. Invisible data are ignored.
Only positions zero through $`\ell+1`$ are used. The formal proof covers
consistency, including when heads exchange roles. The graph implementation,
resource bounds, global comparisons and compiler are hand arguments.
Lean 4.19.0 with `import Std` reports only `propext`, `Classical.choice`
and `Quot.sound` for all three statements.

Run from the repository root with the pinned Lean installation on the path.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax
(cd lean && lake env lean "../$p/Window.lean")
python3 -B "$p/windows.py"
python3 -B programs/uniformity-logic/heads.py
```

[Targeted controls](windows.py) exercise `direct` and `graph` from
`programs/uniformity-logic/heads.py` at
`799d9e9d8cf77f11fb5fb9f94508e085781276d3`. They test ten explicit
machines on all words through length six and all feasible integer caps
including zero, with 8,960 word checks and 350 graph comparisons. The
opening control separately passes 2,112 comparisons and 12,000 length tests.

* On word `0` the named positions can go from $`(0,0)`$ to $`(1,0)`$, $`(1,1)`$
  and $`(1,2)`$. Retaining orientation allows acceptance. A machine requiring
  the first head to read zero and the second to reread one at the very
  same position has no witness.
* A stationary state change can lead to acceptance, a stationary cycle
  cannot. Simultaneous right-marker attempts count as stays. An instruction
  halting beyond the cap still fails.
* A machine accepts exactly `00` with peak three. At $`L=3`$, using $`C_3=3`$
  on that word would give a false positive because $`C_2=2`$ for $`c=1`$.
  This persists when the trailer catches up and the final gap is zero.
  These cases exercise the fixed-length search and the need for a past
  peak in the refinement. The refinement itself has no software dependency.
