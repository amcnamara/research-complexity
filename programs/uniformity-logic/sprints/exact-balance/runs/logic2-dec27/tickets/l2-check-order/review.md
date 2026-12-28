# CHECK of the joint row preorder

**Confirmed under realization for the specified physical scans and one-isolate compiler.** I reviewed [the stated result](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md) at `e5b39d74baa9a397620453f1ced43debacbb5b2b`. All nine paths in the pin, including the result record, were read by `git show` and checked against their SHA-256 digests.

| Claim | Verdict |
| --- | --- |
| Feasibility for some inventory implies a balanced graph at this same size | Confirmed. A measured clock fixes an individual time. Ordered decisions suffice to force a single accepting history. |
| A balanced graph supplies feasible laws | Confirmed at every level. Restrict the genuine order and use that graph's actual counts. |
| Effective level $`k=\min(n,C(j+1))`$ | Confirmed for simultaneous named centres. Measurements of time are shared within a row and discarded between steps. |

This gives no conclusion that the particular input inventory is attained, that the joint distributions come from one global law, or that a decision can be made within any specified time.

## Scope and exposure

Use $`j\ge1`$ with binary expansion $`1y`$, $`S(j)=2j+4+(j+2)^d`$, $`s=S(j)`$, $`n=2cs^2`$ and $`R=10c(W+5)`$. The [clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) and [physical table passes](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) are part of the hypotheses, including one joint instruction per tick, the mandatory first mark, timer reserve and hold. The simulated table uses unary fields, one-sided tapes, initial acceptance and the inclusive deadline. A failed parse cannot accept. The local argument uses the actual compiler rules in addition to the assumed image of the balance spectrum.

Take restriction-consistent laws on jointly named induced closed balls, including edges between boundary vertices. At each positive tuple a single simple subcubic extension must realize its balls on the prescribed names, with sole isolate one and exactly the observed names in the first half winning among queried centres. Only queried votes are prescribed. The extension need not supply the order. The additional data form a total preorder on **queried checked roots**. The $Y$ roots tie at the bottom and precede all others. Horizontal steps tie. Vertical steps advance with no observed class in between or enter $Y$ from a maximum. Use the stipulated forward and inverse tie and order conditions. All observations, including comparisons, restrict together. Under every positive conditioning $E$ on at most $`k-1`$ names, including the empty one, require the same nonnegative integer vector of total $n$ for unannotated unlabelled types,

```math
 \sum_{x=1}^n \Pr(T_x=T\mid E)=h_T .
```

Previously queried names count too. In particular a refinement by a comparison still has these totals.

