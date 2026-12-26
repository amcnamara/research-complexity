# A restriction on observations that changes the answer

In [the same vector](partners.md#vector-and-deterministic-hypothesis), suppose at least $`b/2`$ left blocks each have at least $`s/2`$ distinct partners over all indices. Consider tests with at most $`dk`$ queries and assigned combined support at most $`uk`$, for fixed constants $d,u$. Allow arbitrary adaptive queries on the right but queries within **at most one left block on any path**. The choice of left block can depend on the path. Repetitions, the number of tests and how they are distributed over labels are all unrestricted.

If these tests guarantee the simultaneous score $`\beta P`$ at the empty restriction, for a fixed $`\beta\gt0`$, they need

```math
B\ge c_{d,u}\beta s\sqrt t. \qquad (4)
```

Here $`0\lt t\le1`$. Use either the all-pivots variant or the large-position variant with $`0\lt r\le r_0=b/2-3s`$. In particular (4) applies at the cutoff in [the upper bound](partners.md#test-lists-and-cost) and at any positive $`o(k)`$ cutoff. Since $`r\le k=8s^2`$, the required ratio $`B\sqrt k/(r\sqrt t)`$ cannot tend to zero. One failing restriction suffices for this obstruction. We make no uniform lower claim on biased restrictions.

Independent uniform permutations meet the distinctness condition with probability tending to one. For each left block the expected number of collisions among pairs of indices is $`\binom s2/b`$. Missing more than half the distinct partners requires more than $`s/2`$ collisions. Apply Markov first to each block and then to the fraction of bad blocks. Thus [the two-count theorem](partners.md) and this obstruction hold together. They also hold together with the left and right roles reversed by the same argument. The two alternative lower bounds use different distributions.

## Many tight blocks at once

Put $`m=b/2`$. An ordinary block is fair conditioned on a count in $`[m-s,m+s]`$. A deficient block is fair conditioned on a count strictly below $`r_0`$. Both conditioning probabilities are bounded below by absolute positive constants, by the fair binomial layer estimate at distance $`O(\sqrt b)`$ from the center. For the second use the $s$ layers just below $`r_0`$.

Include each right block in a random set $Q$ independently with probability $`1/s`$. Use deficient blocks on $Q$ and ordinary blocks elsewhere on the right. On the left put

```math
J_p=\max\{j:\pi_j(p)\in Q\}
```

when the set is nonempty. In this case use a fair block conditioned on count $`r_{J_p}`$. Otherwise use an ordinary block. Given $Q$ use independent block draws throughout.

All resulting words are high. Exactly the left blocks with $`J_p`$ defined are active, with all their present bits breaking $`g_{p,J_p}`$. A deficient right block lies below every threshold. An ordinary block exceeds all thresholds by at least one. Thus no right block contributes pivots. For any particular position to break it is necessary that its right partner belong to $Q$.

A block with at least half the possible distinct partners is active with probability at least $`1-(1-1/s)^{s/2}\ge 1-e^{-1/2}`$. The active fraction lies in $`[0,1]`$ with expectation at least $`(1-e^{-1/2})/2`$. It therefore reaches $`1/6`$ with probability bounded below, and for large $s$ we have

```math
(1-e^{-1/2})/2\gt 1/6,\qquad
r_0\ge 3b/8,\qquad (b/6)(3b/8)=P/32 .
```

Thus with at least some constant probability $`\epsilon\gt0`$ the score guarantee applies. We keep the distribution unconditioned and use nonnegativity of all scores.

## Likelihood of a passing path

Fix a query path including the bit values, and fix a particular right block $q$. Condition just on $`q\in Q`$. The probability of this path in the noisy experiment is at most $`C_d/\sqrt t`$ times its probability under a fair word. We prove this for every consistent pattern on the distinct bits queried.

* **Left.** Given all of $Q$ the observed left block is ordinary or conditioned on a specified count. The former costs a constant likelihood factor. For the latter, start with fair bits. Given the full noisy block, the original count has maximum atom at most $`2\mathbb E[(1+H)^{-1/2}]\le 2/\sqrt{(b+1)t}`$, where $`H\sim\mathrm{Bin}(b,t)`$. Indeed, given the mask, the marked original bits are fair, and the mask is independent of the observed block. Use Cauchy and $`\mathbb E[1/(1+H)]=(1-(1-t)^{b+1})/((b+1)t)`$. Divide by the prior layer mass $`\Omega(1/\sqrt b)`$. This gives $`O(1/\sqrt t)`$ on any projection uniformly in $Q$, by [the reverse resampling calculation](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/ranks.md#how-much-a-test-can-learn). Pull this factor out before averaging the right pattern.
* **Specified right block.** The full density cost is bounded by the reciprocal of the deficient conditioning probability. This also applies after resampling and projection.
* **Other right blocks.** These are independent mixtures after conditioning on $`q\in Q`$. In a pattern of length $l$ in one block, the ordinary likelihood ratio is at most $`\exp(C_1 l/b)`$. Indeed, for the fixed interval length $`2s+1`$, write $`M_n`$ for its maximum fair mass on $n$ bits. Its maximizing interval at $b$ is precisely the centered one. Use $`M_{b-l}/M_b\le(b+1)/(b-l+1)`$ as in [the interval argument](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/ranks.md#how-much-a-test-can-learn) for $`l\le b/2`$, and the constant $`1/M_b`$ otherwise. For the deficient law the ratio is at most $`1+C_2 l/\sqrt b`$. Coupling by overwriting $l$ bits can add to the deficiency probability only from the $l$ layers immediately above its cut. Each costs $`O(1/\sqrt b)`$ before dividing by the constant prior. Both bounds survive resampling, which preserves the fair measure on the pattern. The mixture therefore costs at most

```math
(1-1/s)e^{C_1l/b}+(1/s)(1+C_2l/\sqrt b)
\le \exp((C_1+2C_2)l/b).
```

Multiplying costs on the right uses $`\sum l\le dk=2db`$. This proves the path claim. The path can be adaptive because a given consistent leaf only prescribes the queried pattern.

## Total score bound

For any assigned conjunction drop all but the highest rank on each repeated pair. This preserves its value and its pivots at every input. Each remaining incident block is essential in all its $b$ bits. To check this at any pair, give both endpoints count one below its threshold, omitting the tested bit, and maximize all other blocks. Inserting the bit satisfies the conjunction. Thus at most $`2u`$ blocks occur, even if the cap measures only essential support of the conjunction.

A scoring occurrence requires at least one pivot because $`tr/2\gt0`$. Hence one of at most $`2u`$ incident right blocks must be in $Q$. For each candidate the probability of this membership is $`1/s`$. Apply the conditional path bound and a union bound, dropping the requirement on marks. Sum over passing paths and all tests. Independent test randomness can first be fixed and then averaged. This gives

```math
\epsilon\beta P
\le \mathbb E[\text{total score}]
\le \frac{2u C_d}{s\sqrt t} PB .
```

This proves (4). At $`r=b/64`$ and $`bt\to\infty`$ the order of (4) is attainable for this observation class. Use $b$ tests per block and index checking just the one corresponding block count in [the upper construction](partners.md#test-lists-and-cost), with radius $`2\sqrt{bt}`$, in both orientations. A test on a right block reads no left block. The fair cost is $`O(s\sqrt t)`$ per label on average, and the active-block argument gives constant total success fraction. The separation concerns the observations sufficient to meet the **vanishing** ratio requirement.
