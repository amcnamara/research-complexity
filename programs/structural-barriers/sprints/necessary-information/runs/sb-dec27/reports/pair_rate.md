# The report rate when the first message is sublinear

**Hour five supervisor deduction · [chain and redesign](../../../../../OBLIGATIONS.md) · candidate.** Keep the [ordered-pair task](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task) with $b=4096$, $s=N/b$, $`k=N^2`$, and $N$ a sufficiently large power of two. Use a balanced coloring satisfying the [score comparison](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-pairs/review.md#a-direct-score-comparison). There is one such coloring for each size, fixed before any protocol. Put $`R_*=1-H_2(1/3)`$, with entropy in bits. If the supplier privately sends $p=o(N)$ bits, the observer's report must have length

```math
q\ \ge\ (C-o(1))N,\qquad C=(1-1/b)R_* .
\qquad (1)
```

This rate is attainable with **four supplier bits**. In particular it is the optimal leading rate for every budget $`4\le p=o(N)`$. The [reviewed result](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-pairs/review.md) gave $`q\gt N/2^{21}`$ for $`p\le N/2^{16}`$ and the raw table upper bound $N$. The lower bound here uses its comparison lemma, with a different distribution and a different argument after transfer. Independent review and priority are open.

The supplier knows $S$ of size $s$ and a compatible linear map. The observer has a slot, set $G$, proposed restriction and binary table $V$ on $N$ positions. The reader knows only the report and $`i\in S\cap G`$. On legal inputs the answer is $`V_i`$ for a true proposal with a unique intersection and zero otherwise. On a true proposal the observer's local gate tests uniqueness. Charge fixed maximum lengths with all control, one-way messages and no additional channels. Public descriptions and computation are free. Each legal input is fixed before independent public coins. Require success at least $2/3$ on that input.

## A planted request and a reference map

Divide the positions into $s$ blocks of $b$ letters. Take independent uniform $`X_j\in[b]`$, with $S$ consisting of these letters, one per block. Fix $`0\lt\delta\lt1`$. In the **comparison law**, independently in each block hide $`X_j`$, and with probability $`\delta`$ also hide one uniformly chosen different letter. Write $`Y_j`$ for the visible set and $G$ for their union across blocks. No intersection is present. No accuracy will be assumed on this law.

In the **planted law**, choose an independent uniform block $J$. Replace its rule by omitting just one uniformly chosen letter other than $`X_J`$. Request $`i=(J,X_J)`$. There is exactly one hit. Take the uniform compatible supplier map given $S$, an independent uniform slot, its true restriction, and an independent uniform table. Fix a tape with mean success at least $2/3$, completing unused transitions arbitrarily.

We use [inequality (1) of the pair review](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-pairs/review.md#from-one-sample-per-slot-to-a-public-reference). For each $S$, the law of $G$ has at most one hit and is independent of the map given $S$. For each message and slot, test the actual probability over $V$ of predicting the unique target bit. It belongs to the allowed grid of multiples of $`2^{-N}`$. It depends on the supplier map only through that slot's restriction once the message is fixed. The slot average and the conditional expectation over $G$ precede the maximum over messages. That maximum dominates the performance of the actual supplier. For $`p\le N`$ the comparison therefore loses at most

```math
\Delta=s(s-1)2^{-2N}+\sqrt{p\ln 2/(2k)} .
```

Here the changed ordered labels are the $s(s-1)$ pairs in $S$. The review constructs a coloring working simultaneously for all such tests. Fix the all-zero-color reference map retaining the mean over $X$. Select a maximizing message $U=U(X)$ for that reference, breaking ties deterministically, and only then fix a common slot retaining the mean. Thus we now have an observer depending just on $U,Y,V$ whose planted mean success is at least $`2/3-\Delta`$. The reference and slot are fixed parameters. No supplier encoder needs to run on an incompatible map.

## How an occasional second omission controls a swap

Work in the comparison law. For a block $j$ condition on $`A_j=(U,Y_{-j})`$. Write $`\pi`$ for the conditional law of $`X_j`$. The decision to hide a second letter in block $j$ remains independent of this background and $`X_j`$. Compare two ordered pairs consisting of a target and an omitted letter.

* In a planted block the pair $(x,y)$ has conditional mass $`\pi_x/(b-1)`$ for $`x\ne y`$.
* In a comparison block conditioned on one omission, take a uniform **visible** target. Then $(x,y)$ has mass $`\pi_y/(b-1)`$.

Their total variation distance is $`\sum_{x\lt y}|\pi_x-\pi_y|/(b-1)`$. The omitted letter is visible to the observer through its complement, so both entries must be compared.

Now condition instead on two omissions. The unordered hidden pair $`\{x,y\}`$ has mass $`(\pi_x+\pi_y)/(b-1)`$. Without $U$ the true letter is uniform on this pair given all visible sets. With $U$ its probabilities are proportional to $`\pi_x,\pi_y`$. The total variation from uniform on the pair, averaged over the pairs, is **exactly half** the preceding swap distance, since

```math
2(\pi_x+\pi_y)
\left|\frac{\pi_x}{\pi_x+\pi_y}-\frac12\right|
=|\pi_x-\pi_y|
```

on positive mass pairs. When just one letter is hidden, the posterior is a point mass with or without $U$.

Under the comparison law the letters are independent given $Y$. Hence $`\sum_j I(X_j;U\mid Y)\le I(X;U\mid Y)\le p`$. The squared distance from the posterior without $U$ is at most $`\ln(2)/2`$ times the corresponding relative entropy in bits by the [binary grouping argument](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-pairs/review.md#from-one-sample-per-slot-to-a-public-reference). Average this bound, divide by the two-omission probability $`\delta`$, apply Cauchy–Schwarz and double. The mean swap distance is at most

```math
\lambda=\sqrt{\frac{2\ln 2\,p}{s\delta}} .
```

The background has exactly the same law in both target experiments for fixed $j$. The observer and decoder need only that background, the ordered pair and independent $V$. Consequently under the comparison law with independent uniform $J$, **conditioned on one omission at $J$**, the mean success for a uniformly visible target in that block is at least $`2/3-\Delta-\lambda`$.

## Price one report for all these possible targets

For given $U,Y$ let $A$ be the union of the visible letters in blocks with one omission. Under the unconditioned comparison law $`\mathbb E|A|=s(1-\delta)(b-1)`$. Write $`e_i`$ for the decoder error over $V$ at position $i$ with this fixed background. The conditional experiment just analyzed gives

```math
\frac{\mathbb E\sum_{i\in A}e_i}{\mathbb E|A|}
\le 1/3+\Delta+\lambda .
```

Indeed each eligible position has joint weight $1/(s(b-1))$ before conditioning. This weights a background by its number of eligible positions.

At every background the same $q$-bit report $B$ predicts all these independent fair bits. Thus $`q\ge\sum_{i\in A} I(V_i;B)\ge\sum_{i\in A}(1-H_2(e_i))`$. The first step is entropy subadditivity given $B$. For the second, the answer and its error indicator recover the bit. Average and use convexity. As soon as $`1/3+\Delta+\lambda\le1/2`$ this gives

```math
q\ge s(1-\delta)(b-1)
       \left(1-H_2(1/3+\Delta+\lambda)\right).
```

For $p=o(N)$ keep $`\delta`$ fixed, take the lower limit in $N$ and then let $`\delta`$ decrease to zero. This proves (1).

## A matching report with a four-bit gate

Project the output to two bits with independent uniform linear functionals, then give every projected ambient map an independent uniform four-bit public label. Send the label of the projected supplier map. Use the [four extensions](https://github.com/amcnamara/research-complexity/blob/f0d8c12651cde530d9b25aa639996257854a98ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md#a-test-that-knows-no-normal-at-the-sender) of the projected proposal, accepting any match. A true proposal always passes. For a false proposal the projection hides a fixed discrepancy with probability $1/4$. Conditional on nonmembership the chance of a label match is at most $4/16$. Hence false acceptance is at most $7/16$. **The gate alone need not meet the final error.**

Write $g=N-s+1$. Send a reserved zero answer on rejection, on a zero local gate or when $`|G|\gt g`$. None of these decisions discards a true singleton. Otherwise pad $G$ to $g$ positions in a fixed public order. Set $`d=\lfloor g/3\rfloor-1`$. Independently generate

```math
M=\left\lceil g^2 2^g\big/\binom gd\right\rceil
```

public uniform binary centers of length $N$. Send the index of the first center with **exactly** $d$ disagreements with $V$ on the padded set. Send the reserved answer if none exists. The reader needs only the selected index and its position, without knowing $G$.

Failure has probability at most $`\exp(-g^2)`$. Conditional on finding a center, its disagreements on the padded set are uniform over all $d$-subsets. Thus the error for a true singleton is at most $`d/g+\exp(-g^2)\lt1/3`$. On a false proposal even when $`V_i=1`$, the probability of reporting one is at most $`(7/16)(1-d/g)\lt1/3`$ eventually. For $`V_i=0`$ the factor $d/g$ is smaller. The two random choices are independent. This is why using a sphere, with a lower as well as an upper bound on its error frequency, suffices.

The cost $`\lceil\log_2(M+1)\rceil=gR_*+O(\log g)`$ follows by bounding the modal mass at $d$ of a binomial law of parameter $d/g$ between $1/(g+1)$ and one. Public randomness can be large. The three-bit two-sided test in the parent does not give this upper bound merely by substitution.

## What an early disclosure can save

Suppose the reader may first send $r$ bits to the supplier and $t$ bits to the observer, both functions only of the index and public tape. Charge these separately. Put $`J_0=2^{r+t}`$. A no-hint supplier can tabulate all $`2^r`$ messages, and the observer can tabulate **all $`J_0`$ reports** for pairs of hints. Only the reader selects the true one. Hence whenever $`2^r p=o(N)`$,

```math
q\ge (C-o(1))N/J_0 .
```

This is sharp with $p=r+4$ if $`2^r(r+4)=o(N)`$ and $`B=N/J_0\to\infty`$. Publicly permute the positions into $`J_0`$ equal bins. Send the two parts of the bin address separately and have the supplier forward its part with the four-bit gate. The observer now codes only that bin. After the same rejection rules, pad its intersection with $G$ to $`g'=\lceil(1-1/b)B+B^{3/4}\rceil`$ within the bin, sending zero if the intersection is too large. For each fixed legal target and $`|G|\le g`$, the count has mean at most $(1-1/b)B+O(1)$ and variance at most $B$ by sampling without replacement conditional on that target. Overflow is $`O(B^{-1/2})`$. Use the sphere with $`d'=\lfloor(1/3-B^{-1/4})g'\rfloor`$. Its slack absorbs overflow and search failure on true proposals. The false bound still tends to at most $7/24$. The report costs $(C+o(1))B$ bits. No tradeoff is asserted for arbitrary interaction or a linear effective supplier budget.

## Verification

[Python](pair_rate.py) checks the swap identity over all 512 one-bit messages on two three-letter blocks, and checks finite sphere and error budgets. [Lean](PairRate.lean) checks the swap identity, an auxiliary deviation bound and the scalar gate estimates. The transfer, entropy argument, asymptotic rates and disclosure construction are hand arguments. No class consequence follows.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/pair_rate.py"
F="$PWD/$D/PairRate.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```
