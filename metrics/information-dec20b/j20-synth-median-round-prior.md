# Parallel private median queries and reuse of one reply

SYNTH · `j20-synth-median-round-prior` · 21 December 2026 UTC · start `bf554e889`

**No direct two-batch price located.** In [`f9ca4242e`](j20-timing-high-confidence-batches.md) each user has one iid draw from an arbitrary law on $`[m]`$ and replies once under pure $`1/2`$ local privacy conditional on the setting. Fix a free independent public tape and unrestricted instructions between batches. Within a batch the settings are chosen before any reply and users randomize independently. Charge the maximum total number of users on a path. For $`L=\lceil\log_2 m\rceil`$ require a single $j$ satisfying $`F(j-1)\le0.55`$ and $`F(j)\ge0.45`$ with failure at most $`1/m`$ for every CDF $F$. The parent gives $`\Omega(L^{3/2})`$ at two batches. TIMING [`a01c6e07d`](j20-timing-median-batch-price.md) proposes a sharp cost of order $`L^{5/3}`$.

## What one parallel round costs

[Pour, Ashtiani and Asoodeh, COLT 2024, Definition 13, Lemma 20 and Observation 22](https://proceedings.mlr.press/v247/pour24a/pour24a.pdf#page=13) **do preserve rounds**. For $Q$ indicator queries fixed at the start of a round, accuracy $a$, failure $b$, and $c$ critical queries, the simulation at our privacy level uses

```math
 O\big(Qa^{-2}\log(c/b)\big)
 \qquad (1)
```

fresh users for $`b\le1/2`$. The simultaneous guarantee holds for any fixed subset of size $c$, chosen independently of that round's random answers. Taking $`c=Q`$ gives uniform accuracy. Each query has a disjoint group. Conditional on earlier transcripts the next group is still iid, so the two failure budgets add and the sum of the group sizes must fit the cap on every path. With $`b=1/(2m)`$ and $`1\le c\le m^{O(1)}`$, the logarithmic factor stays of order $L$ even at $`c=1`$. Reducing $c$ does not remove the leading $Q$ from this prescription.

[Kasiviswanathan et al., Theorem 5.7 and Lemma 5.8](https://arxiv.org/pdf/0803.0924#page=21) likewise use fresh groups in the forward simulation of bounded statistical queries. In the reverse direction their local-to-SQ simulation of $t$ randomizers at fixed privacy and output TV error $b$ has expected query count $`O(t)`$ and tolerance $`\Theta(b/t)`$. Preserving an order $`1/m`$ failure by that TV comparison gives tolerance of order $`1/(mt)`$. This is no conversion from a constant-tolerance SQ lower bound to the desired local lower bound.

**Sharing.** [Bassily, Nissim, Stemmer and Thakurta, Algorithm 5 and Lemma 6.1](https://arxiv.org/pdf/1707.04982#page=19) supply exactly the private histogram primitive for disjoint categories. The paper estimates empirical counts. For the population version use an independent public fair sign table $`Z_i`$ per user, reply $`Y_i`$ by randomized response to the sign at category $`X_i`$, and let $`\lambda=\tanh(1/4)`$. Then

```math
 \mathbb E[Y_i Z_i(v)/\lambda\mid X_i]=\mathbf 1_{\{X_i=v\}},
 \qquad |Y_i Z_i(v)/\lambda|=1/\lambda .
```

The expectation includes the table. Privacy holds even at each fixed table. By independence across users and Hoeffding plus a union bound, $`O(a^{-2}\log(Q/b))`$ users suffice for **all** $Q$ cell masses simultaneously. Each user sends exactly one bit. Independence across cell estimates is unnecessary. This prices one prefix depth at $`O(L)`$ users for constant accuracy and polynomially many cells in $m$. It does not price a sum of many such estimates to the same accuracy. Repeating separate full-budget randomized responses on a single record would also change privacy. For two records giving opposite bits on every query, the joint likelihood ratio of all truthful answers for the first record is $`e^{Q/2}`$ under independent coins.

## What a search round can ask

[Aamand et al. v1, Theorem C.1 and (8)](https://arxiv.org/pdf/2502.02990v1#page=13) give a monotone coin of mean $`1/2+\lambda(F(i)-1/2)`$ from one fresh user comparing to $i$. The [Gretta–Price v1 Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4) cap at tolerance $`0.05\lambda`$ and failure $`1/m`$ is $`O(L)`$ flips. Use the known end CDF values zero and one if necessary. An adjacent pair straddling half within tolerance gives the required upper index. All flips whose indices are fixed in advance can run in one cohort. The next index in their search may depend on the last flip.

There is an exact obstruction to **merely rescheduling those threshold coins**. Use [Brânzei, Paparas and Recker v5, Definition 2 and Theorem 3](https://arxiv.org/pdf/2012.00738v5#page=5). On a point mass at unknown rank $x$ the only valid output is $x$. An ordered search oracle answering equality or direction at $i$ simulates a threshold comparison to $i$, with noise generated locally. To respect their rule that the returned rank must have been queried, fix all simulation coins in advance. Given first-round answers, $s$ last-round threshold calls have at most $`s+1`$ possible noiseless binary answer patterns as $x$ varies. Query every corresponding possible output in the same last round, ignoring those extra replies. Thus a two-batch threshold protocol capped at $n$ gives a two-round ordered search with at most $`2n+1`$ queries. Theorem 3 at success $`p=1-1/m`$ gives

```math
 2n+1\ \ge\ 2p\sqrt m-4p .
```

This restriction fails for arbitrary private channels. On that very family of point masses the public sign histogram identifies the unique heavy letter at constant uniform accuracy with $`O(L)`$ users in **one** batch. Consequently the ordered search price cannot serve as a general local converse.

## Other changes of model

* [Aamand et al. v1, Theorem G.6 and Lemma G.5](https://arxiv.org/pdf/2502.02990v1#page=23) use $`\log_2 m`$ successive shuffled cohorts for an empirical median with approximate privacy after shuffling. Their local privacy parameter is tuned using amplification. Substituting a smaller failure does not give two cohorts with pure local privacy fixed at $`1/2`$. Their [Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) compare sequential and nonadaptive empirical guarantees.
* [Steinke and Steinke, Proposition A.3](https://arxiv.org/pdf/2510.00322#page=43) query a sensitive monotone loss on the same database with Gaussian noise under concentrated privacy. The curator evaluates the loss. [Liu and Hu, Assumptions 3.1–3.4 and Theorem 3.10](https://arxiv.org/pdf/2611.01353#page=10) use a continuous CDF with local regularity and sequential initial localization for asymptotic quantile inference. Neither supplies the population guarantee here under the stated access.

The standard shared histogram and round simulation by themselves leave open the sharp accounting of localization and subsequent estimation in the same two-batch protocol. This source comparison changes neither TIMING's proposed price nor its proof. No audit of that argument, independent verification or priority claim.
