# A write and its first returning read

WIDTH · [Realization](../../../../../../OBLIGATIONS.md) · Owner candidate · [Checks and sources](checks.md)

**The two values agree in joint support at logarithmic level on explicit variable streams. On shorter frames a small multiple of the logarithm admits a certain mismatch. Sufficiency of some larger multiple in general is open.**

Use the [original joint row preorder](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope), fixed winning half, one isolate, actual named induced balls, hidden positions and no inventory at the scheduled size $`n=2cs^2`$. For the upper statements use the [setup, finite phase test and timed selection interface](https://github.com/amcnamara/research-complexity/blob/b46c47cf2fa18d98f50ddd4e1425b996be43d170/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-hidden/prefix.md#what-one-can-sum-at-a-selection) and the [specified synchronized passes](passes.md). These include literal padded unary fields, aligned buffers and verified movement through the stream, even at a putative first error. A common movement promise only on legal prefixes does not itself certify these properties in the laws.

## Upper statements

Write $N$ for stream length, $b$ for frame length, $H$ for the simulated horizon, $r$ for the counter length, $`W=O_e((b+H+2)(b+1))`$ for the verified physical buffer bound and $`L=2\lceil\log_2(6s+1)\rceil`$. The inner table $e$ is fixed. Charge $`F=O_e(L+b+1+(r+1)\log(W+2))`$ for the pass and time checks on these examples. Cap all levels at $n$.

| Nested data | Sufficient simultaneous names | Reason |
| --- | --- | --- |
| Unlabelled, with the basic live slot tests | $`O_e(F+\sqrt N\log(W+2))`$ | [Conditional sums](return.md) over earlier starts isolate the least supported difference. |
| Unlabelled, with a recognizable switch and aligned marks | $`O_e(F+b+N^{1/3}(\log(4N))^{2/3}\log(W+2))`$ | [Blocks](blocks.md) of moving switches between two measured endpoints fix a disputed window and any nearby competing occurrence. |
| An ordinary verified label alongside each bit, with unique covering words of length at most $q$ | $`O_e(F+b+q\log(W+2))`$ | [Signed adjacency](windows.md) transfers a word with one payload test. |

The extra sums in all three arguments telescope between two empty prefixes. They leave comparisons of probabilities at actual indexed records or on exhaustive ordered lists. This permits polynomial separation even though a signed expression on hidden positions need not be positive. The comparisons include arbitrary intervening payloads and stays. They do not identify a common hidden column in every intermediate row.

On the [unlabelled example](blocks.md#simultaneous-charge-and-examples), input padding gives $`N=\Theta((\log n)^3/(\log\log n)^5)`$ independent choices at logarithmic level. In the [labelled example](streams.md#arbitrary-payloads-with-a-counter-bit-alongside) ordinary simulated symbols carry one counter digit and a group flag alongside each unrestricted bit. This gives $`N=r2^r`$ independent choices with $`\log n=\Theta(r^2)`$ at logarithmic level. Both examples have arbitrarily variable exterior data and infinitely many sizes passing the phase test. No external labels are given to the laws.

For arbitrary record bags of width $w$ the direct reading still costs $`O_d((w+1)(L+1))`$. The [existence step](streams.md#how-many-records-are-charged) removes counter and input edges only after verifying their prescribed symbols. The remaining path with nested chords has bags of at most three records. Use three full timed readings. Each bad pair in a bag would project to the pair test with both measurements intact. Consistent bag choices now give a single accepted history and hence **one graph at the prescribed size** meeting every ballot. This is an existence conclusion. It does not reconstruct the given laws on all names.

## Adverse family and boundary

[The splice](splice.md) uses a fixed parity check on a sampled subset of $`N=2^r`$ unlabelled positions with $`\log n=\Theta(r)`$. All genuine histories reject. For some effective small $`\epsilon\gt0`$, on infinitely many scheduled sizes the original laws are feasible at $`\lfloor\epsilon\log_2 n\rfloor`$. The construction also admits true rows and the particular deterministic time probes in addition to those names. Both measured record values then disagree with probability one. This stronger observation clause is needed to discuss a pair at a coefficient that might not pay for full strips by itself.

A permutation of cell packets conceals a change of word at the turn. The two words have matching ordered patch counts with all short gaps, and the geometric fields share a period across the changed interval during the separating time band. Beyond this scale a full strip distinguishes repeated columns. Only the projection discarding the geometric digit and carry fields gives the analogous obstruction at every polylogarithmic level.

The examples are arithmetically easy by parsing the size and checking the mode or sample parity rule. Neither a decision lower bound nor a general logarithmic realization theorem follows. The next specific issue is whether the long geometric strips allow a **payload** test across arbitrary unlabelled distances without retaining the corresponding word. An arbitrary-column identification would be stronger. The degree and basic separation argument are checked in Lean. The transport, switch compression, adverse construction and existence implications require independent review.
