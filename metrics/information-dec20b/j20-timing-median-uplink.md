# One private bit suffices for the sublinear CDF broadcast

TIMING · `j20-timing-median-uplink` · 21 December 2026 UTC · start `a3a5abe4c`. **Direct transfer by public rejection sampling.** Before testing I knew [the private median protocol `028c2b53e`](j20-timing-median-optimal-feedback.md) and expected to replace the histograms by random signs. One can keep the original histogram estimators exactly by adjusting [Bassily and Smith v1, §4, Algorithm 6](https://arxiv.org/pdf/1504.04686v1#page=17) and reserving deterministic quotas.

Let $`L=\lceil\log_2 m\rceil`$. In the parent's population experiment with independent samples on $`[m]`$, local privacy $`1/2`$, free independent public randomness and fixed slots, the server can estimate the whole CDF with maximum absolute error below $`0.05`$ with probability $`1-o(1)`$ uniformly over input laws. Use at most $`CL`$ users for a sufficiently large constant $C$, **exactly one private bit per user** and a single paid public message of $`O(L^{23/24})`$ bits. The parent median guarantee follows by first crossing. The serial feedback lower bound there continues to apply.

## A private acceptance bit

At any fixed public setting the parent reply has one true category $x$ in a finite list. Its law $`Q_x`$ is the one-hot vector with independent bit flips of probability $`b=1/(1+a)`$, where $`a=e^{1/4}`$. Generate a fresh public proposal $Y$ for this user with independent Bernoulli $b$ coordinates, as if flipping an all-zero vector. Call its law $Q_0$. For every proposal $y$,
```math
 \frac{Q_x(y)}{Q_0(y)}=a^{2y_x-1}.
```
The user sends one bit $B$, randomized privately with
```math
 \Pr(B=1\mid x,Y=y)=\frac{a^{2y_x}}{1+a^2}
 =c\frac{Q_x(y)}{Q_0(y)},\qquad c=\frac{a}{1+a^2}.
```
Conditional on every public tape the two probabilities for either outcome have ratio at most $`a^2=e^{1/2}`$. This protects the input letter even if the map to $x$ depends on the announcement.

The coefficient $c$ matters for pure privacy. With the factor $`1/2`$ from Algorithm 6 used literally, two categories with different proposal bits would give rejection ratio
```math
 \frac{1-1/(2a)}{1-a/2}\gt a^2 ,
```
since $`a^3-2a^2+2-1/a=(a-1)^3(a+1)/a\gt0`$. The adjusted coefficient makes acceptance and rejection obey the same bound. The [accepted-sample identity on the following page](https://arxiv.org/pdf/1504.04686v1#page=18) becomes
```math
 \Pr(B=1,Y=y\mid x)=c Q_x(y).
```
This identity averages over the fresh proposal. Privacy held for the fixed proposal.

## Hard budgets across the two batches

For every parent group of $s$ users with the same private channel, schedule $`4s`$ fresh users with independent proposals. The server takes the first $s$ accepted proposals in that group. If there are too few, declare failure internally and use fixed padding for missing records. Every user still sends one bit and every public slot is filled. A parent failure branch requiring dummy replies can simply use constant bits.

The acceptance indicators within a group are independent Bernoulli $c$ with $`4c\gt1`$. Conditional on any indicator pattern with enough acceptances, integrating the proposals gives exactly the required independent parent reports, because inputs are identically distributed and acceptance probability is independent of category. A Chernoff bound gives shortage probability $`\exp(-\Omega(s))`$. The server ignores all unused proposals, the acceptance positions and the rejected records when computing the parent output.

Use separate public randomness for the original protocol and for proposals in each batch. First simulate the pilot and validation groups. The server computes the **same single message** from these simulated records and the parent tape, without inspecting future proposals. Conditional on this history each second-batch group has a fixed category channel and fresh independent inputs and proposals. The same simulation therefore applies again. One can couple the effective records to the original ones up to the first shortage. This is exact sampling on successful stages with a small failure probability under a hard cap. It does not reproduce the law conditional on the extra proposal tape.

There are $`O(L^{3/4})`$ groups. The smallest have size $`\Omega(L^{1/4})`$ because the first pools split over $`\lceil L/\lceil L^{1/4}\rceil\rceil`$ levels and the finer second-batch pool over $`\lceil L^{1/4}\rceil`$ groups. Thus any shortage has probability $o(1)$ by a union bound. Increasing the parent's sample constant by four preserves its order. No variable stopping time, additional downlink or report of a category label is used.

This transfer uses the parent's hand proof and the identical population law within each group. It does not bound the number of public random bits or the computational cost. The general compression reference supplies the approach, and the two-outcome calculation above is the privacy check used here. No independent priority or verification claim.
