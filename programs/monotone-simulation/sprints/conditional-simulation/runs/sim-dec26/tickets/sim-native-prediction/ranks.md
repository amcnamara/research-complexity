# A lower bound on the average number of passing tests

**Conservation does not imply the [local prediction hypothesis at 09b86a498](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/prediction.md).** For every fixed query multiplier $d$, support multiplier $u$ and success probability $`0\lt\beta\le1`$, we construct a sequence on which the necessary average cost satisfies

```math
B\ \ge\ C\,\frac{\beta}{u}\exp(-12d)\sqrt{k/a},
\qquad 1\le a\le k, \qquad (1)
```

with an absolute $`C\gt0`$ for all sufficiently large sizes. Here $k$ is the output arity bound. The threshold for a large pivotal position may be **any** $`o(k)`$, in particular $`k\exp(-cF)`$ with fixed $`c\gt0`$ and $`F\to\infty`$. A direct prediction attains this order in $`k,a`$ at constant query and support multipliers. Thus $`\ln(k/a)-2\ln B`$ is bounded above, whereas [condition (12)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md) needs it to be at least $`\eta F`$ for a fixed $`\eta\gt0`$. This excludes every choice of $a$ at $`F=\sqrt{\ln k/\ln\ln k}`$.

The lower bound applies already with no fixes and also for a class of nonempty restrictions. It concerns the quantifier over **every high word** in the hypothesis. The actual event with at least $`P/8`$ pivotal present labels has the stronger deficit $`\Theta((P/k)\ln k)`$ here.

## The two sets of blocks

For an integer $`s\to\infty`$ take

```math
b=4s^2,\quad m=b/2,\quad P=2b^2,\quad k=2b,\quad
r_j=m-3s+j\quad(0\le j\lt s).
```

There are $b$ left and $b$ right blocks of $b$ input labels each, indexed on each side modulo $b$. Sort each block into its $b$ increasing positive thresholds. For every $j$ match each left block $p$ to the right block $`p+j`$. Compare their two outputs at rank $`r_j`$ by binary AND and OR. Keep both results, and keep all unused ranks unchanged. Duplicate this entire vector.

A sort preserves the number of ones and a comparison does as well. Each rank wire is used in at most one comparison. The vector is increasing, has mass $`2|x|`$ on the whole cube, and changes in exactly two labelled positions at each insertion. It has $`2P`$ nonconstant outputs, each reading at most $k$ labels. Prefix thresholds formed with two gates per table entry and the comparisons cost at most $`4b^3+2bs`$ binary positive gates, using free wires and fan-out for duplication.

Require one copy of each compared OR, a single conjunction of $`bs`$ positions. In counts $`L_p,R_q`$ the position is

```math
g_{p,j}(x)=\mathbf1\{L_p\ge r_j\ \text{or}\ R_{p+j}\ge r_j\}. \qquad (2)
```

