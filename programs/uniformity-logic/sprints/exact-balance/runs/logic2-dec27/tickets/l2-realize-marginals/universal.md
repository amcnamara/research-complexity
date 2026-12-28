# The unary universal clock at its actual history cells

Use the [universal test and joint ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) checked in the [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). I specify the choices left open in those scan routines below. Keep exactly the same format, inclusive inner deadline, unary conversion, power timer and outer counting convention. This gives a **single instantiation** of that construction. The proof there does not pin every transition of a unique physical machine or a numerical exponent.

Use the [letter laws and level convention](streams.md) with $r$ now for the universal machine. Put $`f(w)=1^{|w|}0w`$. The binary expansion of the positive guess $j$ is $1y$. On valid frames write

```math
y=f(e)f(x)1^a,\qquad H=2^a,\qquad b=|y|=2|e|+2|x|+a+2.
```

Here $e$ is a table in the pinned grammar, $x$ its binary input, and initial and final inner configurations both count for acceptance through move $H$. In the universal blank machine the timer exponent $d$ is fixed **after** bounding the unary routine. Its possible scheduled sides are

```math
s(j)=2j+4+(j+2)^d .
```

**Claim.** On every rejected side the following upper bound holds. On infinitely many rejected scheduled sides a matching order is necessary.

```math
K(s)\le r+1+\lceil s^{1/d}\rceil ,
\qquad
K(s(j_a))=\Theta(s(j_a)^{1/d}).
```

The lower bound uses one fixed described table, empty input and every sufficiently large suffix length $a$. These are easy negative words. No assumption on separation of complexity classes is used.

## Upper bound by conditioning on the end of the guess

Use deterministic validation, conversion and updating. The only nondeterminism beyond the guess is the table scan's select or skip, once per candidate row at most, repeated at most $H$ times for a valid frame. Invalid choices store failure. The physical tag includes the indexed choice and the joint timer instruction. Use the conditioning and forced-field facts at the end of [the letter proof](streams.md#upper-bound-and-a-deterministic-control).

1. In any feasible family some nonlast row has positive probability on the transition ending the guess. Indeed phase marginals start at Begin. Without this transition the first mark and subsequent marks leave the machine in the guessing phases until the last row, which forbids them. If there is no room even for Begin the initial and final tests already conflict. Phase information propagates along the row and into the next by the bounded scopes, without a joint law on whole rows.
2. Condition at column zero on this event at one such row, losing one level. Keep phase states distinct, with no return to the guess. The only way to reach this transition from the preceding row is by a mark, and earlier rows are forced to remain in the initial segment through their marks. More explicitly, End or a later phase at any earlier row would propagate membership of the post-guess states forward to the selected source state, impossible. The initial row and each preceding transition are thus determined from blank. The index of the selected row is $`j+1`$ with $`j\ge1`$, indexing from zero. The symbols and all head locations through Return and Start are forced.
3. From Start the timer tapes and directions are deterministic projections of all enabled transitions. At each tick, the scanned timer symbols are enforced at their respective heads. Every positive tag has the same projected action, so the projected fields propagate even if the test is still random. Only the first final relay can enter either halt, and neither halt has a continuation. Exactly $`(j+2)^d`$ such ticks must fit after $`2j+3`$ setup transitions. A truncated run cannot stop and an overlong run cannot advance from the halt. Thus $`s=s(j)`$ and $`j\le s^{1/d}`$.
4. Now propagate the full configurations, using the true unary input. A failed parse rejects deterministically. Given a valid frame, condition on a positive indexed tag whenever a simulated row selection branches. From each forced configuration the permitted common tags must respect **all** scanned symbols by separate head tests. Thus this induction really follows a path of the machine. Every skip and every unsuccessful attempt is charged, including a scan selecting nothing. Repeated table rows are charged separately. A canonical physical transition per fixed action suffices. The number of such conditionings beyond End is at most
```math
|e|H\le 2^{2|e|+2|x|+2}H=2^b\le j.
```

At least level $r$ remains at every step under the displayed upper bound. Hence there is an actual accepting computation, as only acceptance permits the last tag. This proves the bound by contradiction. This part works for any realization with those phase projections and branching budget. In particular, on the wrong schedule just one conditioning suffices.

