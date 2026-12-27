# SYNTAX return on three heads

**Candidate result.** In the exact nonsensing binary model of
[unit.md](unit.md), the unit bound with any fixed additive allowance
forces a constant span. In fact an unbounded machine has
$`G(m)-\log_2(m+2)\to+\infty`$. Global emptiness under the promise is
decidable. With $b$ supplied, compliance with this particular cap is
itself decidable. The [absolute graph](windows.md) gives polynomial
inspection through a unary bound for each fixed promised description,
and also for a cap checked on each proposed witness with fixed allowance.
None of these conclusions decides global emptiness for arbitrary
machines with a cap only on eligible witnesses.

## Suggested independent check

The proof and its Lean checks are all present at
`c9a68c9ae8b6c64d7d84ba95c1bc8a490c0c8c21` in
`programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/`.
Start with [unit.md](unit.md). It uses three supporting notes.

1. [windows.md](windows.md) gives one-word replay, counts and algorithms.
2. [placements.md](placements.md) supplies the simple path and the
   density estimate per named placement. Only the estimate for bounded
   smaller adjacent gap is needed. Its proof takes a subsequence with
   each sorted gap fixed or divergent, then chooses a finite window
   before taking the span large. Grouped heads always share one stream.
3. [critical.md](critical.md) proves the rate comparison (A) and the
   forbidden-set estimate (B). The rate concerns a **supremum over
   available paths** on the two old streams. Leader choices may use
   both whole streams.

The main sensitivity is the product of two bounds. On the scale of
the smaller gap $R$, at a retained start, use returns of the **same
span** to obtain many marked prefix pairs. At a hit the intervening
prefix has gain zero, so the gain is available from this start itself.
The probability upper bound can be applied once here. The global cap
also removes $j$ levels of possible starting contents. With
$`j=\lceil h\ln R\rceil`$ the two factors are
$`e^{-\rho j}`$ and $`2^{-j}`$. Their product outpaces the order $R$
choices of placement because $`h(\rho+\ln 2)\gt1`$. On the no-hit side
one needs density to the first power up to polylogarithmic losses,
as in (B). A quadratic loss would not cover all rates. Counting only
one start per block would also lose the bound.

## Adverse cases

* A change of the leading or trailing name can occur on this tape.
  The recorded offsets use names. The median count is global and
  independent of which heads supply it. A frozen order is used only
  during fewer instructions than the two adjacent gaps. The small-gap
  argument instead allows all changes within a group.
* Stalls at both extremes can give many advances of the middle head.
  Counting a repeated rear offset only at **equal span** fixes both
  extremes. A releasable solo scan then has a geometric tail on the
  counted middle bits. A scan with no possible release cannot occur
  on the chosen infinite path. The bits at the two parked heads are
  held fixed in this argument.
* A truncation cannot increase a span after the first arrival at EOF.
  A halt on the arrival itself is included. Replacing that destination
  by a bit preserves the incoming instruction, without claiming that
  later transitions on the two words are identical. Changing a suffix
  beyond a cut is used only for prefixes of computations, including
  computations that will reject.
* The closest direct counterconstruction I found uses coincidence
  twice, at the end of a paired scan and on returning a measuring head.
  [sensing.md](sensing.md) gives it at zero allowance and checks
  malformed and incomplete rows. For valid old row $`01^{d-1}`$ in
  least-significant-bit order the new row is $`1^d`$. With the outer
  heads parked, equality of read letters can stop the measuring head
  after one move. Its remaining constant readings cannot time an exact
  return for unbounded $d$.
* A different proposed stop was to scan up to a front symbol one.
  With the old front at $d$, a first one at $`s\lt d`$ is also a legal
  stop. If the scanner crosses it by one and takes $s$ more steps
  while the rear traverses its initial zeros, the scanner ends at
  $2s+1$. The parked old front can then lie beyond this new intended
  front. Using the old front as the next scanner no longer guarantees
  a one ahead of it. The proof of boundedness is independent of both
  failed schedules.

## Prior work and attribution

