# A linear rank obstruction for dense codegree scores

## Directional model and theorem

Take all sufficiently large vertex orders $v$, $`n=\binom v2`$ labelled edge bits and the predicate $F$ of having a clique of size $`h=\lceil v/2\rceil`$. A test thresholds a sum

```math
H(x)=\sum_{i\lt j}f_{ij}(d_i(x),d_j(x),x_{ij},c_{ij}(x)),
\qquad c_{ij}(x)=\sum_{z\ne i,j}x_{iz}x_{jz}.
\qquad (9)
```

Here $`d_i`$ is ordinary degree. The real maps may be arbitrary nondecreasing functions of the four displayed coordinates, different at every labelled pair and in every test. A fixed order of the endpoints is used. Coordinatewise monotonicity on attained tuples suffices. Every tuple used in the differences below occurs at some pair of the current graph, hence is attainable at any fixed pair by relabelling. No restriction on the number of thresholds folded into an individual summand is imposed. Constants and nonnegative multipliers are allowed.

Use [the shared directional model](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/degree.md#which-implication-fails). There is one nondecreasing integer rank $`0\le R\lt K`$. A raw entry consists of a rank, a conjunction of present edges and a weight name in $`\{0,\ldots,n\}`$. A yes at its actual rank has a true entry there with name at most its weight. On a no every true entry at the actual rank has name at least its weight. At each yes of rank $j$, at most $`b-1`$ true tests from a common pool must jointly imply $`R\ge j`$ on the cube. The choice can vary arbitrarily with the yes. Include the chosen guard as one further test by counting the required bits. Count the entire guard list in the pool size $N$, taken at least one.

**Theorem.** If $b$ is fixed and $N$ polynomial, then $`K=\Omega_b(n)`$. More generally, take $`d=\lfloor (v-h)/32\rfloor`$. For positive integers satisfying

```math
2^{24}b^2\le d,\qquad b\ln(Nv)=o(v)
\quad\text{we have}\quad Kb^2=\Omega(n).
\qquad (10)
```

This is a restriction on the representation even with free tests. It has no ordinary circuit premise.

**Scheduled form.** Use $T$ from [equation (8)](split.md#stronger-bound-when-the-two-budgets-are-separate) as the number of steps per block in [the graph's list (7)](graph.md#exact-weights-and-synchronization). Take any initial $`1\le K\le dT`$ pairs and retain any nonempty subsequence of $p$ of them. For a retained pair $`(a,c)`$ of new index $j$ starting at zero, ask only the following.

* On each yes of weight $a$ at rank $j$, one can choose at most $b$ true tests so that every no at weight $c$ preserving them has rank strictly above $j$.

Even this is impossible for a nondecreasing rank with values from zero through $`p-1`$. Allow the pool and the rank to be chosen after the subsequence. The constants in (10) and the growth bound are understood uniformly if many schedules are considered.

The directional hypotheses imply this property. The no would retain the lower cut and, in case of equal rank, also the name at most $a$, contradicting $`c\gt a`$. Conversely, taking all pairs proves the global obstruction whenever $`K\le dT`$. Since $`d=\Theta(v)`$ and $`T\ge d/(2^{25}b^2)`$, the theorem follows from the scheduled form.

## Prepare both orders of payment before assigning labels

At level $r$, let $D$ and $`C_r`$ be given by [equations (4) and (5)](graph.md#four-coordinates-at-a-step). For each test and each unordered pair of labels form two nonnegative arrays, suppressing the test and level indices.

```math
\begin{aligned}
\Delta_{ij} &= f_{ij}(D,D,1,C_r)-f_{ij}(D,D,0,C_r),\\[0pt]
w_{ij} &= f_{ij}(D,D,1,D-1)-f_{ij}(D,D,1,D-2).
\end{aligned}
\qquad (11)
```

Use the same entry in either orientation. This is possible because the degrees in these differences are equal. If the pool is empty of scores, add a zero one. Randomly label the graph roles, including the matching slots, by a uniform permutation of the $v$ labels.

**Incident losses.** On each side condition just on the union of its $d$ main and $d$ companion labels. The split there is uniform, so [the strengthened split bound](split.md#stronger-bound-when-the-two-budgets-are-separate) applies to the array $w$ restricted to that union. Except with the probability in (3), after any earlier steps of this block fewer than $`m=\lceil d/(8b)\rceil`$ fresh main endpoints are bad. This works even if the earlier choices used the whole labelling. Indeed fewer than $T$ main and at most $`2b(T-1)`$ companion rows per side have been advanced. For each test the split conclusion holds jointly over all such removals.

**Direct loss.** Put $`k=\lfloor d^2/(16b)\rfloor`$. Sort all $n$ pairs by decreasing $`\Delta_{ij}`$, breaking ties by label. We require more than $bT$ of the first $k$ pairs in the particular outside matching of this block. We prove exponentially small failure in $`d/b`$, allowing orders concentrated at very few vertices.

Let $`g_i`$ be the degree of label $i$ in the graph of the first $k$ pairs. The $`2d`$ matching slots receive a uniform sample of distinct labels. Set $`Z=\sum g_i/v`$ over those slots. For clarity, the exponential moment bound for sampling without replacement used here is

```math
\mathbb E \exp(Z)
\le \left(v^{-1}\sum_i \exp(g_i/v)\right)^{2d}
\le \exp\left(4d(\mathrm e-1)k/v^2\right)
\le \exp(k/(8v)).
```

The first inequality follows by averaging products of distinct entries. For nonnegative numbers with given sum that average is maximized at equality. Indeed at a maximizer of minimum sum of squares, replacing two unequal entries by their mean leaves the terms using just one unchanged in total and can only increase terms using both, a contradiction. This is also the [sampling comparison of Hoeffding](https://arxiv.org/pdf/1309.4029#page=2). Next use the chord bound for the exponential on the unit interval and $`\sum g_i=2k`$, then $`64d\le v`$. Hence the chance that the matching slots together meet more than half the first $k$ edges is at most $`\exp(-3k/(8v))`$.

Reveal the matching one edge at a time. Until the exposed vertices meet more than half the prefix, the next edge hits it with conditional probability at least $`q=k/(2n)`$. After the first violation, count every remaining trial as a success. For the resulting number $X$ of successes, iteration of the conditional bound gives

```math
\Pr[X\le dq/2]\le 2^{dq/2}\mathbb E[2^{-X}]
\le 2^{dq/2}(1-q/2)^d
\le \exp(-(1-\ln 2)dq/2).
```

This avoids conditioning on the final set of sampled vertices while exposing pairs. With no violation the count is the actual number of prefix hits. Eventually $`n\le 2^{12} d^2`$ and $`k\ge d^2/(32b)`$, so

```math
dq/2=dk/(4n)\ge d/(2^{19}b)\gt bT .
```

Both failure probabilities are at most $`\exp(-\Omega(d/b))`$. A union bound for the two split events and the matching event over $Nd$ choices of test and block succeeds by (10). No independence of the good events is required. Fix one successful labelling for all steps.

## A simultaneous response

Take the at most $b$ tests selected at a retained equality. On each side exclude the bad fresh main labels for all of them, at most $`b(m-1)\lt d/8`$ labels. Fewer than $T$ have advanced. Thus more than $`d/2`$ candidates remain per side. Between the two sides exclude the top $k$ pairs for each of the selected direct orders. This discards at most $`bk\le d^2/16`$ pairs. Choose one pair $`e=\{a_0,a_1\}`$ left over.

For each selected test choose a distinct fresh matching edge from its direct prefix. Even the last selection is possible since the whole block uses only $bT$ matching edges and all edges of this matching are disjoint. On each side choose two distinct qualifying companions for the test at the chosen endpoint, also unused for any other selected test in this step. The split bound offers $`2b`$ qualifying choices for each. Fill to $b$ matching edges and $`2b`$ companions per side by arbitrary eligible choices. Advance these and the main endpoints. Write $x$ for the old graph, $y$ for the result after all these additions and deletion of $e$, and $`x'=y\cup\{e\}`$. The graph proof makes $x$ and $x'$ yes inputs and $y$ a no.

For a given test, use [the changes to the four coordinates](graph.md#four-coordinates-at-a-step). The old score minus the new score on the deleted pair is at most $`\Delta_e`$. The gain on its assigned matching edge $z$ is at least $`\Delta_z\ge\Delta_e`$. Now use (2) for each side $i$, with columns $`F_i`$ the other fresh main vertices there. Let $p,q$ be the two companions assigned to the test on this side. The **total** loss at $`\{a_i,j\}`$ for $`j\in F_i`$ is at most $`L_{a_i}`$. The total gain at $`\{p,j\},\{q,j\}`$ for those same columns is at least

```math
G_p(a_i)+G_q(a_i)\ge L_{a_i}.
```

These pairs are all distinct and separate from $e$ and $z$. [Every other pair](graph.md#all-remaining-incident-pairs) has coordinatewise nondecrease. Adding the inequalities proves $`H(y)\ge H(x)`$ for this test. **The same $y$ works for all selected tests and the raw guard.** There is no averaging of scores across different inputs.

## Induction through retained pairs

Maintain a yes whose rank is at least the number of previously retained pairs. Start at the initial graph. On a retained pair with rank equal to its new index, the response gives a heavier no with rank strictly higher by the scheduled property. Restoring the edge preserves that lower bound. At every omitted pair, even at equality, and at every retained overshoot, simply make the same numbers of eligible advances with no deletion. At the end of a block complete the remaining advances if needed. All these latter changes are monotone and have the exact weights of (7). This proves the invariant and finally requires rank at least $p$, impossible.

The proof needs one common rank on the chosen subsequence and one pool at that leaf. It places no compatibility conditions on the choices made at other leaves.
