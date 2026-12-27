# Supplying the time bound with two streams

SYNTH for SYMMETRY · candidate deduction · 27 December 2026 UTC

**The missing input.** A global finite satisfiability theorem says nothing about how soon the first model occurs. To test blank-input acceptance through $n$ it would suffice to compile one text sentence per machine and a polynomial unary cutoff per machine, with no models below the cutoff for a later first acceptance. Here is a stronger input for the [path interpretation](interpretation.md). Under the verified history schedule cited below, the text sizes for machine $M$ are exactly

```math
\{2(t+1)(t+2): M\text{ has an accepting run of exactly }t\text{ transitions}\}.
```

This uses two successors and unary letters, without either underlying order as a predicate. The interpretation therefore gives a single three-variable sentence on graphs and one auxiliary order. Its disagreement sizes are exactly those same sizes multiplied by $K$ for its fixed alphabet. No computation grid is used here.

## A regular trace compared with itself

Take a finite symbol alphabet $B$. A trace is a nonempty sequence of events $`F(a)`$ or $`R(a)`$ with $`a\in B`$. Its two projections retain just the front or rear symbols, respectively. Let a finite automaton specify a regular language of traces. Say that a trace satisfies a gap limit $`g\ge1`$ if **consecutive occurrences of each side** have indices differing by at most $g$. There is no bound on an initial or final stretch of just one side. The temporary difference in the two counts can be unbounded.

**Lemma.** One can effectively write a three-variable sentence over finite texts whose possible sizes are exactly the lengths of traces in that language having equal projections and satisfying the gap limit.

1. Use the first successor $`S_1`$ for trace order. Each letter names an event and a transition of the automaton on that event. Use a deterministic complete table, obtained by the finite subset construction if needed. Require a valid transition at each point, the initial state at the first source, matching states across every $`S_1`$ edge, and a final state at the last destination. First and last mean no predecessor and no successor. All these are finite disjunctions of letter tests and two-name conditions.
2. In the second successor $`S_2`$ require the first event to be front and the last rear. Every edge must be either $`F(a)`$ to $`R(a)`$ for the **same symbol**, ignoring the transition annotation, or $`R(a)`$ to $`F(b)`$ for **arbitrary** $a,b$. These endpoints and edge tests give a nonempty sequence of complete matching pairs.
3. Universally impose

```math
S_2^2(x,y)\ \longrightarrow\ \bigvee_{j=1}^{g} S_1^j(x,y).
```

Use positive powers by the three-name compositions in the interpretation. No extra variable is used to remember a pair.

Indeed, in second order each side forms a list containing all its events exactly once. By clause 3 each list is strictly increasing in first position and hence equals the corresponding projection in its original order. Clause 2 now yields symbol equality at every index. This direction also proves the gap bound. Conversely, label a qualifying trace with the state transitions of its accepting run. In second order pair the first front with the first rear, then the second front with the second rear, and so on. This works even when one side runs out far earlier in first order. With the deterministic table and fixed trace the annotations and pairing are unique.

**Adverse examples.** For unequal projections $01$ and $10$, pairing by symbol alone can match both letters by reversing one list. The implication rules that out. Conversely, on equal projections $01$ the second order must allow the intervening rear 0 to front 1 edge. Requiring symbol agreement on both directions would fail. Just requiring that a consecutive pair *in the first projection* continue in the second order when a matching intermediate vertex exists can be vacuous at the end. The displayed implication starts from every required pair in the second traversal.

## A trace language with exact sizes

