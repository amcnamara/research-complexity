# Which batches permit the optimal rate?

**Candidate characterization.** Put $`s=2/3`$ and $`\rho=2^{-1/s}=2^{-3/2}`$. On $h$ rows let there be $h$ batches of size $`D\to\infty`$, each row in $D$ batches, and all singleton requests. The following are equivalent.

1. With $h$ private bits, some allowance $`b=o(D)`$ permits a fixed report of at most $`(\rho+o(1))h`$ bits with joint success at least $s$ on every input.
2. There is a fixed $`Z\subseteq[h]`$ of size $`o(h)`$ and one law on partitions $`\Pi`$ of the rows into blocks of size $`o(h)`$ on every draw such that

```math
\max_{S\text{ a batch}}\ \mathbb E_\Pi\left[
 |S\setminus Z|-\max_{C\in\Pi}|(S\setminus Z)\cap C|
\right]=o(D).
\qquad (1)
```

This includes the requested case of distinct batches with no repeated pair. The proof needs only the two regular degrees and equal numbers of rows and batches. No exact pair-cost premise is used. By the [regular converse](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#converse-for-every-vanishing-allowance), the rate in item 1 is optimal to first order.

## Observations and timing

As in [the model of sb-vanishing-loss](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#model), on a common independent public tape the supplier maps $`x\in[h]^h`$ to its private message before the request $S$ is known. The observer knows that message, $S$ and a binary table $`V\in\{0,1\}^h`$. It sends $q$ bits including control. The reader gets the report, $S$ and $`(x_u)_{u\in S}`$. The outputs for all late choices on that draw must agree with $`V_{x_u}`$ except on at most $b$ rows of a batch, or on no rows of a singleton. All inputs are fixed before the coins. Computation and maps are free.

The inverse direction must control even a few requests that cross many blocks. We first reduce the code to short descriptions of sets of table positions. We can afford to record descriptions for a small selection of requests in a counting argument. One selection gives reference sets for nearly all rows. A second selection tests the requests that would disagree most with these references. Near equality in the counting bound leaves little room for such disagreement.

## A list for each batch

Pad shorter reports so $`q/h\to\rho`$. Define

```math
K=\left\lfloor\sqrt{D/(b+1)}\right\rfloor,\qquad
r=\lceil q+8h/K\rceil,\qquad d=r/h,\qquad k=Kb .
```

Eventually $`K\to\infty`$, $`k=o(D)`$, $`K\log K=o(D)`$ and $`1/3\le d\le1/2`$. Enlarge the tape with independent randomness for the proof only. For each word and batch $S$ we will have a list $`L_S`$ that is either all of $`[h]`$ or an **active** set of size $r$. It misses at most $k$ row occurrences of the word on $S$ and satisfies, uniformly in fixed words and batches,

```math
\Pr(L_S\text{ active})\ge s-o(1).
\qquad (2)
```

Given the enlarged tape, the original private message and $S$, an additional $`\ell=o(D)`$ bits specify this list **and** its missed rows. This is an auxiliary description for counting. The protocol does not send it.

Fix the original tape, message and batch. The observer partitions the tables into report classes. For a fixed tuple of letters let $p$ be its success fraction over uniform tables. Sample one class with its original probability, discarding classes of size less than $`2^{h-q-4h/K}`$ and recording failure on a discard. At most $`2^{-4h/K}`$ mass is discarded. In a retained class draw $K$ independent uniform tables. By convexity applied to the conditional success fraction with discarded values set to zero, the probability that all tests pass is at least $`(2K)^{-K}`$ when $`p\ge1/K`$, for large $h$.

The [common-report count](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#converse-for-every-vanishing-allowance) gives in each retained class

```math
\Pr(\text{at least }r\text{ columns constant across the tests})
\le \frac{\binom hr 2^r 2^{K(h-r)}}{2^{K(h-q-4h/K)}}\le 2^{-2h}.
```

Choose the constant positions and values, then all remaining bits, to obtain the numerator. When fewer than $r$ columns are constant, pad them to an $r$-set by a fixed rule. If all tests passed, the tuple has at most $k$ rows outside this set. The reader gave a fixed answer at each row across the tests, so every row using a nonconstant column consumed at least one mistake. This charges repetitions by row.

For each original tape, message and slot, make $`M=(2K)^{2K}`$ independent such trials on the auxiliary tape, ignoring discards and outcomes with too many constant columns. Use the first resulting list missing at most $k$ rows, defaulting to the full alphabet if none works. The chance of default when $`p\ge1/K`$ is at most $`\exp(-(2K)^K/2)=o(1)`$, since $`K\log K=o(h)`$. For every fixed word and slot the original tape gives $`\mathbb E p\ge s`$ by the guarantee for every table. Thus $`\Pr(p\ge1/K)\ge s-1/K`$ and (2) follows. All trials can be fixed in advance independently of the word. One can take

```math
\ell=\left\lceil\log_2\left(1+M\sum_{j=0}^{k}\binom Dj\right)\right\rceil=o(D)
```

by the binary entropy bound on the partial binomial sum. On a missed row replace the slot list by the full alphabet, writing $`L_{S,u}`$ for this corrected list on $`u\in S`$. Now $`x_u\in L_{S,u}`$ always.

## Two counts for the same descriptions

Fix **any** nonempty row set $W$. Test on a uniform injection from $W$ to $`[h]`$ and independent uniform letters elsewhere. This test word $X$ is independent of the enlarged tape. All estimates below are uniform in $W$.

Choose an integer $`t\to\infty`$ so slowly that $`t(\ell+k)/D\to0`$, and set $`N=\lceil th/D\rceil`$. Fix at most $N$ reference batches covering all but $`o(h)`$ rows. Indeed $N$ independent uniform batches miss a given row with probability $`(1-D/h)^N\le e^{-t}`$ by regularity, so one such selection exists. Assign each covered row $u$ to one selected batch $`S(u)`$ containing it. This assignment precedes the word and tape.

Use the corrected list $`P_u=L_{S(u),u}`$ on assigned rows, and the full alphabet elsewhere. Call a row active if $`|P_u|=r`$. Let $n$ count active rows, $`p_u`$ be the probability of activity, and $`a_S`$ the probability that $`L_S`$ is active. We take probabilities over the test word and the enlarged tape. By (2), $`a_S\ge s-o(1)`$ for every batch. At most $`Nk=o(h)`$ assigned rows can suffer corrections on each outcome. Thus, writing $`y_+=\max(y,0)`$,

```math
\sum_u(s-p_u)_+=o(h),\qquad \mathbb E n\ge sh-o(h).
\qquad (3)
```

In addition to the references, fix any collection $J$ of at most $N$ test batches. For each fixed enlarged tape the private message and the descriptions on the references and $J$ make a record $A$ with at most $`2^{h+2N\ell}=2^{h+o(h)}`$ values. They determine the row lists and every corrected list on $J$. We will bound the probability of each record in two ways and use

```math
\mathbb E[-\ln\Pr(A\mid\text{tape})]\le(h+2N\ell)\ln2=h\ln2+o(h).
\qquad (4)
```

Here the probability inside the logarithm is evaluated at the realized record. We never encode which requests are chosen. Each test uses one predetermined collection, with bounds independent of that choice.

We recall [Brégman's bound in entropy form](https://doi.org/10.1006/jcta.1996.2727). With $`B(0)=0`$ and $`B(j)=(j!)^{1/j}`$ for $`j\ge1`$, the number of permutations respecting sets of sizes $`j_i`$ is at most $`\prod_i B(j_i)`$. Indeed if there is any such permutation, take one uniformly, then expose its entries in independent random row order. Each conditional entropy is at most the expected log number of still available options. Given the permutation, a row is uniform in order among the $`j_i`$ rows using its options. Hence its available count is uniform from one to $`j_i`$. Summing proves the bound. Transposition gives the column form. For $`0\le j\le m`$ and $`m\ge1`$,

```math
B(j)/B(m)\le\min\{1,j/m+\epsilon_m\},\qquad
\epsilon_m=2(1+\ln m)/m.
\qquad (5)
```

Monotonicity gives the cap. The integral bounds for $`\ln(j!)`$ give $`j/e\le B(j)\le(j/e)\exp((1+\ln j)/j)`$ for positive $j$. Use $`e^x\le1+2x`$ on the unit interval to get (5).

### Intersections charge disagreements

For the fixed $J$, assign disjoint row sets $`U_S\subseteq S`$ to its batches. Put $`R_u=P_u\cap L_{S,u}`$ on $`U_S`$ and $`R_u=P_u`$ elsewhere. Each record requires $`X_u\in R_u`$. For the injection on $W$, complete the incidence matrix of allowed letters to a square matrix with $`h-|W|`$ unrestricted rows. The row form of (5) bounds its permutation probability. Outside $W$ multiply the independent probabilities. Hence for any realized record on a fixed tape,

```math
\begin{aligned}
\Pr(A\mid\text{tape})
&\le\prod_u (|R_u|/h+\epsilon_h)\\[0pt]
&\le d^n\exp\left(3h\epsilon_h-\sum_u |P_u\setminus R_u|/h\right).
\end{aligned}
\qquad (6)
```

For the second line factor out $`|P_u|/h\in[1/3,1]`$ and use $`1+x\le e^x`$. Put $`g=\ln(1/d)`$. Since $`gs\to\ln2`$, (3), (4) and (6) imply

```math
\mathbb E n=sh+o(h),\qquad
\sum_u|p_u-s|=o(h),\qquad
\sum_{S\in J}\sum_{u\in U_S}\mathbb E\,|P_u\setminus L_{S,u}|/h=o(h).
\qquad (7)
```

In fact $`g\mathbb E n\ge h\ln2-o(h)`$ already spends the available leading term. Replacing the corrected lists in (7) by $`L_S`$ adds at most $`Nk=o(h)`$. For $`u\in S`$ define $`\delta_{uS}=\mathbb E\,|P_u\mathbin{\triangle}L_S|/h`$, setting it to zero for other rows. The exact identity

```math
\delta_{uS}=2\mathbb E\,|P_u\setminus L_S|/h+(1-d)(p_u-a_S)
```

and disjointness of the assigned sets now give

```math
\sum_{S\in J}\sum_{u\in U_S}\delta_{uS}=o(h)
\quad\text{uniformly for } |J|\le N.
\qquad (8)
```

Only a lower bound on $`a_S`$ was needed. This is important for a batch of negligible sampling probability.

### Columns force balanced splits

Take $J$ empty. For a fixed record let $m$ be the number of active rows in $W$, $`\beta=m/h`$, and $`f_i`$ the fraction of these $m$ lists containing letter $i$. Set $`f_i=d`$ when $m=0$. We claim

```math
\Pr(A\mid\text{tape})\le d^n
\exp\left(O(1+\ln h)-\frac{\beta^2}{32}\sum_{i=1}^h(f_i-d)^2\right).
\qquad (9)
```

For $m=0$ the bound is immediate. Otherwise use the [injection count of sb-neighbors](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/proof.md#necessity-via-injective-words-on-a-chosen-subset) on just these $m$ rows. We give the details since the density here is below one half. For a fixed record, bound its event by the product constraints from its fixed lists. Without conditioning the word on the record, those $m$ rows are a uniform injection and the independent rows outside $W$ contribute $`d^{n-m}`$. Given the uniform $m$-set of visited letters, the column bound gives probability at most the product over visited $i$ of $`c_i=B(mf_i)/B(m)`$. Sample each letter independently with probability $`\beta`$. The size equals $m$ with probability at least $`1/(h+1)`$, since $m$ is a mode. Conditional on that size the set is uniform. Thus

```math
\Pr(A\mid\text{tape})\le(h+1)d^n
\prod_i(1+\beta(c_i-d)/d).
```

Both $`\beta(c_i-d)/d`$ and $`\beta(f_i-d)/d`$ lie in $`[-1,2]`$. On this interval $`P(x)=x-x^2/32`$ is increasing with derivative at most two, and $`\ln(1+x)\le P(x)`$ for $`x\gt-1`$ by the second derivative bound. A zero factor is harmless. By (5), using the second argument in $P$ instead of the first costs at most $`2\beta\epsilon_m/d`$ in the upper bound per factor. The linear terms sum to zero since $`\sum_i f_i=hd`$. This proves (9). Again by (3) and (4),

```math
\mathbb E\left[\beta^2\sum_i(f_i-d)^2\right]=o(h).
\qquad (10)
```

For now fix any constant $`0\lt\alpha\lt1`$ and suppose $`|W|\ge\alpha h`$. By (3), $`\mathbb E m\ge s|W|-o(h)`$, so $`m\ge |W|/3`$ with probability at least $`1/2-o(1)`$. Choose a fresh uniform letter $i$. By (10) the event

```math
m\ge |W|/3,\qquad 1/4\le f_i\le3/4
\qquad (11)
```

has probability at least $1/4$ for all sufficiently large sizes, uniformly over these $W$. Indeed on the size event $`\beta\ge\alpha/3`$, and any bad letter has $`|f_i-d|\ge1/12`$. Condition on (11) and split $W$ by membership $`i\in P_u`$. Each child has at least $`|W|/12`$ rows from the active rows alone.

## From selected tests to every batch

For this $W$ choose $J$ maximizing, over **all** collections of batches,

```math
F(J)-\lambda |J|,\qquad
F(J)=\sum_u e_u(J),\qquad
e_u(J)=\max(\{0\}\cup\{\delta_{uS}:S\in J\}),\qquad \lambda=D/t.
```

These are deterministic expectations before conditioning on (11). Comparing with the empty set gives $`\lambda|J|\le F(J)\le h`$, hence $`|J|\le N`$. Assign each row of positive maximum to one maximizing batch. This is a fixed disjoint assignment, so (8) gives $`F(J)=o(h)`$. Write $`e_u^W=e_u(J)`$. Comparing with the collection obtained by adding any single batch $S$ gives

```math
\sum_{u\in S}(\delta_{uS}-e_u^W)_+\le\lambda .
\qquad (12)
```

In particular for **any** $`U\subseteq S\cap W`$ the expected number of rows of $U$ going to the other side from the bit $`\mathbf1\{i\in L_S\}`$ in the conditioned split is at most

```math
4\sum_{u\in U}\delta_{uS}\le 4\lambda+4\sum_{u\in U}e_u^W .
\qquad (13)
```

Before conditioning, a fresh uniform letter distinguishes the two lists with exactly the normalized symmetric difference probability. Conditioning costs at most a factor four. Each split uses the same law for every batch. The comparison bits only witness the loss.

### One fixed exceptional set

Start at all rows and split each node $W$ of size at least $`\alpha h`$ by a fresh draw from its conditioned law. All leaves have size below $`\alpha h`$ and at least $`\alpha h/12`$, so there are at most $`12/\alpha`$ internal nodes. Put

```math
c_u=\mathbb E\sum_{W\text{ internal}}\mathbf1\{u\in W\}e_u^W,
\qquad \xi=\frac1h\sum_u c_u,\qquad
Z=\{u:c_u\gt\sqrt{\xi}\}.
```

The uniform bound on $`F(J)`$ gives $`\xi=o(1)`$ at fixed $`\alpha`$. Thus $`|Z|\le h\sqrt{\xi}`$, also when $`\xi=0`$. This set is fixed by the tree law and precedes the final draw.

For any fixed $S$ follow its comparison bit at each split along one root-to-leaf path. A row of $`S\setminus Z`$ outside that leaf disagreed at some split containing it. Sum (13) over **all** internal nodes with $`U=(S\setminus Z)\cap W`$, conditioning on reaching the node before its fresh draw. The expected loss to the largest block is at most

```math
48\lambda/\alpha+4\sum_{u\in S\setminus Z}c_u
\le 48D/(t\alpha)+4D\sqrt{\xi}=o(D).
\qquad (14)
```

This is uniform over batches. For each integer $`j\ge2`$ take $`\alpha=1/j`$ and a size threshold beyond which the exceptional fraction and (14) divided by $D$ are both at most $1/j$. Take strictly increasing thresholds and use the corresponding law between consecutive thresholds. This proves (1), including the bound on every realized block.

## Sufficiency with the same observations

Given (1), restrict the partitions to the complement of $Z$. Let $z$ be the size of $Z$, $B$ a uniform bound on the ordinary block size, and $`\delta`$ the left side of (1) divided by $D$. Both $`z,B=o(h)`$ and $`\delta=o(1)`$. Take

```math
b=\lfloor D\sqrt{\delta}\rfloor,\qquad
f=\frac{s}{1-\sqrt{\delta}},\qquad
p=2^{-(h-\log_2\binom hz-\log_2(1+h\ln h))/(fh+B)} .
```

Eventually $`f\le1`$, $`0\lt p\le1`$ and $`p\to\rho`$. Use [the finite construction of sb-vanishing-loss](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#finite-transfer) with one change. Choose the block with the most ordinary requested rows, breaking ties publicly. This choice uses the partition and request alone. In particular it ignores the activation draw.

For clarity, lay out ordinary blocks consecutively around $h$ positions with $z$ unused places. Activate a block if its start lies in a uniform cyclic interval of $`\lceil fh\rceil`$ places. The active rows fit in its extension by $`B-1`$ places, hence number at most $`fh+B`$. Each block is active with probability at least $f$ conditional on the partition. A candidate private message has one uniform $z$-set for exceptions and an independent uniform list of size $`\min\{h,\lceil ph\rceil+B\}`$ for each active block. For a fixed word the chance all lists contain their required letters is at least $`p^{fh+B}/\binom hz`$ by sampling without replacement. At each public outcome, $`2^h`$ independent candidates miss some word with probability at most $`h^h\exp(-(1+h\ln h))\lt1`$. Fix a cover. The supplier sends the name of a covering candidate before the demand.

The observer protects the exceptional list and the chosen block list if active. Their union has at most $`M'=z+\lceil ph\rceil+B`$ positions. A common array of $`2^q`$ tables with $`q=M'+\lceil\log_2(1+h\ln3)\rceil`$ extends every assignment on up to $`M'`$ positions. Independent uniform tables fail with probability at most $`3^h\exp(-2^{q-M'})\lt1`$. The observer sends one name matching $V$ there. The reader looks up each addressed letter in that table.

The ordinary count outside the chosen block exceeds $b$ with probability at most $`D\delta/(b+1)\le\sqrt{\delta}`$, including the zero case. Activation then gives success at least $`f(1-\sqrt{\delta})=s`$ by conditioning on the partition. Requests entirely in $Z$ are always correct. Ordinary singletons succeed with probability at least $f$. This proves item 1 with all repetitions and control counted.

## Consequences for incidence graphs

A disjoint union of regular systems on uniformly sublinear components satisfies (1) with no exceptions or loss. For the converse diagnostic, (1) gives a deterministic partition with total loss $`o(hD)`$ by averaging. In the bipartite graph between rows and batches delete all incidences on $Z$ and those outside the assigned largest ordinary block of each batch. These cost $`D|Z|+o(hD)=o(hD)`$. Delete the remaining incidences of batches that lost more than half their rows, at most doubling the cost. Each surviving batch now uses at least $`D/2`$ rows in one block $C$, so at most $`2|C|`$ surviving batches can use it by the row degrees. All components have $`o(h)`$ vertices on both sides combined.

In particular a fixed singular value gap forces a **strict rate loss**. Let $A$ be the batch-by-row incidence matrix divided by $D$, with second singular value $`\sigma\le1-\kappa`$ for fixed $`\kappa\gt0`$. Write $`p_C=|C|/h`$. For any partition, decompose each block indicator into its mean and its orthogonal remainder. Since $A$ is doubly stochastic,

```math
\frac1h\sum_S\sum_C (|S\cap C|/D)^2
=\frac1h\sum_C\|A\mathbf1_C\|_2^2
\le \sigma^2+(1-\sigma^2)\sum_C p_C^2
\le \sigma^2+(1-\sigma^2)\max_C p_C.
\qquad (15)
```

The left side tends to one in expectation under (1), since the mean missing fraction even counting $Z$ as missed is at most $`|Z|/h+o(1)`$ and $`x^2\ge2x-1`$. The right side stays below one by a constant. Thus for any vanishing loss on such a sequence, $`\liminf q/h\gt\rho`$. Otherwise take a subsequence with $`q/h\le\rho+o(1)`$ and apply the inverse direction there.
