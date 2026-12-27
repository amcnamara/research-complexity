# Linear edits are necessary and sufficient with fresh local coins

**UPDATE · candidate hand proof.** The [randomized search](choice.md) answers with one-sided error and $`O(d)`$ distinct changes on every path for every array. The bound below matches this order on typical arrays. It improves the [first unlimited-coin estimate](floor.md) by sharing sampled positions across different orders of edits. Even here the only output is the delayed answer bit.

## Statement

Use the [same one-head local model](choice.md#setting-and-quantitative-answer), with unlimited fresh fair coins, arbitrary common random preparation before the query, unlimited travel, almost sure halting and error at most $`1/3`$ per input. Let $E$ count distinct cells actually changed through the answer. Restoring a cell does not remove it from this count. Put $`r=\lceil2^{3d/4}\rceil`$.

Fix the machine $M$. There is a $`\beta_M\gt0`$ such that, for all sufficiently large $d$, except on a set of arrays of probability at most $`2^{-dr/2}`$, the following holds for **every** allowed preparation law on the array. Except on a set of addresses of fraction less than $`2^{-d/4}`$,

```math
\Pr[\text{accept and }E\le \lfloor\beta_M d\rfloor\mid i,A[i]]
\le 1/3+2/d .
\qquad (1)
```

On each of those addresses at least $`1/3-2/d`$ probability is on acceptance with more changes. The [exponential analogue](sites.md#uniform-bound) applies to the union with distinct choice sites. The separation between those costs is exponential.

## Size of an approximate description

Fix now a preparation and suffix length $n$. Mark the starting head position as an anchor. Give changes there for free throughout this proof. Let $`E'`$ count all other distinct sites changed and put $`0\le e\le n`$. We will approximate the profile of probabilities of acceptance with $`E'\le e`$ for all words of length $n$ to additive error $`1/n`$. This suffices since $`E'\le E`$ and even the enlarged event cannot accept a negative more often than the machine does.

Use binary logarithms. Set

```math
L=\lfloor n/64\rfloor,\qquad
F=(e+1)\log(2+n/(e+1))+\log(n+2).
```

For sufficiently large $n$, descriptions of the following **bit length** suffice,

```math
2^{L+O_M(F)} .
\qquad (2)
```

This includes all the information for evaluation. The decoder need not be efficient. In particular a description is not an extra lookup facility in the physical machine.

Trim to a finite interval with acceptance loss at most $`n^{-2}`$ on every word, as in [the first estimate](floor.md#an-approximation-to-the-acceptance-profile). The old set $U$ consists of the anchor and every changed position. A gap is a nonempty component of its complement on the trimmed line. Old sites stay old even when restored. An **epoch** starts on an old site and ends at the next first change outside $U$, or at the answer. Keep the [pending move convention](floor.md#event-convention) so the head is at the newly changed site at the start of the next epoch. Kill a path on a new change beyond budget. Omit rejection and divergence. There are at most $`e+1`$ epochs.

Write $h$ for the number of bit consumptions strictly before the ending action within this epoch. Exclude a consumption simultaneous with the new edit. The sum of $h$ along any path is at most $n$. Call an outcome short if $`h\le L`$ and long otherwise. The probabilities of all short outcomes, including their $h$, depend on at most the first $`L+1`$ letters still available with a persistent end marker. No matter how long silent work takes, a short outcome cannot inspect anything further.

## Step 1. Keep a small table for long outcomes

Fix $U$. The old assignment, starting old site, state and remaining word may vary. At most $`e+1`$ sites belong to $U$. There is a table of $`G^{O(e+1)}\mathrm{poly}_M(n)`$ states, for alphabet size $G$, describing approximate long outcomes from **all** these starts. The possible new positions for such outcomes lie in a fixed list of $`\mathrm{poly}_M(n)`$ sites depending on $U$, shared by all old assignments. Here and below take the old control and assignment after an epoch as part of its outcome.

Specifically, use [the single old-set construction](floor.md#reusing-one-support-for-all-assignments) at `fbf478b4044d964ce115adfa92a9e63e5b790a35` with event horizon $`n+1`$. Stop at the first new site or answer. Count $h$ with a finite counter in this **description**. Give short endings value zero. For long outcomes use two value tests.

1. Give a long acceptance or allowed new change value one. This measures retained long mass.
2. Give that acceptance value one and a new change the true trimmed probability of subsequent budgeted acceptance from its resulting configuration.

At an intermediate event use the true expectation of the selected test from the successor until epoch end. Index the functions by the remaining word, the number of advances already consumed in this epoch, the old assignment and the test number. The tests still number at most $`2^{O_M(n+e+\log(n+2))}`$. The point $y$ of a trial event is an **argument** of the function. The tests need not index all possible $y$ separately. No continuation table is encoded. The earlier proof gives both expectations to within $`\delta=n^{-4}`$ by using per-event error at most $`\delta/(n+1)`$. Its empirical supports have polynomial size because they use the logarithm of the test count. In particular this applies even after arbitrarily many silent visits to old sites. The table evaluates long outcomes by discarding its short endings.

Combine these approximate long outcomes with **exact** short outcomes. Multiply both parts by $`1/(1+\delta)`$ at each epoch. The first test ensures that this gives a subprobability transition, and the second gives one-step error at most $`2\delta`$ against the true continuation values. The resulting process, called the reference process below, differs in acceptance by at most $`2(e+1)\delta`$ by backward induction. Fix all long tables for all possible old sets before any sampling below. Their dependence on $U$ is allowed. Dependence on the discovery order is unnecessary because the assignment and all relevant physical data are already specified.

## Step 2. Group short changes by the last trip inside a gap

For each gap and each entry side and arriving label use the [conditional first-event law](density.md#use-inside-a-gap) after a departure from an old endpoint. Denote this entry specification, including the gap, by $g$. Call the trip productive if, before hitting any old site, it consumes a bit, makes a first change or answers. The first event conditional on productivity has a law determined just by $g$ and the original symbols in the gap. The label includes the currently scanned letter. The other old symbols and the rest of the input cannot affect this law.

Given productivity, let $`R_{g,l,w}`$ be the subdistribution of a first change at $y$ in this same trip with exactly $l$ earlier consumptions in the trip. Here $w$ is the remaining word at departure. If the trip returns to an old site before changing a cell or has another ending, it contributes nothing. For zero productivity use zero mass.

Fix an epoch start and word. For $`0\le l\le h\le L`$ let $`p_{h,l,g}(y,\xi)`$ denote the reference probability of a short new edit at $y$, ending data $`\xi`$, with the specified $h$ and last trip of type $g$ and length $l$ in consumptions. Then, writing $`w_{h-l}`$ for the remaining word after $`h-l`$ consumptions,

```math
\sum_\xi p_{h,l,g}(y,\xi)
\le c_{h-l}(g)\,R_{g,l,w_{h-l}}(y),
\qquad \sum_g c_j(g)\le 1 .
\qquad (3)
```

Indeed take $`c_j(g)`$ to be the probability in the exact trimmed epoch of starting a productive trip of type $g$ with $j$ previous consumptions. There can be at most one productive trip at that count. If it returns without ending the epoch it has consumed a bit. One can sum over the finite departure histories, weighting each by its productivity probability. After conditioning on productivity, the remaining behavior inside the gap until first change, answer or return is independent of the earlier path for the given entry and unread word. Summing out the old assignment gives (3), with the reference scaling only decreasing the left side. In particular a rare individual departure can be retried without charging a factor for the number of failures.

## Step 3. A path budget for likelihood ratios

For each pair $`(g,l)`$ fix the law $`\pi_{g,l}`$ in [the density lemma](density.md#one-distribution-covering-every-accuracy-scale) at `2962e2dc440e9deedb4fcb38ec7583d9c815d794`, independent of $w$. On a short new edit let $R$ and $`\pi`$ denote the corresponding laws in (3). Charge the nonnegative integer

```math
b=1+4\lceil\log(h+2)\rceil
 +\left\lceil\log\max\{1,R(y)/\pi(y)\}\right\rceil .
\qquad (4)
```

All other outcomes, including omitted mass treated as rejection, cost one. The charge is for analysis and encoding. The machine never computes it.

There is a constant $`C_M`$ such that at **any** epoch start of the reference process the least integer $`Z\ge0`$ satisfying $`b\le C_M(\log(h+2)+Z)`$ has $`\Pr[Z\gt j]\le 2^{-j}`$ for all integers $`j\ge0`$. For other outcomes set $`Z=0`$, using $`h=0`$ on omitted mass. For fixed $h,l$ use the density lemma at scale $`j+4\lceil\log(h+2)\rceil`$ and $`l\le h`$. Equation (3) permits summing over $g$ with no extra factor. Increasing $`C_M`$ absorbs the charges in (4). It remains to sum $`2^{-j}(h+2)^{-4}`$ over $`0\le l\le h`$ and $`h\ge0`$. The sum is at most $`2^{-j}`$.

Consequently the conditional expectation of $`2^{Z/2}`$ is at most $`1+\sum_{j\ge1}2^{j/2}2^{1-j}\lt 6`$. Pad with zeros up to $`e+1`$ epochs. By iterated conditioning and Markov's inequality, except with probability $`n^{-2}`$,

```math
\sum Z\le 2((e+1)\log 6+2\log n).
```

Concavity gives $`\sum\log(h+2)\le(e+1)\log(2+n/(e+1))`$ with zero padding. Thus a fixed integer $`K=O_M(F)`$ suffices to cap the total charge, losing at most $`n^{-2}`$ acceptance on each word. Enforce this cap in the reference process.

## Step 4. One sample per possible gap entry and local length

Independently sample **one** position $`Y_{g,l}`$ from $`\pi_{g,l}`$ for every possible physical gap, entering side and label, and every $`l\le L`$. This is over a finite, possibly enormous, population. The description size will use only reachable parts.

For each short new change replace its transition weight by

```math
{\bf1}_{Y_{g,l}=y}\frac{p_{h,l,g}(y,\xi)}{\pi_{g,l}(y)} .
\qquad (5)
```

Ignore zero-probability outcomes. Leave long transitions and short halts unchanged. Reuse the same sample for all epochs and histories having this gap and key, including across different old assignments. Keep the same cap on (4). Let the score of a word be the sum over retained accepting paths of the products of these weights.

**Unbiasedness.** Expand the score on the fixed, unsampled reference paths, with the sample indicators still present. A key appears in a path product only when the gap is split by a new change. That open interval then permanently disappears, even if the cell is restored. Unsuccessful visits did not use a sampled factor. The factors on every fixed path therefore concern distinct independent variables. Taking expectations cancels all denominators in (5). This argument would fail if earlier decisions to return from the gap were computed by subtracting its sampled outgoing mass. Here short weights are direct probabilities, and long tables were fixed in advance. The expected score equals the capped reference acceptance probability.

**Boundedness.** The sampled weights need not sum to one. Temporarily discount every weight by $`2^{-b}`$. For fixed $h,l$, sum (5) over the selected destination, group $g$ and ending data. By (3) and (4) the discounted sum is at most $`(h+2)^{-4}/2`$. Summing over all $h,l$ gives at most half. All other outcomes together cost at most the other half after discounting. Thus discounted transitions give a subprobability process even for a very unlucky sample. Since each retained path has total charge at most $K$, every score lies in $`[0,2^K]`$.

## Step 5. Count destinations without paying for their order

For fixed samples we bound the number of reachable sets $U$ over **all** words and paths. There are at most 64 long epochs on a path since each spends more than $`n/64`$ input bits. Number these long changes chronologically. They separate at most 65 phases of short changes.

Encode a reachable set by two ordered binary trees rooted in the initial gaps to the left and right of the anchor. The first change in a gap is its root. Its two subtrees correspond to the new gaps to the left and right. Empty subtrees are allowed. These are the gap trees of the [deterministic edit argument](../tape-update-edits/edits.md#locating-all-edits-without-specifying-their-order-in-time) at `64db6cc7e53ec3150d64efff9ca86b5fee13a664`, adapted to sampled locations.

* The shapes cost $`O(e+1)`$ bits by preorder with null children. Label each node by its phase for a short change, or by its long change number, at constant cost.
* On short nodes give the entering side and label and the nonnegative integer $l$. The physical gap is supplied by the ancestors. Its sampled position is now specified. The sum of these $l$ is at most $n$ because they count consumptions in distinct epochs. Length-prefixed binary codes and concavity cost $`O_M(F)`$ bits in total.
* On each long node give the index of its new position in the fixed polynomial-size list from Step 1 for the old set just before that change. This costs $`O_M(\log(n+2))`$ bits altogether, since at most 64 positions use such a list.

To recover the set given the preparation, long tables and sampled choices, process each short phase in ancestor-first order, then perform its next long change if present. Changes in disjoint gaps within one phase do not affect each other's sampled locations. At each long change the complete old set required for its list is now known. A final partial phase gives the same argument for any reachable intermediate set. Thus there are at most $`2^{O_M(F)}`$ sets. This counts reachable states **for each fixed sample**. The evaluator will not receive the preparation, a tree, a position index on the original tape or a random oracle.

## Step 6. Encode the scores and take their mean

Number the reachable old sets arbitrarily. At an epoch boundary include the set number, old assignment, head site within this set, control and remaining charge. This costs $`O_M(F)`$ bits per state name, since $`G^{e+1}`$ assignments and the budget are covered. Include long-table states, event counters, and input cursors if needed. The state count is still $`2^{O_M(F)}`$. Here are details of the data to store.

* For short outcomes index a table by the current state and up to $`L+1`$ unread letters, padding with the marker. There are fewer than $`2^{L+2}`$ such suffix prefixes. Store the successor weights, consumption counts and charges directly, aggregated by these fields. The successors already have set numbers. The likelihood ratio, and hence the charge, depends on no later letters because only a report after $l$ earlier consumptions in the last trip is tested. Entries exceeding the remaining charge are dropped.
* For long outcomes store the transition tables in Step 1 and retain only long endings. These tables read subsequent letters by actual event consumption. Apply the scaling and any accounting discount just once per long branch. The short and long contributions are added. The evaluation computes a weighted sum from the given word, so it may inspect a prefix and also evaluate a separate long contribution starting at the same input offset.
* There are at most $`2^{L+O_M(F)}`$ numeric entries. For precision one can store **undiscounted** nonnegative weights rounded down to multiples of $`2^{-n^4}`$. Nonzero retained short weights are at most $`2^K`$ even after aggregation by charge, by the discounted row bound. The long tables have ordinary subprobability entries. All dimensions, successors and such weights take polynomially many bits per entry. To check rounding, every score expands into paths of length $`O((n+1)^2)`$ since there are at most $`e+1`$ epochs and each long computation uses at most $`n+1`$ events plus fixed overhead. Each step has at most $`2^{O_M(n)}`$ possible terms and magnitude at most $`2^{O_M(n)}`$. Telescoping each path product and summing costs at most $`2^{-n^4+O_M(n^3)}`$ absolute error. Missing mass is never reassigned to acceptance.

Use $`O(n^3\,2^{2K})`$ independent samples of the whole score construction. By [bounded-variable sampling](sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones) after division by $`2^K`$, their average simultaneously approximates the capped reference probabilities on all $`2^n`$ words to within $`1/(4n)`$ for some list. Clip the rounded mean to the unit interval. The sample list, precision and state names fit in (2). The trimming, epoch approximation, charge truncation and rounding errors together with the sampling error are at most $`1/n`$ for large $n$. This proves the description claim.

## From a description to a positive-query bound

Set $`n=2d`$ and $`e=\lfloor\beta_M d\rfloor`$. Take $`\beta_M`$ small enough that (2) is at most $`2^{d/2}`$ bits for large $d$. Indeed $`L\le d/32`$ and $`\beta\log(2+2/\beta)`$ tends to zero as $`\beta`$ decreases to zero.

For each common preparation distribution choose $`O(n^3)`$ actual preparations with mean profile within $`1/n`$ on every query, by the same sampling argument. Replace each profile by its description. The total error in the mean is at most $`2/n`$. Declare every pair with resulting mean strictly above $`1/3+2/n`$. No wrong pair is declared. Every correct pair whose actual probability of acceptance with $`E\le e`$ exceeds $`1/3+4/n`$ is declared since $`E'\le E`$.

A fixed description list declaring at least $r$ distinct addresses forces at least $`dr`$ specified array bits, or is inconsistent. Union over the at most $`2^{O(n^3)2^{d/2}}`$ lists gives probability at most $`2^{-dr/2}`$ for large $d$. Since $`(r-1)/2^d\lt2^{-d/4}`$, this proves (1).

The source of the linear bound is the limit on how many different positions can be selected **reliably per bit consumed between first edits**. It does not charge a fixed price to each coin toss. The proof requires one common preparation and fresh local choices. A guess that knows the future or an independent pointer tracking the chronological coin stream is outside the argument. This is a result about addressing under a short query and gives no total-time conclusion for circuit membership.
