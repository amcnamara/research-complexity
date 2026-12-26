# Mean, maximum and support at the boundary

Use [the same single guard and gate model](construction.md) and write $`C=20h+88`$ for an arbitrary supplied instance on $n$ bits. A law at success $p$ must work separately on every pivot and tested pair. Let $U$ be its mean gate count, $V$ its maximum, and $`Q_1`$ the minimum cost of a single vector passing every test on this instance. None of the upper constructions is required to imitate the law it replaces.

## Nine equal draws

The first [two assignment rules](construction.md#four-ways-to-assign-requests) suffice with just nine equiprobable choices. Take six tournament orders and three orders with both diagonals bidirectional.

Index a singleton request by $`(k,l)`$, its label and the unique position outside the label and the tested edge. With vertices in cyclic order $`(a,b,c,d)`$ the tournament rule misses exactly $`(c,d)`$ and $`(d,a)`$ of either sign. Indeed the missing arrows are $`c\to a`$ on triangle $`a,b,c`$ and $`d\to b`$ on triangle $`b,c,d`$. Take the three directed two-step paths $`(0,i,j)`$ for $`(i,j)=(1,2),(2,3),(3,1)`$ and their reversals. They partition the twelve ordered pairs of distinct vertices. Use each path as $`(c,d,a)`$ and the remaining vertex as $b$.

For the other three choices, take each perfect matching of the four vertices once as the pair of diagonals. This rule misses exactly the double labels on those diagonals, for both signs. Thus **every request is omitted exactly once** over the nine draws, giving $`p=8/9`$ and $`V\le C`$.

Taking any $`t\le9`$ entries uniformly guarantees $`1-1/t`$. For any number $m$ of equiprobable entries, repeat each of the nine orders either $`\lfloor m/9\rfloor`$ or $`\lceil m/9\rceil`$ times, for a total of $m$. Every test succeeds with probability at least $`\lfloor8m/9\rfloor/m`$. Improving this last guarantee on the grid of probabilities with denominator $m$ would strictly beat $`8/9`$.

There is an unconditional limit on what fewer choices could save. Any draw of probability strictly above $`1-p`$ passes every test. Otherwise its failing test would have too much error. Consequently a law on $t$ atoms with $`p\gt 1-1/t`$ obeys

```math
V\ge Q_1,\qquad U\ge Q_1/t.
\qquad (11)
```

This applies at the endpoint for at most eight atoms and at any strict improvement for at most nine. At nine atoms and endpoint success, if there is no exact atom then all nine probabilities must be equal. This does not prove that nine are necessary for polynomial feasibility, since polynomial exact size is open.

## Inverse polynomial excess with no support restriction

Now take the [four-tag instance (6)](converse.md) on $`n+4`$ inputs based on any $n$-input source. Here $P$ denotes minimum exact positive size on the **original pivotal set**, and $C$ uses the lifted continuation size $`h'`$. Recall $`Q_1\le P\le4Q_1+19`$ from [the exact six-pair comparison](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md#a-direct-price-comparison). The upper bound broadcasts the data separator. The lower bound conjoins four three-bit majorities on singleton tags.

Put $`p=8/9+\delta`$, $`0\lt\delta\le1/9`$. Define $`D(m)=2^k k(k+1)/2`$ with $`k=\lceil\log_2 m\rceil`$ for $`m\ge1`$. For any law of finite mean on this lifted instance,

```math
J=\left\lceil\frac{n+2}{\delta^2}\right\rceil,\qquad
P\le 2J(U+1)+D(J).
\qquad (12)
```

Choose one of the twelve ORs in [the score (8)](converse.md#a-score-with-a-sharp-error-budget) uniformly, independently of one vector draw. Its two inputs come from the **same** singleton tag evaluation, so it costs at most one vector plus one gate. Its mean is at least $`8/9+\delta`$ on low data pivots and at most $`8/9-\delta/2`$ on high data pivots. Use the midpoint $`8/9+\delta/4`$ to compare the empirical average of $J$ independent trials. By [Hoeffding's inequality, Theorem 1](https://doi.org/10.1080/01621459.1963.10500830) the probability of an error at any pivot is at most

```math
2^n\exp(-9J\delta^2/8)\lt 1/4.
```

By Markov's inequality the chance that total trial cost exceeds $`2J(U+1)`$ is at most one half. Fix a list avoiding both failures. Its empirical cut costs at most $`D(J)`$ positive gates. With a maximum cap replace $`2J(U+1)`$ by $`J(V+1)`$.

For clarity, [Batcher's bitonic sorting network](https://doi.org/10.1145/1468075.1468121) on a power of two uses $`k(k+1)/2`$ stages of disjoint comparisons, each a binary AND and a binary OR. Pad by zeros. To see correctness on bits, join oppositely sorted halves, so the ones form a single cyclic interval. Comparing antipodal positions puts the smaller bits in one half and the larger bits in the other. When the interval has length at most half the smaller half is all zero. Otherwise the larger half is all one. The remaining half again has its ones in a cyclic interval by projection modulo the half length, using the complementary zero interval in the second case. Recursing in parallel merges in $k$ stages. Summing the successive merge depths gives the stated cost for any one cut or all cuts together.

In particular a universal polynomial **mean** bound at any guaranteed inverse polynomial excess yields polynomial exact last-NOT deletion by (12) and $`S_0(f)\le P+h`$. The lifted size is linear in $`n+B+1`$, so inverse polynomial excess at its own size suffices. Conversely an exact positive circuit on any original instance supplies a perfect vector by broadcasting the increasing answer, which forces only deletions at low pivots and only insertions at high ones. The universal polynomial mean and maximum questions therefore coincide at such excess.

## Arbitrarily small excess on few atoms

Continue on the lifted instance. For a law on $t$ atoms with any $`\delta\gt0`$,

```math
P\le 4t\min(V,U/\delta) + O\big(t^2\log^3(2t)\big).
\qquad (13)
```

For a maximum bound use every atom. For a mean bound drop atoms of mass less than $`\delta/t`$ without renormalizing. The discarded mass is at most $`\delta`$. The expected score on low pivots was at least $`32/3+12\delta`$ and loses at most $`12\delta`$. On high pivots it was at most $`32/3-6\delta`$ and cannot increase. The cut at $`32/3`$ on the retained weighted sum is therefore exact. Four copies per retained vector cost at most $`4tV`$ or $`4tU/\delta`$, respectively. There are at most $`12t`$ ORs.

Here is the weight accounting used also in [the earlier small-support comparison (6)](https://github.com/amcnamara/research-complexity/blob/8e3a0df5e49717a8672ba73048debb793f00112d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md). For a nonconstant nonnegative weighted cut on $m$ bits, move its threshold between the largest rejecting and smallest accepting sums on the finite cube. Scale to margin one on both sides. The resulting weak inequalities in weights and threshold, all variables nonnegative, have a feasible vertex. For example, minimize their sum, whose nonempty sublevel sets are compact when restricted to the nonnegative orthant. A vertex satisfies $`m+1`$ independent tight constraints. Clearing determinants yields nonnegative integer coefficients of $`O(m\log(2m))`$ bits by the determinant expansion, since system entries and right sides have absolute value at most one.

Use [Beimel and Weinreb's carry construction, §2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3). Add as a constant the difference between a larger power of two and the integer threshold, choosing that power also larger than all integer weights. In each binary column sort the selected input bits, the constant bit and the unary incoming carry. Keep every second threshold as the next unary carry. At most $`m+1`$ carry bits suffice by induction. The first carry beyond the last column indicates acceptance. The column cost is $`O(m\log^2(2m))`$ by the sorting bound in (12), giving the overhead of (13) at $`m\le12t`$. A constant cut needs no gates.

Thus polynomial support and polynomial maximum with any strictly positive excess already imply exact polynomial deletion in the universal problem. At ten atoms the mean conclusion is different. Mix nine endpoint draws with an exact vector with respective total probabilities $`1-9\delta`$ and $`9\delta`$. Together with (13), this gives

```math
\frac{\delta}{40}\big(P-O(1)\big)
\ \le\ \inf_{\text{at most ten atoms}}U
\ \le\ (1-9\delta)C+9\delta P.
\qquad (14)
```

Every such maximum is at least $`(P-O(1))/40`$. For at most nine atoms even the mean is at least $`(P-19)/36`$ by (11). A vanishingly rare exact vector can always be made affordable in mean for **some** positive excess. For example use $`\delta=1/(9(P+1))`$. These are comparisons with the unknown $P$, without a hardness assumption on it.

## Equal weights and fair bits

A law uniform on $m$ entries, with repetitions allowed, that attains $`8/9`$ must strictly exceed it when $`9\nmid m`$. Each test has integral failure count at most $`\lfloor m/9\rfloor`$. For any strict excess, compare the sum of all $`12m`$ ORs with $`32m/3`$ on the lifted instance. The strict expectation gap from (9) suffices, giving

```math
P\le4mU+12m+D(12m).
\qquad (15)
```

The first term is exactly the budget for four copies of every entry before simplification. In particular a **fixed budget of fair bits** $b$ per draw, padding unused bits, has $`m=2^b`$. At endpoint success, polynomial mean and $`b=O(\log(n+B+1))`$ would give polynomial deletion. With nine equal choices the integral constraint disappears. The original question allows arbitrary probability masses.

In contrast, $`2n+4`$ fair bits suffice for a strict improvement on any $n$-input instance at maximum size $`C+n+3`$ with an unrestricted nonuniform chooser. Use $`n+4`$ bits to give the nine entries preimage counts differing by at most one. Independently choose a uniform raw word $z$ with $n$ bits.

* If $`f(z)=1`$, OR the conjunction of positions in $z$ into each of the four signals. At every affected pivot $`x\supseteq z`$ we have $`f(x)=1`$, hence $`G(x)=0`$. The forced ones can only delete bits there.
* If $`f(z)=0`$, AND the disjunction of positions outside $z$ into each signal. At every affected pivot $`x\subseteq z`$ the guard is one and the forced zeros can only insert bits.

This [positive correction technique](https://github.com/amcnamara/research-complexity/blob/8e3a0df5e49717a8672ba73048debb793f00112d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#if-only-strictness-is-required) preserves every success and repairs every test when $`z=x`$. The per-test error is at most

```math
(1/9+2^{-(n+4)})(1-2^{-n})
\le 1/9-(7/144)2^{-n}.
```

The word and its correct answer are fixed in the drawn circuit description, independently of the input and tested pair. Only positive gates occur in the draw. This is a bound on gate cost and the number of coin bits under the stated model, with no uniform generation claim.
