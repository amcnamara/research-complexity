# Checking resampling at one original prefix

**CHECK · i20-check-access · 20 December 2026.** Both [RANK guarantees](i20-rank-access.md) at `3841451fb` hold. I previously reviewed [full conditional access](i20-check-robust.md) and [unlinked suffix moments](i20-check-repeats.md). Before reading this proof I flagged off-trajectory likelihood queries, rare columns and reuse after adaptive compression. My independent checks use prefix mass transport, a posterior basis estimate and exhaustive omission of training words. I reported a budget rounding issue in the parent Python code separately.

For a law $P$ on $N$ letters with alphabet sizes at most $q$, each independent trajectory has one predetermined cut for extra draws of its suffix, conditionally independent of each other and the original suffix given that original prefix. Exact ordinary joint rank at most $r$ at every cut needs one extra draw per such path. If arbitrary rank-at-most-$r$ probability fits have joint TV errors $`\alpha_t`$, the second guarantee uses polynomially many extra draws per path at the same cut. With probability at least $`1-\zeta`$ the respective deployed word TV bounds are $\varepsilon$ and $`80\sum_t\alpha_t+\varepsilon`$. Width is $`O_r((N/\varepsilon)^{r-1})`$ with time-dependent kernels and fresh local randomness. Training is polynomial for fixed rank in $`N,q,1/\varepsilon,\log(1/\zeta)`$ and rational input lengths. An internal clock costs a further factor at most $`N+1`$.

## What the deployed states actually remember

Fix all later suffix maps and define $`C=(X_{t+1},S_{t+1})`$ on real words, with terminal state constant. Write $`M_{uc}=P(U=u,C=c)`$ for original prefix $U$ and $`H_{us}=\sum_{h(c)=s}M_{uc}`$ for the compressed joint table. If $A$ emits a letter and successor from a label, and $G$ is the current generated prefix-label law, then

```math
2D(GA,M)\le\|G-H\|_1+\|HA-M\|_1 .
```

Indeed, sum absolute discrepancies first over output columns for each fixed prefix. Row sums of $A$ are one, even when the two prefix masses disagree. Reindexing a column as the appended letter and successor is bijective. Thus the original joint errors $`D(HA,M)`$ add from the empirical root to the complete word. This also controls prefixes absent in training and generated histories impossible under $P$. Deployed states never have to be computed from generated futures.

Let $w$ denote the column masses, $`z_c`$ their prefix posteriors. Under the ideal decoder proportional to $w$ within each group, the reconstructed column is $`w_c`$ times the group posterior. Replacing the group posterior by an arbitrary center $`v_s`$ therefore gives the upper bound $`2\sum_c w_c D(z_c,v_{h(c)})`$ by convexity. Using decoder masses $`\widehat w`$ instead adds at most $`2D(w,\widehat w)`$. Insert the table of estimated masses paired with their group names. The group marginal change costs at most the full mass change, even with a group absent on one side.

## Single sibling

All batches, including the root, can be collected in advance. For each cut condition on later batches alone. Evaluating the fixed suffix maps on two continuations gives the joint law $`H'_{cd}=\mathbb E[p_U(c)p_U(d)]`$ for $`p_u=P(C=\cdot\mid U=u)`$. This estimates the Gram matrix of $`f_c=p_\cdot(c)/w_c`$ under prefix measure after division by $`w_c w_d`$. No extension of a new path occurs.

For a direct energy proof take an orthonormal basis $`e_j`$ of the positive-mass densities' span in prefix $`L^2`$. Its size is at most $r$ by linear grouping and diagonal scaling on positive marginal supports. Parseval and conditional Jensen give

```math
\sum_c w_c\|f_c\|_2^2=\sum_j\mathbb E[\mathbb E(e_j(U)\mid C)^2]\le\sum_j\mathbb E[e_j(U)^2]\le r .
```

The span contains one by averaging. Mean-one densities have affine dimension at most $`r-1`$ and $`s_c=1+\|f_c\|_2^2`$ has mean at most $`1+r`$.

Use the parent's $`L,\tau=1/L,B,\gamma,b`$. Hoeffding at tolerance $b$ on $`B+B^2`$ events costs at most $`\zeta/(4N)`$ and requires no independence between events. On retained masses the two marginal products are at least $`\gamma^2`$ and differ by at most $`2b`$. Thus each Gram error is at most $`3b/\gamma^4`$. The four terms in a squared distance have total error at most $`3\tau^2/16`$, even if the raw estimate is negative. Removing empirical masses below $`2\gamma`$ and estimated scales above $`L^2`$ loses at most $`3B\gamma+2(1+r)\tau^2\lt1`$. Scale ratios on the tested pairs are at most $`5/4`$. At the acceptance threshold $`4\tau^2\widehat s_c^2`$, a match costs distance at most $`4\tau s_c`$, while a rejection implies distance above $`\tau s_c`$. The posterior TV is at most half that distance.

In the scale shell $`[4^j,4^{j+1})`$ all centers are within $`2^{j+1}`$ of one. Balls of radius $`\tau4^j/2`$ are disjoint by the later member's rejection. Volume gives at most $`(1+4L/2^j)^{r-1}`$ centers, at most $`(8L/2^j)^{r-1}`$ since $`4^j\le L^2+\tau^2`$. Summing gives the parent's cap for $`r\ge2`$. Rank one gives a single density. The joint loss is bounded by