Use the [published CHECK schedule, sections on the scan and distance](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/review.md) for a nondeterministic machine on finitely many initially blank tapes with heads at zero, simultaneous transitions and unit moves or stays. Its [launch source](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/TWO-HEADS.md#L5-L37) uses a binary code of fixed width $b$. For this transfer a symbol is one **whole code block**, a cell or delimiter. A successful word of $`b(t+1)(t+2)`$ bits has $`h(t)=(t+1)(t+2)`$ symbols. We need that the scan itself checks the complete history, including the final end test. A theorem only about words passing an external distance filter would not by itself supply this fact. It follows here from the schedule's direct validation of the initial row, repeated single transition, adjacent updates and accepting stop. The cap is never needed to exclude malformed histories on this schedule.

Build a finite automaton on events as follows. The front-only read of a code block consumes one front event. The simultaneous read of two blocks consumes a front event followed by a rear event. Hold the first symbol in finite control until the second arrives. Decode the two together, including the final joint read in which the rear delimiter is discovered. The remaining front-only delimiter is still required. The machine alphabet, all annotations, pending cells and control flags have fixed finite ranges. A test of the next front symbol can be delayed until its event. At a successful stop, end the front stream and allow a drain of arbitrary rear events, with no further front events. This implements the right end test on the front projection. The rear reads no further symbols for validation. No endmarker, drain instruction or internal state transition contributes a separate point.

More explicitly, the scan starts with two front events for the initial cell and delimiter. If the row tag continues, one front cell opens the next comparison. Then read pairs until a rear delimiter occurs, followed by one front delimiter. Reject misplaced delimiters and any failed test of the original finite verifier. If the new tag continues repeat, and if it stops successfully enter the drain. An immediate successful initial tag enters the drain directly. No control branch guesses a width. This description permits checking a candidate trace before requiring equal projections.

**Soundness.** On a text passing the lemma, the same list of symbols occurs on both sides. Replay the scheduled scan on that list as a single input. Each consumed symbol is at the correct position of its head, since each stream advances only in its own order and covers the word once. Stays in a front-only phase require no new rear read. The artificial drain can be discarded. The rear head in the original scan stops at the start of the last row. The lack of later front events means a genuine endmarker there. Original validation now gives an accepting history. Both projections have length $h(t)$, so the text has size exactly $2h(t)$. An unequal, truncated or extended rear tail cannot repair an invalid front word.

**Completeness and the gap audit.** For any accepting history emit the scheduled trace and consume the unread rear suffix at the end. With symbol contents suppressed, its event word is

```math
 FF\ \prod_{i=0}^{t-1}\bigl(F\,(FR)^{2i+2}\,F\bigr)\ R^{2t+2}.
```

The product denotes concatenation in increasing order. The $`2i+2`$ joint reads cover the old row including its delimiter. Each head contributes exactly $h(t)$ events. Consecutive front entries are separated by at most one rear entry. Between successive rear entries there may be three front entries at a comparison boundary, namely the previous delimiter, the new left cell and the front part of the next pair. The distance in positions is then four. Within a comparison, into the drain and within the drain it is at most two. No bound is needed before the first rear event or after the last front event. Thus $g=4$ works for every $M$.

At zero transitions the trace is $FFRR$, giving four text points. At two transitions the rear positions include $5,7,11$ in one-based indexing. A limit of three would reject this schedule. The gap in trace positions is different from the distance between the heads on the original input, which grows with the row width.

## Consequence for bounded inspection

Use the finite alphabet of annotated events as the interpretation alphabet, with scale $K$ computed once from the machine. The exact disagreement map and its step are

```math
N_M(t)=2K(t+1)(t+2),\qquad N_M(t+1)-N_M(t)=4K(t+2).
```

In particular agreement through $`N_M(n)`$ means no acceptance through $n$, including the case of never accepting. The same sentence works at every bound. Compiling it is a finite cost for each machine, and the unary bound takes polynomial time with a fixed degree. This gives the hard direction for **one deterministic inspector polynomial per fixed sentence** even on the compiler image, using [Chen–Flum, 2012 author text, pp. 4–6 and Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31). Their positive p-Halt answer means absence of a short accepting run.

Conversely, disagreement through unary $L$ for the unrestricted three-variable target is monotone in $L$ and jointly in NP. Guess one size, one digraph and two orders, verify the orders, and evaluate twice. A table for every subformula on assignments to at most three names suffices in polynomial time even with the sentence as input. [Chen–Flum, Pr998, Corollary 7 and Theorem 8](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=7) therefore give the converse from p-optimality for TAUT. Their nondeterministic comparison gives the separate length-optimal criterion for polynomial **shortest accepting** time per description on agreement instances. The exact map preserves this polarity as well. A promise that the sentence is false off paths needs no membership test for this argument. The upper algorithm works on all sentences and the lower construction meets the promise.

These are candidate restrictions of published equivalences. The new stream transfer and path interpretation have not inherited the independent verdict for the two-head schedule. Neither a class separation nor a computable dependence of the hypothetical inspection exponent on the sentence follows.

## Source of the matching idea

[Manuel, 2010, Theorem 4(b)](https://doi.org/10.1007/978-3-642-15155-2_45) states the global result. His [October 2011 thesis, Theorem 5.4.6(b), pp. 67–70](https://devmanuel.github.io/papers/thesis.pdf#page=78) describes matching two projections of a correspondence solution by a second traversal and using bounded local steps in the first. The solution word there yields twice its length in positions. That construction supplies no calibration by blank-machine time. Here clause 3 runs from **every** two-step pair in the second traversal to a bounded forward walk in the first. Combined with the regular computation trace it gives an explicit time calibration. The proof above is independent of the displayed correspondence formulas or any claimed bound on the lengths of tiles.

## Finite controls

Run `python3 -B streams.py` here. The [event driver](streams.py) reuses the [pinned verifier and fixtures](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/trace.py). Fourteen histories passed, including immediate acceptance. Both two-step fixtures failed at gap three. All 42 deletions, duplications or changes of a final rear event passed the regular check alone but failed the canonical pairing. Eighteen spliced histories had matching projections and failed regular validation. For the two-symbol alphabet and up to three pairs, the test examined 46,472 balanced alternating traversals against the projection criterion. Exactly 188 passed. A separate twelve-event case has equal projections but needs a gap of six. These checks concern finite fixtures. The reductions above are hand proofs.
