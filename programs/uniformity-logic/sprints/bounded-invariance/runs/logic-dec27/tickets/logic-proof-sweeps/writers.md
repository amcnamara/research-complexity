# Ordered streams and the writer question

Use the [same model](direct.md#model). For a producer class $D$ write $S(D)$ for a deterministic inspector deciding whether every output at custom lengths zero through a unary bound $n$ is a tautology. Include unsound descriptions. The running time is polynomial in $n+1$ per description. Write $P(D)$ for the existence of a single unrestricted total polynomial-time surjection $V$ onto TAUT with the following property. For each globally sound member $A$ of $D$ there is a deterministic polynomial-time proof writer $`T_A`$ such that

```math
 V(T_A(z))=A(z)
```

as bit strings on **every** full proof $z$. Count writing time. No effective selector or common degree is assumed. All claims below concern ordinary machines.

## The separate comparisons

Use $Q$ for two named forward heads on the same word at gap at most $`L(m)^3`$ in every configuration. The [cubic-gap compiler](../logic-proof-cubic/compiler.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648` lands in $W$. At $`m\ge2`$ it uses $`r=\lceil L(m)/4\rceil`$ forward validation scans of the chronological arrival certificate. On scan $j$ it checks consistency of data arrivals to both heads on residue $j$ with a queue of at most $`4L(m)^2+1`$ bits. There follows one forward output scan. Counting the $r$ returns gives $`2r+1\le L(2m)`$. For $m=0,1$ one scan suffices. Every reversal is at a marker. Every malformed proof is handled within the budget. Agreement and replay give a sound transformation on all inputs and an exact writer with custom length $2m$. Conversely the [two-group example](../logic-proof-cubic/bounds.md#the-reverse-direction-costs-exponential-in-a-cube-root) already lies in $W$ and costs $`\Omega_E(2^{m^{1/3}})`$ for almost all labels at the indicated lengths in any fixed sound $Q$ target $E$.

The inclusion into $C$ with the original sweep test implemented at the original constants preserves custom length. An attempted violation can halt the simulation before making that move, waiting stationary for host discard if necessary. The [finite comparisons](../logic-proof-cubic/translation.md#finite-tests) therefore give

```math
 S(C)\ \Longleftrightarrow\ S(W)\ \Longleftrightarrow\ S(Q)\ \Longleftrightarrow\ H_3.
```

Here $`H_j`$ is one deterministic test for a branch of a blank nondeterministic machine first accepting at some actual time $`t\le n`$ with $`cL(t)^j`$ visited cells per one-sided tape, including origins and final moves, with the stated left boundary rule. Time is polynomial in $n+1$ for each fixed machine and $c$. In detail, $S(C)$ inspects the modified sweep producer at bound $n$. To use $S(W)$ for $Q$, inspect through $2n$ since odd lengths are harmless and false outputs reflect back to actual proofs at half the custom length. To use $S(Q)$ for $C$, go through the blank test. Its lower reduction puts an accepting history in the supplied proof. Its upper reduction verifies one consistent input and a falsifying assignment with two adjacent lists of crossing states in cubic space. Neither step finds an accepting history from the length.

With the [timed guard and stationary reflection](../logic-proof-cubic/translation.md#translation-implications-with-all-inputs-accounted-for), the corresponding writer implications are

```math
 H_3\ \Longrightarrow\ P(C)\ \Longrightarrow\ P(W)\ \Longrightarrow\ P(Q)\ \Longrightarrow\ H_2.
```

The middle two arrows use actual proof writers by composition. The last uses formula variables for the eligible computation with adjacent squared-width rows. Putting a whole cubic row there fails the stated retreat charge. In particular, a finite reduction in which every sound custom function is constant cannot by itself recover the missing writer implication.

## An exact normal form for sweeping

Consider one nondeterministic machine with input parameter $m$ in binary, polynomial time and $`O(L(m)^3)`$ cells per work tape. It has $`p\le cL(m)`$ numbered write-only bit streams on one path, a sign for each, and an acceptance test. A step may emit one bit to a specified stream. The sign vector and count may be guessed once at the start. On a successful path concatenate the streams by increasing number, reversing the **bit order** on negative streams. Require the same syntax, polynomial index bound and squared name retreat on that concatenation. Failed paths or checks give $`\tau`$. All constants are fixed in the description. A supplied path gives its choices and may give its whole history. Use the same fixed branches. A fixed polynomial padding at each $m$ with checked canonical format suffices for path descriptions.

**Claim.** These machines and $W$ give the same writer requirement. In both directions a successful path or proof has an exact image computable in polynomial time, and every legal image comes from the simulated machine. Failure may be sent directly to the empty proof.

### From one checked path to sweeps

Choose a strictly increasing custom length $`N=(m+2)^D`$ large enough for a complete padded history, invertible from the binary length track. Check the endpoint type and all padding. Use the [adjacent-row test](../logic-proof-cubic/translation.md#finite-tests) with a constant-size block for each tape cell, head indicators, control, joint step choice, and a short tag with the emitted bit if present. Put the number and signs of streams in a header, checked against the computation. Rows have $`O(L(m)^3)`$ bits including padding. Verify one accepting computation with silent accepting padding.

Here is a direct implementation on one sweeping tape. Divide a row into $`L(m)`$ consecutive slices with boundaries between cells, each of size $`O(L(m)^2)`$. A dry forward scan for a slice checks that, away from the old scanned cells, that slice is copied in **every** adjacent pair. Retain the old slice, compare and replace it during the next row. In parallel scan all fields of every row. Check global form, unique head positions, read symbols, transition choice, new state and moves, old scanned cells' new contents, and exact output events. For a new row use the preceding positions to collect those new contents. All such information lives in the slices or a fixed number of counters and registers. Check initialization, bounds, accepting endpoint and no change in padding. Thus the unchanged cells across all slices and one specified joint step exhaust the test. Repeated scans read the very same rows and choices. This rules out joining individually possible transitions from unrelated histories.

After verification read just the events for each successive stream on its own forward or backward scan. Use fixed widths so the tag and bit are also recoverable backwards. Add full traversals to reach the required marker before each scan. The total including all positioning is $`O(L(m))`$. One dry concatenation checks the original host conditions on the resulting bit string. Repeat for output only on success. All failures can emit $`\tau`$ stationary. Reserve a sufficient outer clock and coefficients for the polynomial number of bits, work, names and every real sweep even on malformed inputs. Given a path, writing this proof is polynomial time. Thus this argument requires no ability of a sweeping head to store a cubic row.

### From sweeps to one checked path

Guess the terminal time, cell and the original immutable word one cell at a time in spatial order. Use the [incident lists and local simulation](direct.md#connecting-the-walk-to-the-chronological-computation) including sweep state, endmarker tests, host checks and parser. Use the original $`bL(m)`$ list bound per cut. The space is cubic, and successful paths describe genuine runs. No output prefix has to be stored.

Assign each step to its sweep, charging the first move in the new direction to the new sweep and any preceding pause to the old sweep. Stays without a preceding move belong to the initial forward sweep. For a given cell the steps charged to any one sweep form a single interval, possibly empty. The outgoing reversal step may therefore have a different stream from the preceding stays. Use a positive sign for rightward sweeps and a negative sign for leftward ones. In a rightward sweep place the bits from the cell in their true order. In a leftward sweep place them in **reverse** order. The latter operation needs no large buffer. Replay from the saved arrival state on that one cell symbol as often as necessary, taking the step indices in reverse order. The simulation is deterministic and the extra time polynomial. The final reversal of each negative stream restores both cell and within-cell order. Use empty streams at the end if needed. A supplied successful run determines the whole checked path.

This establishes the claim. It explains why a polynomial-size spatial certificate alone leaves a difficulty for $C$. It supplies a cubic-space checked path, but the chronological pieces in a cell can belong to many different local excursions across the whole input. The [direct bound](direct.md#lower-bound-with-many-independent-intervals) excludes any polynomial-size exact replacement by this normal form for all sound sources, even with different certificate layouts.

## A larger class covered by the writer hypothesis

On a legal custom computation call a name live at time $u$ if its token has completed by step $u$ and another occurrence completes strictly later. Use one incremental parser, with the terminal flush assigned to halt. Include the first and last step of the custom computation. For a consecutive interval $I$ of steps and a cut $e$ of the original proof let

```math
 U(e,I)=\bigcup_{\substack{u\in I\\[0pt]\text{step }u\text{ crosses }e}}\{\text{names live just after step }u\}.
```

Let $`C_{\mathrm{phase}}`$ consist of $C$ descriptions for which there exist fixed positive integers $p,d$ such that **every successful custom run** admits a partition into at most $`dL(m)`$ consecutive intervals, with

```math
 |U(e,I)|\le pL(m)^2
```

for every cut and every interval of that partition. The same partition works at all cuts of the run. There is no promised algorithm for class membership and no extra host check. Failed runs place no demands on this condition.

**Candidate theorem.**

```math
 P(W)\quad\Longleftrightarrow\quad P(C_{\mathrm{phase}}).
```

Every successful sweeping run qualifies using its sweeps, because an individual live set lies in the current name window. A simulated violation returning by stationary timeout is a failed run. This proves the implication to the left. The [earlier single-union condition](../logic-proof-cubic/translation.md#a-precise-partial-converse) allows just one interval and is also included. The new test permits arbitrarily many local turns as well as disjoint windows at the same cut in different intervals.

### Obtaining the intervals

On a supplied successful proof compute the whole run and annotate actual last uses. For each successive start extend to the longest prefix that still satisfies the bound at every cut. The test is hereditary under shortening, since liveness is defined on the **whole run**. The greedy endpoints reach at least as far as any feasible endpoints after the same number of intervals. Indeed if the preceding greedy endpoint already reaches the next proposed endpoint there is nothing to prove. Otherwise shortening the next proposed interval to the new start gives a feasible choice. Reject if even a singleton fails or if too many intervals are needed. This is polynomial time for each fixed description. A zero-step halt cannot print a legal nonempty custom formula. A fallback still has an exact image via the empty proof.

### Producing a different tautology

Fix $A,p,d$. Make one checked-path machine of the normal form. Its successful outputs on an accepted run with $`A(1x)=\neg F`$ will be of the form $`\Phi=\neg D`$ satisfying

```math
 D\ \text{has a satisfying assignment}\quad\Longleftrightarrow\quad F\ \text{has a satisfying assignment}. \qquad (1)
```

It uses no satisfying assignment as part of the path. In particular (1) holds even for an unsound source description.

1. Guess the consecutive nonempty intervals and the **post-step configurations at their boundaries**, augmented by liveness. Verify the original proof, computation and parser at the original constants by the same spatial lists as above, allowing all $C$ movements. Use the [three-status test](../logic-proof-cubic/translation.md#check-the-original-run-in-order-of-proof-cells) from the single-union construction. A name enters unseen, and on use must be unseen or live. Guess live or finished after that use. Reject an outstanding live promise at eviction or end, and reject a later occurrence after a finish. The name rule prevents reentry. These checks characterize actual liveness. Match the boundary guesses at the indicated times during the local simulations. Store all boundary configurations, including parser windows, with $`O(L(m)^3)`$ bits. Time and position identify the ends uniquely.
2. At each incident cut impose the proposed union test independently per interval on its list of crossings, **including** a crossing on an interval's last step. Store the statuses by window offsets. To work on one interval at a time, make a sorted dictionary of its distinct live names at each of the two incident cuts. Each dictionary has at most $`pL(m)^2`$ entries with $`O(L(m))`$ bits per name. Stop on overflow. Names need not be stored as separate full indices for all intervals at once.
3. Allocate one positive stream per interval. Work through cells from left to right. At a cell process all intervals successively using the saved lists. Split each visit at interval endpoints. Keep just its nonempty pieces of real steps. Generate in the corresponding stream the constraints below for all pieces in this cell, in increasing time order within the cell. An incoming crossing on a halting move creates no further piece. Evaluate any final flush on the last real step, using its post-state. Costs for the original move and its target cell have already been checked, even if no subsequent step reads that cell.

### Wires in the printed formula

Call the vector of live values, partial clause disjunction and conjunction of completed clauses the truth data. Its initial flags are false and true. Syntax, signs and the positions of live slots are fixed by the checked path. The actual truth data are **variables** of $D$.

- **Inside an interval.** For each spatial cut provide one slot per dictionary name and one pair of flags per crossing. Incidences of a live name at that cut within the interval use the same slot. For a crossing followed by a step of the same interval connect the departing piece and arriving piece to this common crossing interface. This works for either direction. An exterior list is empty. A crossing ending an interval uses the temporal connection below instead. Its inclusion in the union test is conservative.
- **Between intervals.** Carry two additional vectors throughout each stream, its chronological initial and final truth data. Copy them from the first spatial cell through the last, including empty cells. At the unique piece starting the interval bind its initial data to the first vector. At the unique piece ending it bind its result to the second vector. At the join of consecutive **streams** equate the previous final vector to the next initial vector in the checked common window order. This rule also handles a stay on a temporal boundary and a last movement into a different cell. Initialize the first vector of the first stream, and require a true conjunction after completion of the last stream.
- **Inside a piece.** Bind its input data by the applicable rule. At an occurrence use the live bit or create a fresh free bit on a first use. Update the disjunction with its signed value and keep that bit until its last use. Copy untouched live values. At a clause boundary conjoin its truth to the accumulated flag and reset the disjunction. Bind the resulting data to the outgoing interface or endpoint. Use ordinary constant-size CNF truth tables, units for fixed values and two implications per copy.

There are $`O(L(m)^2)`$ simultaneously needed wires in the **printed order**. During one cell keep both cut interfaces, both temporal vectors, the current truth data and a constant number of temporary windows. Copy still-needed wires, including the shared cut on a change of cell, through fresh consecutive rows of fixed width $`B=O_{A,p,d}(L(m)^2)`$. Use one row per elementary update with clauses involving only consecutive rows. On stream boundaries copy the chronological endpoint from the preceding last row. Give every stream a first and a last row even if its first or last spatial cells have no steps. Emit the outer syntax only once and use a tautological clause if necessary.

In particular the path machine can number variables *before* the streams are concatenated. Choose a common polynomial row bound per stream, keep one row counter per stream, and pad to the fixed row count at that stream's end by copying the final vector and using dummy tautological clauses. Reserve disjoint consecutive ranges by stream number. The previous stream's last row therefore has a known address even when producing the next stream's first cell. Use the same fixed slot conventions at temporal joins. The largest retreat is less than $2B$. The index and time bounds are polynomial with explicit loops for every bit, copy and clause. Headers, two lists and all row counters fit cubic work, with only a constant number of dictionaries and working windows at once. If a late test fails there is no accepting path for that guess. The sweeping implementation checks one path globally before releasing bits.

Given a satisfying assignment of $F$, evaluate the flags in original time order. Use the same assigned bit at every occurrence and all aliases of that name. This satisfies $D$. Conversely a solution of $D$ threads values and flags through **every** successive step of the unique original computation by one of the internal, spatial or temporal connections above. Between first and last occurrences the bit is live and copied at each boundary. Thus the literals use a single original assignment and the terminal conjunction proves that it satisfies $F$. These directions prove (1). Aliasing within an interval is safe because the chronological equalities would already force it. Even wrong constants $p,d$ can only lose runs. For every sound $A$ the auxiliary sweeping producer is globally sound.

### Release and time

Suppose $P(W)$ with unrestricted target $V$. Define one new target on self-delimited custom frames holding $A,p,d,x,y$ and unary fuel. Retain the fixed common and empty branches. Simulate the original fully filtered run, including all charges. On success compute the greedy partition, lists, canonical path and **exact** associated $`\Phi`$. Use fixed printing and indexing conventions throughout. Require a complete successful construction and $`V(y)=\Phi`$. Only then release the original string. Cap the whole computation, including parsing, simulation, comparison and output, using a fixed universal interpreter and the fuel. Return $`\tau`$ on any failure. This is one polynomial-time system on arbitrary frames. The common branch gives surjectivity. Even a malicious description has to pass the comparison on this run, so soundness follows from (1).

For each globally sound source in $`C_{\mathrm{phase}}`$, fix sufficient constants and apply the writer promised for its one sound sweeping producer. On a supplied valid custom proof, build the actual path and its swept history, use that writer to obtain $y$, and measure sufficient time for the frame computation. A unary simulation budget for the body suffices, with ordinary polynomial overhead for the interpreter and reading the fuel. On a failed custom computation send the empty proof. Copy the other branches. This takes polynomial time per fixed source, constants and writer, and gives the exact original bit string in every case. It proves the remaining implication.

### How much this covers

The source giving the [sharp direct lower bound](direct.md#lower-bound-with-many-independent-intervals) uses only logarithmically many selector names and one data variable. The increasing tail adds at most one live name at a time and may be printed stationary. One interval suffices even with data-dependent turns. A simpler unrestricted target could just check the diagonal template and the supplied labels for this particular source.

One can also combine the two effects in one computation. After the diagonal groups, use $`L(m)`$ complete traversals. During each traversal introduce $`L(m)^2`$ fresh names by tautological clauses before crossing the central cut and repeat them afterwards. Start from the right marker, reached by one extra forward continuation. Keep the increasing tail last. All costs fit after enlarging fixed coefficients. Use one interval for the original groups and one per traversal. Now the single-union bound fails at the central cut and the original local turns rule out a sweeping **run**. Even the direct lower bound persists. The template monitor can check the inserted deterministic clauses with logarithmic counters, and the same grouped splice applies. Thus the transfer handles sources exhibiting both effects simultaneously.