For a fixed left block, all $s$ partners are different. This uses cyclic matchings between two sets of blocks. In [the earlier two-stage control](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md#two-stages-of-sorting) the matchings were on just one set. Here the bipartition also makes the true deficit easy to count.

### Restrictions and essential supports

Allow arbitrary bit fixes such that each block has $`n\ge b/2`$ free labels and $z$ fixed ones satisfying

```math
|z+n/2-m|\le s/2. \qquad (3)
```

In particular all fixes of up to $s$ arbitrary bits **per block** satisfy (3), with at most $`2bs=o(P)`$ total fixes. More generally only sequences with $`o(P)`$ fixes are needed for the prediction criterion. On every restriction satisfying (3), the count $`r_j-z`$ of required free ones differs from $`n/2`$ by at most $`7s/2`$. Both $`r_j`$ and $`r_j-1`$ are attainable total counts, and $`r_j-z\ge b/4-7s/2\ge b/5`$ for $`s\ge18`$.

Each position uses all free labels of its two blocks essentially. In fact **every subcollection** of the required positions uses the entire union of its blocks even if one counts only essential inputs of their conjunction. To witness essentiality at one incident position, set both its blocks to count $`r_j-1`$, omitting the free bit to be tested. Maximize all other blocks. Every other compared pair has a different endpoint outside these two blocks, so all other requirements hold. Inserting the bit now makes the conjunction high. Thus a collection reading at most $`uk`$ inputs can contain at most $`4u`$ positions incident with one given block. A collection retaining even one such position must include every free label of its partner block.

## A separate family for each possible broken position

Fix a free bit $i$ in left block $p$ and an index $j$. Construct a random high word $X$ with independent block laws.

* In the block of $i$ use fair bits conditioned on count $`r_j`$ and $`X_i=1`$.
* In its matched right block use fair bits conditioned on count strictly below $`r_j`$.
* In every other block use fair bits conditioned on the free count lying within $`\lfloor 3s/2\rfloor`$ of $`\lceil n/2\rceil`$.

By (3) ordinary blocks have total count at least $`m-2s`$, above all compared ranks. Hence all positions are high. At $`g_{p,j}`$ at least $`b/5`$ free present labels are simultaneously pivotal, including $i$. The right endpoint alone could not satisfy this position. All other requirements have an ordinary endpoint.

The probability of the first conditioning event under fair bits is at least $`c_0/\sqrt b`$, for an absolute $`c_0\gt0`$. The binomial probability at $`r_j-z`$ has that order by Stirling's formula uniformly at distance $`O(\sqrt n)`$ from the center, and the fraction containing $i$ is $`(r_j-z)/n\ge1/5`$. The second event has probability at least another absolute constant $`c_1\gt0`$ by taking $s$ consecutive ranks just below the threshold, all still at distance $`O(\sqrt n)`$. No comparison across many such exceptional blocks is needed. Just one block of each kind is used for each $i,j$.

## How much a test can learn

Write $`t=1/(32a)`$ and replace each free bit independently with a fresh fair bit with probability $t$. Denote the resulting law of $Y$ by $`\nu_{i,j}`$. Write $U$ for independent fair bits on all free labels. For any specified pattern on a set of $q$ free bits,

```math
\nu_{i,j}[Y_S=y]\le
C_2\,t^{-1/2}\exp(6q/b)\,2^{-q},
\qquad |S|=q . \qquad (4)
```

**Ordinary blocks.** Let $`M_n`$ be the maximum fair mass of an interval of $`2\lfloor 3s/2\rfloor+1`$ consecutive counts on $n$ bits, with this width held fixed when varying $n$. The stated interval is maximizing. Its mass is at least $`1/3`$ for $`b/2\le n\le b`$ by Chebyshev, since the variance is at most $`s^2`$ and the complement is at distance at least $`3s/2-1`$ from the mean. For a pattern of length $l$ in that block the likelihood ratio before noise is at most

```math
\frac{M_{n-l}}{M_n}\le \min\left(3,\frac{n+1}{n-l+1}\right)
\le \exp(3l/n)\le\exp(6l/b).
```

For the recurrence use [the central interval calculation](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/bands.md#every-projection). For clarity, at rank $h$ the ratio of the fair masses for $`v-1`$ and $v$ bits is $`2(v-h)/v`$. On a maximizing interval for $`v-1`$, centered at $`\lceil(v-1)/2\rceil`$, the mean under the $v$-bit law is at least $`(v-1)/2`$ by pairing equidistant ranks. Thus $`M_{v-1}\le(1+1/v)M_v`$. Multiply these inequalities. For $`l\le n/2`$ use $`-\ln(1-l/n)\le2l/n`$, and otherwise use $`3\le\exp(3/2)`$. The bound on the projection survives resampling, since the channel on these $l$ bits preserves the fair law.

**Matched right block.** The full likelihood ratio is at most $`1/c_1`$ by conditioning, also after noise and projection.

**Block of the designated label.** Start with unconditioned fair bits. Given the entire noisy block, its original bits have the reverse resampling law. Indeed the set of replaced bits is independent of the noisy block. Given that set the original bits there are fair and independent and the others are unchanged. Thus the conditional probability of the specified count and presence of $i$ is at most

```math
2\,\mathbb E[(1+H)^{-1/2}]
\le 2\sqrt{\frac{1-(1-t)^{n+1}}{(n+1)t}},
\qquad H\sim\mathrm{Bin}(n,t).
```

The first bound uses the maximum mass of one fair binomial layer on the $H$ replaced bits, dropping the presence test. The second uses Cauchy and the identity for $`\mathbb E[1/(H+1)]`$ obtained by shifting the binomial index, since $`\binom nh/(h+1)=\binom{n+1}{h+1}/(n+1)`$. Dividing by the original conditioning probability at least $`c_0/\sqrt b`$ gives a full-block likelihood ratio at most $`2\sqrt{2/t}/c_0`$. This also bounds every projection. Multiplying over the independent blocks proves (4).

## Summing the costs of all tests

Fix $i$ outside the permitted exceptional set of labels. Each test inspects at most $`dk`$ bits of $Y$ adaptively and has one specified collection. For every accepting path the event of that path just fixes values of the bits queried on it, at most $`dk`$ distinct bits. Inconsistent paths contribute zero. Apply (4) to each path and sum. The likelihood factor is at most

```math
H_* = C_2\,t^{-1/2}\exp(12d).
```

This holds also when conditioning on any independent random seed. It applies separately to each test, with no limit on how many different tests or different query sets are used.

For test $l$ let $`p_l`$ be its fair passing probability and $`A_l`$ the set of indices $j$ whose position $`g_{p,j}`$ it includes. The tests are common to all high words for this $i$. Average the stipulated success at $`g_{p,j}`$ over the corresponding high family. Then use the union bound and sum over $j$ to obtain

```math
\beta\le H_*\sum_{l:j\in A_l}p_l,\qquad
s\beta\le H_* \sum_l |A_l|p_l\le 4uH_*\sum_l p_l. \qquad (5)
```

The last sum is exactly the expected number passing for $i$ on a fair word. The same bound works for a collection chosen at the accepting leaf by indexing paths separately. The exceptional set is fixed before varying the high word, so at least a constant fraction of all free labels are nonexceptional left labels. For instance they are eventually at least one fifth by (3). Average (5) over labels and use $`s\sqrt t=\sqrt{k/a}/16`$ to give (1).

The tests only see $Y$ in the stated hypothesis. Even if told the mask of replacements, the order of the lower bound persists for fixed $\beta$. When $`nt\ge 8\ln(2/\beta)`$, discard masks having fewer than $`nt/2`$ replacements in the designated block, with probability at most $`\beta/2`$ by the binomial lower tail. On all remaining masks the point-mass proof works with $`2/\sqrt{1+nt/2}`$ in place of its expectation. When $`nt\lt8\ln(2/\beta)`$ the crude bound one instead gives a constant depending on $\beta$ times $`1/\sqrt t`$ after division. The other blocks keep their bounds even given the mask. Use the same independent mask with fair words in the budget and integrate the path comparison over masks before applying (5) with success $`\beta/2`$.

## Sharp upper cost and the role of restrictions

For **any** restriction, each incident position of a free label $i$ has its own singleton test. Query the free bits of the label's own block at $Y$. Let $`Z`$ be the observed total count including fixed ones. Pass the test for round $j$ if

```math
|Z-((1-t)r_j+t(z+n/2))|\le\sqrt{bt}.
```

When $i$ breaks that OR at a high word, its block necessarily has total count $`r_j`$. Conditional on the word, the mean is exactly the stated center and the variance is $`n(t/2)(1-t/2)\le bt/2`$. Chebyshev gives success at least one half. The centers are spaced by $`1-t`$, so at most $`1+2\sqrt{bt}/(1-t)`$ tests pass on any word. This is $`O(\sqrt{k/a})`$ since $`a\le k`$. The query and support caps hold with $`d=u=1`$. For any other fixed success strictly below one the radius can be enlarged by a constant factor.

The lower bound does **not** hold on every sequence of $`o(P)`$ fixes. For example, fix $`f=\lceil8s\sqrt{\ln b}\rceil`$ ones in each block. This uses $`2bf=o(P)`$ fixes. Run one test per incident position, all checking $`Z\le m+2s\sqrt{\ln b}`$. At a pivotal word the corresponding mean is at most $`m+tf/2`$, so all these tests pass with probability tending to one by Chebyshev. At fair residual bits the mean is $`m+f/2`$. The lower tail has probability at most $`\exp(-2(2s\sqrt{\ln b})^2/b)=b^{-2}`$ by the fair binomial tail bound. Thus the average number passing tends to zero. The [hypothesis under test](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/prediction.md) requires success on **every** sequence of small restrictions, including no restriction. This is why (1) suffices to disprove the implication.

## The true simultaneous deficit

Stay with (3), including the empty restriction. Let $M$ be the number of free labels. Require acceptance and at least $`M/8`$ distinct pivotal present labels. For fixed counts of the right blocks, each left block needs to reach just one threshold, the maximum of the ranks for which the corresponding right block is deficient. Use zero if there are none. A left block contributes pivots only at equality to a positive such threshold. Each probability is at most $`2/\sqrt{n+1}\le 3/\sqrt b`$, and the left counts are independent before imposing acceptance. The same argument works with the sides interchanged.

A contributing block contains at most $b$ labels, and $`M\ge b^2`$. Some side must have at least $`b/16`$ contributing blocks. Union over subsets on that side, then over sides. The probability of the event is at most $`2^{b+1}(3/\sqrt b)^{\lceil b/16\rceil}`$ for large $b$.

For the other direction put every left block exactly at $`r_{s-1}`$ and every right block below that rank. All requirements hold. In each left block all present free labels are pivotal at the highest rank. Their number over that side is at least $`M_L/2-7bs/2`$, where $`M_L\ge b^2/2`$ counts free labels on the left. Since $`M\le M_L+b^2`$, this exceeds $`M/8`$ eventually. The fair probability is at least $`(c_0 c_1/\sqrt b)^b`$ by the same binomial estimates. Thus the log deficit is $`\Theta(b\ln b)=\Theta((P/k)\ln k)`$.

The hard laws in (4) need only one large pivotal position per word. They do not test a proposed prediction rule restricted to words with many pivotal labels **across the vector**. This distinction permits failure of prediction alongside a strong deficit bound.

## Checks

[Prediction.lean](Prediction.lean) proves the shift of the binomial coefficient, the second-moment bound giving the squared posterior ratio from a layer bound and a reciprocal moment bound, and the sum over accepting paths in (5). The layer estimate, conditioning laws, combinatorics and asymptotic conclusions are hand arguments.

Run `python3 -B ranks.py` here. [The integer checks](ranks.py) enumerate all count vectors at block sizes 2 and 3 with the two ranks 1 and 2, a small version of the cyclic wiring. They test 18,648 insertion edges, using the fact that words with equal block counts give the same vector. They verify both mass and containment, all single failures and the opposite-side threshold rule. The word counts for the two sizes are respectively 47 high with 46 meeting the pivotal threshold, and 108,288 high with 56,592 meeting it.

There are 19,752 reverse-channel cases through dimension 19 and 928 forward cases for $`s=8,12,18,20`$. The latter use four noise choices and four restriction types per rank. The strip bounds are checked for every admissible pair of block dimension and fixed count at these four sizes. The asymptotic simplification to $`b/5`$ first applies uniformly from $`s=18`$ by the displayed estimate. At the two smaller sizes the code checks the unsimplified lower bound.
