# NATIVE · the price of choosing a partition

**Candidate for [native](../../../../../../OBLIGATIONS.md).** A partition chosen separately for each high word can lose the entire logarithmic gain when made common. Several fixed overlapping partitions give a stronger deficit test. The strict implication under conservation alone remains open.

## Exact question and answer

Take $`P=\Theta(k^2)`$ independent fair labels, one increasing vector with mass $`c+2|x|`$ on the whole cube and support size at most $k$ per output. Fix one conjunction of outputs. Let $E$ be the high words with at least $`P/8`$ distinct present labels whose deletion breaks the conjunction. Write $`R=P/k`$ and $`D(A)=-\ln\Pr(A)`$. A zero certificate at a deletion forces failure by the indicated absent labels alone.

For **any** single fixed partition into parts of size $`O(k)`$, [the length prediction](exposure.md#one-partition-or-an-indexed-list) gives $`D(A)=\Omega(R\ln k)`$ if every word of $A$ has $`\rho P`$ pivotal deletions certified on $`O(1)`$ parts each for fixed $`\rho\gt0`$. This uses the [earlier estimate (12)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks) with only a fraction of the pivots. Hence if $`D(E)=o(R\ln k)`$, **no** subfamily of that deficit order could admit the proposed partition. The requested implication is therefore equivalent to excluding its premise altogether.

Four results separate the issues.

1. **Word-dependent choices have a price.** After any adaptive transcript $T$ of queried labels, specifying a partition $J$ that succeeds on $`\rho P`$ remaining pivots with probability $`\delta`$ for $X$ uniform on $A$ requires
```math
D(A)+I(X;J\mid T)\ge\delta c_1 R\ln k-\ln2 .
```
This [conditional bound](exposure.md#choices-after-seeing-part-of-the-word) charges information beyond the exposed bits. For fixed partitions the estimate also tolerates $`k^{1-\epsilon}`$ scattered extra labels per certificate for any fixed $`0\lt\epsilon\le1`$.
2. **At logarithmic deficit the relative loss can be exponential.** In [one fixed positive construction](separation.md), $`D(E)=(1/4+o(1))R\ln k`$. Almost every word in $E$ has a personal partition giving one-part certificates for $`P/16`$ deletions. Every fixed partition covering even $`\rho P`$ on a bounded number of parts of size $`O(k)`$ per deletion loses an additional factor $`\exp(-\Omega_\rho(R\ln k))`$ **inside** $E$. The necessary log list size for positive conditional coverage at $`\rho=1/16`$ is $`\Theta(R\ln k)`$. The first construction still permits a fixed partition on a subfamily with deficit $`\Theta(R\ln k)`$ by averaging over the list. [A second construction](separation.md#no-partition-even-for-one-word) precludes even personal short certificates on a linear number of labels. Both examples can be handled after exposing their auxiliary pools.
3. **Several overlapping partitions suffice under a size condition.** In [the theorem (8)](overlap.md), fix $d$ partitions. Each output may use any number of parts of total size at most $Ck$ across all partitions. If $`\rho P`$ pivotal labels each satisfy
```math
\prod_{j=1}^d \frac{|B_j(i)|}{4Ck}\ge k^{-1+\epsilon},
```
where $`B_j(i)`$ is the part of $i$ in partition $j$, the corresponding event has deficit $`\Omega(R\ln k)`$. All parameters are fixed. [Covers of the required zero certificates](overlap.md#covers-of-certificates-chosen-after-the-word) may even be chosen per word and requirement. Merge large intersections first. The [earlier deletion bound](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) controls the remaining double coverage. A random selection of parts and independent thinning then give polynomially many retained pivots in each of order $R$ separate tests. The selection probabilities pay for the possible sets of tests. [The transverse square](transverse.md) satisfies this theorem with two partitions while every single partition can lose an exponential fraction even under the more generous total size test. Its deficit is $`(3/8+o(1))R\ln k`$.

4. **Mixed sizes can be unrestricted under a use bound.** Suppose the outputs each combine increasing inner answers from two partitions at total group cost $`O(k)`$ per output. Charge each answer separately to every requirement using it. With $`O(Pk^a)`$ uses for fixed $`0\le a\lt1/6`$, [the same logarithmic bound holds](reads.md) for arbitrary part sizes. The proof groups small parts, then uses the low probability of simultaneous changes in many independent groups. This is a structural restriction on the representation.

The examples refute automatic reuse of a partition without additional logarithmic cost. None has little-oh deficit. All use one fixed vector of binary positive size $`O(k^3)`$.

## Placement and next decision

For [one-weight native HALF-CLIQUE placement](native.md#one-weight-under-the-covering-hypothesis) with $`k=\lceil C_*v\rceil`$, the covering hypothesis on all output supports and the product bound on all but $`o(n)`$ old labels imply the sharp worst-case order
```math
V=\Theta\left(v\sqrt{\ln v/\ln\ln v}\right).
```
The alternative hypothesis with two partitions and $`O(nk^a)`$ uses across the full placement gives the same conclusion. The lower bound charges all physical witnesses and extensions, and the raw placement supplies the upper bound. [A physical hosting test](native.md#put-the-examples-on-a-physical-witness) shows exactly how the examples still permit a false positive. The unrestricted lower bound remains $`\Omega(v\ln\ln v)`$. [The conditional conversion](native.md#conditional-circuit-budget) still requires a common polynomial-size signed source on the entire band in addition to the ordinary size premise. No stronger budget follows here.

**Next decision.** Retire recovery of one common partition from wordwise short certificates alone. Test a route to (8) through a fixed number of partitions after partial exposure. At any proposed violation of the logarithmic bound, [the deletion profile](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) leaves almost all pivots at requirements with at least $`k^{1-\eta}`$ simultaneous pivots for each fixed $`\eta\gt0`$, outside a vanishing fraction of the words. The missing step is to organize enough of their zero certificates with the product condition on the same remaining labels, charging any choices beyond the observations. The transverse example is a control for this step because relying on a single partition can add $`\Omega(R\ln k)`$ to the log deficit.

[Checks and comparisons](checks.md) give the exact scope of twelve Lean lemmas, four finite tests, source versions and remaining hand arguments. Independent verification and priority are open.