```math
4\tau(1+r)+6B\gamma+4(1+r)\tau^2+Bb\le16(r+1)\tau.
```

## Repeated suffixes and inconsistent fits

Keep each of the $m$ original sample **indices** as a separate row with mass $`1/m`$, even if prefix names repeat. The measured table $T$ uses $R$ continuations per such row. Normalize the fixed fitted rows, filling zeros with one normalized nonzero row. Row extraction, duplication, scaling and suffix grouping preserve the rank bound. Inserting the unnormalized fit charges at most the joint plus marginal errors, so the mean original conditional discrepancy is bounded by $`2\alpha_t`$. Hoeffding adds $\tau$ for sampling prefixes. All measured compressed rows are within $\tau$ of the true ones using coordinate error $`2\tau/B`$. Hence for the comparison table $Q$ on these indices, $`\Delta=D(T,Q)\le2\alpha_t+2\tau`$.

The same normalization argument applied to columns charges $`2\Delta`$ under measured masses, including columns missing in $Q$. Fitted posteriors have diameter at most one and affine dimension at most $`r-1`$. Disjoint balls of radius $`\tau/2`$ inside radius $`1+\tau/2`$ give a covering by $`W=(1+2L)^{r-1}`$ centers. Snapping each used center to its nearest assigned measured member at most doubles mean distance. This gives measured center cost at most $`4\Delta+2\tau`$.

I checked the [single-swap bound of Arya et al.](https://scholars.duke.edu/publication/789854) with the parent's stopping tolerance. Match optimal centers to nearest current ones, prioritizing self matches. Open each missing optimum once, closing a unique match when available. Other closures use each unmatched current center at most twice since a degree $`d\ge2`$ consumes only $d$ slots and supplies $`d-1`$ unmatched centers in the count. For each client with old and optimal distances $a,b$, opening its missing optimum saves $`a-b`$. Otherwise a closure can reroute it through its optimum's surviving match at cost at most $`b+(a+b)`$. Shared optima have $`b-a\ge0`$. Thus total proposed change is at most five times optimum minus current cost, also with coincident points. The at most $k$ proposals together cost at least $`-\tau`$ in changes. At most $`k/\tau`$ improving steps are possible. The joint error on $T$ is at most twice this final center cost.

Rounding each decoder row to denominator $BL$ changes any row loss by at most $\tau$. A union bound over $`W^B(BL+1)^{BW}`$ choices on **true** sampled rows costs $`3\tau`$ including two roundings. Replacing measured rows by those true rows costs $`2\tau`$ by contraction. Combined, the layer loses at most $`40\Delta+27\tau\le80\alpha_t+107\tau`$. Each of the three repeated-sample events has failure probability at most $`\zeta/(4N)`$ by the parent's $m,R$. Fresh root frequencies cost $\tau$ at the same failure budget. Union over conditional failures and addition of the errors with the two specified choices of $L$ prove the claims, also for $`N=1`$.

All operations use finite counts or rational comparisons. The search grid enters only through its log size. A product of the positive column counts clears the distinct posterior denominators, with another factor $`2mR`$ covering weighted TV costs. These lengths and swap counts are polynomial for fixed rank. The [earlier compiler](i20-rank-robust.md) at `2f7b0149b` buys exponent $`(r-1)/2`$ with broader queries. [Liu and Moitra v1, Definitions 1.1–1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow chosen histories and polynomial dependence on rank. This review makes no priority claim. Approximate fits with only one sibling remain outside this proof because the mean squared density can grow with alphabet size.

## Distinct controls and implementation status

[Python](i20-check-access.py) checks the following exactly.

* A binary law on 000, 011, 101, 111 has masses proportional to 5, 2, 1, 3. Take all binary suffix partitions at both cuts and independently omit one word before estimating each of the three decoder tables. All 4096 runs passed, with a positive group absent in 768 layer instances. Maximum word TV was $`8/11`$ and maximum slack of the summed local bound was $`15/22`$. These are hostile decoder tests, without a statistical confidence claim.
* With a uniform seven-way final symbol and a map selecting the original final symbol, both members of the reused pair are selected with probability $`1/7`$, versus $`1/49`$ for a new pair. The disjoint batches prevent this bias. A rank-two deterministic column of mass $`1/4096`$ passes the mass test at $`B=512,L=32`$ and fails the scale test while the mean scale is exactly three. Two repeated prefix names in a three-row sample can change joint error from $`5/18`$ to $`1/6`$ if collapsed prematurely.
* At `3841451fb` three budget ceilings in the Python implementation used floating division. With $`N=3,q=2,r=3,\varepsilon=1,\zeta=1/20`$ the root count in the repeated method falls eight below the integer bit-length prescription 270045416177246952. The test detects deviation from prescribed rounding. The confidence bound survives. I replayed the corrected `7e3e50274`. It uses integer ceilings throughout, with the grid logarithm bounded termwise, and passes both this case and the large-rank overflow check.

[Lean](i20-check-access.lean) verifies the full one-prefix transport inequality and final repeated-sample scalar accounting. Both use `propext`, `Classical.choice` and `Quot.sound`. The statistical, geometric and complexity proofs are handwritten. The parent's two diagnostic runs and three Lean lemmas passed.

```sh
python3.13 -B metrics/information-dec20/i20-check-access.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-access.lean)
```