I froze the adverse test and prior exposure on 28 December 2026 at 04:19:34 UTC, before obtaining the pin at 04:20:18 UTC. I had checked the [numerical-axis claim](https://github.com/amcnamara/research-complexity/blob/833f29d103c868b50206df09dcf7b3fc73b9a911/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis/review.md) and its inputs, including the named upper argument, the lower construction for scans, compiler and clock. I also had exposure to related program results and earlier searches. I did not recall reviewing this preorder argument. The overlap is substantial. I challenged it with changing conditional ranks, split classes and repeated removal of time readings. My independent checks use a weighted prefix, a scalar timer change and a matrix of individual decision times.

## What a comparison determines

**Local rules.** I used the [slot incidence argument](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) and the [shortened corner tail](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). A root and a slot agree on ownership in their two-name law by common extension and disjointness. Summing over names, with $M$ roots, $D$ corners, $u$ uncovered nonisolates and $f$ missed eligible votes in expectation, gives

```math
 1+2cM-D+u=n,\qquad 1+cM-D-f=n/2,\qquad D+u+2f=1 .
```

Each total is integral by the original types. Thus $`f=0`$ and $`D=1`$, since $`D=0`$ would force $`2c`$ to divide two while the compiler has $`c\gt1`$. Hence $`u=0`$ and $`M=s^2`$. A queried first eligible tail of a checked cell certifies its [rule tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero). Ownership, eligibility, local ports and their terminal tests fit inside the stated radius. The unique isolate fixes the global guard. In particular this argument tests a tail when needed, without requiring an extension to vote correctly at unseen names.

**Sum at a fixed comparison.** Let brackets sum conditional masses over checked root names. Expand a move with its two names and their incidence indicator. Summing on either name gives the same mass by the inverse join. Any extra path is read by deterministic requests, whose branch probabilities are the corresponding joint tuple masses. Thus transport is valid in the presence of a fixed external transcript, even if its names recur in the path.

Write $`h,v`$ for the horizontal and vertical moves and $`P,N,Z`$ for positive, negative and zero sign indicators. The [sign tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) give $`P(hx)-P(x)=Z(x)-X(hx)`$ and $`N(vx)-N(x)=Z(x)-Y(vx)`$, including the cut endpoints. Thus $`[X]=[Y]=[Z]=w`$, fixed by the types. For any retained checked root $a$, the critical [cut identity](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#cancel-up-to-an-observed-row) is

```math
 {\bf1}_{vx\preceq a}={\bf1}_{x\prec a}+Y(vx).
```

On a wrap the source cannot precede $a$. On any other step the equality uses immediacy, including when $a$ ties an endpoint. Subtract the weak source prefix and sum, first without a weight, then weighted by the invariant flag $X$. The tied mass is $w$ and its first-column mass is $`[XY]=1`$. This works with no initially retained flag. Sum over tied pairs with the second root in the first column. Conditioning on the first root gives $`s^2`$ and conditioning on the second gives $`w^2`$. Hence $`w=s`$.

The same subtraction for a tape head leaves its unit initial mass. Each arrival away from $Y$ in the weak prefix corresponds to exactly one departure in the strict prefix. All possible senders to the same site must be in the same uncut segment with that site's predecessor and agree on the direction. A horizontal displacement preserves the tie. Every source in the strict prefix has a legal destination. Thus each tape has conditional head mass one in the tied class. Unit mass also holds at the last column by horizontal transport. A fixed positive representative uses the entire unit. Conversely, summing over possible representatives restores the original law because the normalization holds after conditioning on the term being tested.

**Hidden rows and gaps.** For a bad event absent at $Y$ and inherited backwards on nonwrap edges, retain its full witness at $a$. Its destination mass through $a$ is bounded above by its source mass strictly below $a$. The former equals the weak source mass by transport. The retained witness contributes at least one to the difference. This contradiction applies to tests on the first column alone as well as to tests with bounded auxiliary paths.

A retained return from the corner after $l$ positive vertical steps with no intervening wrap exhausts the first column. Every additional first-column root must tie one of those $l$ positions by the endpoint and immediacy conditions, and their unit masses then give $`s=l`$. A short return elsewhere transfers to that column by following the tied representative, with the forward and inverse rules. Thus for $`s\ge64`$ at least one direction supplies a strip of $`L=2\lceil\log_2(6s+1)\rceil`$ uncut vertical steps, since $`2L\lt s`$. Test forward first and reverse if necessary. All roots tied to a common reference use the same direction.

The [strip comparison](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue) now needs only the tied mass, the two endpoints, inverse moves and commuting diamonds. I checked it with my [integer drift bound](https://github.com/amcnamara/research-complexity/blob/833f29d103c868b50206df09dcf7b3fc73b9a911/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis/bounds.md#one-row-with-a-retained-transcript). For any invariant disagreement away from the cut, fix its multiplier word. The phase advances by one to six modulo an integer greater than $`6s`$. A retained modular loss would alone exceed the total possible increment. Without a loss, transport of a positive increment is impossible. This excludes a separate component carrying a different tag or word. For the whole tied row, translate the first phase to zero and charge the cut separately. The same loss bound excludes uncut wraps, and summing the changes of integer prefix indicators excludes overlapping intervals. Uncut neighbours are immediate in the resulting order. Comparison with a fixed reference has the same changes along the row as comparison with its vertical image on the next row. The predicates agree at the first column. A least supported disagreement would have a smaller predecessor, impossible. Each test uses only a bounded number of strips per selected root.

## Reading a time

Set $`J=j+2`$. There is no return during the first $J$ vertical steps from the corner because $`J\lt s`$. The same length of horizontal prefix from the first column is available. An earlier return would give a fixed closed list. Its complement in the tied row is invariant, avoids the cut and has positive mass by the row count, contradicting the drift argument. With two adjacent horizontal prefixes retained, each commuting diamond can be tested separately.

Retain a positive first-column path through source $`j+1`$. If End has not occurred, [the clipped timer calculation](measured.md#pricing-a-late-guess) forces at least $`(j+3)^d`$ running ticks, exceeding $`s-1`$. If End is at source $`g+1`$ with $`1\le g\le j`$, the earlier named sources force Begin and exactly $g$ marks. Each later source can be tested using the [projection](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md#a-short-guess-supplies-a-readable-clock) through column $`g+1`$. Return moves left $g$ times. Start stays at zero. A signalled timer advances one place towards the other delimiter, or stays and reverses there, relaying on that same tick. Its distance travelled from its current departure end is a digit in base $`g+2`$. Unsignalled timers hold. The first timer is least significant. The digits continue through answer storage and the hold.

Initialization and preservation on each nonwrap edge imply this projection everywhere by the retained violation argument. It includes the final relay and the forced halt. A missing required instruction makes a positive comparison impossible. The measured index $`\tau`$ on first-column roots is the known setup time, then the return or Start time from head position, then $`2g+3`$ plus the digit value. The last index is $`S(g)-1`$. Its increment is one except for the reset to zero. Summation gives $`0=s-S(g)`$, so $`g=j`$.

Each index has unit first-column mass by transport from the corner. An independent [weighted prefix identity](measured.md#recovering-the-strict-prefix-from-one-reading) gives the exact strict-prefix mass after reading one index. Two different measured representatives in observed order have indices separated by at least one. This is enough to compare the last entry of a list to a new proposed endpoint. The proof never fixes the expected rank of an unmeasured name. The [two relabellings](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank) explain why that shortcut fails. Repeated finite coloured block shapes can be aligned with identical names in the two copies, preserving the winning classes and histogram. A separate first-column name placed in between distinguishes the two starts.

## Sharing one time reading through a tape step

I checked [the transfer](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md) against the [marker lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md) and [motion identities](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md). Keep the same external observations on both sides of the step. In any tuple sum at time $t$, insert one first-column representative with its measured index $t$ and tie every selected root to that representative. For a transition insert its successor and read both. Conditioning on any one summand still gives the unit normalizations above. The reference can be removed after summation. A repeated name uses its existing answer. In particular the order on a large marker tuple does not require one horizontal time prefix per marker.

For precision, let $B$ be the persistent transcript described below. At each time compare with a single genuine computation prefix. Use two stacks per tape, ordered away from the head. At total conditioning size at most $A$ including $B$, length and nonblank mass must agree with the comparison. At size at most $a$ require agreement also for

```math
 M_\ell(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{\ell},\qquad 0\le\ell\le m ,
```

where $N$ is the comparison marker count. The features are one, a letter indicator and the number of all nearer positions. Count a marker pivot and $`\ell`$ ordered distinct farther markers with factor $`1/\ell!`$. For the position test include a nearer position. Initially both stacks have no markers and their lengths are zero and $`s-1`$ by the head and row masses. Initialization fixes all reads.

* A disputed top can be retained with its neighbour and one measured representative. Retain up to $`\min(m,N)`$ nearest supported markers successively. At each choice extremize the horizontal key under the readings retained so far. Restriction prevents a new intervening marker later. At prefix pivot $i$, after fixing any nearer cell, exactly $`i+1`$ markers are nonfarther. A nearer marker already counts among those. Successive available masses for farther choices start at $`N-1-i`$ and drop by one per choice. The unit representative remains normalized after each refinement. Thus the prefix contributions have exactly the displayed binomial weights. Other pivots exclude the prefix and themselves. The resulting tail bound is $`s^2\binom{N-1-m}{\ell}`$ when $`N\gt m`$ on either comparison. A wrong top separates the first letter or position feature by at least one. If $`0\lt N\le m`$, degree $`N-1`$ detects this, and zero mass handles $`N=0`$. Otherwise the [earlier coefficient estimate](https://github.com/amcnamara/research-complexity/blob/833f29d103c868b50206df09dcf7b3fc73b9a911/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis/bounds.md#a-real-coefficient-bound-for-the-top-read) excludes the discrepancy above the effective threshold.
* With an action fixed, reindex selected positions by their vertical images. The two named incidences implement inverse changes of variables, and joint restriction recovers each margin. Include the head, its destination and both row references. A stay leaves both stacks unchanged. A move pops the now forced top on one side and pushes the written symbol on the other. First transport length and nonblank mass through $A$. Going from the shorter to the longer stack adds $`f_*\binom N\ell`$ for constant or letter features, with zero for a blank extra position. For the position feature it adds the **shorter** $`M_\ell(1)`$, including on a blank push. On a pop obtain that shorter constant moment first. The same larger count limit pays for the farther choices. This recovers the moments through $a$.

A positive tag can be checked against each head separately because its indexed action is common across the tied row. The statement propagated between steps quantifies over all external conditionings through the same two limits. The temporary witnesses to a wrong top are discarded. Thus long waits do not consume the observation budget at every tick. This induction only needs the next action to be fixed when the step is taken.

## Why the decision list suffices

Use the [specified selection passes](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Mark the first-column source of each post-guess tick whose state and read tuple admit more than one indexed instruction before boundary tests. Both selection and skipping count. They are distinguishable in the joint tag. There is no choice in deterministic validation, updates, timing or hold. With $`y=P(e)P(w)1^u`$, $`P(z)=1^{|z|}0z`$, a genuine prefix including a currently enabled decision has at most

```math
 |e|2^u\le 2^{2|e|+2|w|+2+u}=2^{|y|}\le j
```

such decisions. There are at most $`2^u`$ passes, including any final failed pass. Each offers every record at most once and charges duplicate rows separately. Invalid frames have none. This bound applies initially only to actual computations.

**Independent check by individual time laws.** Fix the setup transcript and an increasing list of $q$ marked names $`z_i`$ with their tags. Include either a later marked cut with measured time $r$ or take $`r=s`$ with no extra name. Assume the list exhausts marks strictly before that cut in supported extensions. Let $B$ contain just these retained data. Form

```math
 p_{it}=\Pr(\tau(z_i)=t\mid B),\qquad
 b_i=\min\{t:p_{it}\gt0\},\qquad 0\le i\lt q,\quad 0\le t\lt r .
```

Every row sums to one by extending to its own reading, which always gives a time before the cut. If $`i\lt l`$, extend a reading at $`b_l`$ also to $`z_i`$. Its time is strictly smaller, so $`b_i\lt b_l`$. The two experiments suffice. The matrix need not have a joint time assignment.

Induct in time. Suppose all entries with $`b_i\lt t`$ have already used their whole unit at $`b_i`$ and the genuine prefix through the preceding tick is forced. At a quiet tick the column is zero. At a compulsory decision the column sums to one. Indeed the measured first-column mass at time $t$ is one, every such representative has a mark by the forced state and reads, and by exhaustion all are listed. The contribution of name $`z_i`$ to that sum is precisely $`p_{it}`$ by restriction with $B$. This equality is the step that rules out an unobserved extra choice.

Any positive entry at $t$ must have $`b_i=t`$, since an earlier row of the matrix has spent its unit and a later first hit is impossible. There can be only one such $i$. Its column therefore fixes the entire unit and its indexed tag prescribes the one action needed for the tape induction. This proves both the actual prefix and the mass assertion at the next tick. At the cut all $q$ entries have occurred in order. [DecisionMass.lean](DecisionMass.lean) verifies this argument from the individual probability rows, the pair extension for first hits and the stated simulation step. In the parent's [support argument](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md#an-exhaustive-list-up-to-a-cut), extending any proposed hit alongside a compulsory time plays the same role as spending the unit.

**Exhaustion is justified.** If $`j+1`$ different marked names could occur together with the fixed setup path, minimize the measured time of their last one over all such lists and answers. The minimum exists by finite support. Keep one witness. A new mark strictly before this cut would join the earlier $j$ names to give a new list of $`j+1`$. Adjoin a reading only at its latest name, retaining the old cut for the comparison. After restriction the new endpoint is still supported and strictly earlier, a contradiction. The earlier list is therefore exhaustive. Its genuine prefix has $j$ decisions, and the retained cut gives an enabled next decision in that very state with those very reads. This violates the genuine bound. There was no appeal to a bound on local marks before proving exhaustion.

A longest list with the fixed setup now has at most $j$ entries and is exhaustive to $s$, including when empty. The forced accepting stop is the last source with no extra transition. The [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) then provides one balanced graph with exactly $`2cs^2`$ vertices from that $`s-1`$ transition history.

## Reverse direction and effective constant

The [balanced square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#after-balance-there-is-exactly-one-square) has one isolate and side $s$. Assign name one to the isolate, the rest of the first half to the other winners, and the remaining names to the losers. The actual row order restricted to queried checked roots has the required ties and first class. Consecutive steps admit no intermediate class, a wrap starts at the maximum and the inverse comparisons also hold. Restrict this graph as a point law. All observed boundary edges are included, each tuple has the same graph extension, and its actual integer histogram works after every positive conditioning.

For the forward direction set

```math
 \begin{aligned}
 t_*&=\lceil\log_2(j+2)\rceil,\quad m=\lceil(j+1)/t_*\rceil,\quad L=2\lceil\log_2(6s+1)\rceil,\\[0pt]
 D_*&=j+3+(m+20)(L+1),\qquad a=10^5D_*,\qquad A=3a .
 \end{aligned}
```

The persistent data cost at most $`j+2`$ initial names, $`j+1`$ marked names and $`J+1`$ names for one optional endpoint reading. This is below $`4(J+1)`$. A pair of additional readings can test a new endpoint or a pair of first hits. For a wrong top retain the time, head, prefix and strips within $`20(J+1)+(m+20)(L+1)`$ further names. After selecting the row direction once, only that strip per prefix marker need persist. The same extra allowance over $a$ covers any moment term before using counts through $A$. At $A$ the full comparison allowance is bounded by

```math
 20(J+1)+2000(3m+40)(L+1)\le6000D_*\lt 10a-A .
```

This includes both trial strip directions, the vertical images, short returns and an extra disputed comparison. A local tail, a diamond or a specific order discrepancy can be tested one at a time with the relevant paths retained. Thus the last count conditioning has room for another queried name. There is no factor of $j$ multiplying the cost of reading one time.

The [actual marker estimate](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers) uses two reused configuration buffers with at most $`|y|`$ simulated tapes, $`|y|+2^u+2`$ slots per tape, fields of width $`O(|y|+2)`$, a finite record list and scratch, and unary intervals. On genuine prefixes this gives $`N\le K(j+1)(1+\log_2(j+2))^6`$ per tape for a fixed effective $K$, including failed parses and holds. The [effective cutoff](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff) applies unchanged. A time bound alone would not supply that marker estimate.

Beyond this cutoff take $`t_*\ge4`$, $`s\ge64`$, so $`(j+1)/t_*\ge2`$. Then $`m+20\le21(j+1)/t_*`$, $`L+1\le(11+2d)t_*`$ and $`j+3\le2(j+1)`$. Hence $`10a\le C_0(j+1)`$ for $`C_0=10^6(2+21(11+2d))`$. Raise $`C_0`$ to cover $`\lceil n/(j+1)\rceil`$ for each of the finitely many earlier schedules. Whenever $`k=n`$ a positive full tuple already has a balanced extension. This verifies the claimed effective $C$. The inequality excluding a late guess needs only $`d\ge2`$. For the rest of the proof I used the actual implementation with the strict timer reserve, including buffer reuse and the hold after answer storage.

## Controls, comparison and limits

[The finite tests](controls.py) checked 1,785 successor and anchor triples, including the wrap. All 3,060 artificially skipped intermediate anchors violated the weighted edge identity. In a two-block order test a hidden starting rank of mean $`15/2`$ refines to four or eleven under one extra comparison. The clipped timer tests covered 1,260 position, direction and signal cases, including 35 returns into the prefix and 140 strictly slack inequalities. In 24 small clock examples over 28,712 ticks the projected digits agreed with elapsed time at every source and each example had exactly one final relay.

For the list test each row put two half-units on times, allowing both at one time. I used at least as many times as names. Over 14,725 matrices on up to three names and six times, 97 had strictly increasing first hits and all column masses zero or one. All 97 were deterministic. Keeping the column bound of one, there were 560 split cases with integral column masses once strict first-hit order was dropped and 911 with ordered first hits once fractional column masses were allowed. For example, two identical rows $`(1/2,1/2)`$ defeat the first relaxation and a single such row defeats the second. These are controls for the matrix inference only. They make no claim of graph feasibility.

I replayed both pinned Lean files, [OrderCut](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/OrderCut.lean) and [Decisions](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/Decisions.lean), from the specified bytes. Their seven declarations and the nine independent declarations in [Measured.lean](Measured.lean) and [DecisionMass.lean](DecisionMass.lean) passed with trust zero and warnings as errors on Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The graph interpretation, projection and physical scan semantics, conditional marker argument, realization of the induction hypotheses and observation counts remain hand proofs. The earlier numerical-axis verification is a dependency with its own stated limits.

I checked [Dantchev, Ghani and Martin, v1, equations (1)–(4) and Theorem 9](https://arxiv.org/pdf/1911.00403v1#page=9). Their least number principle uses an exact predecessor witness sum on a fixed domain. The cancellation here uses inverse moves on observed roots and must establish tied masses and clock transport. [Karlin, Mathieu and Nguyen, v1, Theorem 13 and equation (5)](https://arxiv.org/pdf/1007.1283v1#page=7) give a Lasserre decomposition with a moment vanishing hypothesis. The ordered list calculation uses local probability laws and derives its support bound by a least measured endpoint. It gives no convex decomposition of all observations.

I searched the program, historical, semantic and formal indexes for ordered decisions, conditional ranks, the least number principle, cardinality decomposition and finite sums. I sampled references and citing records under both preprints and the [LATIN](https://doi.org/10.1007/978-3-030-61792-9_27) and [knapsack](https://doi.org/10.1007/978-3-642-20807-2_24) publication identifiers. The local snapshots were S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref links of July 2026 and arXiv 316 through 25 December. Local history and DOI vectors were stale. The first publication lookup missed locally and the indexed reference lists were empty. I checked the primary preprint statements separately. Edition coverage and priority remain open.

**Decision.** Retain the preorder implication for existence at the specified size. For any proposed weakening of the comparisons, first test the weak target prefix identity on an intervening observed root. The proof uses it both before time recovery and after a time is measured. The realization of a particular inventory and the optimal number of simultaneous observations remain separate questions.

## Replay

```sh
set -eo pipefail
rev=e5b39d74baa9a397620453f1ced43debacbb5b2b
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for f in OrderCut Decisions; do
    git show "$rev:$src/$f.lean" | "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin
  done
)
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for f in Measured DecisionMass; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/$f.lean"
  done
)
python3 -B "$here/controls.py"
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
