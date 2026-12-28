# CHECK of one supplied axis for the universal scans

**Confirmed for the specified physical scans and one-isolate compiler.** I checked [the parent](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/result.md) at `c3cbdc31bc434b6cc7608837e7024dba3833d10b` under the realization obligation.

| Implication | Verdict |
| --- | --- |
| Row feasibility for some inventory implies balance at the same size | Yes at $`k=\min(n,C(j+1))`$ with an effective constant. The time labels synchronize the computation. The missing spatial order can be compared locally. |
| Balance implies row feasibility | Yes. The genuine labelled square gives point laws at every level with its own inventory. |
| Column feasibility on rejected schedules | Yes through $`\lfloor\eta s\rfloor`$ for every sufficiently large rejected schedule, for an effective positive constant. The earlier name assignments already fix the column of each root. |

This concerns simultaneous names only. The conclusion certifies neither a specific inventory nor a coupling of the proposed laws. No time bound for deciding the size follows.

## Exact scope and prior exposure

Use $`s=2j+4+(j+2)^d`$, $`n=2cs^2`$ and $`R=10c(W+5)`$. The observations are jointly named induced closed balls retaining edges between boundary vertices, with a residue only at a queried checked root. The row residue is preserved on observed horizontal steps, increases by one modulo $s$ on observed vertical steps and vanishes exactly at $Y$. Interchange the directions and use $X$ for columns. Include residues in every restriction and conditioning. The type vector counts only unannotated, unlabelled types. Each positive tuple needs a single simple subcubic extension on the same names with sole isolate one, in which the queried winners are exactly the queried names in the first half. Neither unseen votes nor unseen annotations are prescribed there. For one fixed nonnegative integer vector of total $n$ the equation is

```math
 \sum_{v=1}^n \Pr(T_v=T\mid E)=h_T .
```

It holds for each type $T$ and every positive annotated tuple $E$ on at most $`k-1`$ names, including the empty tuple. Already queried names remain in the sum.

I froze the test and disclosure on 28 December 2026 at 03:59:58 UTC and pinned at 04:00:27 UTC. All seven pinned paths were read by `git show` and their SHA-256 digests verified. I had reviewed the earlier [named-ball upper argument](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/review.md), [scan lower bound](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/review.md), compiler and CLOCK arguments. I had also worked on the census, bit and shell comparisons. This is substantial prior exposure to the ingredients. Incidental exposure through earlier searches is possible.

I tried duplicate row cycles, incompatible order comparisons, a wrong top after popping, a guess with a longer wait, and conditioning across changed column joins. The [independent bounds](bounds.md) use ordinary integer drift and a real coefficient calculation. I also tested the marker counts in a local example with no global law on the names.

## Recovering what the row number does not supply

**Local tests.** I used [the named counting argument](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) and [the modified cell tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). The radius covers the owner, slot, neighbour geometry and the eligible ballot, including the extra layer for terminal tests. The isolate and nonadjacent nonisolates required by the global guards are supplied by the unique isolate and the large number of nonisolates in a subcubic graph. A checked cell is determined by any of its slots and intersecting checked cells agree. For each slot the root's claim and the slot's ownership agree in the two-name law by a common extension.

Write $b$ for root mass, $D$ for corner mass, $u$ for uncovered nonisolate mass and $f$ for missed eligible votes. Summing those incidences gives

```math
 n=1+2cb-D+u,\qquad n/2=1+cb-D-f,\qquad D+u+2f=1 .
```

These quantities are sums over the original types and hence integral. Thus $`f=0`$. The case $`D=0,u=1`$ would make $`2c`$ divide two, impossible here. So $`D=1,u=0,b=s^2`$. They stay fixed after allowed conditioning. Querying a root's first eligible tail therefore certifies the [whole local rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) in the joint observation. This includes checked destinations, inverse joins and commutation. This step uses the observation budget for a tail when needed. It does not assume a successful vote at an unobserved name in a chosen extension.

