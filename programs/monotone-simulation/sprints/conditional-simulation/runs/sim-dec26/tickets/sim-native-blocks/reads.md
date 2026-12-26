# Arbitrary group sizes with a bound on total uses

Here is a class where one can drop **all** lower bounds on part sizes. As in [the several-partition theorem](overlap.md), let $`P=\Theta(k^2)`$, $`R=P/k`$. Use a fixed conjunction of outputs of one increasing vector of arity at most $k$ and full-cube mass $`c+2|x|`$. Assume the following for the required outputs.

1. Two fixed partitions of the labels are given. Each inner Boolean function reads one part of either partition and is increasing. Different functions can read the same part.
2. Each required output $g$ is a function of a fixed list of these inner answers. The distinct parts used in this list have total size at most $Ck$, counting the two partitions separately. No bound on the number of parts per list is imposed.
3. For some fixed $`0\le a\lt1/6`$, the sum of the list lengths over all required outputs is $`O(Pk^a)`$. Charge a shared answer once **for each output that uses it**. One can remove repeated occurrences inside the same list. This is an incidence hypothesis, separate from circuit size.

**Claim.** Acceptance with $`\rho P`$ or more distinct pivotal labels, for fixed $`\rho\gt0`$, has log deficit $`\Omega(R\ln k)`$. The proof only uses monotonicity of the inner functions and the full outputs. The functions combining the inner answers need no additional monotonicity hypothesis.

For example, both copies of the labels can be sorted locally, each copy with its own arbitrary partition. Ranks may feed arbitrary increasing tests with the stated total incidence and group costs, provided the whole output vector obeys the weight and arity laws. Bounded use of each rank across the requirements suffices for the incidence bound. In [the transverse construction](transverse.md), private bits can be included as raw inner answers in their horizontal parts. The charge for the required outputs is $`bu(1+s+\ell)=O(P)`$ regardless of their large overlaps.

## Coarsen the two partitions

Choose $`\Delta,\tau,\sigma`$ with
```math
\Delta\gt0,\quad \tau=a+\Delta,\quad
\sigma=2\tau+4\Delta,\qquad
\zeta=1/2-\tau-\sigma\gt0 .
```
For example take $`\Delta=(1/2-3a)/8`$. Call a list long if its length exceeds $`k^{1/2+\tau}`$. There are $`O(P k^{-1/2-\Delta})`$ long lists.

Split any unused parts larger than $Ck$ first. In each partition keep parts of size at least $`m=\lceil k^{1/2-\tau}\rceil`$. Merge shorter parts greedily into parts of sizes between $m$ and $`2m`$ and attach any final remainder to a preceding part, possibly a kept part. There is room for this since $`P\gg m`$. All groups made entirely of short parts have size at most $`3m`$. In each partition there may also be one kept part absorbing a short remainder. Charge its full coarsened size of at most $`Ck+m`$ even if the list only uses an answer from the remainder. Thus a short list uses coarsened parts of total size at most
```math
Ck+3m k^{1/2+\tau}+2(Ck+m)=O(k).
```
Call an original part large if its size exceeds $`k^{1-\sigma}`$. Every label in at least one large part now has normalized product at least a fixed constant times
```math
k^{1-\sigma}m/k^2\ge k^{-1+\zeta}.
```
Here the product uses the increased constant of the coarsened cover.

Apply [theorem (8)](overlap.md#statement) with $`\epsilon=\zeta/2`$ to the conjunction of just the **short** lists. The vector remains the same. A pivotal label breaking a short list at full acceptance is also pivotal in this smaller conjunction. Thus the event with at least $`\rho P/4`$ such labels in large original parts already has the claimed deficit. Separately [the deletion estimate (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) gives this deficit for the event with at least $`\rho P/4`$ labels pivotal at full requirements having at most $`k^{1-\Delta/2}`$ simultaneous pivots.

Suppose toward contradiction the original event has deficit $`o(R\ln k)`$ along a sequence. Removing the two exceptional events preserves this order. Every remaining word has at least $`\rho P/2`$ distinct labels each breaking a long list or breaking a short list with more than $`k^{1-\Delta/2}`$ simultaneous pivots while belonging to no large part.

## Control the rest using local fair probabilities

As in [the density restriction](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#step-1-fix-patterns-of-excess-density), choose $`A\ge1`$ with $`A=o(\ln k)`$ and remaining deficit $`o(AR)`$. Whenever a pattern on $l$ current bits has probability greater than $`2^{-l}\exp(Al/k)`$ under the uniform remaining family, fix it and retain that fiber. This saves more than $`Al/k`$ of deficit, so altogether only $`o(P)`$ labels are fixed. In the final family, for each nonnegative statistic of at most $`C'k`$ remaining bits, its expectation is at most $`\exp(C'A)=k^{o(1)}`$ times the fair expectation for any fixed $`C'`$. All counts of simultaneous pivots used to classify a word above refer to the **original** word. A pivot that was not fixed remains pivotal on the restricted cube.

At fair bits on this restriction the expected number of present pivots per long output is at most $`\sqrt k`$ by [the increasing-function estimate](overlap.md#charge-the-selected-groups). Thus the expected total contribution of long outputs on the final family is
```math
O(P k^{-1/2-\Delta})\sqrt k\, k^{o(1)}=o(P).
```

Fix a short output $g$ and one of the two original partitions. For each part $B$ used by $g$ of original size at most $`k^{1-\sigma}`$ let $`Z_B`$ count remaining present labels in it whose deletion changes at least one inner answer on this part used by $g$. At fair bits these counts are independent **within this partition**. Each is at most $`b_0=k^{1-\sigma}`$. Its mean is at most the number of answers used there times $`\sqrt{b_0}`$, again by the increasing-function estimate. Therefore
```math
\mathbb E\sum_B Z_B\le k^{1/2+\tau}\sqrt{b_0}=k^{1-2\Delta}.
```
For $`0\le Z\le b_0`$ convexity gives $`\exp(Z/b_0)\le1+(\mathrm e-1)Z/b_0`$. Multiplying over the parts and applying Markov gives
```math
\Pr\left[\sum_B Z_B\ge k^{1-\Delta}\right]
\le \exp\left(((\mathrm e-1)k^{1-2\Delta}-k^{1-\Delta})/b_0\right)
\le \exp(-k^{\sigma-\Delta}/2)
```
for large sizes. This tail event uses at most $Ck$ inputs. The factor $`k^{o(1)}`$ still allows summing it over both partitions and all short outputs since there are only $`2P`$ nonconstant outputs. Constant high outputs can be discarded and constant low ones prevent acceptance.

Thus except on a vanishing fraction of the final family, every short output has at most $`2k^{1-\Delta}`$ remaining pivotal labels belonging to no large part. Indeed a deletion breaking it must change some inner answer. At each word the original vector has at most $`2P/k^{1-\Delta/2}`$ required positions with more than $`k^{1-\Delta/2}`$ simultaneous pivots, by conservation. Their short lists account for at most $`4P k^{-\Delta/2}=o(P)`$ remaining pivots of the specified kind. Even allowing all $P$ labels on the exceptional fraction and adding the long lists and fixed labels, the expected total is $`o(P)`$. This contradicts the lower bound of $`\rho P/2`$ at every word.

The exponent $`1/6`$ is where this choice of inequalities ceases to have slack. No necessity claim about that exponent follows. A polynomial bound on the number of gates alone does not bound the summed incidences as required here.
