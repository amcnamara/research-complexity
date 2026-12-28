# What the table index buys

SYNTH · [Conditional result](clock.md) · [Counting proofs](Chain.lean) · [Controls](limits.py)

## Fixed-table convergence

Suppose a baseline deterministic procedure with a common time bound has a vanishing fraction of wrong promised bits on dyadic blocks for **each fixed table**. The first failure in replacing [(1) of the result](clock.md#conditional-result) by this premise is the use of a common onset at tolerance $`1/128`$ for the growing census indices.

For example, for $`L\in I_W`$ modify that baseline to force zero whenever the query description has at least $`\lfloor(\log_2 W)/20\rfloor`$ bits. A length and prefix scan fits the same common exponential bound. For every fixed description the change affects only finitely many lengths. The [explicit construction](clock.md#literal-table-width) with $`\kappa=1/10`$ stores all $`\lceil n/10\rceil`$ bits of the index, including leading zeros, and its length is at least that many bits. Even at $`t=1`$ all index bits are present. Since $`W=4N`$ this forces zero on every marker eventually.

Take one fixed source accepting every word at positive powers of two and none elsewhere. Counting length and checking the binary expansion fits $`O((r+1)\log(r+2))`$ time and hence the target deadline eventually. Each large block has one high offset, zero. The modified baseline defeats the census decoder there. This is a construction **conditional on a baseline**, specific to the moving descriptions and this readout. The source itself is easy. At a known constant cap and fixed source one can instead use the [same thresholds](bracket.md#finite-statement) with that cap, one fixed literal table per index across all blocks. The common seed, code and cost estimates still hold, and a maximum over finitely many onsets suffices.

## How many monotone tables must a transcript distinguish?

Here the unknown input is a hidden support. The decoder sees only the prescribed row answers, with no access to the representation of the support. Each distinct table has $W$ binary rows, monotone on supports, and up to $E$ adversarial edits **separately**. An adaptive decoder may choose each new table from the whole preceding transcript. Reading an entire table on the first access only helps, and later accesses are cached. The lower bounds also hold for monotone probability rows with arbitrary allowed gap completions, by taking as clean rows one monotone threshold completion at $`1/2`$. That completion always respects the two promises.

Already on the chain of supports $`\varnothing,\{1\},\ldots,\{1,\ldots,K\}`$ the sharp conditions for this experiment are

```math
L_0=\left\lfloor\frac{W}{2E+1}\right\rfloor,\qquad
mL_0\ge K\quad\text{in parallel},\qquad
(1+L_0)^q\ge K+1\quad\text{adaptively}.
\qquad (1)
```

Here $m$ is the number of parallel tables and $q$ the maximum number of tables inspected on any adaptive transcript. The receiver supplied the adaptive midpoint argument for radius $E$, including the required order of changes. [Chain.lean](Chain.lean) checks the radius and bin calculations, adaptive recursion, total change and integer packing bounds.

**Parallel lower bound.** Every adjacent pair needs some table with at least $`2E+1`$ changes between their clean words. Otherwise each table separately has a common edited word and the two inputs can yield the same transcript. Assign the pair to one such table. A row flips at most once, so each table receives at most $`L_0`$ pairs. This gives the integer bound as well as $`mW\ge K(2E+1)`$.

**Adaptive lower bound.** Given the current possibilities, sort the bits of the proposed table by their first flip along that chain. Put always-one bits first and always-zero bits last. Break simultaneous ties in any fixed order. Insert the skipped weights one flip at a time. In the resulting path of words $`P_0,\ldots,P_W`$, every clean reply is the word at its own weight and distances are weight differences.

Group possible weights by $`j=\lfloor w/(2E+1)\rfloor`$. All members of a bin can receive the common edited reply

```math
P_{\min(W,j(2E+1)+E)} .
```

The path must pass through **all** the nested words. Between `00` and `11` an arbitrary middle word `01` would be two edits away from `10`. There are at most $`L_0+1`$ bins. Each can have at most $`(L_0+1)^{q-1}`$ hidden inputs by applying the same argument to the continuation on its common reply. With zero queries there can be at most one. This proves (1) by induction. All answers along a transcript are compatible with each surviving input because budgets are separate and a table is never charged twice.

**Attainment on the known chain.** For parallel tables split the $K$ adjacent cuts into groups of at most $`L_0`$. Within each group repeat each cut test $`2E+1`$ times. Each comparison is recovered by majority. For adaptive tables divide the current ordered possibilities into at most $`L_0+1`$ consecutive parts as equally as possible, repeating their separating cuts in one table. Queries at later steps are fresh or can be read from a previously recovered answer. Whenever (1) holds this leaves one possibility by the last round. If $`L_0=0`$, no positive $K$ is possible. These attaining tests use the known chain order. For unrestricted exact supports in the sparse regime the [census construction](clock.md#uniform-decoding) supplies the corresponding **orders** of growth with no order promise on the support. Indeed on full and empty events its predicates are monotone existential tests of positive subsets. All $T$ observations agree at each label.

**Unspecified vanishing rate.** To be correct eventually against every $`E=o(W)`$, a sequence of parallel layouts must use $`\Omega(K)`$ tables for growing $K$. Otherwise along a subsequence with $`m/K\to0`$ take $`E=\lceil mW/K\rceil`$, zero elsewhere, contradicting (1). Similarly, on any subsequence where $`q/\log K\to0`$, put $`b=\lfloor K^{1/(2\max(q,1))}\rfloor\to\infty`$ and $`E=\lceil W/b\rceil`$ there, zero elsewhere. Eventually $`L_0+1\le b`$ and $`b^q\le\sqrt K`$. Thus $`\Omega(\log K)`$ adaptive tables are needed. These statements quantify over adversarial reports. They give no time lower bound for an algorithm that knows its source, chooses a different representation or exploits special structure of the error sets.

## Which intermediate responses are free?

[The earlier collection bound](https://github.com/amcnamara/research-complexity/blob/8e087762ac29e8d7235e9424e9998dd5e8e7238d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/cover.md#when-higher-positive-certificates-cannot-help) allows **any** clean vector between the monotone outputs on $H$ and on $S$, independently in every row. Under that requirement a linear number of tables cannot generally suffice. For example, put $`m=K`$ and $`E=\lfloor W/K^{1/4}\rfloor`$, with $`W=4N`$ and $`K=\lceil N^{1/10}\rceil`$ in the finite comparison. Then $`L_0=\Theta(K^{1/4})`$, $`mL_0=o(N)`$ and the [previous bound (4)](https://github.com/amcnamara/research-complexity/blob/8e087762ac29e8d7235e9424e9998dd5e8e7238d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/cover.md#range-and-boundaries) permits support cap at most $`O(L_0\sqrt m)=O(K^{3/4})`$. The same separation holds with power-of-two rounding.

In the actual experiment the free replies occur only where the **queried table's** probability is intermediate. The same $`H,S`$ can force opposite replies. Give offset zero fraction one, offset one fraction either $`3/8`$ or $`\lfloor2N/3\rfloor/N`$, and all other offsets fraction zero. Both alternatives have the same mandatory and possible sets. At growing $K$, eventually $`3/8\le u_2-\delta`$ and $`\lfloor2N/3\rfloor/N\ge u_2+\delta`$ because $`1/N=o(\delta)`$. Thus the two alternatives force zero and one respectively at every marker position of table two. Each is realized by one fixed deterministic source. Detect the offsets by length, compare three or $n$ initial bits with the indicated integer and use the denominator $`2^n=N`$ for the latter comparison. All costs fit $`O(N(n+1)^{O(1)})`$ time. The census estimates one actual tuple of fractions through positive witnesses and exploits agreement on good seeds. It does not assign a consistent bit to all repetitions of an unpromised query.

## A wider alternative

The initial comparison uses $4K$ equally spaced open bands between $`1/3`$ and $`2/3`$, each of width $`1/(12K)`$, and one table for every pair of a band and a proposed census size. Test at the band midpoint on both halves. At most $K$ bands contain a fraction in their open interior. For each other band all labels are at least $`\delta'=1/(24K)`$ away from its midpoint, including those at endpoints. With uniform absolute error **strictly** below $`\delta'`$ the empirical set is fixed. All marker majorities in that band therefore answer exact size comparisons. Choose the largest positive census there, using empty if none, and decode its data. Finish by majority per label over bands only after these separate decodings. All unpromised source labels can vary in the allowed output.

For this version replace $T$ by $`16n/(\delta')^2`$, costing four times as many samples. Using two fresh increments as in [DECIDE's count estimate](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence) costs $`O(T^8/N)`$ after the union over all labels, vanishing if $`\kappa\lt 1/16`$. The [larger even power](clock.md#paying-for-simultaneous-concentration) also works with (2) there. All versions use the same $4N$ seed budget by adjusting the chunk count. There are $`4K^2`$ tables, so require $`\beta+2\kappa\lt \nu/2`$ in place of the single-index width condition, still $`\xi+3\kappa\lt 1/2`$. For example $`\beta=\xi=1/10,\ \kappa=1/25`$ works even with two increments. The same per-table errors, inclusive replay and polynomial decoding apply, with at most $`4K^2W`$ calls. The primary decreasing-threshold proof avoids this second index.

## Arithmetic control

For a fixed positive integer $c$, the easy square spectrum $`2c(t+1)^2`$ for all nonnegative $t$ is recognized by divisibility by $2c$ and a positive-square test on the quotient. This takes polynomial unary time including the input scan. It does not require the clean records above. At the complete instance the eligible root can carry an arbitrary computation. The proof supplies no reduction of that decision to the sparse promised regime. Neither the cost of describing a hidden set nor its recovery from restricted replies is a necessary cost of deciding existence at one graph size.
