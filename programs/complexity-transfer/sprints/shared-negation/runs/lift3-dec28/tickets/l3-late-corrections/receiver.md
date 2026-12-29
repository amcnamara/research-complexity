# One guard shared with the two reviewed outputs

**GUARD · reuse · candidate.** The [late correction](bands.md#the-local-rule) can cover **all** remaining failures using one actual weight selector. The direct construction has an explicit price depending on the width. [The obstruction](reread.md) addresses replacing its many restricted calls by shared answers, even with alternative raw inputs.

## Comparison and goal

Use [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the labelled ordered split family including requests, trees, constants, matching and first-core singleton charge before circuit choice. For $`P=16v`$ ports write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Require deterministic nonuniform zero error on the entire upward closure $U$ of coherent binary address rows and downward closure $V$ of common two-entry edge-table words satisfying the local parities. Gap answers are free. Charge physical binary AND, OR and unary NOT gates once, including input complements. Inputs, constants, wires, fan-out and depth are free.

Use [the reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` on [its parent](../l3-projected-budget/budget.md) at `812d6c58bf954295bbc902deddfc45780f44b82a` with a fixed upper scale for the logarithmic regions. We use the same Boolean functions. The positive-side guarantee gives $`F_+=1`$ on $U$ and the negative-side guarantee gives $`F_-=0`$ on $V$. Let

```math
 Z=\{x:F_-(x)=0,\ F_+(x)=1\}.
```

On this set require both signs on the original closures. The [remaining-decision identity](../../reports/2026-12-29-000129-remaining.md#uniform-price-of-the-reduction) at `650a92ed60cd5d5a827a8dcf55d6049786919779` returns

```math
 F_-\lor(F_+\land G). \qquad (10)
```

Indeed only a positive failing $`F_-`$ or a negative passing $`F_+`$ can need $G$. Both lie in $Z$. The new construction synchronizes all three outputs before the last two gates. It uses no supplied value of $Z$, no location information, no promised layout and no additional NOT for merging. Correctness is independent of the three lower premises.

## Use the same rank at a chosen width

Choose an integer $`1\le w\le\lfloor c\ell\rfloor`$ for the sufficiently small **fixed** $c$ of [the local unary calculation](../l3-projected-budget/budget.md#physical-circuit-cost). Set

```math
 R=\lceil(P+1)/w\rceil,\quad k=\lceil\log_2 R\rceil,\quad
 K=2^k,\quad j=\lfloor |x|/w\rfloor,\quad a=jw .
```

Make all thresholds of $`|x|`$ for $`P(P+1)`$ gates by the two-gate prefix recurrence. In a padded binary tree on $K$ positions, the next producer is the OR over live parent flags ANDed with the corresponding upper-half thresholds. Negate this once and AND the two rails into the child flags. At depth with $b$ parents this costs $`b+b-1+1+2b=4b`$ gates. Thus $`4(K-1)`$ gates including exactly $k$ NOTs give the actual digits of $j$ and one-hot flags at the leaves.

For the fixed lists of local tests underlying $`F_-,F_+`$, use their original monotone predicates $f$ on at most $`H\ell`$ ports. Use the unary bits of $`|x|+wf`$ as in the cited calculation. For the selected $j$, threshold $`(j+1)w`$ gives exactly $f$. Shrinking the shift to $w$ directly in that construction works because the number of cached subsets only decreases. In detail, there are at most $`P^{3/2}`$ tests eventually. The cost per test is

```math
 O\left((1+H\ell+w)(1+H\ell)^3P^{1/2}+(P+w)^2+R\right)
```

including the unary table, exterior count and leaf readout. With the outer ANDs and ORs the pair costs $`O(P^{7/2})`$ beyond the selector. Thus this use at smaller width reimplements the **same functions**, without changing the residual set.

Any positive circuit for the residual with the same flags and auxiliary gate cost $S$ gives a full decision at

```math
 k=\ell-\log_2 w+O(1),\qquad
 S+P(P+1)+4(K-1)+O(P^{7/2})+2 . \qquad (11)
```

Here $S$ counts distinct binary gates outside the displayed shared computations. For example if separate tests cost at most $`CP^7`$ per interval, hardwire all $R$ tests and select with at most $`2R`$ more gates. This fits the literal eighth power eventually for **any** $`w\to\infty`$ in range. One flag-dependent network of size at most $`(1-\epsilon)P^8`$ for fixed positive $`\epsilon`$ also suffices. A price of exactly $`P^8`$ for the residual alone has no assured margin. In general a fixed exponent strictly above eight absorbs the additive charge in that case.

## A concrete positive circuit for the remaining input

At port $i$ use the column having the vertex charge in a last coordinate and one in each of the four addressed edge cells. Write $f$ now for membership of the last unit in the span over the binary field of enabled columns. It is increasing. A coherent row sums to this target. A covering table extended by one in the last coordinate annihilates every enabled column and is one on the target. Thus $f$ is correct on both closures. An ordinary signed circuit has $`O(P^3)`$ gates by elimination with shared pivot selection on the linear-size system. As in [the local proof](bands.md#the-local-rule), push signs to literal inputs by keeping both rails of each binary gate. Only the positive simulation is built.

For each set $A$ of at most $`d=w-1`$ distinct ports create a call, in decreasing order of size. Use the signed circuit at $`x\lor A`$, the input with those bits set. Both signs at a forced input are constants. Other positive literals read raw wires. Each other negative literal at $i$ is given the single answer of the call for $`A\cup\{i\}`$. When $`|A|=d`$ supply instead

```math
 [\,|x\setminus (A\cup\{i\})|\ge a\,] . \qquad (12)
```

The cardinality counts enabled ports outside the indicated set. Build every fixed threshold for this count, then OR the possible thresholds gated by the actual selector flags. Negative thresholds and thresholds above capacity use constants. This needs $`O(P^2+R)`$ positive gates per supplied literal, with shared uses and no physical complement.

The demands of a call are to give one on residual positives missing every member of $A$ and zero on residual negatives containing all of $A$, in the chosen interval. The following induction even covers both full signs there.

* For a positive missing $A$, $`f(x\lor A)=1`$. A true negative literal has $`x_i=0`$, so the child returns one. At the last level (12) counts $`|x|\ge a`$. A false negative literal may be overestimated.
* For a negative containing $A$, $`x\lor A=x`$ and $`f(x)=0`$. A false negative literal has $`x_i=1`$, so the child returns zero. At the last level (12) counts $`|x|-w\lt a`$. A true negative literal may be underestimated.

The signed simulation is positive in the supplied rails, proving the demands. Take $G$ from the empty set. The program of gates is fixed across ranges. Only the selector at (12) changes. All calls are charged, and all parents asking for a given child share it. Combining with (11) gives the sufficient joint price

```math
 O\left(P^{7/2}+P^3\sum_{i=0}^{w-1}\binom Pi\right) . \qquad (13)
```

The count in (13) has logarithm at most $`(w-1)\log_2(eP/(w-1))+O(\ell)`$ for $`w\ge2`$. With $`w=\lfloor\sqrt{\ell}\rfloor`$ the NOT count is $`\ell-L/2+O(1)`$ but this gate estimate is superpolynomial. With $`w=\lfloor c\ell\rfloor`$ the NOT count is $`\ell-L+O(1)`$, also without polynomial size here. A separate proof is required to exclude other ways of sharing the calls. [The next test](reread.md) supplies such a proof for a class allowing real raw rereads. The construction itself gives no unbounded saving at any fixed degree, even along a subsequence.

This is the dual substitution of [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) with the last test at the selected lower endpoint. [Lift2's interval work](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md) at the brief pin and the reviewed pair already use shared subsets and unary shifts. [Terminal.lean](Terminal.lean) covers the signed induction given a terminal contract. [Reread.lean](Reread.lean) checks the threshold arithmetic. [reread.py](reread.py) tests the readout and the changed calls. Gate counts, placement, the host span argument and the application of the induction to (12) are by hand.
