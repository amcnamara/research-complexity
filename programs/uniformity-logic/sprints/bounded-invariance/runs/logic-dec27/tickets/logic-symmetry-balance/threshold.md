# One sentence for every fixed rational cutoff

There is **one** first-point sentence on simple graphs for which every one of these counts of labelled graphs is $`\#\mathrm P_1`$-complete under a polynomial unary query and polynomial-time arithmetic:

* $`D_G\ge\lambda`$ for any fixed rational $`0\lt\lambda\le 1/2`$,
* $`D_G\gt\lambda`$ for any fixed rational $`0\lt\lambda\lt 1/2`$.

Here $`D_G=2b_G(n-b_G)/n^2`$ with $`b_G`$ the number of successful first points. This includes exact balance at the weak upper endpoint. The sentence does not use $`\lambda`$. The length calculation in the reduction does. For a direct reduction with exact zero preservation at balance and at selected lower cutoffs see [private partners](stars.md). This stronger uniformity in the cutoff uses an integer quotient and allows a remainder.

## A feature of the source

Use the [deterministic trace check](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#why-the-local-checks-suffice-with-equal-projections) and its [direct transition letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders) for the single universal machine in [the reduction](result.md). Take $`r\ge1`$ bits encoding each letter uniquely. A letter records a transition of the finite control including its input event, which gives a side (front or rear) and a cell.

Use the [primary checks](stars.md#the-local-checks-to-be-enforced) with a **direct** step 3, so no further truth bits are needed. At each row require a legal letter. Test initial and accepting control states at the first and last rows of order one and compatibility along every step from the designated row to its immediate successor. For order two require first front, last rear, alternation at every such step, and identical cells at every front-to-rear step. Do not compare cells at rear-to-front steps. In addition, directly at this row compare it to every other row of the same side, requiring agreement of both order comparisons. These tests use the two neighborhood comparisons, their empty earlier or later sets and their relative successor formulas. For a test of the designated letter use a disjunction over its finitely many possible values. Every test is available with two names. On full success this is precisely the source whose canonical model count at $m$ rows is denoted by $`A(m)`$, with no choices of a matching among repeated cells.

We will need a conclusion even when only **some** row checks succeed. Among any $a$ selected passing rows, both inclusion orders are strict total orders by comparison on neighborhoods in the **entire** corresponding column set. All selected rows have legal sides. Within each side the two orders on the selection agree. Thus given their bits, there are at most $`a!\,2^a`$ order pairs on the selection. After choosing the first order, the second is an interleaving of the two known side lists. For any $b$ selected columns of the first block and $c$ of the second, their neighborhoods restricted to these rows must be suffixes in the respective orders. This gives at most

```math
 a!\,2^a(a+1)^{b+c}
```

incidence matrices on the selection, including $`a=0`$. The order **need not be determined by the restricted matrix**. Empty and repeated suffixes are allowed here. This estimate would require a separate argument for a source whose same-side comparisons use unverified auxiliary bits.

## Sentence and query

Use [the star layout](stars.md#one-partition-on-the-whole-graph) with $`Q=32(r+8)`$ and padding enabled. Write $s$ for its fixed number of structural positions. Accept a start exactly when the layout parses and the start belongs to a good star, **all** $Q$ indices included. Structural and padding starts are false. Thus each good star contributes exactly $Q$ true starts on a single graph. Their disjointness and the common interpretation of the roles hold even for graphs with false local checks.

For the source size $m$ put $`V=3m`$. The [unary reduction](result.md) ensures $`V\ge6`$ and $`QV\ge2s`$. Let $`\triangleright`$ be the desired comparison, weak or strict. Use the **largest** integer $`n\ge2QV`$ such that

```math
 \frac{2QV(n-QV)}{n^2}\ \triangleright\ \lambda .
```

The left side at $2QV$ is $`1/2`$. It is bounded above by $`2QV/n`$, so a scan through $`\lfloor 2QV/\lambda\rfloor`$ works in polynomial time for the fixed rational. Use integer cross products throughout. There is no rounding of a root of a quadratic. At the weak endpoint $`n=2QV`$ is even.

If $`b_G\lt QV`$, then

```math
 \frac{b_G}{n}\le\frac{QV-1}{n}\lt\frac{QV}{n+1}\lt\frac12.
```

The disagreement probability is strictly increasing on this range of fractions, so it is below the test value at $`n+1`$, which fails. See [Votes.adjacent](Votes.lean). This works for either comparison. Consequently every counted graph has a layout and at least $V$ disjoint good stars. We **do not** assume the graph lies on the increasing side of the probability curve when it passes. This lower bound covers the reflected fraction as well.

There is even an all-even query convention available. If the largest $n$ is odd, replacing it by $`n-1`$ keeps the target density above the same cutoff (or at it when allowed). No smaller true count can pass there either, since $`(QV-1)/(n-1)\lt QV/(n+1)`$ follows from $`2QV\lt n+1`$. The estimates below use only that the query is at least $`2QV`$ and the target is the least passing true count. In contrast, rounding down by two can fail this arithmetic condition. For instance with a target count of $5$ and weak cutoff $`12/25`$, the largest size is $12$ where $`70/144\gt12/25`$, while at $10$ even $4$ passes with equality. This example concerns counts of starts before imposing any divisibility by $Q$.

## The contribution with the most padding

Set

```math
 k=n-s-QV\ge QV/2,\qquad W=\frac{n!}{k!}\,2^{\binom{k}{2}} .
```

We have $`k\ge3Q`$ and $`k\ge256`$. Split the qualifying graphs by the actual number $`k-t`$ of padding points. Since good stars occupy at least $QV$ points outside the structural positions and padding, $`0\le t\le k`$. Write $`N_t`$ for the number in this part.

At $`t=0`$, exactly $V$ stars cover all nonpadding data. Every primary check passes. Both column sets have size equal to the row size, so there are $m$ rows. Conversely every such full model has $QV$ true starts, hence passes the comparison at the chosen size. Assign labels to the $`s+QV`$ recovered positions. They consist of the structural slots, the rows in order one, the two column lists in cut order, and their indexed partners. Choose arbitrary internal edges on the remaining $k$ actual labels. These choices are recovered uniquely, even when padding vertices are twins. In particular there is **no ordering of the padding labels** to count. Thus

```math
 N_0=W A(m).
```

## Upper bound with less padding

Let $`1\le t\le k`$. Select any $V$ good stars, with $`a,b,c`$ primaries in the three families, $`a+b+c=V`$. We count graphs with this additional selection for an upper bound. With $t$ further data vertices, assign the structural positions, the chosen stars, the extra set and the padding set in

```math
 \frac{n!}{(k-t)!\,t!\,a!\,b!\,c!}
```

ways. Indeed the stars within each family are unordered, and their $Q$ slots have fixed indices. Their primaries have distinct labels so these permutations act freely. We can refer to the resulting sets by their labels.

* Choose one of $3Q$ roles for each extra vertex and at most $`r(V+t)`$ total bits for rows. The structural edges, role indicators and all bit edges are then fixed.
* All incidences inside the chosen stars' partner blocks are fixed. There is **no** free partner edge between a selected star and the extras, since a selected primary already has its unique partners and each such partner has its unique primary. At most $Vt$ free edges run between selected primaries and extra primaries.
* Among the $t$ extras, every possible free pair is across the bipartition $`A_0\cup\bigcup_{i\gt0}(B_i\cup C_i)`$ versus $`B_0\cup C_0\cup\bigcup_{i\gt0}A_i`$. This bounds the number of free pairs by $`t^2/4`$. The padding contributes $`\binom{k-t}2`$ free pairs separately.
* For the incidence blocks between selected primaries use the earlier bound $`a!\,2^a(a+1)^{b+c}`$. The rows' full comparisons are required by goodness, irrespective of the extra vertices.

Divide by $W$. The $`a!`$ cancels. Since $`(a+1)^b/b!\le\binom{a+b}{b}\le2^{a+b}`$ and likewise for $c$, the two factors together cost at most $`2^{2V}`$. The factor $`2^a`$ costs at most $`2^V`$ and the number of population splits is at most $`3^V\le2^{2V}`$. We obtain

```math
 \frac{N_t}{W}\le \binom{k}{t}(3Q)^t
 2^{(r+5)V+rt+Vt+t^2/4+\binom{k-t}{2}-\binom{k}{2}} .
```

The last three terms of the exponent sum to $`3t^2/4+t/2-kt\le(1/2-k/4)t`$. Also $`\binom{k}{t}(3Q)^t\le(k^2)^t\le 2^{kt/8}`$. Indeed for $`2^u\le k\lt2^{u+1}`$ with $`u\ge8`$ use $`16(u+1)\le2^u`$ by induction. The combined exponent is therefore bounded above by

```math
 \left((r+5)V+r+V+\tfrac12-k/8\right)t\le -2t,
 \qquad k/8\ge 2(r+8)V .
```

This bound counts arbitrary failures, arbitrary extra role populations and multiple possible selections. It applies also to $`t=k`$, where there are no padding vertices at all. Summing gives

```math
 0\le\sum_{t=1}^k N_t\le W/3\lt W,\qquad
 A(m)=\left\lfloor\frac{\sum_{t=0}^k N_t}{W}\right\rfloor .
```

One oracle answer and one integer quotient suffice. The normalizer can even be recovered from the query size and the fixed comparison alone. The least passing true count found by scanning is exactly $`QV`$, so it determines $k$. The total and normalizer have $`O(n^2)`$ bits. The construction makes no inference about existence from a positive remainder. For that application use the [exact transfer](stars.md#exact-equality).

## Arithmetic checks

[Tail.lean](Tail.lean) takes the counting bound above with $`\lfloor t^2/4\rfloor`$ for the integral number of free pairs, replaces $`\binom{k}{t}(3Q)^t`$ by $`(k^2)^t`$ and clears the denominator. The proof uses integer exponents throughout, bounding $`k^2`$ by $`2^{\lfloor k/8\rfloor}`$ by induction in steps of eight. It proves the per-part margin, geometric bound and quotient under the combinatorial hypotheses. [Finite tests](threshold.py) check selection, cutoff and numerical edge cases. See [verification details](evidence.md).
