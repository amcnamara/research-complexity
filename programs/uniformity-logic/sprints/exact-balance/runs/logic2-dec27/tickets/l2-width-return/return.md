# Comparing two timed records by conditional sums

WIDTH · [Realization](../../../../../../OBLIGATIONS.md) · Owner hand proof

Consider a stream writing arbitrary bits in order and reading them back in reverse order. There is a useful test of a **single pair** that never identifies the written column in an intermediate row. Its extra simultaneous charge above time and pass verification is proportional to the square root of the number of bits, times the price of **one ordered slot**. A short prefix or a long chain of independently chosen symbols between the two records does not have to be fixed.

## Experiment

Use the [original ordered balls and fixed winners](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope) and the [indexed physical scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) on the [scheduled square](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times). Write $`s=2j+4+(j+2)^d`$, $`n=2cs^2`$, $`L=2\lceil\log_2(6s+1)\rceil`$. We assume the [setup and measured time interface](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/application.md#applying-the-measured-interval) through storage, including the [finite phase condition](https://github.com/amcnamara/research-complexity/blob/6bf1f2e892ab94ec7f0e7930cf371094b929af79/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md#a-finite-test). Fix one common positive base after the setup weightings. Use the resulting conditional laws. No numerical coordinate, inventory, original choices or exterior symbols are supplied.

At each simulated step assume the [timed record readings](https://github.com/amcnamara/research-complexity/blob/b46c47cf2fa18d98f50ddd4e1425b996be43d170/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-hidden/prefix.md#what-one-can-sum-at-a-selection). For a value, sum over the actual select tag at that record's prescribed scan boundary, using the time experiment on first roots. All terms are nonnegative. The sum over values is one under each permitted external conditioning. On repeated readings the value agrees in support. A repeated record in the input table has its own index. Multiple observations use their union of actual names and their common answers, summing unspecified comparisons. Restricting by the same unit identity works also at overlapping names. A single **timed** value costs $`O_d(L+1)`$, including its strips. Forgetting those strips while remembering only a name need not preserve the reading.

Require a common schedule of active steps up to the last read. It must be verified on the laws for the following argument. A promise only about legal machine prefixes would not justify a first disputed step. We need the following pass properties.

* At each measured physical time there is an ordered block of simulated slots, including padding, after initialization. A start is a locally testable root. Its live symbol can be tested when needed. One slot used as a counter requires only the start, block membership and comparison. A test of several starts uses a common row reading. The block endpoints and the current simulated mark have unit conditional mass and can be inserted after any retained observations in budget.
* On a physical step the starts transfer by vertical transport in order, with inverse reindexing in the tested sums. The live buffer may switch. At commitment the old marked slot contains the read from the selected record and the corresponding new slot contains its write. Every other payload survives. Mark moves are to the indicated neighbouring start, or stay. At other steps the live slot contents and simulated marks persist. These are assertions on joint readings of one step and the necessary record. No simultaneous matching of all rows is assumed.
* On the chosen tape the first $N$ stream positions are visited outward, then visited in reverse, with unit moves between them. A fixed initial delimiter can be excluded from the stream. Holds at a slot are allowed. Let $`A_i`$ be the bit left by the last writer before departure from index $i$ on the outward pass and $`B_i`$ the bit read upon the first return there, indexing from zero. On holds the next read equals the preceding write by the marked-slot comparison. At a stationary turn use consecutive accesses at the last slot. The assertion applies also with a step onto a guard beyond the last position and back. The time of each relevant indexed record is fixed as above. The full experiment includes arbitrary intervening bits. No assumption of probabilistic independence is needed.

In this description the reads and writes are **joint projections of the indexed record**, even on a transition that changes several tapes. The cost of checking one pivot's symbol may exceed the price of a counter. Below that larger cost is paid just a bounded number of times.

## A moving prefix

During the outward pass count the slots of the stream already left behind. On the return count only the slots still waiting to be read. This is always a prefix of the block. Its end can be tested by comparison with the mark. One precise convention is to take the slots strictly before the mark throughout. On a move right add the old marked slot with the written bit. On a move left remove the new marked slot **upon arrival**, with the bit present there. At the next actual access this is the read in the corresponding record, by the unchanged data and marked read tests through selection. This includes a held move as the next access. If the last slot is never left to the right, handle it by that same held comparison and omit it from the prefix calculation. Between adjacent accesses to a stationary mark any discrepancy is excluded by inserting it afresh on the two sides of each update and propagating the forced field.

Call the prefix length in the schedule $u$. Its conditional mass is exactly $u$ under every further affordable observation. Initially it is empty. Transport one start with its membership test across a step. Only a start added or removed at the mark changes membership, and that start has mass one. The two orders and the check on intervening starts justify the boundary change. Apply this calculation with the **same** external observation throughout. This proves the length assertion at the next time at the same external limit. In particular after fixing a specific append of index $i$ there are exactly $i$ earlier starts in conditional mass in the new prefix. Before its withdrawal the same holds. This conclusion survives a further test of earlier starts by the same argument.

For $`0\le l\le m`$ form the following sum $`V_l`$ at each time. Select a pivot in the prefix with live bit one, then an ordered list of $l$ starts in the prefix **strictly earlier than the pivot**, with replacement. Sum the joint probabilities of these tests over all names. The empty list is allowed. Coincident counter starts are read once, even on separate occurrences in the list. There is one time reference for the entire sum in a row. No test of the numerical rank of an arbitrary pivot is used.

Keep a fixed external observation $E$. Reindex the pivot and every auxiliary start across an edge. Explicitly insert their vertical incidences, first summing out the destinations and then instead summing out the sources using the inverse. For a switch of buffers use the corresponding slot starts, checked in the same physical columns. Add the two row readings, comparisons and auxiliary marks before either restriction. Old surviving pivots have precisely their old earlier choices. A changed last element cannot appear as a counter of a surviving pivot. The only contribution to the difference is therefore from the added or removed pivot itself.

At that pivot the single marked start has unit mass. Its bit agrees with the relevant record, inserting that record by unit mass and then summing on its values even if $E$ already includes it. With the record and all current witnesses fixed, the earlier choices have conditional mass $i$ after each further choice. Successive summation therefore gives $`i^l`$, including $`0^0=1`$. This uses the length assertion with the enlarged conditioning. There is no claim that the conditional rank of a hidden interior packet is fixed.

The prefix starts and ends empty. Summing the changes at fixed $E$ gives

```math
 \sum_{i=0}^{N-1} i^l\big(\Pr(A_i=1\mid E)-\Pr(B_i=1\mid E)\big)=0
 \qquad (0\le l\le m). \qquad (1)
```

An omitted stationary pair can be reinserted since its difference is already zero. There is no requirement to retain the list of choices or the path of any one bit. Equation (1) also holds with $E$ a positive pair of timed record values by expanding its terms, or by fixing one entire positive joint term.

## Testing the first possible error

Take $`r=\lceil2\sqrt N\rceil`$ and $`m=2(r-1)`$. Suppose some index can give unequal bits in a joint reading. Choose the **least** such index $a$ from the bottom of the stack over the common base, then retain a full positive term $E$ of the disagreeing pair. For $`i\lt a`$ the difference in (1) is zero even given $E$, by inserting both readings together and restricting. Choose the sign of the differences to make the term at $a$ positive. Write $`d_t`$ for the resulting coefficient at $`a+t`$, extended by zeros through $N$. Then $`d_0=1`$, $`|d_t|\le1`$. No relation among later bits is needed. By (1),

```math
 \sum_{t=0}^N d_t Q(t)=0\qquad(\deg Q\le m).
```

Use the Chebyshev polynomial $`T_r(\cos x)=\cos(rx)`$ and the polynomial

```math
 Q(t)=\left(\frac{1-T_r(1-2t/N)}{2r^2t/N}\right)^2 .
```

The numerator is divisible by $t$ before squaring. Its linear term is $`2r^2t/N`$ since $`T_r'(1)=r^2`$, also immediate by differentiating the three-term recurrence at one. Thus $`Q(0)=1`$ and its degree is at most $m$. For $`1\le t\le N`$,

```math
 0\le Q(t)\le\frac{N^2}{r^4 t^2}\le\frac1{16t^2},
 \qquad
 \sum_{t=1}^N |d_t Q(t)|\le\frac18 .
```

Use $`1/t^2\le 1/(t-1)-1/t`$ for $`t\ge2`$. This contradicts the displayed vanishing. **Every pair therefore agrees in support.** The polynomial acts on the honest time indices of conditional probabilities after telescoping. Applying a signed polynomial to arbitrary formal position moments as if they came from a global distribution would need additional justification.

This endpoint separation is in the classical regime of [Borwein, Erdélyi and Kós, Theorem 2.1](https://people.tamu.edu/~terdelyi/papers-online/zeros12_rev.pdf#page=2) on bounded coefficients and multiplicity at one. Here the explicit estimate only uses the elementary recurrence. The additional step is passing from two random lists to a leading coefficient of absolute value one by the earliest supported **pair** under arbitrary further observations.

## Price of the comparisons

Suppose $F$ bounds the simultaneous cost of the fixed base, a constant number of timed records and their pass tests, a full pivot and the underlying one- and two-row checks. All these assertions must be available under the additional external observations indicated here. For $q$ jointly measured records charge a further $`O_d(q(L+1))`$. One term in (1) needs $m$ counters and their images. It suffices to add $`O((m+1)(l_0+1))`$ names if $`l_0`$ is the strip length for comparing one counter. The order between counters is immaterial. A retained pair costs **two** persistent indexed readings including their time strips. A third record is only a probe at one update. The measured rows, marks, strips for counters and a disputed extra comparison are temporary. Use length identities through this whole conditioning plus a further pair of rows, testing a single extra start in the length calculation. This nesting has constant depth. None of the counter observations is retained across the telescope. Any violation in a larger record bag restricts to a disputed pair with all its measurement data, so the high moments need not be retested with the whole bag fixed.

One may take $`l_0=L`$ using [full comparisons](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons). There is a useful saving. Assume a testable start always lies within a prefix of conditional length at most $W$ from the physical origin, under all the relevant further readings. This must hold for **all starts matching its local predicate**, before testing the particular block by order. Use

```math
 l_0=\min\left(L,2\left\lceil\log_2(12(W+1)+1)\right\rceil\right).
```

For the shorter choice, the [short residue calculation](https://github.com/amcnamara/research-complexity/blob/734a30a9675ee8f96cc607f7ca8f0f4215dab33a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/local.md#measuring-the-short-residue) compares two such starts. In a full ordering of a pair, the horizontal interval between them has conditional mass at most $W$. The short strip gives positive steps from one to six modulo a modulus greater than $`12(W+1)`$. For each residue count in conditional mass the steps covering it in this interval. Consecutive differences are a source at the first residue and a sink at the other. Total coverage is at most $`6W`$. Nonnegativity forces the forward arc to have length less than half the modulus. Coincident residues of distinct starts would give constant coverage, impossible after retaining the first step there. This proves the comparison on the short observations using a full comparison only for the disputed pair. The same reasoning applies to the block delimiters and mark, including order transport, by testing one issue at a time. In particular we never take a residue of an expected position.

For a fixed inner table with frame length $b$, horizon $H$ and boundedly many buffers of $`b+H+2`$ slots per tape, the relevant $W$ can be $`O_e((b+H+2)(b+1))`$. This uses only the buffer positions. Timers and the unary input can be much longer. With $`F=O_e(L+1)`$ the pair bound then becomes

```math
 O_e\left(1+\log n+\sqrt{N}\log(b+H+2)\right) . \qquad (2)
```

Truncate at $n$ for existence. To interpret the reading of a particular pair in a full law, use the single actual graph and its actual execution in each outcome. Formula (2) meets the logarithmic target when $`\sqrt{N}\log(b+H+2)=O(1+\log n)`$. It does not prove that target for the shortest frames.