The two-head candidate [gap.md](../logic-syntax/gap.md) and
[adaptive tree check](../logic-syntax/Avoid.lean) are in the sibling
`logic-syntax` directory at `67d8475a9213b4ebd6daa32dff8320f42f3defee`.
A repeated relative record there can be removed on a shortest first
visit. One trailer prefix suffices to prescribe the forbidden suffix.
Here the extra offset can encode progress and the extra head may have
consulted future trailer bits already. The two separate prefix indices,
the matching argument and the gain rate address both losses. The
stronger two-head [rate argument](../logic-syntax-rate/rate.md) at
`8f535e4d3397f6ec701279cae9ed2f7435829d51` uses one old input label
per normalized edge. Two asynchronously consumed strings do not give
that representation. No multiplicative growth margin for three heads
is asserted.

Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006),
Theoretical Computer Science 449 (2012), distinguish the single-tape
head model in section 7 from the multiple-tape model. In the
[available text](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
Theorem 14 in section 7.1 gives undecidability of finite synchronization
for a one-way two-head DFA without the promise. Theorem 16 tests a
given constant even with a richer one-way control. The latter is the
constant-bound comparison used here. The quantitative implication from
the unit binary cap is an additional step. An extra head duplicating
one of two heads preserves span, but this does not put an arbitrary
description under the promise. I located the
[DCFS 2011 version](https://doi.org/10.1007/978-3-642-22600-7_15)
and used the journal text for theorem numbering.

Holzer, Kutrib and Malcher,
[Multi-Head Finite Automata](https://arxiv.org/pdf/0906.3051#page=5),
Example 9, describe checking a computation history. Their
[discussion of sensing](https://arxiv.org/pdf/0906.3051#page=8)
explicitly separates observing a coincidence from reading the symbols.
The charging of a first visit to a width on **every** binary input is
essential to the result here.

The maximal inequality in (A) uses the classical iteration of
one-parameter maximal estimates on a product. Compare Cairoli,
[Une inégalité pour martingales à indices multiples et ses applications](https://www.numdam.org/item/SPS_1970__4__1_0.pdf#page=4),
Theorem 1 and its proof, Séminaire de probabilités IV (1970).
The finite event bound is proved directly in [critical.md](critical.md).
Its use to close and repeat paths with two different consumption counts
is part of the present argument. For a distinct scheduling question
allowing knowledge of two whole random walks, see Gács,
[Clairvoyant scheduling of random walks](https://arxiv.org/abs/math/0109152).
No result on survival of random walks is used to infer anything about
one-tape executions.

The program index, public semantic search and title searches covered
head synchronization, logarithmic separation, sensing, and two-parameter
maximal inequalities. The local sources reported arXiv 316 with updates
through 2026-12-25, S2AG CS v2 dated 2026-11-10, and July 2026
Crossref-to-arXiv links. The DOI vectors were stale. Citation and
reference checks on both synchronization DOIs returned one S2AG citing
work for the journal article and none for the conference version, with
no outbound entries. For the automata survey, checks by arXiv and DOI
returned seven S2AG citing records and no S2AG references. The local
slice restricts years and fields. I used external primary texts for
the comparisons above. Coverage of older work and alternate editions
is incomplete. Priority for the three-head result remains open.

## Verification and chronology

The following commands run from `lean/` after setting `dir` to the
ticket directory relative to `lean/`.

```sh
dir=../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three
lake env lean "$dir/Prefixes.lean"
lake env lean "$dir/Exposure.lean"
lake env lean "$dir/Stride.lean"
```

Lean 4.19.0 with `import Std` verified a dyadic two-prefix maximal
inequality in [Prefixes.lean](Prefixes.lean) and the local score
sums, score comparison and weighted tree tail in
[Exposure.lean](Exposure.lean). Their printed dependencies are subsets
of `propext` and `Quot.sound`. See [critical.md](critical.md) for the
scales, integer weights and exact scope. The graph projection, event
concatenation, asymptotic estimates, bin selections, coupling of each
scan to its strings, replay and final summation are by hand. This
is a candidate, with no independent verdict yet.

The following tracks document how the remaining case was addressed.
[matching.md](matching.md) and [deficit.md](deficit.md) first treated
a single forbidden pair. [weight-test.md](weight-test.md) gives a
sufficient finite graph condition and an example showing why it alone
is insufficient. [doubling.md](doubling.md) and [tails.md](tails.md)
remove subexponential tails. [critical.md](critical.md) retains the
rate even for exponential tails. The [delay comparison](allowance.md)
and [conditional global reduction](end-test.md) are auxiliary, with
[Stride.lean](Stride.lean) checking only the latter's stride implication,
also using `Classical.choice`. The unit theorem excludes the premise
of that reduction. Neither is required for the main result.
