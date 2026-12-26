# What adaptive pools cannot recover from a known partition

MIX · rep-dec25 · cr-early · partition · hand proof, independent review open

Use the [sprint model](../../../../SPRINT.md#hidden-partitions-and-measurement-timing) on $n$ labeled sites. Unknown masses sum to one and lie in $`[0,n^{-1/2}]`$. Unknown damping and efficiency lie in $`[1,2]`$ and $`[1/2,3/4]`$ and may vary arbitrarily with sites and masses. The [response law](../../../../../../../../metrics/information-dec20b/j20-coins-pool-duration-cap.md) at each site is

```math
Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\quad Z(0)=1,\quad Z'(0)=0,\quad q_t=\eta(1-Z(t))/2.
```

Each fresh shot returns both counts of independent bits of probabilities $`q_t`$ on a chosen bipartition. The cost is its integer duration $`1\le t\le T`$. Allow adaptive designs and stopping, independent coins, unlimited storage and unrestricted joint decoding. For every input and balanced partition fixed independently of all coins and measurements given the input, all unions must be correct within additive $`\varepsilon`$ simultaneously with probability at least $`2/3`$. Cells differ in size by at most one.

For sufficiently large $n$, $`3\le T\le n`$, $`d=10q`$ with $`1\le q\le n/40960`$ integral, and $`0\lt\varepsilon\le1/4096`$, the worst expected total duration $B$ **even with the partition known before measurement** satisfies

```math
 B=\Omega\left(\frac{d n^2}{T\varepsilon^2}
                \max\left\{1,\frac{d}{T\varepsilon}\right\}\right). \qquad (1)
```

For blind acquisition the lower bound in this range is $`\Omega(d n^3/(T^2\varepsilon^3))`$. The latter also follows from the [earlier hidden partition argument](../../../../../../../../metrics/information-dec20b/j20-supervisor-report-check.md) at `d27f426d35af5163930612aee2e0b325535e9bec`. Below is a short derivation for the smaller tolerance range. This is no review of that proof.

## Within-cell heterogeneity

Put $`g=d/2`$, $`b=\lfloor n/(18d)\rfloor`$, $`a=4096\varepsilon`$, $`U=n/a`$. Give each cell $b$ blocks of nine sites. All other sites share $`1-a`$ equally. They occupy at least half the sites, including the padding for any remainders. Reveal the filler counts separately to strengthen each measurement. These independent counts have the same law on both sides. In units of $`a/(99db)`$ use the following masses and efficiencies in a block, with damping $`3/2`$ everywhere and filler efficiency $`1/2`$.

| Sites | Type A | Type B | Score |
|---|---|---|---|
| Five | $`(12,1/2)`$ | $`(10,3/5)`$ | $4$ |
| Four | $`(10,3/4)`$ | $`(12,5/8)`$ | $-5$ |

In each cell pair one cell has all blocks of type A and one all type B. An independent fair bit per pair chooses the order. Write $\sigma$ for these bits. Each block independently chooses its five positions uniformly, giving hidden assignments $S$ independent of $\sigma$. The partition is fixed. Total block masses in the stated units are 100 and 98, so normalization is exact and all sites obey the cap. The physical product $`\eta p`$ at each position agrees under reversal. **Expected block counts also agree exactly at every duration** since $`5/2=4(5/8)`$ and $`5(3/5)=4(3/4)`$. A whole-cell count can still carry information through higher moments.

Write $`u=t/U\le1`$. On the active sites probabilities lie in $`[cu,\min(Cu,1/2)]`$ for absolute constants. Switching a bit changes each affected probability by $`O(u^2)`$. Indeed, for small $tp$ the integral equation with kernel $`(1-e^{-\gamma v})/\gamma`$ of norm at most $t$ gives $`q_t=\eta p c_t(\gamma)+O((tp)^2)`$, with $`c_t=2\int_0^t(1-e^{-\gamma v})/\gamma\,dv\asymp t`$. For larger $tp$ the slow root $`r=(\gamma-\sqrt{\gamma^2-16(\arcsin\sqrt p)^2})/2\asymp p`$ gives $`Z(t)=e^{-rt}+O(p)`$, with $`0\le Z(t)\le1`$ for small $p$. See the [local comparison](../../../../../../../../metrics/information-dec20b/j20-supervisor-local-risk.md#a-family-with-a-fixed-spectrum) at the same revision.

## The cost of one and two deletions

Consider one pool with $k$ active positions. Omit empty pools. Write $P$ for the polynomial generating their count and use $`P_{-i}`$ for deletion of a factor. For a signed polynomial $V$ let $`\|V\|_P^2=\sum_h V_h^2/P_h`$ on the support. With indeterminate $z$, set $`D_i=(z-1)P_{-i}`$. Uniformly for any probabilities in the displayed interval,

```math
 \|D_i\|_P^2\le C/(ku),\qquad
 \|(z-1)^2P_{-i,-l}\|_P^2\le C/(ku)^2\quad(i\ne l). \qquad (2)
```

For the first inequality use [one deletion](../../../../../../../../metrics/information-dec20b/j20-supervisor-local-risk.md#information-per-shot). Replace the denominator bit at $i$ by one of mean $`v=cu`$, losing at most two pointwise. Each other bit is a mixture of a bit of mean $v$ and a deterministic one, with random component probability at least half. Condition on the mixture choices. With $m$ other random bits the score is the conditional expectation of the designated centered bit divided by $`v(1-v)`$ given their count including the designated bit. Binomial symmetry gives squared norm $`1/((m+1)v(1-v))`$. Averaging costs $`\mathbb E[1/(m+1)]\le\int_0^1((1+x)/2)^{k-1}dx\le2/k`$. Cauchy–Schwarz allows this mixing bound. For the second inequality split the pool into nearly equal halves separating $i,l$. Multiply the two first-deletion scores under independent counts and condition on their sum. This gives exactly the second score by convolution, and conditional expectation contracts its second moment.

Let $`k_j`$ be the number of active positions from cell pair $j$ in the pool, $`w_j=k_j/k`$. Reverse bit $j$ with fixed assignments. Along the straight segment between the two probability vectors the count derivative is $`\sum_i\Delta_i D_i`$, where $`\Delta_i`$ are the endpoint changes. For any anchor $l$ split off $`(\sum_i\Delta_i) D_l`$. Each remaining difference $`D_i-D_l`$ is the second deletion polynomial times the difference of two current probabilities, of magnitude at most $Cu$. Hence (2) bounds the squared norm of the derivative by

```math
 C\left(\frac{(\sum_i\Delta_i)^2}{ku}+u^4 w_j^2\right).
```

Use squared Hellinger distance $`H^2(P,Q)=\sum_h(\sqrt{P_h}-\sqrt{Q_h})^2`$. Integrating the derivative of the square roots and using Cauchy–Schwarz gives the same bound up to constants. Write $`V_j`$ for the sum of the table scores on the chosen positions from pair $j$, reversing scores in its second cell. By the exact cancellation, $`\sum_i\Delta_i`$ is a common multiple of $`V_j`$ of size at most $`Cu^2`$. Thus

```math
 H^2_{\rm pool}\le C\left(u^3 V_j^2/k+u^4w_j^2\right),
 \qquad H^2_{\rm pool}\le C u^3 k_j^2/k. \qquad (3)
```

The second bound also follows by using (2) directly on each derivative term.

## How much can adaptive selection gain?

Include the independent tape and the assignments in the laws being compared, keeping assignments hidden from the policy. For sequences, squared Hellinger distance telescopes as the sum of conditional squared distances weighted by the geometric means of the two prefix probabilities. This follows by differencing successive affinities. Upper bound each weight by the arithmetic mean. At a common history the designs agree and the two independent pool costs add as upper bounds. Pad a stopped experiment by dummy observations. The proof can first use a finite horizon and then let it grow, since all finitely many input laws stop almost surely for finite $B$.

For the first bound in (3) fix $\sigma$ and a pair $j$. Charge each shot $`t\sum_{\rm pools} w_j`$ to that pair. For this comparison alone stop just before the cumulative charge would exceed $`R=\beta U^2/T`$, where $\beta$ is a small absolute constant. This rule uses the known active positions and the design alone. Let $`S_j`$ be the random assignments within the pair. At each prefix let $D$ be the KL divergence from the posterior of $`S_j`$ to its prior, conditioning on the tape and the stopped data with $\sigma$ fixed. Do **not** include the assignments themselves in this conditioning.

First, the terminal expectation satisfies

```math
 \mathbb E D_{\rm end}= I(S_j;\text{stopped record}\mid\sigma)\le C R/U. \qquad (4)
```

Indeed by independence, bound information by the sum over blocks in this pair of information on that block conditional on all other blocks. Convexity in the reference bounds each term by the mean KL to an independently resampled block. On any common history at most nine positions change. A changed probability differs by $`O(u)`$, so the first bound of (2) gives chi-square cost $`O(u/k)`$ per change. In telescoping these changes the intermediate count laws are within a constant likelihood ratio of the final one since at most nine Bernoulli factors change, all comparable in both outcomes. Squaring costs at most a further factor nine. At most $`k_j`$ blocks touch the pool. Summing the KL chain rule under the original histories therefore charges $`Cu\sum_{\rm pools}w_j`$ per shot, giving (4).

Second, the chosen pool is fixed at a prefix. Under the prior its score $`V_j`$ is a sum of independent centered block scores. A block contributing $m$ positions has score range at most $9m$, and $`m^2\le9m`$. Hoeffding's bound and tail integration therefore give $`\mathbb E_{\rm prior}\exp(V_j^2/(C k_j))\le3`$ when $`k_j\gt0`$. Tilting by this exponential, or applying Jensen after dividing by the posterior density, gives

```math
 \mathbb E[V_j^2\mid\text{prefix},\sigma]\le C k_j(1+D).
```

Finally $D$ is a submartingale by convexity applied to the posterior martingale. For the nonnegative predictable charges $`c_s`$ at steps $s$, this yields

```math
 \mathbb E\sum_s c_s(1+D_{s-1})
 \le \mathbb E\left[(1+D_{\rm end})\sum_s c_s\right]
 \le R(1+C R/U).
```

Combine with (3), using $`u^4 w_j^2\le u^3w_j`$ and $`u^3\le tT^2/U^3`$. The stopped squared distance is at most $`C T^2 R(1+R/U)/U^3\le C'(\beta+\beta^2)`$. This argument applies under each endpoint law. Taking $\beta$ small makes stopped TV at most $`1/16`$, since TV is at most $H$.

## From transcript distance to simultaneous error

Average over uniform bits and uniform reversed pair. In restoring the original comparison we lose at most the two probabilities of exceeding the charge quota, by coupling up to the first excess. Their average sum is at most $`4B/(gR)`$ because the charges over all pairs sum to at most twice the duration. Thus if $`B\le c d U^2/T`$ for a sufficiently small constant, the averaged TV between neighbors is at most $`1/8`$.

Independently the second bound in (3) summed over pairs costs at most $`C u^3 n/d`$ per shot since $`\sum_j k_j^2/k\le\max_j k_j\le18b`$. Summing the sequential bound under the two endpoints and averaging over bits relabels the second endpoint back to the first. The average squared distance per pair is at most $`C B T^2 n/(d^2 U^3)`$. Consequently the same TV conclusion holds if $`B\le c d^2 U^3/(n T^2)`$.

For either conclusion, forgetting the assignments and mixing the other bits can only reduce the average TV. With fair bits the minimum expected fraction of bit errors from the full transcript is therefore at least $`7/16`$, by binary testing. Yet two answer lists differ maximally on a union by the TV of their cell vectors, which here is $`a/99`$ times the fraction of different bits. From arbitrary joint answers choose a closest candidate list in sup norm. On success this gives bit error fraction at most $`198\varepsilon/a=198/4096`$, even if the answers need not come from a probability vector. Its expectation is at most $`1/3+198/4096\lt7/16`$. This contradiction proves (1).

## Blind acquisition on the same parameter space

Use $`h=\lfloor n/(2d)\rfloor`$ active sites per cell, all remaining sites sharing $`1-a`$. For each cell pair arrange $h$ physical site pairs. Give them opposite masses $`(1\pm1/5)a/(dh)`$ with efficiencies $`(3/5)/(1\pm1/5)`$ and damping $`3/2`$. Each fair cell bit chooses which cell gets all the larger masses. Independent fair physical swaps $W$ assign one site per pair to each cell. Fill remaining places to the balanced sizes in fixed order. The partition reveals the swaps only **after** acquisition and is independent of the protocol's randomness given the input.

Physical orientations $\xi$ are independent fair signs conditional on any bit string, since swaps are fresh per site pair. The blind transcript $X$ including the tape depends only on $\xi$. The one-deletion argument for (4) now charges $`Cu^3/k`$ per affected pair per pool since $`\eta p`$ agrees. At most $k$ pairs touch a pool. Thus

```math
 I(\sigma;X,W)=I(\sigma;X\mid W)\le I(\sigma,W;X)=I(\xi;X)
 \le C B T^2/U^3 .
```

If the right side is a sufficiently small multiple of $g$, the average error fraction is again at least $`7/16`$. Indeed the sum of single-bit informations is bounded by joint information by independence, and Pinsker bounds each posterior bias in mean by the square root of half its information in nats. Here the TV per fraction of changed bits is $`a/5`$, so the same nearest-list argument gives the contradiction. This establishes the blind lower bound even if the subsequent encoder receives the partition. The information identity would fail for an acquisition policy using $W$.

The selection estimate builds on the [posterior comparison](../../../../../../../../metrics/information-dec20b/j20-coins-pool-duration-cap.md#accounting-for-information-used-to-select-the-next-pool) and [block information argument](../../../../../../../../metrics/information-dec20b/j20-supervisor-query-check.md#information-in-the-report) at the pinned revision. The new steps here are the mean-matched cell pair, the second-deletion control for exact counts and the per-pair quota allowing posterior selection under a common exposure budget. No independent or formal verification of the full argument is claimed.
