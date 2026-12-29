# A fractional loss gives simultaneous decisions on smaller parts of the same host

**SPREAD · reuse · candidate transfer.** Use [the fixed seven-rank grid](paths.md#fixed-comparison) at `63d04fc3ff90d90fc7966788c47d083e2dd41245`. Keep the ordered split graph, its singleton charge and both zero-error closures. No local support or lifting hypothesis is required here. Suppose a monotone scalar $B$ on the full cube has

* $M$ different values, numbered from zero, with **all** thresholds in one monotone circuit of $S$ binary gates,
* maximum $H$ distinct values on a nested chain of positives.

Allow any monotone side vector $A$ determined by $`(B,R)`$, including $A=B$. Write $F$ for its grid count. Assume for some fixed $`\delta\gt0`$ that

```math
 D+1-7F\ge 2\delta P,\qquad H=O(P/\ell),\qquad \ell=\log_2 P. \qquad (5)
```

Since $`D=\Theta(P)`$, the first inequality asks for a constant fraction saved from $`F_0=\lceil(D-1)/7\rceil`$, up to rounding and the choice of constant.

**Consequence.** On **any** disjoint collection of induced pieces meeting old rank groups with at most $`\delta P`$ crossing incidences in total, the joint promise below has a decision with at most

```math
 \log_2\!\big(\min\{M,H(V+1)\}\big)+O_\delta(1)
 \quad\text{NOTs}. \qquad (6)
```

Here $V$ counts horizontal falls at one exact rank, defined below. Even when both bounds are large, (5) gives a single list of $O_\delta(H)$ sampled scalar readings with a constant relative distance guarantee on opposite signs in every sufficiently short rank interval. For polynomial $S$ both decoders have polynomial size. At $`M=O(P/\ell)`$, or at $`V=O(1)`$, (6) gives $`\ell-\log_2\ell+O(1)`$ NOTs on these tasks. At $`V=o(\ell)`$ it still gives a growing saving. See the literal size checks below. A bound on $H$ alone does not give either of the extra hypotheses.

## The joint promise and independent padding

Select disjoint vertex sets. Give each its original full tuple ports and any fixed odd local charge vector. For each piece use coherent rows supported on internal edges, with all its exterior address bits zero. Local table columns use arbitrary binary two-entry tables on internal edges and the given local parity tests ignoring exterior incidences. Accept simultaneous supersets of rows. Reject if even one piece lies below such a column, with other words arbitrary. There is one output. No comparison among labels or rank groups inside a piece is assumed.

Mark every original rank group meeting these vertices. Let $E$ count all its marked crossing incidences, taking a group only once, and $T=D-E$. Every choice of at most a sufficiently small fixed fraction of host vertices qualifies since group order is bounded. Pieces may have linear size, and no enumeration over placements is used. The circuit is chosen for the given collection.

Leave piece ports raw. In marked groups set the other vertices to all tuples. In unmarked groups leave internal addresses free and release the first $q$ crossing incidences in a fixed order from zero pins, for $`0\le q\le T`$. This is one fixed family of substitutions. For all-positive data use the union of row addresses with zero elsewhere. For a negative on one piece, extend its tables by zeros. Add common offsets to both entries on each edge with boundary the sum modulo two of the physical and that local charge vector extended by zero. A spanning tree suffices since this sum is even. The physical parity tests now give the local column on the piece and accept all tuples elsewhere. This is the [Lift2 offset argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#simultaneous-witnesses) at `c060812c806717c8acbca153a2de1d39121b3dfc`.

For any data $x$, write $g=g(x)$ for the rank in marked groups. On the padded input the exact total is $g+q$, where $`0\le g\le E`$. All thresholds of $g$ cost $`W=O(P^2)`$ together by the reviewed local hull enumeration and unary counting. Write $`b_q=B(x,q)`$ using the substitution above. This is nondecreasing in both arguments. Ranks of both signs include the same padding contribution. Only the positive trajectory needs the bound of $H$ values.

## A common set of sampled endpoints

At each integer rank $s$ choose a binary row $`f_s(b)`$, over ordered scalar values $b$. Force zero for every attained negative pair $`(s,b)`$. Force one for a positive pair whose grid cell $`(\lfloor s/7\rfloor,A)`$ supports **no** negative. These requests are consistent because $A$ is determined by rank and scalar. Other entries can be filled freely. Let $V$ be the maximum, over rows, of the number of adjacent one-to-zero falls as $b$ increases. One can minimize this by deleting free entries before counting and filling monotonically between equal or rising prescribed entries, with just one fall between decreasing ones.

For fixed positive $x$ at most $7F$ paddings have a cell supporting a negative. Otherwise take one such paired cell for each distinct selector value. They form an increasing chain because the positive padding words are nested. Every consecutive pair charges one. Thus for

```math
 L=T+1-7F\ge\delta P
```

there are at least $L$ paddings with $`f_{g+q}(b_q)=1`$. For a negative every one is zero. This is a restriction on all the thresholds together. Each input may have a different set of successful paddings.

Partition $`0,\ldots,T`$ into $J$ consecutive intervals of width $`w=\max(1,\lfloor L/(2H)\rfloor)`$, with possibly shorter last interval. Then $`J\le1+4H(T+1)/L`$. Sample only the two endpoints of each interval. On interval $I$ of length $n$ let $l,u$ be the left and right scalar readings. When $l=u$, monotonicity fixes all interior readings. On a positive, at most $H-1$ intervals have unequal endpoints. They discard at most $L/2$ successful positions, or none at width one. Thus at least

```math
 c=\lceil L/2\rceil
```

successes remain on constant intervals. There is no corresponding bound on changes of a negative. The following two constructions both give monotone integer scores $X,Y$ with $`X\ge Y+c`$ on positives and $X=Y$ on negatives.

**Distance consequence for general range.** The same samples work without knowing the exact marked rank. Trim $a$ positions from each end of each constant interval, with $`a=\lfloor L/(8J)\rfloor`$. At least $L/4$ successes remain. For a negative of rank difference at most $a$, shift its padding by the opposite rank difference. The rank is identical and the position is in the same interval. If both endpoint readings agreed with the positive there, the negative would have the same scalar at this shifted padding, impossible. At least $`L/(4w)`$ intervals therefore differ, a constant fraction since $`Jw\le T+1+w`$. This gives the stated distance for width $`\lfloor L/(8J)\rfloor`$, which is $`\Omega_\delta(\ell)`$ under (5).

## First correction using the scalar range

For an interval $I$ compute

```math
 Y_I=g+n(l+u),\qquad
 X_I=Y_I+[l=u]\sum_{q\in I} f_{g+q}(l).
 \qquad (7)
```

Both tables are monotone in the three arguments. A strict endpoint increase pays at least $n$ and the bonus lies between zero and $n$. With fixed endpoints a unit rise of $g$ slides the summation interval, losing at most its first term. Thus $X_I$ is produced by positive threshold gates, with no equality test supplied. Summing over $I$ gives the required gap by the successful positions. Both totals are at most

```math
 U_1=JE+(2M-1)(T+1).
```

## Second correction using horizontal falls

Let $`d_s(b)`$ be the number of downward changes from the first entry through entry $b$ in row $s$. Both $d_s$ and $`d_s+f_s`$ are nondecreasing. Use

```math
\begin{aligned}
 Y_I&=(V+1)g+\sum_{q\in I} d_{g+q}(u),\\[0pt]
 X_I&=(V+1)g+\sum_{q\in I}
       \max\{d_{g+q}(u),d_{g+q}(l)+f_{g+q}(l)\}.
\end{aligned} \qquad (8)
```

The maximum exceeds the first term by one exactly if every entry from $l$ through $u$ equals one. Indeed if an intervening entry is zero, monotonicity of the two row functions gives $`d_s(l)+f_s(l)\le d_s(u)`$. With all ones there is no fall in between. In particular an actual negative at any interior reading precludes a contribution there. Constant intervals on positives retain all successes as before. The maximum is monotone in the endpoints and lies in $`[0,V+1]`$. Again sliding by one loses at most the first term, which the bias pays. Both sums are at most

```math
 U_2=(V+1)(JE+T+1).
```

An exceptional row can be omitted by setting it identically zero and subtracting one from $L$ before selecting the sampling width. A positive trajectory visits that exact rank at most once. In particular one may omit $`\lfloor\delta P/2\rfloor`$ rows and retain the orders of all bounds, using $`L\ge\delta P/2`$ in the revised calculation.

## Physical gate price

Use either pair of scores and the corresponding bound $U$. Put $`K=1+\lfloor U/c\rfloor`$ and $`Q=2^{\lceil\log_2 K\rceil}`$. Select $`\lfloor Y/c\rfloor`$ by the reviewed binary flag search using thresholds at multiples of $c$. Gate $`[X\ge(j+1)c]`$ by leaf $j$ and OR. Exactly the positives pass. This costs at most $6Q$ gates including $`\lceil\log_2 K\rceil`$ NOTs. Since $`J=O_\delta(H)`$ and $H\le M$, the smaller choice proves (6).

Charge a circuit for all thresholds of $B$ once per distinct sampled padding, at most $2J$ times. A gate with only data ancestors can be shared globally, and a gate with only padding or constant ancestors specializes to a constant. If $s$ gates of the $S$ have both data and padding ancestors, charge at most $`S+(2J-1)s`$ in total. Count one common DAG at each sample even though all threshold results are used. A sufficient **total** price for either choice is

```math
 W+S+(2J-1)s+4J(E+1)M^2+2U+2U(U+1)+6Q .
 \qquad (9)
```

Indeed enumerate the triples of marked rank and two scalar values for each interval. Two ANDs suffice per principal upset, then at most two ORs per triple in grouping by each table's value. Suffix ORs produce all unary result wires in at most $2U$ further gates in total, using each interval's own upper bound. Monotonicity is why these tables work at the actual triple. Concatenate the unary lists and use the prefix counting recurrence once per sum, costing at most $`2U(U+1)`$ gates. All choices of supports, labels and rows in the proof are hardwired off line. There is no gate reading the required answer.

For (8) there is also a price **independent of $M$** outside the sampled circuit. In (9) replace the term $`4J(E+1)M^2+2U`$ by

```math
 (E+1)\big((T+1)(V+1)+2U(U+1)+4U\big).
 \qquad (10)
```

For each fixed candidate rank $i$, every summand before the bias has a unary representation. Each first-term threshold is a wire or constant. Each maximum threshold needs one OR of two threshold wires, because both row functions are nondecreasing. Pay these ORs for all $T+1$ padding positions. At this $i$ build each interval sum with its constant unary bias by prefix counting. The total input lengths per score sum to at most $U$, so the displayed quadratic allowance suffices. Now for each resulting threshold at each interval AND with $`[g\ge i]`$ and OR over guesses. This selects exactly the desired threshold by monotonicity in $g$ and costs at most $4U$ gates per rank guess across the two scores. The final two total sums are still charged in (9).

At $`M=O(P)`$, (9) for (7) beyond $`S+(2J-1)s`$ is $`O(P^4)`$. At $`V=O(\ell)`$, (9) using (8) and (10) beyond that same term is $`O(P^5)`$. Thus $`S=O(P^7)`$ suffices in either case for the literal $`P^8`$ cap since $`J=O(P/\ell)`$. More generally a fixed positive fraction of spare room and $`s=o(P^7\ell)`$ suffice. Starting from $`S\le P^8`$ without further information only gives $`O(P^9/\ell)`$ in these cases. The induced tasks are smaller promises. The original host still needs its own [full-grid decoder price](../l3-grid-order/scalar.md#pay-for-the-supplied-code) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`.

## What would obstruct this transfer?

A lower bound $`\log_2 P-O(1)`$ at all fixed polynomial degrees on **some** qualifying pieces at each small enough positive fraction would force both linear $M$ and $`V=\Omega(\ell)`$ in (5). Even after omitting a sufficiently small linear number of rows this would hold, so linearly many exact ranks would have to exhibit large horizontal alternation. The needed lower bound on such pieces is open. The [usual packed lower input](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) only supplies the scale $`P/\ell`$ in levels. The [logarithmic product construction](../l3-projected-budget/budget.md) through `812d6c58bf954295bbc902deddfc45780f44b82a` already attains that scale on its tested products. Here the collection can instead contain a single piece of small **linear** order, and the whole local promise is required on it.

The transfer uses neither the conclusion that $B$ decides the global problem nor a decoder that first observes the whole input. Compared with the [earlier padding argument](../l3-grid-order/height.md), the same samples serve every rank and all positive and negative choices. The [Lift2 transcript test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-transcripts/review.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` uses a bound on transcript multiplicity on each observation fiber to extract a monotone weight-window test. This proof uses a missing-level budget to obtain two monotone scores with a gap. The comparison between the scores still uses NOTs.

[Sample.lean](Sample.lean) checks sliding monotonicity for (7), the gap arithmetic for short intervals, the final comparison and the row corrections in (8). [sample.py](sample.py) checks 37,886 row comparisons, 52,382 table entries and 2,495 sampled trajectories, including 1,541 with width above one and 1,193 with a short last interval. These are implications given the hit count, with unconstrained negative changes. They do not verify the asymptotic or graph arguments.
