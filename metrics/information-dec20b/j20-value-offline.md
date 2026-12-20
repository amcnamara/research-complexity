# Independent offline fits suffice for one-bit learning

**VALUE · j20-value-offline · 20 December 2026 · starting `041831b05`.** The worst-case group size for reusable learning is of the same order as the optimal number of unrestricted samples. At fixed accuracy, **both** group size and total outgoing bits can attain order $`n\log n`$ simultaneously. The observers may answer in parallel. The referee can run in polynomial time even when a fit takes exponential time.

## Common task and prices

Partition $`N=dn`$ labeled bits into $n$ hidden blocks of fixed size $`d\ge2`$. The word is uniform conditional on the count $K$ of all-one blocks, with arbitrary unknown count masses. Each independent observation gives the full word and a bit with known conditional mean $`g_n(K)`$. Every group shares the same hidden parameters. No word is shared between groups. A referee must recover one model of the **joint** law in TV, with success at least $`3/4`$. Its later samples may use fresh randomness. Fix error $`\epsilon=1/16`$ for the comparison. The upper bounds work at any smaller fixed positive error.

- $`O_d(n\log n)`$ independent observers, each holding $`O_d(n\log n)`$ observations, suffice. Each sends **one bit**. The assignment of questions is fixed before any observation. A version uses only private randomness at observers and a polynomial-time referee. Equivalently for this upper bound use $`O_d(n\log n)`$ nonadaptive bounded group expectation queries of constant tolerance, allowing arbitrary errors in tolerance.
- Total reply bits must be $`\Omega_d(n\log n)`$ even with larger groups and interaction. The same order of queries is necessary at fixed positive tolerance. For an uninformative reading, the group size must also be $`\Omega_d(n\log n)`$ with polynomially many observers and logarithmic total outgoing bits **per observer**, even with interleaved visits. The latter lower bound also holds for polynomially many group queries of inverse polynomial tolerance.
- The local fit used here costs $`\exp(O_d(n\log n))`$ time at fixed accuracy. The bounds count group size and replies separately. They spend $`O_d(n^2\log^2 n)`$ total observations, and do not optimize that sum. Smaller groups can suffice for informative channels as in [`05708516a`](j20-value-batches.md). We make no unrestricted offline running-time lower claim.

