# One fixed clock and one unary query

Use positive unary inputs and count accepting branches with multiplicity for distinct transition indices. A fixed sentence must work for **every** function in $`\#\mathrm P_1`$. The order of construction matters. Fix one universal interpreter, then its timer, then one finite automaton, then the sentence. The reduction for a particular function only chooses a query length.

## A source count with no additional guesses

[Kuželka, v1, Theorem 1(ii), p. 2](https://arxiv.org/pdf/2609.32959v1#page=2) gives a fixed unary nondeterministic one-tape machine whose accepting-path count is complete by parsimonious polynomial-time tally reductions, even in strong $`O(j\log j)`$ time. That theorem can supply the interpreter below. It gives a count on input $`1^j`$, with no requirement that all branches halt at the same step. We need the next clock argument even with this source.

Here is a direct alternative using [SYNTH's polynomial padding](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/pairs.md#producing-one-fixed-description). Number machine and exponent pairs by an integer $`e\ge0`$ with a table encoding parsable in time polynomial in the length of the binary expansion of $`e+1`$. Use the bits after the leading one. Require an explicit list of tapes, states and instructions, with a positive exponent $d$ written in binary. Reject malformed codes. For any tally counting machine pick such an index with $`(r+2)^d`$ bounding its running time on every branch at every positive length $r$. Send $r$ to

```math
 j=2^e\big(2(r+2)^d+1\big).
```

One fixed interpreter recovers $e$ as the valuation at two, tries $`1\le r\le j`$ with powers capped at $`j+1`$ by repeated squaring, and rejects if there is no solution. There is at most one by strict increase. Simulate the indicated machine for at most $j$ steps on $`1^r`$, checking for a halt before guessing and at the endpoint. Use a fixed-width code for an index in its decoded transition list at each nonterminal step. Reject invalid codes and inapplicable instructions. This gives one branch per accepting index sequence, including for a duplicate instruction. Scanning the explicit description and the tape regions reached in at most $j$ steps costs a fixed polynomial in $j$ for the universal interpreter. Every operation besides the indexed guesses can be deterministic. For the selected $e$ the time limit is sufficient. If $f$ is the original tally count, the interpreter has exactly $`f(r)`$ accepting branches at this $j$. The map including writing the unary string costs a polynomial in $r$ for this function.

## Timing a branch on blank tapes

Use the [pinned timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) with a fresh fixed integer $`D\ge1`$ dominating the chosen interpreter's polynomial, including setup. The blank machine guesses a positive length by writing a left delimiter, $j$ marks and a right delimiter simultaneously on the data and timer tapes. Move right on the first delimiter and marks, left on the right delimiter, move left across the marks and spend one tick at the left delimiter. This takes $`2j+3`$ steps. The continue and stop choices give one finite guess per positive $j$. Infinite guessing never accepts.

Signal the first timer every following step. A timer goes to the opposite delimiter, then spends one signal staying there, reversing direction and sending a signal to the next timer **in that same step**. This takes $`j+2`$ received signals per outgoing signal. All heads and control states are available to a simultaneous transition, and $D$ is fixed. Thus the first final signal occurs at time

```math
 t=\tau(j)=2j+3+(j+2)^D.
```

Run the unary interpreter on separate tapes during this phase. On early acceptance store success and wait deterministically. Accept only on the first final signal with success, otherwise halt without accepting. Choose $D$ so all branches have finished by the signal. The product control can give one transition per indexed choice even when a signal propagates across multiple timers. The blank machine $W$ therefore has $`H_W(\tau(j))`$ equal to the interpreter count at $j$, where $`H_W(t)`$ counts accepting histories of exactly $t$ simultaneous steps. No other guessed size contributes since $`\tau`$ is strictly increasing. The fixed machine need not be timed on its infinite guessing branch.

## History count on two orders

The relevant source is [SYNTH, exact trace](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) and [block encoding](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/blocks.md). The input of the [transfer lemma](projection.md) is the number of true second orders on a **fixed first order**. We use neither the count of disagreeing order pairs there nor its inversion. The checks below explain why the multiplicity is one.

A cell records all symbols and head bits, an origin, two moving markers, row and column boundary flags, and the common tag of the row. A tag is a transition **index**, or the unique stop tag of the accepting halt state in a last row. A finite control reads these events in order one.

1. Read a top row on the front side.
2. Until the front row is bottom, read a group of pairs. Each pair is a new front cell followed by an old rear cell. Read the two rows together from left to right.
3. Read one bottom row on the rear side and require end of input.

Require a nonempty row with left and right flags precisely at its ends. Its tag and top and bottom flags are constant. Check one origin and one head per tape, blank initial contents and initial state. The heads and markers start at the origin. Only the first row on each side is top. A row is bottom exactly for a stop tag. In a group the old row is nonbottom, the new row is nontop and the two ends must align. Require the same origin in both rows, the next state from the old tag, all reads and writes of that instruction, copying away from heads, and the shifted heads according to the tag. Every tape uses this same index. Reject moves out of bounds. Shift the west and east markers one step left and right respectively, with absent neighbor bits zero. Require the west marker at the left edge and the east marker at the right edge each exactly on bottom rows. Unit moves need only the previous, current and next column of a group, with a flush at the last column. These checks admit deterministic finite control. The row flags delimit the groups, with the empty group sequence allowed.

Impose equality of the two projected cell words including row ends and tags, omitting side and automaton state. The old row paired with each new one is then exactly the preceding front row. With $t$ groups there are $`t+1`$ rows in each projection, all of one width. Starting at origin $p$ in zero-based columns, the markers in row $i$ occupy $`p-i`$ and $`p+i`$. An early exit would require hitting an edge before bottom. Therefore $`p=t`$ and the last column is $2t$. This also forces one cell if $`t=0`$. All visited cells fit, with the exterior blank. Conversely each accepting history fills exactly this rectangle with all fields determined. It gives exactly one accepted sequence of transitions of the deterministic control, of length $`2(t+1)(2t+1)`$.

There are two useful ways to count such sequences. Both use ordinary two-variable sentences.

* **Pure orders at every time.** For $s$ transition letters put $`K=7+3\min\{i\ge1:2^i\ge s\}`$. The [block lemma](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/blocks.md#decoding-and-uniqueness) uses $K$ points in order one per event. The starts and letters are recoverable from codes of disjoint adjacent reversals. Order two alternates front and rear blocks and checks the same cell on each front-to-rear step between starts. Every same-side comparison of points is prescribed by order one and those reversals. The two within-side lists and the alternating pattern determine the whole second order, including non-start points. Thus the pure source count is $`H_W(t)`$ at $`m=2K(t+1)(2t+1)`$ and zero off these sizes. The transfer costs exactly $`n=2m`$, including below the column threshold. This gives
  $`n=4K(t+1)(2t+1)`$.
* **Direct use of the reverse columns.** An alternative skips the block lemma. Use $h$ unary input bits sufficient to code a control transition, rejecting out-of-range codes. Test initial and final states at the ends of order one and compatibility on every immediate step. In order two require first front, last rear, alternation at every step, and equality of cell symbols only on front-to-rear steps. On any two points of the same side require the comparisons to agree. Each condition is a test on one point or a pair using only unary data and the orders and their successors. The only possible order two is the alternating merge of the two projected lists, beginning with front. It exists with these tests exactly for equal projections. Repeated cells give no extra matchings. Hence each history determines one bit assignment and one second order at $`m=2(t+1)(2t+1)`$. Here the transfer gives
  $`n=4(t+1)(2t+1)`$
  whenever $`m\ge h`$. The query can even ensure $`m\ge q`$ for the total column count $q$ and omit the finite disjunction. Use the direct interpreter above and take a sufficiently large $d$ in its input index. The machine $W$, its finite control, $h$ and $q$ have already been fixed independently of that index. In fact $`j\ge 2\cdot 3^d+1`$ even at the smallest input. This second sentence need not represent small times below threshold.

## Extracting the answer

For the first sentence take $`t=\tau(j)`$, $`n=4K(t+1)(2t+1)`$, and query $`S_\theta`$ once in unary. For the second use the shorter length just given with its own fixed sentence. In either case

```math
 f(r)=\frac{(2^n-2)2^{n(n-1)}-S_\theta(n)}{n!}.
```

The maps to $`j,t,n`$ are polynomial-time and polynomially bounded per source function. The answer, power of two, product and difference need at most $`n^2+O(1)`$ bits. The factorial takes $`O(n\log(n+1))`$ bits. Subtraction and exact division give a polynomial-time postprocessor using only the queried size and the returned integer. In particular a **zero** source count means full mixed support. The postprocessor is necessary for this proof.