**Transport.** Fix any positive transcript with the comparison slack below. On a deterministic adaptive branch the requests are fixed by earlier answers, so its mass is exactly the joint mass of the resulting tuple. Repeated names add no independent factor. For a local observable sum over a source name and destination name with the step indicator. Inverse joins let one sum first on either side. This preserves conditional sums horizontally and transports row $y$ to $`y+1`$ vertically. A sum on row $y$ means summing over all possible names with the indicator for being a checked root carrying that residue.

Consequently each row has mass $s$. First-column mass is one at row zero by the corner count and stays one by vertical invariance of $X$. Last-column mass is also one by horizontal reindexing. Each tape has head mass one initially. Before the last row each head sends exactly one arrival. All possible senders to a given destination see the same indexed move, since legal sends stay within the uncut segment containing its predecessor column. Hence at most one can send, and the arrival rule requires precisely the next head bit. This proves mass one on the next row at the same external conditioning. We have derived these masses without adding annotated coordinates to the inventory.

For a class of conditional mass one, fixing an actual occurrence excludes any other distinct occurrence. To use it in a sum, adjoin a representative by summing its indicator over names. The sum is one after conditioning on the term's readings. This permits removing the auxiliary reading again. Different classes may use the same name.

**Ordering.** In [the strip comparison](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md) the $`L=2\lceil\log_2(6s+1)\rceil`$ vertical steps fit on one side of the given row without a vertical cut for $`s\ge64`$. Reverse the path if necessary, evaluating its equations in increasing order. An initially uncut horizontal edge remains uncut throughout the strip by preservation of $X$. Commuting diamonds make the multiplier word constant across that comparison.

For the successive pairs $`(p_i,q_i)`$ multiply each digit equation by $`\prod_{a\lt i}q_a\prod_{a\gt i}p_a`$. The internal digits cancel, leaving increment $`P D_0-Q D_L`$ in the weighted left carries for $`P=\prod_i p_i`$, $`Q=\prod_i q_i`$. The products are coprime powers of two and three. Reducing modulo the larger product and dividing by the signed coefficient of the surviving digit gives an increment in $`[1,6]`$. The modulus is at least $`2^{L/2}\gt6s`$.

