# Two small one-way messages preserve every rank fall

**SPREAD · reuse · candidate.** On the width-seven selector, even a partition into arbitrary port classes chosen after seeing the circuit gives exactly the original unweighted count, provided the joint count vector has subexponential range. The result extends to the two communication tests below. The proof pairs **every** integer rank through the last negative, with all positives on one increasing input chain. The negatives may change their covering tables. This is a limitation of one ordered reduction.

## Fixed inputs and count

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled Lift2 split graph of order $v$, ordered link trees, matching, request order, constants and first-core singleton charge fixed before budgets. Among $P=16v$ ports a positive contains a coherent assignment of binary edge addresses. A negative is contained in the tuple word satisfying the local parity equations from common two-entry edge tables. Both closures require zero error. Gap answers are free. In these nonuniform circuits pay for every physical binary AND, OR and unary NOT once, including input complements and shared producers. Constants, wires, inputs, fan-out and depth are free.

Use the [width-seven decision](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319` and the [independent review](../l3-review-windows/review.md) through `1f42985a23d9f3b842688c7f2759ab1c7040c197`. Use its 64-cycle grouping. At each group list the crossing incidence strings admitting internal edge addresses and enabled tuples. Sum the affine dimensions of their binary hulls to get $R$, counting an empty list as zero. The number $D$ of crossing incidences has $`D+1\le v/1200`$ eventually. Also $`D=\Theta(P)`$ by connectivity and bounded group size. The left-to-right binary selector with unused high leaves has actual NOT-input word $`p=\lfloor R/7\rfloor`$, high bit first.

On the whole cube let $A$ be a monotone vector in a product of chains. Form the attained promised cells $`(p,A)`$ with all signs appearing at each. Use the [unweighted grid](../l3-spread/grid.md#which-cells-force-an-increase) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb`. Along a strictly increasing cell chain in product order, charge one per adjacent pair when the first cell supports a positive, the second supports a negative and $p$ strictly increases. Let $F$ be one plus the largest total ending at a cell supporting a negative. Both signs can appear at one cell. The two inputs for a charged step need not be comparable.

Every negative has $`R\le D-2`$. Indeed every proper group has positive even boundary by connectivity and four-regularity. An empty list already loses at least two dimensions. With nonempty lists and total loss at most one, at most one group has a proper hull. Any point of that hull extends across all other groups, since the incident crossing edges are distinct variables. But summing the covering table equations inside each group cancels internal contributions and gives an affine equation on its entire hull. A common assignment would cancel the crossings too, contradicting the odd charge. Consequently

```math
 F\le F_0=1+\left\lfloor\frac{D-2}{7}\right\rfloor . \qquad (1)
```

## Two cuts of the observation

Greedily choose two disjoint sets of $m$ oriented crossing edges each, all $4m$ endpoint groups distinct. One can take $`m=\Theta(P)`$ since the quotient has bounded maximum degree and $D/2$ edges, counting multiplicities. At the first endpoint of each chosen edge let $z$ be the all-zero tuple and $t$ the tuple with just the chosen address one. Call the other endpoint its partner.

Use a vector $B$ such that $A$ is determined by $`(B,R)`$, for instance $B=A$. Only $A$ must be monotone. For each cut below hold the specified ports on the first side. Each assignment there gives a **row**, the function sending every remaining port assignment to the value of $B$. Equality means agreement for every common completion. Equivalently, count the messages needed for deterministic exact one-way evaluation, with no public randomness and arbitrary local computation.

* **Low.** On the first set take all sixteen ports at each first endpoint. For a subset $I$ of indices allow exactly $t$ at the indices in $I$ and exactly $z$ elsewhere.
* **High.** On the second set take only the port of $t$ at each first endpoint. Enable it precisely on a subset $X$ of indices. The other fifteen ports there belong to the completion.

**Criterion.** Suppose both cuts have two distinct equal-cardinality subsets giving the same row, within each cut. Then $F=F_0$. In particular it suffices that each cut has fewer than $`\binom m{\lfloor m/2\rfloor}`$ rows, as holds with $o(P)$ bits per message. Conversely even one saved level forces, in at least one cut of **every** such pair, distinct rows throughout each fixed-cardinality layer. Thus it costs at least $`m-\log_2(m+1)`$ bits there. This is a one-way observation cost. There is no communication restriction on the original binary gates.

For any sum of contributions from individually enabled ports in a commutative monoid, transmit the partial sum by filling the complementary ports with zero. Combining with the other partial sum suffices. Thus the criterion applies to a joint sum with $`2^{o(P)}`$ possible values on the full cube, even followed by arbitrary processing with $R$ giving a monotone result. Examples include arbitrary nonnegative weighted sums, overlapping counts and counts capped separately under saturating addition, subject to this **joint** range bound before final processing. For $c$ disjoint classes the count vector has at most $`(1+P/c)^c`$ values by the arithmetic-geometric mean inequality. Every $c=o(P)$ therefore qualifies, in particular every constant $c$.

## Pairing the two signs

Use collisions $I,J$ on the low cut and $X,Y$ on the high cut. Choose $`c_0\in I\setminus J`$, $`a\in X\setminus Y`$ and $`b\in Y\setminus X`$. A conflict requiring one at the partner and zero at the first endpoint is sufficient for a negative. Put constant table offsets on a path from the charged vertex to that partner (empty if equal), zero elsewhere. Toggle the address-one entry on the conflicting edge. The only restrictions are exactly these two pins, regardless of whether the path uses the edge. Further deletions preserve rejection. This uses the [ordered-sign witnesses](../../reports/2026-12-28-ordered-signs.md) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce`.

**Start.** On the low edges use $I$ at the first endpoints of the positive. Freeze each partner to the matching single tuple, zero away from this edge. Change just $I$ to $J$ for the negative. The edge at $c_0$ conflicts. For both inputs the local ranks of the frozen endpoint tuples are the same. All these groups are disjoint. The two values of $B$ agree for every common completion, so whenever the ranks agree the observations coincide.

**Prepare the second collision.** Keep both ends of the low pairs frozen. At the high first endpoints use the following final sets of allowed tuples.

| Site | Common ports apart from $t$ | Status of $t$ |
|---|---|---|
| $a,b$ | All eight with chosen bit zero | According to $X$ |
| Other high first endpoints | All fifteen others | According to $X$ |

Pin just the partner bit of $a$ to one. All other unmentioned vertices will eventually allow all tuples. Fix a coherent witness with ones precisely on the low edges in $I$ and the high edge at $a$. The common high configuration above contains it.

To start at rank zero, at each high first endpoint and the partner of $a$ initially allow just its witness tuple. Elsewhere outside the frozen low endpoints fix all crossing incidences to the witness and leave internal addresses free. Release those ordinary crossing pins one at a time. Then enlarge each high first endpoint and the partner of $a$ to its stated set one tuple at a time. In a group with a special vertex, all other vertices have unrestricted internal addresses throughout. Its boundary list is the product of the projection of that vertex's set onto its crossing bits and the free or pinned bits at other vertices. The same description with no special factor works elsewhere. Hence each change adds zero or one dimension. The low switch preserves dimensions and keeps supplying a matching negative at every step.

**Switch and finish.** Keep the positive unchanged. Now use $I$ on both sides and change $X$ to $Y$ for the negative. This changes only the high cut, so the two values of $B$ again agree. The negative conflicts on $a$. Among the high first endpoints, one of $a,b$ loses one dimension on each input and the other loses none. Indeed the extra point $t$ extends the zero-bit hyperplane to full affine dimension. Deleting just $t$ from sixteen also leaves full affine dimension, hence so does projection to crossing coordinates. The partner of $a$ loses one on both inputs. Total ranks agree exactly.

Release each frozen low vertex to all tuples, one tuple at a time, identically on both sides. Its group contains no other special vertex, so again every jump is at most one. The high negative stays valid, equality of observations persists and the ending rank is $D-2$. In the entire construction the positive only gained ports. Its observations are therefore nondecreasing. Taking the paired cells at ranks $`0,7,\ldots,7\lfloor(D-2)/7\rfloor`$ charges every step until equality in (1). No larger count is possible even with zero side information. The same argument works with any positive integer width in place of seven.

## Physical meaning and checks

All class thresholds together cost at most $`\sum_i n_i(n_i+1)\le P(P+1)`$ gates for class sizes $`n_i`$, by inserting each bit into a unary prefix count with one AND and one OR per threshold. Where (1) is tight one may use level $`\min(p,F_0-1)`$ directly. Use the reviewed rank thresholds and binary flag selection for $F_0$ leaves before padding, at most $`4(2^{\lceil\log_2 F_0\rceil}-1)`$ gates including $`\lceil\log_2 F_0\rceil`$ NOTs. Run the reviewed seven-offset decision for the selected start. OR in $`[R\ge D-1]`$ because no such input is negative. This covers any ranks past the last tested interval. With the $`O(P^2)`$ shared rank table and all class thresholds included, total size is $`O(P^6)=o(P^8)`$. The observations cannot decrease this count of levels. This does not require an implementation to return unused counts. An arbitrary weighted summary still needs its own producer budget if computed.

[Collide.lean](Collide.lean) checks the sufficient collision inequality $`(m+1)\lvert S\rvert\lt 2^m`$ for a message set $S$ and the level lower bound from paired ranks for any positive width. Lean 4.19.0 with trust zero and warnings as errors reports `propext`, `Classical.choice` and `Quot.sound` for `opposite_swaps` and only `propext` for `saturation`. The graph and witness construction are by hand.

Run `python3 -B rows.py` in this directory. [The replay](rows.py) uses small four-regular rings with consecutive groups of sizes one, two and three. It checks 162 paths and 74,196 paired states, recomputing boundary lists, dimensions, counts, positive inclusion and containment in actual path-table columns. The first test failed on releasing a low partner prematurely. The proof holds both endpoints to the switch. The replay uses selected collisions and small graphs, independent of the asymptotic host estimate.