**Prior exposure and tests.** [`1779787cb`](j20-value-hidden-count.md) gives the unrestricted word sample order and minimum-distance fit. [`dfd652d02`](j20-value-hidden-count-inference.md) gives a transposition test of partition ambiguity. [`05708516a`](j20-value-batches.md#from-one-batch-to-one-reusable-model) uses uniqueness on a residue example. The recorded prediction here was that the offline order would suffice without uniqueness. The adverse case was disagreement across independently fitted partitions, with individual swaps nearly invisible. The finite-family transfer and, separately, the test of Gray digits with unrelated errors were checkpointed during this investigation. The two proofs below address different computational costs.

## First transfer through a finite list and independent random tests

Let $P$ be any law on a finite alphabet $`\Omega`$. Put $`\eta=\epsilon/1024`$. Suppose a known finite list $`\mathcal F`$ contains a law within $`\eta`$ of $P$ in TV and a batch of $m$ independent observations yields a fit $Y$ with $`\mathbb E\,\mathrm{TV}(Y,P)\le\eta`$. The fit can be random and need not belong to the list. The source quantities are the offline error at size $m$ and the logarithm of the list size, which can in particular be the log covering number. These are invariant under a known permutation of the alphabet. The covering number cannot increase under applying the same stochastic map to the list and target, by TV contraction.

**Conversion.** Use

```math
O\!\left(\frac{\log(2|\mathcal F|/\delta)}{\epsilon}\right) \qquad (1)
```

independent groups of unchanged size $m$, each returning one bit, to produce an element of the list within $`\epsilon`$ of $P$ with probability at least $`1-\delta`$. The same count of bounded expectation queries works with tolerance $`\epsilon/128`$ and public randomness. The referee may search the entire list. The conversion uses the fit as a distribution whose masses can be evaluated, a stronger interface than an unknown sampler available for one draw.

Round any involved law to a vector of multiples of $`1/M`$, $`M=\lceil|\Omega|/\eta\rceil`$, rounding down and distributing leftover units in a fixed order. This moves TV by at most $`\eta`$. Represent the rounded law $R$ by the set

```math
A_R=\{(x,j):x\in\Omega,\ 1\le j\le M R(x)\}.
```

All sets have size $M$ and $`|A_R\triangle A_S|=2M\,\mathrm{TV}(R,S)`$. Select each possible atom with pairwise independent indicators of common probability $`p=2^{-\lceil\log_2(4M)\rceil}`$. Report whether any atom of the set is selected. The public randomness for one test consists of a random binary matrix with $`\lceil\log_2(4M)\rceil`$ rows and $`\lceil\log_2(|\Omega|M)\rceil`$ columns and an independent uniform offset vector. Select atoms whose distinct binary names are mapped to zero after adding the offset modulo two. For distinct names, their difference is nonzero so its image is uniform, and the offset makes the first output independently uniform.

Call the resulting bit $`B(R)`$. Its disagreement under the **same** selection satisfies

```math
\frac18\mathrm{TV}(R,S)
\le \Pr(B(R)\ne B(S))\le\frac12\mathrm{TV}(R,S). \qquad (2)
```

Indeed any disagreement selects at least one atom of the symmetric difference. Conversely each such atom has probability at least $`p-2Mp^2\ge p/2`$ of being selected alone in the union, and these events are disjoint. This argument needs only two-point independence.

Give each observer its own independent selection, shared with the referee. The observer fits **without using the selection** and applies the test to its rounded fit. For each list member the referee compares to its rounded bit under the same selection. For a member within $`\eta`$ of $P$, expected disagreement is at most $`2\eta`$ by (2). For one farther than $`\epsilon`$, it is at least $`(\epsilon-3\eta)/8`$. By the Bernoulli Chernoff bounds and a union bound, with (1) tests the first empirical score is below $`\epsilon/32`$ and all the latter scores exceed $`\epsilon/16`$ except with probability $`\delta`$. For example apply the upper tail at mean $`\epsilon/64`$ and lower tail at mean $`3\epsilon/32`$ by stochastic domination. Choose a minimizer. For queries ask for the probability of the observer's bit given the selection, integrating its private coins into the test. The exact conditional disagreement scores are independent $`[0,1]`$ variables over selections, with the same mean bounds. The same tails apply by convexity of the exponential on the unit interval. Each approximate answer shifts every average score by at most $`\epsilon/128`$.

The argument transfers **the distribution fitted by each group**, even if a conventional binary name for that fit is never repeated. It can use exponential time at both ends. A direct implementation can enumerate atoms sequentially, using $`O(\log^2(|\Omega|M))`$ public bits per observer. For comparison, [Acharya, Canonne, Liu, Sun and Tyagi, NeurIPS 2021, Theorems 1.1–1.3](https://proceedings.neurips.cc/paper_files/paper/2021/file/9d740bd0f36aaa312c8d504e28c42163-Paper.pdf#page=3) analyze distributed estimation of unrestricted discrete distributions. Here the alphabet can be exponentially larger than the description length of a structured list.

## An offline fit for the joint experiment

For partition $A$ use a histogram on the $`s=2(n+1)`$ pairs of count and reading. A law $`P_{A,p}`$ fills each such cell uniformly according to histogram $p$. The word and reading together are the observable alphabet. We allow the fitted reading probabilities to be empirical, so the algorithm requires no exact real arithmetic on the known channel.

For any fixed $`0\lt\xi\lt1`$ a finite list with histogram denominator $`\lceil 16s/\xi\rceil`$ on all partitions is a TV $`\xi/16`$ net. Its size $F$ satisfies

```math
\log F=O_d(n\log n+n\log(1/\xi)).
```

Indeed there are at most $`N!`$ partitions and the number of histograms is bounded by the number of weak compositions of the denominator into $s$ parts. For every ordered pair of list members use the event where the first assigns strictly more point mass than the second. Select a list member minimizing maximum absolute discrepancy to empirical frequencies on these events. This is the finite comparison method of [`1779787cb`](j20-value-hidden-count.md#upper-bound-by-ordering-count-densities), now including the reading.

With $`O((\log(2F)+\log(1/\xi))/\xi^2)`$ samples, Hoeffding gives all empirical errors at most $`\xi/16`$ except with probability $`\xi/2`$. A nearest list member has maximum discrepancy at most $`\xi/8`$, so the selected one does too. On their mutual comparison event their mass difference equals their TV distance and is at most $`\xi/4`$. The fit therefore has expected TV error at most $`\xi`$. This proves the required inputs to (1) at $`\xi=\eta`$.

At fixed accuracy one can enumerate lists, ordered pairs and words in $`\exp(O_d(n\log n))`$ bit time with polynomial workspace. The count-cell size for a given reading and count $k$ is $`\binom nk(2^d-1)^{n-k}`$. These sizes and the histogram denominator give a common denominator using $`O_d(n^2+n\log(1/\xi))`$ bits. Storing the samples at fixed accuracy takes $`O_d(n^2\log n)`$ bits. Each fit uses only $`O_d(n\log n)`$ bits.

## Second transfer with a polynomial referee

We now retain the optimal reply order using a deterministic assignment of questions. No public random code or list search at the referee is needed. The structural ingredient is the set of symmetries of the fit, which gives a bound on how much it costs to transport an arbitrary good fit to the true partition. This also explains the case where independent fits disagree.

### Moving several pairs at once

Permutations act on word positions, fixing the reading. Let $`P=P_{A,p}`$ be the target and $`Y=P_{B,y}`$ any fit of TV error $e$. Let $m$ count blocks of $B$ missing from $A$. The automorphisms of a partition may permute its blocks and permute positions within each block. They preserve its fitted law. Every automorphism $u$ of $B$ satisfies

```math
\mathrm{TV}(P,uP)\le2e . \qquad (3)
```

This follows by inserting $Y$ and using the isometry of relabeling. It also holds for any conjugate of $u$ by an automorphism of $A$. Costs of successive permutations add by the triangle inequality and isometry.

Suppose $`m\gt0`$. In each missing block choose one pair crossing two blocks of $A$. Greedily retain pairs with all endpoint blocks distinct. Each step deletes at most $`2d`$ pairs since an endpoint block contains only $d$ sites. Thus some $`s_0\ge m/(2d)`$ pairs remain. **Any subset** of the retained swaps simultaneously is one automorphism of $B$. Conjugating by automorphisms of $A$ makes (3) available for any list of at most $`s_0`$ swaps whose endpoint blocks of $A$ are all distinct. The prescribed bijection on these blocks and one marked point per block extends by arbitrary bijections on the remaining points and blocks.

A permutation supported on $u$ sites factors into two involutions on those sites. On each cycle indexed cyclically use $`i\mapsto-i`$ then $`i\mapsto1-i`$. In each involution ignore the free swaps inside blocks of $A$. Color the crossing swaps greedily by at most $`2d`$ colors so that each color has distinct endpoint blocks since the multigraph on blocks has degree at most $d$. Split each color into chunks of size at most $`s_0`$. The number of paid chunks across both involutions is at most $`4d+u/s_0`$, since the two involutions together have at most $u$ transpositions. Consequently with $`C=2(4d+64d^2)`$,

```math
\mathrm{TV}(p,y)\le(1+C)e,\qquad m\ge n/32\ \Longrightarrow\ \sup_{\pi}\mathrm{TV}(P,\pi P)\le Ce. \qquad (4)
```

For the first assertion map $B$ to $A$ fixing common blocks pointwise. This uses $`u\le dm`$, so the transport moves $P$ by at most $Ce$. The transported fit is on $A$ with histogram $y$ and error at most $`(1+C)e`$. On a common partition, TV is exactly histogram TV. If $`m=0`$ this is immediate. For the second assertion allow $`u=N`$. This bounds the cost of a macroscopic relabeling even when one swap changes the law imperceptibly.

### Identifying blocks only when necessary

Each independent group runs the offline fit at expected error

```math
\xi=\epsilon/(4096(1+C)).
```

First relabel the word sites by a uniform random permutation, fit using fixed tie rules, then undo the relabeling. This leaves the guarantee intact and makes the distribution of the output equivariant. The observer can use private randomness. An expectation query integrates that randomization into its test. Even exact averaging over all permutations remains within the stated exponential work order.

Call a fit good at error at most $`\alpha=\epsilon/(8(1+C))`$. Failure costs at most $`1/512`$ by Markov. There are two cases.

- If a good fit exists with $`m\ge n/32`$, every permutation moves the target by at most $`\epsilon/8`$ by (4). The referee can use any partition with the correct histogram to that accuracy.
- Otherwise on every good fit at most a fraction $`1/32`$ of sites have the wrong block. By equivariance under the transitive group of $A$, each particular site's block is wrong with probability at most $`1/32+1/512\lt1/16`$.

Encode each possible block at a specified site by a binary codeword of length $`L=O_d(\log n)`$ and minimum distance at least $`L/4`$. Greedy packing suffices. Balls of radius below $`L/4`$ have relative size $`e^{-\Omega(L)}`$ by the fair binomial bound, and there are at most $`N^{d-1}`$ required names. Even enumeration of codewords costs only polynomial time for fixed $d$.

Assign each digit for each site to a different observer. In the second case, with failure at most $`1/16`$ over all sites, each site has fewer than $`L/8`$ wrong digits by Hoeffding for independent replies and a large enough length. Nearest codeword decoding therefore recovers $A$. For expectation queries, tolerance $`1/8`$ and threshold one half already give the true digit. Always check that the decoded blocks form a partition and use any fixed partition on failure. In the first case even inconsistent replies are harmless. The referee never needs to decide which case holds.

### Fitting the masses one digit at a time

For each of the $s$ histogram entries set $`x=\lfloor M p_i\rfloor`$ and $`Y_i=\lfloor M y_i\rfloor`$ with $`M=\lceil s/\xi\rceil`$. By (4),

```math
\frac1M\sum_i\mathbb E |Y_i-\lfloor M p_i\rfloor|
\le 2(1+C)\xi+s/M\le3(1+C)\xi . \qquad (5)
```

Use the reflected Gray code $`G(x)=x\oplus\lfloor x/2\rfloor`$, where $`\oplus`$ denotes bitwise exclusive or on $`\lceil\log_2(M+1)\rceil`$ digits. Gray coding for simultaneous estimation is used, for example, in [Acharya et al., Definition 2.3](https://proceedings.neurips.cc/paper_files/paper/2021/file/9d740bd0f36aaa312c8d504e28c42163-Paper.pdf#page=6). We need only first absolute moments of the fitted entries, with no binomial premise on the fits.

For a fixed integer $x$, let $`w_b(x)`$ be its displacement in absolute value when just Gray digit $b$ is toggled. Number the digits starting with zero at the right. Inverting the Gray transform by cumulative parities shows that this toggle flips exactly the low $`b+1`$ ordinary binary digits. It is a reflection in the dyadic interval of $`2^{b+1}`$ integers containing $x$. Then for every other integer $z$ on the grid,

```math
|x-z|\le\sum_{b:G_b(x)\ne G_b(z)} w_b(x)\le6|x-z|. \qquad (6)
```

For the first inequality toggle the differing digits in descending order. Prior higher toggles either preserve or complement the entire low $`b+1`$ suffix, so the next displacement still has length $`w_b(x)`$. For the second put $`D=|x-z|\gt0`$. The sum over $`2^b\le D`$ is at most $`\sum_{2^b\le D}2^{b+1}\le4D`$. A change of digit $b$ requires crossing a boundary from $`k-1`$ to $k$ at an odd multiple $k$ of $`2^b`$, by the Gray formula. There is at most one such boundary in the segment for **all** $`2^b\gt D`$, since those multiples lie on a grid with spacing greater than $D$. Its reflection about $`k-1/2`$ moves $x$ by at most $`2D`$.

Now assign a separate group to each digit of each coordinate. Let $`Z_i`$ decode the resulting digits. Each wrong digit has the marginal probability it would have for **one** fit. Thus the first inequality of (6), linearity, then its second inequality show

```math
\mathbb E|Z_i-x|\le6\mathbb E|Y_i-x| .
```

No joint consistency of digits is assumed. For expectations to tolerance $`1/8`$, a wrongly thresholded digit has true error probability at least $`3/8`$. Charging its indicator at most four times that probability gives the same estimate with factor 24, pointwise for every legal query transcript.

Normalize the nonnegative vector $`Z_i/M`$, with arbitrary fallback at zero sum. Its TV error from $p$ is at most the raw absolute sum error, since normalization changes the sum norm by at most that error. Including rounding, the expected bound for replies or the deterministic bound for queries is at most $`73(1+C)\xi`$ by (5). For replies, Markov gives error below $`\epsilon/2`$ except with probability at most $`146/4096`$. The partition error adds at most $`\epsilon/8`$ outside the earlier exceptional event. These two failure probabilities sum to less than $`1/4`$. The total number of histogram replies is $`O_d(n\log n)`$ at fixed accuracy. The referee uses polynomial bit time throughout.

**A wrong encoding can be costly.** Let each estimate independently equal $`2^{k-1}-1`$ or $`2^{k-1}`$ with equal probabilities. Its mean error from the first integer is one half. Taking each ordinary binary digit from a fresh estimate yields a uniform integer on the whole $k$-bit range with mean error $`2^{k-2}`$. The Gray digits differ at just one position. This example concerns combining estimates, independently of the sample size needed for the estimates themselves.

## Converse, reuse and limits

The separated family in [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement) contains $`2^{\Omega_d(n\log n)}`$ word laws separated by more than twice the stated TV error. Appending any prescribed reading preserves the lower bound by marginalization. Fix all public and referee randomness. Each transcript can be successful on at most one member, so the number of leaves must be at least three quarters of the family size on average. Binary replies of total length at most $b$ have at most $`2^b`$ leaves when the question and speaker schedule is determined by the transcript and the fixed coins. All private signaling, including termination, counts. For bounded queries an adversarial oracle may round to a grid with $`O(1/\tau)`$ answers at tolerance $`\tau`$. This gives the same order of lower bound at constant tolerance.

For a constant reading the [Gram bound of `1779787cb`](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations) through group size $`c_d n\log n`$ and [the reference transcript estimate of `bc8b8da00` (8)](j20-value-signals.md#lower-bounds-and-transfer-to-communicating-observers) give the group lower bound as in [`05708516a`](j20-value-batches.md#equal-unary-scores-with-different-composition-costs). In particular the mean absolute discrepancy of each bounded group test from the reference is smaller than every inverse polynomial. For $b$ reply bits per group and $u$ groups its contribution to transcript TV is at most $`u2^b`$ times that discrepancy bound, with no need to forbid revisiting a group. For a fully unrestricted sample the same sample order is necessary at fixed accuracy by [`1779787cb`](j20-value-hidden-count.md#sample-lower-bound), also for every reading since adding one bit per word gives at most one further bit of information.

The learned joint histogram and partition cost $`O_d(n\log n)`$ bits at fixed accuracy. Draw a histogram cell, assign its full blocks uniformly and fill the others independently with uniform nonfull patterns. This exact sampler for the fitted law has expected polynomial bit cost for rational entries. If desired, use the fitted count marginal and reattach the true known channel, which retains the TV guarantee by contraction and costs the table precision separately. Any transcript of adaptive questions applied to the same sampled word and reading inherits the same joint TV bound. Conditional accuracy after selecting rare evidence requires a separate probability allowance.

The first transfer needs evaluable masses for its direct implementation. Polynomial work for separate black-box access to sequential conditionals is a different question being tested by SYNTH. The second transfer needs invariance under arbitrary within-block permutations and permutations of blocks of a fixed size. No comparable bound for general approximate symmetries or unrestricted offline polynomial time is inferred.

[Python](j20-value-offline.py) checks 225 exact selector comparisons, 794 partition transports and 262,144 ordered Gray pairs including the binary carry control. [Lean](j20-value-offline.lean) verifies the symmetry shift, isolated selection bound, reflection and boundary inequalities, threshold charge and normalization at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The full conversion, coding and resource proofs are by hand. Priority and independent review remain open.