## Fixing the universal scans

The lower bound needs a property of the **physical** letters. A polynomial bound on simulation time alone gives no such property. Use the following implementation for all tables. No table is recognized specially.

* Use $`P=b+H+2`$ slots per simulated tape, each with a head bit and a padded symbol field of width $`b+1`$. Use delimiters and fixed tracks for the loops. Keep two configuration buffers. Pre-expand the validated table into a list of fixed-width records for this input, with the same padded field widths, including source, target and all triples. Each record has size $`O(P^2)`$, and each list or buffer size $`O(P^3)`$. All this uses a constant number of one-sided tapes. Do this work deterministically.
* Make one selection scan per simulated move. At each record boundary before selection, allow select or skip. Traverse **all** records regardless of choice. Sweep the selected-record scratch across one record and back at every record, writing the record if selected, preserving scratch otherwise. Thus no physical head location after a scan depends on which index won. Require a selection. Use fixed passes comparing old state and all reads, and checking left exits. Use equality of padded fields bit by bit, retaining only a mismatch flag. Read a simulated symbol for comparison only at its marked slot. Validate before committing any change.
* Copy the old buffer to the clean one, substituting the proposed symbols at marked slots. For instance scan the two buffers in synchrony. At an unmarked slot copy directly, at a marked slot copy the corresponding padded field from the record. A separate head-mark pass needs the old mark and at most one adjacent mark on each side, with allowed movement from the same record. Such a pass can use a bounded lookahead and delay, treating tape boundaries separately. Sweep through the record fields in tape order or use separate passes per tape. Positions for these operations depend at most on the framing, step counter, routing by head marks and simulated movement directions. They are independent of the other payload symbols. Store the new state, erase the old buffer and scratch in full passes, reset temporary registers and swap roles. Test for acceptance and the deadline, including the initial test. Once the answer is stored the test holds until the relay.
* More explicitly, use position tracks with start and end markers for fields, slots and tapes. Loops run to markers, with the same number of ticks for either value of a data bit. A comparison can hold one record bit throughout a pass, comparing at the marked field and specified offset by an offset marker advanced one place per pass. The markers for each slot can be advanced together by a scan. Similarly carry one proposed bit on a pass to write the marked field at this offset, after copying unchanged data. A work marker can advance to the next tape block on completion. Resetting or advancing the markers uses a constant number of additional passes per iteration. Ignore all other visited symbol bits in the control. Copy or erase an unselected payload bit in place in the joint transition, or through a fixed one-step delay. Invalidity is the only accumulated flag needed for checks. There is no accumulator for the contents of the unmarked slots.

These choices fit the pinned costs. Even one whole layout scan per constructed bit with sequential position markers costs $`O(P^6)`$ in preparation. A constant number of passes per record bit and per simulated tape, a table scan with scratch resets and full cleaning take $`O(P^2)`$ passes of length $`O(P^3)`$ per move. With at most $H$ moves this fits $`O(P^6)`$. The malformed case and unary conversion are as in CLOCK. Fix the constant $C$ for the complete unary routine, and take $`d=6+C`$ as there. The product with $d$ timer tapes runs that routine without changing its speed. The first final relay strictly follows answer storage on every actual branch.

## One family of rejected frames

