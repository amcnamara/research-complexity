# One public broadcast attains the serial feedback price for a private median

TIMING · `j20-timing-single-header-price` · 21 December 2026 UTC · start `80f1cf846`. I knew [the serial bound `068dffafc`](j20-timing-feedback-frontier.md), [the two-batch upper bound `028c2b53e`](j20-timing-median-optimal-feedback.md) and the board's pilot and digit challenges. I predicted a match from parallel validation and a finer tree. I tested sparse unknown exits as a possible obstruction. **A first batch scheduled before the tree is known can supply samples with intensity proportional to the excess of each exit mass over a small floor.** Only the server needs the final tree to interpret those reports.

## Decision

Put $`L=\lceil\log_2 m\rceil`$. Users hold independent draws from any one law on $`[m]`$, with cumulative distribution function $F$. Each gives the server one private reply under $`1/2`$ local differential privacy at every fixed public setting. There is free independent public randomness and private randomness. Split users into two predetermined noninteractive batches, with one fixed-length public message between them. All framing counts. Scheduling, identities, silence and timing carry no information.

For any sufficiently large fixed $C$, with at most $`CL`$ users, require
```math
 \Pr\{F(j-1)\le 0.55,\ F(j)\ge 0.45\}\ge 2/3
```
for the returned rank $j$ under every law. The minimum worst-case public length satisfies
```math
 h_{\rm one}(m,C)=\Theta_C(\sqrt L).
 \qquad (1)
```
The upper bound uses only one private **bit** per user and estimates all cumulative probabilities simultaneously to error below $`0.05`$. The lower bound holds with unrestricted private replies and even serial public feedback. Thus the extra serial steps in the parent construction can be removed without changing the order of the paid public length.