I checked both uses of this comparison by [retaining a supposed violation](bounds.md#one-row-with-a-retained-transcript). First, an uncut invariant field such as the tag or multiplier word must agree with its value at the first column, even on a putative separate component. Second, after translating the first phase to zero, the digit intervals are disjoint in any joint observation and an uncut neighbour is immediate. The parent's cyclic coverage proof also works. In its two-region case, total coverage below the modulus forces the smaller plateau below one and the larger below two under every allowed refinement. The zero-endpoint case is excluded by retaining the first interval.

Comparing two rows takes only one further predecessor at a putative least supported disagreement. The two predicates of being before corresponding reference roots have the same changes along an edge and agree at the first column. This transports order vertically, including when one of the roots is itself first or last. The keys need not provide a global list of columns.

## Forcing a top and carrying a tape one row

Use the two sides ordered away from the head, excluding the head itself. Call each side a stack. Mark all symbols other than the chosen background. For a deterministic stack with $N$ markers, use the three kinds of feature from [the reading argument](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md). They are one, a specified marker-letter indicator, and the number of physical positions strictly nearer than the pivot. For marker index $i$ from the near end write $`f_i`$ for the feature and use the moments

```math
 M_\ell(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{\ell},\qquad 0\le\ell\le m .
```

On the observed side use the conditional mass of a marker pivot with an ordered list of $`\ell`$ distinct farther markers, divided by $`\ell!`$. For position include one additional nearer cell of either kind. Test stack length separately. At every time retain a positive transcript $B$ of choices. The invariant requires agreement with **one** deterministic comparison for every conditioning extending $B$ through total size $a$ for moments, and through $`3a`$ for length and marker mass. These are the caps defined below. The same comparison also fixes the state and the symbol at the head, or their chosen projections. At row zero the rule forces the initial state, blanks and the head at the first column. The left stack is empty and the right has conditional length $`s-1`$ by the row total and unit head mass. All its marker moments vanish. This supplies the invariant even when the retained transcript mentions later rows.

**Prefix test.** An endpoint has no cell beyond it. Otherwise its immediate neighbour on the given side forces positive length after retaining that reading. This settles existence. Zero marker mass excludes every supported marker. For a wrong top with $`N\gt0`$, fix the neighbour, head and order references with their strips. Successively retain the nearest supported remaining marker until $`p=\min(m,N)`$ markers are retained. After $i$ choices the remaining mass is $`N-i`$. A later visible marker nearer than the one chosen at a given stage would, by restriction, have been an available extension then. Distinct jointly observed keys cannot tie. This yields a prefix in support without ever jointly locating the entire tail.

For a prefix pivot $i$, exactly $`i+1`$ retained markers are nonfarther. The rest of the marker mass lies farther, including any retained farther markers. After $t$ distinct farther choices the available mass is $`N-1-i-t`$ until exhausted. Fix a nearer-cell reading **before** applying this argument for position. A nearer marker is already among the nonfarther names. A nearer blank removes no marker. There is no subtraction for a fresh observation as such. Summing over all nearer options after the factorial count gives the conditional position feature $`u_i`$ times $`\binom{N-1-i}{\ell}`$. [Counts.lean](Counts.lean) proves this multiplication for arbitrary finite branching with the stated mass equations. It allows zero mass and exhaustion.

The first feature difference has magnitude at least one for some test. Different marker letters are separated by the indicator. If only one top is background, the position of the first marker is zero on one side and at least one on the other. This uses the observed neighbour, even if its name is already retained. When $`p=N`$, degree $`N-1`$ singles out the first marker. In the other case, each tail pivot excludes the whole prefix and itself from farther choices. The same recursion now gives an upper bound with $`N-1-m`$ available. Pivot mass and nearer-cell mass are each at most $s$. Thus with $`c_i=u_i-f_i`$ and $`K=N-1`$,

```math
 \left|\sum_{i\lt m}c_i\binom{K-i}{\ell}\right|
 \le 2s^2\binom{K-m}{\ell}
 \quad(0\le\ell\le m),\qquad \sum_{i\lt m}|c_i|\le s^2 .
```

For higher degrees use the bound $`s^2\binom K\ell`$ directly. The [finite transform](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/Reading.lean) with weights $`(1-q)^\ell q^{K-\ell}`$ gives

```math
 \left|\sum_{i\lt m}c_i q^i\right|
 \le 2s^2q^m+s^2\,2^{-m}(2-q)^K .
```

At $`1-2\delta\le q\le1-\delta`$, $`\delta=m/(8N)`$, the last factor after $`s^2`$ is at most $`e^{-m\log 2+m/4}\le e^{-m/3}`$. The whole bound is at most $`3s^2e^{-\delta m}`$. With $`D_*=\lceil\log(2s^2)/\delta\rceil`$, [the independent finite proof](bounds.md#a-real-coefficient-bound-for-the-top-read) excludes this wrong top if

```math
 \delta m \gt \log(6D_*)+(D_*-1)\log(D_*/\delta).
```

The parent's circle calculation is consistent with this inequality. In particular its pole at zero contributes at least $`2s^2`$ in modulus against a contour bound $`s^2`$, and the spacing bound on the other derivatives uses denominators at most one. No integer rounding of the conditional coefficients is justified or needed.

**Motion.** The critical quantifier in [the step argument](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md) is that the external conditioning is identical on the two sides. Include the old head, its destination and both sets of order references. Match each selected position with its vertical image. Sum the weights of the joint readings of the two tuples, with indicators for the vertical incidences. For a fixed source tuple the destination names are forced. Summing over their remaining answers recovers the old term by restriction. In the other direction the inverse steps do the same. Auxiliary heads and first roots can be inserted and removed as above. This works if a name is already in the conditioning or if the nearer cell repeats a permitted earlier name. The lemma `changeIndex` checks this finite summation once the two margins and pointwise agreement hold.

On a move the old neighbour becomes the next head. Its symbol is forced by the top test. The old head becomes an extra nearest position on the opposite side with its new letter. Unmoved positions preserve order and symbol. On a stay both stacks are unchanged. Apply the one-position comparison first through $`3a`$, so the new length and marker mass are available even for a pop. Then compare moments through $a$. Write $N$ for the marker count on the **shorter** stack and $+$ for the longer stack. For a constant or letter feature $g$ put $`g_*`$ equal to its value on the extra cell, zero for background. The changes are

```math
 M^+_\ell(g)-M_\ell(g)=g_*\binom N\ell,\qquad
 M^+_\ell(\mathrm{position})-M_\ell(\mathrm{position})=M_\ell(1).
```

The extra pivot is nearest, hence all shorter markers qualify as farther choices. Their successive masses use the larger conditioning cap. For every old pivot the extra cell adds exactly one nearer option even when blank. In a pop subtract the short constant moment recovered by the first identity. Subtracting the long moment instead would introduce an error of $`\binom N\ell`$ when the removed cell is a marker.

The top conclusion holds in any admissible larger comparison by restriction to its small witness with $B$. Neither the exposed prefix nor the temporary order references remain in $B$. Extending $B$ by an actual row choice preserves every previous equality needed at that time, since the caps count total names. The induction never decreases either cap from one time to the next.

## Timing and number of names

**Identify the guess first.** The [clock argument](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md) cannot initially assume that the guessed length is bounded by $j$. Row zero is initialized and only the last row can stop, since only its successor carries $Y$. Some End must have positive support. Otherwise the compulsory first mark and further marks would continue into the required stop. To propagate a possible state one only needs a successor observation and can restrict away the old one, retaining any fixed choices. This reasoning concerns support, not a joint path law. Fix a positive root with the End tag on row $`g+1`$ as one permanent name. An earlier End would force post-guess states up to that row and conflict with its common tag. Before End, the phase ledger and vertical predecessors force Begin followed by $`g\ge1`$ marks.

Use the [joint transition ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger). Project marks and blanks to background, keeping the two distinct delimiters. Through Start this applies to the data and timer tapes, and thereafter to the timers. At most two markers per tape suffice at this stage. An interior blank instead of a required mark could prevent a Return but could not license a different projected move. The projected top test therefore forces the return to the left delimiter, with $g$ Return ticks and one Start. The elapsed time is $`2g+3`$. Unsignalled timers hold. A signalled timer moves on $`g+1`$ signals and relays, stays and reverses on the next signal. The following timer receives that relay on the same tick. Iterating integer division by $`g+2`$ gives first final relay at $`(g+2)^d`$ test ticks. A forced halt cannot be continued, and a stop before the relay is impossible. Thus

```math
 s-1=2g+3+(g+2)^d=2j+3+(j+2)^d.
```

Strict increase gives $`g=j`$. The last relay is included. The stop costs zero.

**Now use the actual alphabet.** Restart the induction with the retained End and the full alphabet. I checked the [specific physical passes](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) against the [outer clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times). With $`b=|y|`$ and $`y=P(e)P(w)1^u`$, $`P(z)=1^{|z|}0z`$, one has $`b=2|e|+2|w|+u+2`$ and $`H=2^u\le2^b\le j`$. Invalid frames fail deterministically. The table uses unary fields and indexed joint rows. A legal branch uses the same row on all tapes, with no left exit, and accepts through tick $H$ inclusive, including initial acceptance.

The data and timers have intervals of length $`j+2`$. The unary conversion uses repeated increments and copies, and the failed-parse checks use at most a quadratic number of quadratic scans in $`b+2`$. The tally occupies $`O(H+1)`$ sites on a valid input. Each configuration buffer uses at most $b$ simulated tapes of $`b+H+2`$ slots of width $`O(b+2)`$. There are two such buffers. Each of at most $b$ expanded records has width $`O((b+2)^2)`$, with one record of scratch. The marker tracks and resets operate on these same intervals. Consequently even in the middle of a pass there are at most

```math
 K_0(j+1)(1+\log_2(j+2))^6
```

nonblank sites per physical tape for an effective fixed $`K_0\ge1`$. This concerns the genuine comparison branch. It uses the literal fields, buffer reuse and hold after storage. The coarse cubic layout bound alone would be insufficient. The specified timing reserve uses $`d=6+C_0`$ for the fixed positive cost constant $`C_0`$. The size estimates need only $`d\ge2`$, but the verdict does not apply to an arbitrary implementation with just that exponent and the same spectrum.

Every supported tag can be tested at each head separately because the indexed tag is common across the row. At a selection choice retain one positive such tag by its root. There is at most one encounter per record per simulated move, including unsuccessful selections and duplicate records. Thus at most $`|e|H\le2^b\le j`$ choices beyond End are needed. The induction now forces a genuine prefix at each step, so the physical bound used for the next top applies. The last stop gives an accepting computation and the [one-isolate square theorem](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) supplies a balanced graph on the required number of names.

**Effective constant.** Take

```math
 t=\lceil\log_2(j+2)\rceil,\quad m=\lceil(j+1)/t\rceil,\quad
 a=j+10+10000(m+10)(L+1).
```

At most $`j+1`$ persistent names and $`(m+10)(L+1)`$ prefix and reference readings fit in $a$. Starting there, the extra choices and heads for the factorial calculation cost at most $`(m+20)(L+1)`$ within $`3a`$. Even beyond $`3a`$ the transport of up to $`3m+30`$ positions fits

```math
 3a+1000(3m+31)(L+1)\le10a.
```

For each selected root one may include its strip, the image strip, and the two neighbours in each row. First, last and head representatives and a bounded number of discrepancy strips fit the slack. Tail witnesses and individual diamonds can be tested separately while the compared names remain fixed. A violation is excluded one at a time. The argument needs no simultaneous retention across all tapes or times. With $`(m+10)t\le12(j+1)`$ and $`L+1\le t(11+2d)`$ we get

```math
 10a\le C_{\rm base}(j+1),\qquad C_{\rm base}=10(10+120000(11+2d)).
```

For an explicit cutoff choose an integer bound $`K_0`$ as above, put $`U=8K_0t(1+t)^6`$ and $`V=1+U(5+2dt)`$. In the long case $`\delta^{-1}\le U`$, $`D_*\le V`$ and $`\delta m\ge2^{t-1}/(Ut)`$. It suffices to require

```math
 2^{t-1}\gt Ut(6V+V^2 U).
```

The right side is a polynomial with nonnegative coefficients. For its degree $r$, once $`(1+1/t)^r\lt2`$ the right side grows by a factor below two at each step, so a strict success persists. Take $`t_0\ge4`$ past this threshold with the strict inequality. Then $`m\ge2`$ and $`s\ge64`$ also hold. Put $`S(i)=2i+4+(i+2)^d`$. One safe choice is

```math
 C=\max\{C_{\rm base},\,2c S(2^{t_0})^2\}.
```

This covers every earlier schedule by the full level $n$. Whenever the level is $n$, one positive full tuple directly gives a balanced extension. The cutoff depends only on the fixed implementation. No efficient computation of these constants is claimed.

## The converse and the column comparison

A genuine balanced graph has a unique isolate and a [single checked square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#after-balance-there-is-exactly-one-square) of side $s$. Relabel the isolate as one, the other winners in the first half and all other names in the second. Row distance from the cut modulo $s$ gives the required increment including wrap. Restrict the point law, taking the actual type vector. This verifies every positive conditioning at every level. Column distance works on these graphs too.

For a rejection use the earlier [named scan construction](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/result.md) with [fixed column pools](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/laws.md#fixed-pools-of-names). I checked the transfer against the [reversible placement proof](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/seam.md). An exchange permutes packets **within** their respective columns. Both vertical permutations stay within a column. Horizontal joins advance one column, including the wrap. Each checked root has $X$ precisely in column zero. Its name fixes that column even if its row is hidden or if a later request reveals a previously visible name. The augmented answer is a deterministic function of the original local answer and the name. Forgetting the annotation recovers the original answer. Thus every positive annotated conditioning has exactly the original event, even at the last allowed conditioning. Restriction, the entire named induced balls, the graph extension, votes and the same unannotated conditional histogram all persist.

With $Q$ physical control states and $`N_0=Q\cdot Q!+1`$ the [earlier level calculation](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/review.md#effective-level-and-rejection) permits

```math
 \eta=\frac1{16^d\,1000(N_0+1)(2R+1)} .
```

The construction covers all sufficiently large schedules. In particular the two-state, one-tape, three-symbol table with zero rows, empty data and arbitrarily long unary timing suffixes is stuck before acceptance. By the assumed exact image those sizes have no balanced graph. Since $`s/(j+1)`$ grows without bound, the column examples eventually cover any fixed multiple of $`j+1`$. This part depends on the earlier lower construction. The row proof does not.

## Evidence, comparisons and limits

[stacks.py](stacks.py) uses a finite system of name readings with no joint law on the full naming. Eleven pairs each occupy a marker followed by a blank. One bit per pair tells which name is on the marker. For up to six specified bits with $r$ ones among $m$ specified values, give that particular pattern weight

```math
 \frac{(11/2)_{\underline r}(11/2)_{\underline{m-r}}}{(11)_{\underline m}},
 \qquad (x)_{\underline j}=\prod_{i=0}^{j-1}(x-i).
```

These probabilities are positive. The two one-bit extensions add to the old weight. A putative full sum of the bits would have mean $`11/2`$ and variance zero by the singleton and pair laws, impossible for an integer. The example tests only the finite conditional counts. It is not a graph extension claim. With the first two marker names retained, all 132 pivot sums agreed. They included 13,276 instances of a nearer retained marker. Among 39,360 push and pop comparisons the incorrect long-moment subtraction failed 25,520 times. Pushing a blank changed a position sum in 11,912 cases. The timer checks included 35 combinations of guess and timer count with 158,802 individual signals.

The three pinned [transform declarations](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/Reading.lean), the eight [independent drift and energy declarations](bounds.md#controls-and-limits) and eight [counting and budget declarations](Counts.lean) passed at trust zero with warnings as errors on Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All nineteen print `propext`, `Classical.choice` and `Quot.sound`. The local-law hypotheses, actual comparison cost decomposition, compiler semantics, power-series weights, scan implementation and eventual inequalities are hand arguments. The scripts do not search for histories.

[Scott, proof of Theorem 2](https://people.maths.ox.ac.uk/scott/Papers/recseq.pdf#page=5) relates subsequences ending in a designated letter to binomial moments of a word. [Nazarov and Peres, v1, Lemmas 2.1 and 2.2](https://arxiv.org/pdf/1612.03599v1#page=3) use deletion-trace expectations and a bound on an arc for restricted coefficients. Here only the first markers are fixed, the coefficients can be real and the tested interval lies below one. [Siefken, v2, equation (1)](https://arxiv.org/pdf/1410.1572v2#page=4) supplies a multiplier comparison. [Raghavendra and Tan, v1, p. 10](https://arxiv.org/pdf/1110.1064v1#page=10) impose conditional cardinalities in a system also involving vectors. This proof uses finite name laws, conditional type sums and per-tuple extension.

I searched the program and semantic indexes for marker moments, reconstruction from subsequences and polynomial bounds, and sampled the academic index in both citation directions for these references. I used the available preprint identifiers and publication identifiers for [Scott](https://doi.org/10.1016/S0012-365X%2896%2900153-7), [Nazarov and Peres](https://doi.org/10.1145/3055399.3055494), [Siefken](https://doi.org/10.1017/etds.2015.118) and [Raghavendra and Tan](https://doi.org/10.1137/1.9781611973099.33). I checked the primary locators separately. The snapshots include S2AG CS v2 of 10 November 2026 with citing years since 2020, arXiv 316 through 25 December and Crossref links of July 2026. The local history and DOI vectors were stale, the last two DOI lookups missed locally and outgoing coverage was incomplete. Priority remains open.

**Decision.** Retain the row implication and the column separation under these observations. A claim for fewer row observations would have to account for the number of persistent choices and the number of temporary comparisons separately. These results leave the optimal row level and exact inventory realization open.

## Replay

```sh
set -eo pipefail
rev=c3cbdc31bc434b6cc7608837e7024dba3833d10b
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  git show "$rev:$src/Reading.lean" | "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin
)
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
python3 -B "$here/stacks.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Counts.lean"
)
python3 -B "$here/bounds.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Drift Energy; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
