# Reducing the cost before the cut

The [direct implementation](readers.md#uniformity-preparation-and-decision) searches over entire tables. There is a smaller deterministic construction of schedules for the **same obstruction**. It still has substantial cost before the cut. All computations here take place as part of preparing the next possible batch, without seeing its letters.

Write $`m=\lfloor\log_2 q\rfloor`$. With the original choice $`p=64\cdot 2^b`$, the graph preparation can use at most

```math
2^{O_\mu(Z\sqrt m)}\,\mathrm{poly}_\mu(N)
```

steps altogether, retaining the $o(BQ)$ comparison on all large even exponents. At arbitrary fixed fractions of $BQ$ on a subsequence, one can even keep the full time through halt, including all earlier preparations, at most $`2^{O_{\mu,c,w}(Z)}\mathrm{poly}_\mu(N)`$. Neither statement provides a fast decision.

## Search only for the needed property

The number $W$ and all dimensions are as in [the graph proof](strips.md). Use the same proof with the vertex threshold $2W$ in the auxiliary property replaced throughout by

```math
V_0=\lfloor 2W/(p+1)\rfloor .
```

In the one-step argument the parent level sets of a child set have no more vertices than the child set. In the final argument the number of used ancestors on any level is at most the number of used vertices in the final graph. Hence (1) still holds for edge sets of size at most $W$ using at most $`V_0`$ vertices. This suffices. A putative counterexample with all used degrees greater than $p$ has at most $`2W/(p+1)`$ used vertices by double counting. The revised construction need only enforce this restricted version. The through-read and individual controls require just the increasing injections and their dimensions.

## Deciding each shift by conditional expectation

At one depth the parent graph is already fixed and passes its auxiliary property. Enumerate precisely the tests in [the one-step argument](strips.md#a-numerical-bound-that-survives-one-step). For each vertex set $S$ up to the new threshold, use the threshold $k$ and the endpoint histories and current lists there. The following records are enough to enumerate just the extendible choices.

* On each path give the past cost of each child on that path. Require agreement wherever two paths mention the same child. At every ancestor check the multiplicity limits counting each named child once. These tests are sufficient because the other children can take the maximum cost $a$.
* Give the current lists in increasing child order with all default entries omitted. Check the child count bounds as before. No data outside these records affect the old numbers or eligibility of edges inside $S$.

Let a bad event mean at least $`2^{k-1}|S|`$ **additional** eligible parents as defined in the proof. The expected number of bad events over all these tests is strictly less than one for large lengths. All tests have description length $`O(qV_0)`$ and there are at most $`2^{O(qV_0)}`$ tests. Use canonical sorted lists and fixed widths for the headers.

Fix shifts one by one, evaluating for every candidate the conditional expectation of the number of bad events. Choose a minimizer, breaking ties in integer order. This does not increase the expectation since the old value is the average over candidates. At completion the value is an integer below one, hence zero. This supplies the next level. Use the ordinary fallback if an initial test fails at a small length, including failure of the expected-number check.

Here is a direct finite way to perform the evaluations. In a particular test the additional-parent indicators are independent over still unassigned edges. For each edge let $z$ count the shifts in $`\{0,\ldots,J-1\}`$ yielding an additional eligible parent. For an assigned edge use $J$ or zero according to its fixed outcome. Take zero for irrelevant edges. The coefficients of

```math
\prod_e (J-z_e+z_e X)
```

divided by $`J^{\#\text{parent edges}}`$ give the exact distribution of the number of additional parents. Add the coefficients from the test threshold upward. The denominator is common across tests and candidates at that depth. This uses only integer arithmetic. With at most $`Q^{14}`$ edges, all arrays, indices, counts, products, sums over tests and the table so far have polynomial bit length in $N$. The counts of favorable shifts can be obtained by scanning the child pairs. Repeated scans and ordinary integer arithmetic on the single work tape suffice with polynomial overhead **per test**. No simultaneous storage of exponentially many tests is required. The number of candidate assignments evaluated across all levels is polynomial as well, since only the next shift is being set.

This gives $`2^{O(qV_0)}\mathrm{poly}_\mu(N)`$ steps for a predicted batch. Since $`qV_0=O(qD/p)=O(Z\sqrt m)`$ with the original $p$, earlier predictions and schedule installation fit the first claimed bound. This is an optional replacement for whole-table search.

## Fixed fractions with a smaller exponent in preparation

This variant uses the same four roles with a different schedule, still fixed before the coefficients. On even exponents $n$ write $`k=\lfloor\log_2 n\rfloor`$ and use

```math
g=2^{1+\nu_2(k)},\qquad s=g^2,\qquad p=\lfloor q/g^4\rfloor .
```

Use ordinary storage when any required size test fails, in particular if $`p\lt64\cdot2^b`$. All other parameters, including the graph dimensions defined from $q$ and $K$, are unchanged. At each fixed $g$ the tests eventually succeed. The first two movement terms in [the physical estimate](readers.md#total-steps-from-the-cut) sum to at most $`C_\mu BQ/g`$ for an implementation constant independent of $g$ and sufficiently large lengths. Indeed $`(g+1)/s\le2/g`$ and $`(g+1)ps/q\le2/g`$. The per-slot polynomial costs are absorbed since $`g\le q`$ on enabled lengths and $K$ grows faster than any polynomial in $n$ there. The final report remains $o(BQ)$.

Choose a fixed power of two $g$ large enough for every prescribed positive coefficient $`c_i`$ and width $`w_i D`$, and consider the infinitely many $k$ with that value of $g$. Take $`n=2^{k+1}-2`$ in each interval. In this interval the parameter $g$ is constant. The bound on $`qV_0`$ there is $`O(g^4 Z)`$ for all enabled lengths. Every earlier interval has exponent less than $`2^k`$. Even the crude $`O(qD)`$ bound on its search exponent, at its own parameters, is $o(Z)$ at the selected length by exponential growth in $n$. Thus all earlier predictions fit the second bound, including failures and all input retention. The marker fallback has the same time upper order. The coefficient in that upper bound can depend on the imposed fractions and widths via the chosen subsequence. The readers receive none of those constants.