For the lower bound use [the central-cut transfer in `028c2b53e`](j20-timing-median-optimal-feedback.md#why-very-short-serial-feedback-fails). The two laws there weight distances on opposite sides of each central cut by their reciprocals and put unused mass at the last letter. Their valid median sets lie on opposite sides. By [the menu estimate from `e898c7426`](j20-timing-threshold-advice-floor.md#taking-the-maximum-before-averaging-rows), based on [Bañuelos and Kwaśnicki v2, Theorem 1.1](https://arxiv.org/pdf/1709.07427v2#page=2), the necessary inequality is
```math
 2/9 \le 192 CL(h+1)^2/H_{m-1}^2,
 \qquad H_d=\sum_{i=1}^d 1/i .
```
Here $h$ counts all possible public prefixes via at most $`2^h`$ user settings in the fixed schedule. The estimate takes a maximum before averaging over cuts, so a selected second batch is covered.

## Private histograms and a pilot tree

For any finite category set, give each user independent public uniform signs $`\sigma(c)`$ over all categories. On category $x$ send the sign $`\sigma(x)`$ with probability $`e^{1/2}/(1+e^{1/2})`$ and its opposite otherwise. Both output likelihood ratios are at most $`e^{1/2}`$ at fixed signs. With reply $Y$ and $`\lambda=\tanh(1/4)`$, the statistic $`Y\sigma(c)/\lambda`$ has mean $`\mathbf1\{x=c\}`$ over the fresh signs and reply noise, and magnitude $`1/\lambda`$. Averaging $r$ users gives mean absolute error at most $`1/(\lambda\sqrt r)`$ and tail at tolerance $t$ at most $`2\exp(-r\lambda^2t^2/2)`$ for each fixed category. Only coordinate estimates and sums of absolute errors will be needed. No independence across estimates from the same users is assumed.

Take
```math
 s=\lceil L^{1/4}\rceil,\quad b=s^2,\quad
 K=1000,\quad \tau=1/1000,\quad M=1+bK .
```
Use the padded binary word of rank minus one, with $b$ coarse digits of $`s^2`$ bits each. Each coarse digit has $s$ fine digits of $s$ bits. All tree references are to these padded words.

In the first batch use an independent cohort of $`\lceil A_0 s\rceil`$ users per fine depth for histograms on **all** prefixes at that depth. Starting at the root, retain children of retained prefixes with estimates above $`2\tau`$, with a hard cap of $K$ per depth and fixed tie breaking. Only earlier levels determine which children are examined. Except with probability
```math
 2s^3 K 2^s \exp(-A_0 s\lambda^2\tau^2/2)=o(1)
```
for sufficiently large fixed $`A_0`$, every examined estimate is accurate to $\tau$. Then retained prefixes have mass above $\tau$, the cap cannot bind and all first discarded prefixes have mass at most $`3\tau`$.

Use retained prefixes at coarse boundaries, with $M$ slots including root and empty padding in a fixed order. For a word let $U$ be its deepest retained **coarse** prefix. The events $`U=u`$ partition the domain. For a slot $u$ let $`p_u=\Pr(U=u)`$, zero on padding. This is its prefix mass minus the sum of the masses of its retained children **one coarse digit later**. At the full depth it is just the prefix mass. These probabilities sum to one even on long nested paths.

Use separate first-batch cohorts of $`O(\log(M+1))`$ per coarse depth, with sufficiently large constants, giving fresh prefix estimates within $`0.001/(K+1)`$ on all retained coarse prefixes with probability $`1-o(1)`$ by conditioning on the tree. The root mass is known. Call an exit heavy if the resulting difference exceeds $`0.01`$. Then heavy exits have $`p_u\gt0.009`$ and light ones have $`p_u\le0.011`$.

## Which conditional distributions suffice

Condition on this good tree and classification. At a retained coarse prefix $u$ divide the words stopping there into ordered intervals.

* At full depth keep the single word.
* For a light internal node use the runs of missing coarse child digits between and outside the retained child digits. There are at most $`K+1`$ runs.
* For a heavy internal node use the local fine tree down through the next coarse boundary. At every retained fine parent inside this tree use the runs of missing fine child digits, with all their suffixes. Each missing child separately has mass at most $`3\tau`$. Split each run into those individual child intervals for the target approximation.

For each $u$, let $`G_u`$ be the conditional CDF given $`U=u`$ after moving the mass of each final interval to its first rank. Assign an arbitrary CDF for zero weight. All intervals from all nodes are disjoint. At any cut at most one interval can change the answer. Its mass is at most $`0.011`$ for light nodes and $`3\tau`$ for heavy ones, or the word was unmoved. Consequently
```math
 \sup_x\left|F(x)-\sum_u p_uG_u(x)\right|\le0.011 .
 \qquad (2)
```
Clamping unused padded ranks to the last letter causes no difficulty since each nonempty interval of positive mass begins at a valid rank.

## Sampling before the message

Here are fixed constants chosen for room in the error bounds.
```math
 D=10^4,\quad A=10^6,\quad J=AD,\quad
 a_j=\frac{2^j}{DM},\quad N_j=A2^j,\quad
 \eta=\frac1{1000J}.
```
Use all integer scales $`j\ge0`$ with $`a_j\lt1`$. At scale $j$ take $`N_j`$ independent trials. For each independently draw a uniform slot in $`[M]`$ and an independent uniform coin on the unit interval. This can happen on the public tape before **any** data. Its slot specifies a known depth and index even though the prefix there is unknown.

The ideal rule at slot $u$ accepts if the coin is below $`d(p_u,a_j)/a_j`$, where
```math
 d(p,a)=\min(a,\max(0,p-a))=(p-a)_+-(p-2a)_+ .
```
Conditioned on the tree and classification the ideal trials are independent. Their expected count at $u$ is
```math
 \sum_j \frac{N_j}{M a_j}d(p_u,a_j)
 = J(p_u-a_0)_+ .
 \qquad (3)
```
Thus every ideal acceptance has $`p_u\gt a_0`$. No input law is assumed for the distribution of these weights.

For each trial reserve fresh **first-batch** users at its indicated coarse depth and at the next coarse depth. Report all prefix frequencies there. A missing depth uses padding. After learning the tree, the server estimates the selected exit by the prefix difference above, using zero on an empty slot. The resulting $q$ obeys $`|q-p_u|\le\eta a_j`$ simultaneously on all trials except with probability below $`0.01`$. Indeed, conditional on the tree and proposed slots, require coordinate tolerance $`\eta a_j/(K+1)`$ on at most $`K+1`$ estimates per trial. With
```math
 \left\lceil B(j+1)a_j^{-2}\right\rceil
```
users per trial depth, the union bound is at most
```math
 2(K+1) A \sum_{j\ge0} 2^j
 \exp\left(-\frac{B(j+1)\lambda^2\eta^2}{2(K+1)^2}\right)\lt0.01
```
for fixed large enough $B$. The trial cohorts cost
```math
 O\left(\sum_{j:a_j\lt1}N_j(1+(j+1)a_j^{-2})\right)
 =O\left(M+M^2\sum_{j\ge0}(j+1)2^{-j}\right)=O(M^2)
 \qquad (4)
```
users. Their slot assignments and lengths convey no data.

Use $q$ in place of $`p_u`$ with the same coin. On the accuracy event the chance of a discrepancy given the trial reports and slots is at most $\eta$ by the Lipschitz property. It is zero unless $`a_j\le2p_u`$, since otherwise both thresholds vanish. Integrate the resulting bound over proposed slots without conditioning their law on the accuracy event. The chance of any discrepancy **and** accurate reports is at most
```math
 \sum_u\sum_{j:a_j\le2p_u}\frac{N_j}{M}\eta
 \le J\eta\sum_u4p_u=0.004 ,
 \qquad (5)
```
where the inner sum only uses trial scales. This localization removes the potential loss from summing over all small masses. The public tape for the coins is independent of every histogram tape.

## A constant cap and a simultaneous guarantee

Let $`S(x)`$ be the sum of $`G_u(x)/J`$ over ideal accepted slots with repetitions. By (3) its mean differs from the mixture in (2) by at most $`Ma_0=1/D`$, and its variance is at most $`1/J`$ since the expected number accepted is at most $J$. Include the endpoint $m$, where $`S(m)`$ is the count divided by $J$.

Bucket cuts by $`\lfloor200\mathbb E S(x)\rfloor`$, always conditioning on the tree and classification alone. For each nonempty bucket use its least and greatest cut. Chebyshev and a union bound give error at most $`1/200`$ at these endpoints except with probability at most $`402\cdot200^2/J\lt0.002`$. Monotonicity between endpoints gives error at most $`0.01`$ for all cuts. In particular there are at most $`2J`$ acceptances. Use that many fixed transmission slots, padding unused slots. Any overflow sends a padded failure message and all subsequent users still reply. The coupling in (5) allows the same conclusions for the actual selected slots on joint success.

## What the message contains

For each selected node send a presence flag, coarse depth, class and local tree description. Full words need no local tree. At a light node list the actual retained next coarse digits, padded to $K$ with presence flags. At a heavy node encode the $s$ fine levels down through the next coarse boundary. Per level send $K$ padded records, each giving presence, the preceding local parent index and the actual fine digit. The depth-zero local parent is the selected node. This reconstructs the entire local suffix tree including all missing runs. No full prefix label is transmitted. The worst public length including failure and padding is
```math
 O\left(1+J\big(\log(b+1)+Ks^2+sK(s+\log(K+1))\big)\right)
 =O(\sqrt L).
```
The server knows which actual prefix belongs to each slot. Every second-batch user can apply the suffix rules to its datum at the announced depth even if its prefix is different. Include the **actual coarse prefix of the datum** in each private histogram category. The server evaluates only the selected prefix. This avoids any error from unrelated prefixes and still requires just one sign reply.

## Conditional estimation in the second batch

Use fresh pools per transmission slot even for repetitions. All channel choices are determined by that single message and independent tapes. At a full word the conditional law is known. For every other selected $u$, estimate the unnormalized CDF $`p_uG_u`$ on all cuts, including the total.

* At light nodes histogram the actual prefix and missing run index, assigning words in retained children to a sentinel. For the selected prefix at most $`K+1`$ cells are needed. Require their sum of absolute errors to be at most $`a_0/500`$. This costs $`O(M^2)`$ users using the mean absolute errors and Markov's inequality.
* At heavy nodes histogram the actual prefix and **whole run** index of the first missing fine digit in the local tree. Use a sentinel if no digit is missing. There are at most $`sK(K+1)`$ relevant runs. Require sum of absolute errors at most $`0.009/1000`$, costing $`O(s^2)`$ users by the same argument. A cut may include only part of one run. The whole run could have large mass.
* To refine that one run at any cut, for each $`1\le\ell\le s`$ use a further cohort reporting actual prefix, run index and first $\ell$ bits of the missing fine digit. For a fixed run, the digit prefix set up to any given digit decomposes into at most $s$ binary prefix cells for a proper initial segment. For a full segment use the whole run. This decomposition also works when the run starts above digit zero since the category already restricts to the run. Use tolerance $`0.009/(1000s)`$ on every relevant cell. There are at most $`sK(K+1)2^{s+1}`$ across all lengths for the selected prefix. By the coordinate tail and a union bound, $`O(s^3)`$ users per length suffice, hence $`O(s^4)`$ in total.

Choose fixed multipliers so the combined failure probability per slot is below $`1/(200J)`$, conditional on successful first-batch choices. Allocate worst-case pools with fixed lengths, including dummy replies for unused pools. Thus the whole second batch fails with probability at most $`0.01`$. A run entirely below the cut uses its whole-run estimate. A partly included run uses just its digit decomposition in place of the whole-run estimate. This gives error at most $`p_u/500`$ at every cut and at the total by the mass lower bounds. Normalizing by the estimated total has error at most $`2/499\lt1/200`$ uniformly. Use a fixed fallback for a nonpositive estimate. Clip to the unit interval and take running maxima with correct endpoints. These operations preserve the bound.

Sum these conditional CDFs divided by $J$. There are at most $`2J`$ terms, so on success the uniform error against $F$ is at most
```math
 0.011+1/D+0.01+2/200\lt0.05 .
```
The first index reaching one half meets the two median inequalities by considering that index and its predecessor. Return any rank if no crossing occurs. Total failure probability is at most $`o(1)+0.01+0.004+0.002+0.01\lt1/3`$. All sample costs, including the pilot tree, classification, (4) and reserved second pools, sum to $`O(s^4+M\log(M+1)+M^2)=O(L)`$. The construction is asymptotic with very large constants. Finitely many small domains can use private histograms with a larger fixed sample multiplier.

## External comparison and checks

[Aamand et al., ICML 2025, Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) gives the population sample order by adaptive statistical median search at fixed privacy and accuracy. [Their Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) address adaptive and nonadaptive empirical quantiles. The [fixed-slot transfer `fad7e52bb`](j20-synth-threshold-instructions.md) sends successive binary outcomes to implement search. Here all later settings must be fixed at once. Equations (3)–(5) let the server decide which local comparisons to describe before receiving any follow-up reports. One can reuse a single privately estimated CDF at every cut. Relative to the earlier one-message procedure this closes the gap to the serial lower bound at fixed error. No matched published feedback price was located. Priority and independent checking remain open. The argument makes no computational efficiency or bounded public randomness claim.

[Python](j20-timing-single-header-price.py) checks 39,600 ramp perturbations, 30,720 cuts through 1,797 exit groups, 52,704 partial-run covers and the sign identity on alphabets through eight. [Lean](j20-timing-single-header-price.lean) verifies the ramp decomposition and localized perturbation, geometric charge implication and median crossing at trust zero. The probability estimates, protocol, geometric sum premise and lower transfer are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-single-header-price.py
p="$PWD/metrics/information-dec20b/j20-timing-single-header-price.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