Encode the bad table $`e_-`$ of [the stream construction](streams.md#a-single-fixed-table) with a single accepting halt. Its size is constant. Let

```math
y_a=f(e_-)f(\varepsilon)1^a,\qquad
j_a+1=JH,\qquad
N=\left\lfloor\frac{H-4}{3}\right\rfloor .
```

Here $J$ is one plus the integer with binary expansion $`1f(e_-)f(\varepsilon)`$, since appending $a$ ones gives $`J2^a-1`$. Take $a$ sufficiently large. No real computation accepts this inner table. The original outer ledger is injective in the guess, so side $`s(j_a)`$ is rejected. Yet $`3N+4\le H`$ and $`N=\Theta(H)`$. Use the increasing matchings of size parameter $N$ and the same schedule of the bad mode, now as the **simulated** configuration sequence.

For clarity the following argument defines deterministic functions even on bit strings inconsistent at many vertices. On **every** full edge assignment form the simulated configurations prescribed by this schedule, writing and copying bits and moving heads as specified, ignoring parity failures. For each proposed simulated move the two endpoint configurations are related by a real table entry whenever its one checked star has the correct parity. Start, return, reset and finish need no star. At each such legal step the actual table index is a function of that star, the scanned bits and the fixed schedule. Choose a specified copy of any duplicate. Use any placeholder index on a failed star.

### Locality at a physical tick

Divide the universal history into blocks for these simulated moves and deterministic preparation and holding intervals. At each block boundary prescribe its **canonical** buffers, counters, state, clean scratch and head locations for the indicated simulated configuration. All control and all simulated head marks there are independent of the bits. Each symbol field in the buffer is fixed or encodes a single edge bit from a specific write. This statement allows that the same bit is seen at many times. The following check only needs that a single block is legal at a time.

1. Fix a move and include its star and all scanned simulated bits in a set $U$ of at most $`2D`$ bits. On locally legal choices these determine the record index and the entire record. The selection flags, comparisons on marked fields and validity flags use only $U$. All comparisons that should pass do pass. Moves, marks, loop lengths, physical head paths, acceptance tests and the time of the block end are fixed on these choices. In particular the next simulated state in this table depends only on the stage and prescribed last-write decision.
2. From the prescribed boundary run just this block. At every physical tick a symbol in either buffer or scratch is constant, a function of $U$, or depends on a bounded number of individual copied payload bits in addition to $U$. Indeed unchanged fields are copied without combining them. Changed fields and the selected scratch come from the record. During erasure the old fields remain individually readable until erased. Comparisons ignore unmarked fields, and the temporary copy registers keep only a bounded delay. These assertions follow pass by pass from the scan choices above. The end is exactly the next prescribed boundary, including erasure of old data. An arbitrary inconsistency at a different step does not affect this implication.
3. The number of physical tapes is fixed. Thus adding the symbols at all physical heads, including idle heads, and all symbols at **one specified column** adds at most a constant number of edge bits. The control and the prescribed selection choice give the indexed physical transition from those reads. Include this in the letter even far from every head. The timer tracks and geometric fields cost no bits. Hence there is a constant $B$ independent of $a$ bounding the number of dependencies for each physical cell. Locations used in this accounting are fixed by the schedule. One may also take the union over all $`2^{2D}`$ possible values of $U$ at this move.
4. At an illegal star use default values for the interior functions, including the outgoing tag at block start, keeping boundary configuration fields as prescribed. Include the star in every source cell of the block. The legal block length used here exists independently of global consistency, since each individual parity star has a legal assignment. The uniform per-pass bounds apply to these lengths, so even their sum through the last inner move fits the same strict timer reserve. Preparation is the genuine fixed guess and conversion. After the inner halt the success bit is held. Remaining buffer symbols are still functions of individual bits. The first final relay takes the accepting transition and the final row has its stop.

For a scope meeting a block boundary the incoming update sees exactly the prescribed next configuration and the succeeding tag reads that same configuration. No simultaneous observation of two whole blocks is needed. The initial tape contents, left exits, timer relays and final stop obey the physical rules, and the unit-speed head paths stay inside the square. For any set of cells use the law on the union of its edge dependencies as in [the transport argument](streams.md#from-laws-on-bits-to-laws-on-letters). Every checked block in a contained scope is locally legal with probability one, and the letter functions used on all overlaps are identical. This works for $`Bk\lt\epsilon N/8`$. Since $`s(j_a)=\Theta(H^d)`$, it proves the claimed lower bound.

## Scope

This proves that all fixed levels fail on a realization of the **same universal clock**, using its standard select-or-skip layout with the scan details fixed above. Neither the timetable nor equality of the accepted language implies this statement for every possible physical implementation. For example an equivalent test could recognize this one always-rejecting table after validation and reject it immediately. Even retaining an exponent with slack for both routines would then leave this particular family with a deterministic rejection after the guess. The proof does not infer feasibility of marginals just from existence of a reduction between decision problems.
