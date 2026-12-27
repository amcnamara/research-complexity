# Which inputs realize a fixed record?

ONLINE · Candidate hand argument · [Target and factor estimate](factors.md)

## Computation

Present the $n$ pairs of [equation (1)](factors.md) on a one-way, pausable input with a permanent marker after the last pair. A fixed deterministic finite control reads the held input symbol and one work symbol, writes only the old work cell, moves at most one work cell on one initially blank doubly infinite tape, and advances the input by zero or one. There is a single verdict at halt. A silent drain to the marker after deciding changes no work moves, performs no queries and fits in the control. Count $q$ states after normalization and $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$ bits per work cell.

Use the [erased query buffer](../tape-scale-queries/queries.md#input-oracle-and-costs) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27`. It starts empty. On a transition the machine may append a bit, submit and erase, or do neither. Submission returns the value of a fixed Boolean function of the current word, one function per length, and the transition update may depend on the result. Neither the buffer nor a length register is readable. There is no external clock, call number, persistent oracle state or other channel. The machine can use its ordinary storage for its own counters. Empty submissions, repeated words, either answer, arbitrary waits and calls after the marker are allowed. There is no bound on the number of calls. Impose a length bound $Q$ only on submitted words on the paths being counted. Leave any never-submitted final string untouched, however long.

Let $M$ count **all unit work displacements** from the start through halt, including input pauses and post-input computation. Use $p,k,t$ from [the rank estimates](factors.md#rank-estimates-used-below). Fix integers $`w\ge1,c\ge0`$ and $`T=wc`$. We record only returning paths with $`M\le T`$ respecting the length bound. For each such path the following procedure chooses a unique record. The geometry uses [the two cases for a masked verdict](../tape-online-mask/movement.md#cutting-a-completed-path) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. The narrow split here allows the exterior prefix symbols to vary.

## Geometry and ordinary fields

A step, including its possible input consumption and buffer operation, belongs to the **departing** work cell. Sort the old work cells of the first $k$ advances with multiplicity. Let $L,R$ be entries $t$ and $`k-t+1`$ from one. A boundary $b$ is between $b$ and $`b+1`$. Call it cheap over a specified interval when it is crossed at most $c$ times there. Every set of $w$ distinct boundaries contains a cheap one, since one move crosses just one boundary.

Record the initial region and the crossings, each with oriented boundary, state **after** the transition, number of pairs consumed and the new held input symbol, including the marker. Entries from zero to $n$ are nondecreasing, with repetitions. There are at most four oriented edges and five symbols. Up to $d$ crossings therefore use at most

```math
H(d)=3(d+1)(20q)^d\binom{n+d}{d}
\qquad (5)
```

possible logs apart from boundary coordinates. A visit with entry and exit cursors $a,b$ consumes exactly $`[a,b)`$. Repeated reads of the unconsumed symbol at the exit, including when $`a=b`$, are covered by the exit symbol. Save in both cases the verdict and the two subtotals of $M$ by departing owner.

**Wide middle.** If $`R-L\ge w`$, select the leftmost cheap $`b\in[L,R)`$ through halt. Save $L,R,b$ and its log. Visits end at crossings and at halt, allowing an empty last visit. Owner one has the left visits, owner two the right visits. Their consumed positions form a split $`S,S^c`$ with at least $t$ of the first $k$ positions on each side.

**Narrow middle.** Otherwise let the stop be just after the advance past pair $`k-1`$, before reading pair $k$. Select the largest cheap $`a\in[L-w,L)`$ and the smallest cheap $`b\in[R,R+w)`$ through this stop only. Save $L,R,a,b$ and the combined prefix log. The strip of cells $`[a+1,b]`$ has width at most $`3w`$. Save its contents at the stop and, if the head is in it, the head offset and state. Its region is known. These fields have at most $`2^{3wg}(1+3wq)`$ possibilities. End visits at prefix crossings and at the stop. If both occur together, use one handover, retaining the crossing data. Append the entire continuation through halt as one more visit. Owner one has the **interior prefix** visits. Owner two has both exteriors during the prefix and the whole continuation. When the stop is inside a visit with no crossing on that step, there has been no inspection of the new suffix symbol. It belongs to owner two. When the step crosses, the new held symbol is logged as usual.

Consequently the first owner's consumed set satisfies $`S\subseteq[0,k)`$ and $`|S|\ge k-2(t-1)\ge7n/32`$. The log determines $S$ in either case. In particular, the narrow case needs no list of exterior input values. Owner two can compare two continuations using the same strip image even though their interior prefix values differ. The only remaining possible channel is the pending word.

## Pending words across visits

Call each junction between successive visits a handover. There are at most $c$ in the wide case or $`2c+1`$ in the narrow case, including a prefix stop even if the owner stays the same. Describe the pending buffer **after** the departing step at each such junction.

* Empty.
* Nonempty and never submitted before halt. Leave both the length and the contents unspecified.
* Nonempty and later submitted. Save the current length $j$, final length $m$ and actual reply bit, where $`1\le j\le m\le Q`$.

For a nonempty buffer mark whether it is the very same pending submission or unfinished tail as at the previous junction, with no intervening erase. The first nonempty entry after an empty one is new. There are at most

```math
B_Q=8(Q+1)^2
\qquad (6)
```

possibilities per junction, including this bit. In particular erasing and rebuilding with identical fields starts a **new** name. Contiguous entries joined by this bit identify a single word without using any absolute call number. The permanent tail can only be continued. These fields are a description by the analyst, inaccessible to the machine.

A name for a submitted word starts in the visit ending at its first junction. It ends at the first submission of the visit following its last junction. Intermediate visits make no submissions. The lengths at its junctions together with $0$ and $m$ partition $`[0,m)`$ into the successive appended intervals, allowing empty intervals. Assign positions to owners of those visits. An entering live word can end early in a visit which then performs any number of local calls and begins another outgoing word. A submission on the crossing step itself is processed by the departing visit. A submission with no bits pending on entry and no intervening handover of a nonempty prefix is local, even if the choice to make it used a transferred state. Empty words always fall in this local category.

This accounts for every submission. A call with a name may cost only a one-sided test, for example when all writes precede one handover and the other side only submits. There is at most one named submission per junction **starting** a live name.

## Exact form of a class

Fix a realized record $D$, including the fields above. Let $E$ be the set of inputs selecting $D$ with the indicated bounds. Write $U,V$ for its two projections onto the split it specifies. For each submitted name $i$, take the indicator $`C_i`$ of its recorded reply on its recorded partition. There exist functions $`\phi_i:U\to\{0,1\}^{A_i}`$ and $`\psi_i:V\to\{0,1\}^{A_i^c}`$ supplying the respective sets of query positions $`A_i,A_i^c`$ such that

```math
E=\{(u,v)\in U\times V:
     C_i(\phi_i(u),\psi_i(v))=1\text{ for every submitted name }i\}.
\qquad (7)
```

**Local histories are functions.** Compare two actual paths selecting $D$ with identical input projection on one side. Induct over that owner's visits, preserving its ordinary tape contents between visits. The initial tape is fixed. Each crossing determines the landing cell, state and held symbol. Before the stop in the narrow case, the exteriors are kept by the same owner but in distinct regions. On starting the continuation an exterior head and state come from that owner's prefix history or the final crossing. An interior head and state and all interior work cells are covered by the stop fields. All later work is by owner two. Thus ordinary entry data agree.

Within a visit the consumed symbols agree by projection. Any further held symbol read before leaving is fixed by the log or is the marker. At a stop without crossing the last prefix step advances, so it reads a consumed symbol. While a nonempty word from outside is pending it cannot be read. If submitted, its first submission in this visit sees the logged bit in both paths. All subsequent submissions in the visit, and all submissions starting with an empty incoming buffer, use the true predicate on identical locally appended strings. A permanently abandoned entry has no submission. Determinism now gives identical transitions up to the end of the visit, including its writes to work and buffer. The first crossing, prefix advance reaching $k$ when relevant, or halt determines the end without an externally supplied duration. This proves uniqueness of the owner's appended fragments. The invisible string present upon entry need not be unique. Take the maps from these unique fragments and extend arbitrarily outside the projections. Every actual path satisfies the displayed constraints.

**Sufficiency.** Take $`(u,v)`$ on the right of (7) and any realizing donor of each projection. Follow their respective visits in order. Each boundary agrees on ordinary transfer data. Every transition sees the input symbol it had in its donor, by consumption ownership or by the common held symbol of the visit exit. Old-cell writes preserve each region's history. At the stop the complete ordinary configuration agrees with the second donor on the mixed suffix, by the saved strip and exterior histories. This statement about the work tape does not require equality of pending words.

Inductively the submitted names concatenate the specified fragments in order. Each pending word is invisible until submission. At that moment (7) gives its very answer, for either polarity. All local submissions are unchanged and the abandoned tail remains unobserved. Thus each visit actually performs the asserted transitions, even if the donors took different amounts of time. An accidental repetition of a word cannot create inconsistent replies, since the constraints and local answers all use the same stateless predicate. The cap is preserved for local and named calls. The continuation flags and final status are also preserved. The two subtotals give the same total move count and the verdict is the recorded one.

**The selection is still canonical.** In the wide case the numbers of advances among the first $k$ pairs on either side are fixed. The order statistic $L$ is fixed by the left donor and $R$ by the right. Every skipped candidate in $`[L,b)`$ has its entire crossing count from the left donor. In the narrow case both quantiles are fixed by the strip donor and the exterior counts. Every candidate closer to $L$ or $R$ than the selected cheap boundaries has both endpoints inside the strip, and its relevant count ends at the stop. The selected counts in both cases come from the log. The mixed input therefore selects $D$, proving (7).

This proof also works after restricting to any subset of allowed **move counts** or verdicts, which are recorded. A further global limit on elapsed steps could fail under mixing. For a bound on such a subevent one can charge a union of the full exact classes it meets. The argument does not grant an arbitrary choice of hidden histories for the same projection.

## Why keep both polarities?

For equality on two bits, a negative answer on $`(0,1)`$ and on $`(1,0)`$ becomes positive at either diagonal mix. Keeping the negative bit while forgetting its test would admit both impossible mixtures. In (7) the off-diagonal entries survive and the diagonals are excluded. Conversely, merely recording the same positive answer would not preserve equality either. The two inclusions allow the [signed estimate](factors.md#charging-true-answers) to charge just the true tests, once each, even when many unrelated calls take place between junctions.

## Finite audit

Run `python3 -B histories.py` in this directory. [The test](histories.py) enumerates pairs of private five-bit strings for two fixed predicates, two ways of placing a stop and either a live final call or an abandoned tail longer than the submission cap. Ordinary visit boundaries and the control phases are fixed in each experiment. Each side may remember earlier private replies. A repeated shared word is submitted twice. Later writes depend on a reply, an incoming word can be carried on or erased and replaced, and local calls, including empty calls, can have large varying counts. The test reconstructs slots from just the handovers, checks uniqueness of each side's histories and compares (7) with actual membership over **all** pairs of projections in each class.

The 8,192 paths gave 156 classes, 28,672 named submissions and 1,593,344 local submissions, with at most 380 local submissions on one path. Of 19,056 Cartesian pairs tested, precisely 10,864 were excluded. Omitting only the negative tests would wrongly include 4,408 and omitting only the positive tests would wrongly include 5,280. A separate degenerate pair of records exhibits the ambiguity in naming without the continuation bit.

The [earlier geometry audit](../tape-online-mask/walks.py) rerun as `python3 -B ../tape-online-mask/walks.py` checks, separately, 19,292 wide and 90,364 narrow pastes, including 3,342 comparisons of unequal durations. It checks ownership, selection and totals for walks with constant symbols. The two tests isolate different parts of the proof. Neither checks the general state and work tape induction or the asymptotic estimates.
