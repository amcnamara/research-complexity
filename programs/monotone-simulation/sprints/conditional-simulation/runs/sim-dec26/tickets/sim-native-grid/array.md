# A grid example at the product boundary

This construction is for the **fixed support** question. Two partitions into parts of size $`\Theta(\sqrt k)`$ intersect in at most one label per pair. The product in [the earlier input cover theorem](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/overlap.md#statement) is only $`\Theta(1/k)`$. The issue is whether the vector permits a better description. [The covering obstruction](covers.md) will rule out even arbitrary new partitions meeting that theorem on many pivotal labels without an additional cost of logarithmic order. The actual deficit here has logarithmic order.

## Incidence and labels

Use $`u=2^\ell\to\infty`$, $`s=u^2`$, $`b=s^2`$, $`k=4b`$. Take **any** simple $s$-regular bipartite graph with $`bs`$ vertices on each side. The labels are its edges and those of a second disjoint copy. Thus
```math
P=2b^2,\qquad R=P/k=b/2.
```
Use fair independent labels. The left stars are the rows and the right stars the columns. Each of the two resulting partitions has part size $s$. Simplicity gives the intersection condition.

* For disjoint complete grids take $b$ copies of the complete bipartite graph with $s$ vertices on each side before doubling.
* For a sparse example take triples over the field of size $s$ on each side. Join $`(x,y,z)`$ to $`(t,y+tx,z+tx^2)`$ for each field element $t$. Each right vertex has one neighbor per $x$. Distinct left vertices with the same $x$ have no common neighbor. For two different first coordinates the second coordinate equation determines at most one $t$. Thus there is no four-cycle. In particular a group of $`O(s)`$ rows and $`O(s)`$ columns contains $`O(s^{3/2})`$ internal labels. Indeed the sum of the binomial coefficients $`\binom{d_i}{2}`$ of the internal row degrees is $`O(s^2)`$ by counting column pairs, so Cauchy gives the bound.

In the first copy group rows arbitrarily into $b$ bundles of $s$ rows each. A variant $`e=(p,j)`$ specifies a bundle $p$ and a rank index $`0\le j\lt u`$. For each $e$ give it a list $`N_e^L`$ of $s$ rows and a list $`N_e^R`$ of $s$ columns, all in the first copy. Also give it $`\ell`$ private bits in the second copy, disjoint across variants, possible since $`bu\ell\lt b^2`$. The second copy has the same degree and simplicity as the first.

## Fixing the lists

On each side separately, for each $j$ partition the $`bs`$ stars uniformly at random into the $b$ indexed lists of length $s$. Use independent choices across indices and sides. Fix a realization having all the properties below on both sides. Write $`m=\lceil b(\ln u)^2\rceil`$.

1. Any two different lists on the same side share at most seven stars.
2. For **every** star set $M$ of density $`\nu=|M|/(bs)\ge1/\ln u`$, fewer than $m$ lists on that side contain fewer than $`\nu s/2`$ members of $M$.
3. For each variant, the union of its two lists contains at most $`b/100`$ labels of its own bundle.

For the first property same-index lists are disjoint and the union bound for the rest is at most $`2(bu)^2\binom s8 b^{-8}=o(1)`$. For the second, fix $m$ variants and $M$. The total count $Z$ from $M$ is a sum over independent indices of samples without replacement, with mean $`\mu=ms\nu`$. As in [the earlier permutation calculation](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/transverse.md#strips-and-ranks), $`\mathbb E e^{t Z}\le\exp((e^t-1)\mu)`$. In each sample the mean product of the weights $`e^t`$ on $M$ and one off $M$ is bounded by the mean weight to the sample size, by averaging two unequal weights repeatedly. At $`t=-\ln2`$ the chance of $`Z\le\mu/2`$ is at most $`\exp(-\mu/8)`$. This suffices after summing over $`2^{bs+bu}`$ choices per side since $`\mu\ge bs\ln u`$.

For the third property, on either side there are at most $`1000s`$ stars meeting a specified bundle in at least $`s/1000`$ labels. The chance of choosing eight of these for the relevant list is at most $`\binom s8(1000/b)^8`$. Summed over $`2bu`$ choices this tends to zero. The two lists together then meet the bundle in at most $`14s+2b/1000\le b/100`$ labels eventually. All choices are fixed before any bit is seen.

## Conserved outputs

For each input in the first copy give one wire to its row and one to its column. Sort each star to all its threshold wires. Use rank
```math
t_j=s/2+\lceil s^{3/4}\rceil+j
```
of each star in the corresponding list for index $j$. These are distinct valid ranks for large sizes. In each bundle $p$ pool **all remaining row wires**, and sort that pool to all thresholds. Let $`H_p`$ be the count of high wires in the pool. The position required for $`e=(p,j)`$ is
```math
g_e=[H_p\ge r_j]\ \lor\space
  \bigvee_{S\in N_e^L\cup N_e^R} [|x_S|\ge t_j]\ \lor\space
  \bigvee_{a=1}^\ell x_{e,a},\qquad r_j=b/2+j . \qquad (1)
```
Here $`|x_S|`$ is the number of ones in $S$. The pool has $`b-su`$ wires, more than the last requested rank for large $s$. Use just one conjunction requiring all positions (1).

Each OR uses binary comparisons, retaining the AND at every step as a final output. Keep the last OR and all unused wires. Take two copies of each second-copy label, using just one of its wires in (1) if private. No sorted rank is consumed twice. Sorting and comparisons preserve total weight, so the vector has mass $`2|x|`$ and is increasing on the **whole** cube. There are $`2P`$ nonconstant outputs. Each required position fits in $s$ bundle rows, $`2s`$ probe stars and at most $`\ell`$ further rows of the second copy. The sum of these part sizes is at most $`3b+s\ell\le k`$. All other outputs also have support size at most $k$.

In binary AND and OR, with free wiring, constants and fan-out, one positive realization by prefix threshold tables costs at most
```math
2\left(2bs\cdot s^2+b\cdot b^2+bu(2s+\ell)\right)=O(k^3).
```
This charges both comparison outputs. The lists are fixed wiring. The construction does not require a uniform rule for finding the permutations.

## Actual deficit

Let $E$ denote acceptance with at least $`P/8`$ distinct present labels whose deletion breaks acceptance. Call a first-copy star irregular if its count differs from $`s/2`$ by more than $`s^{3/4}/2`$. Each star is irregular with probability at most $`2\exp(-\sqrt s/2)`$. Within a side the stars are independent, so the probability of more than $`bs/s^{1/8}`$ irregular stars on either side is at most
```math
2\cdot 2^{bs}\left(2e^{-\sqrt s/2}\right)^{bs/s^{1/8}}
=\exp(-\omega(b\ln b)).
```
Call a main label regular if both its stars are regular. Outside the exception only $`o(P)`$ first-copy labels fail this test. Only $`bu\ell=o(P)`$ labels in the second copy can be pivotal.

At a regular present label, deletion changes no listed star threshold and decreases its own pool count by exactly one, because no exported row rank was reached. Thus a pivotal deletion there breaks only the unique variant of that bundle with $`H_p=r_j`$. Its private bits must be zero and every listed threshold low. Call the variant active. Each active bundle has at most $`b/2+u+su=b/2+o(b)`$ present labels since at most $`su`$ row ranks were exported. Consequently $E$ needs at least $`(1/2-o(1))b`$ active bundles outside the exception.

The probability of $`H_p=r_j`$ is at most $`O(1/\sqrt b)`$ uniformly. Indeed $`H_p`$ differs from the raw bundle count only if some row is irregular, of probability at most $`2s\exp(-\sqrt s/2)`$, and the maximum binomial atom is $`O(1/\sqrt b)`$. For each fixed $j$ a private defect costs $`1/u`$. Summing over $j$ shows that a specified bundle hits a rank with the matching private defect with probability at most $`O(1/\sqrt b)`$. These necessary conditions are independent across bundles. Sum over at most $`2^b`$ choices.

Conversely require in each of the first $`b/2`$ bundles exactly one index with private defect and the raw count equal to its rank. On the others require no defect. A prescribed active bundle has probability $`\Omega(1/\sqrt b)`$ because the unique-defect probability is $`(1-1/u)^{u-1}`$ and $`u=o(\sqrt b)`$. The others cost a constant factor per bundle. Conditional on all defects and the prescribed counts, all stars are regular with probability tending to one. In fact, a fixed star counts samples without replacement from independent prescribed bundles, plus independent fair bits in the others. Its mean lies between $`s/2`$ and $`s/2+su/b`$. The same product bound as above, now with each bundle's own mean, bounds both tails by the independent Bernoulli bounds, giving $`2\exp(-\Omega(\sqrt s))`$ for irregularity. Sum over both sides. On this event every exported rank is low, the pool counts coincide with the raw counts, and every present bit in the first $`b/2`$ bundles is pivotal. This supplies at least $`b^2/4=P/8`$ deletions.

Together these estimates give, in nats,
```math
D(E)=-\ln\Pr(E)=(1/4+o(1))b\ln b=(1/2+o(1))R\ln k . \qquad (2)
```
Thus (1) tests the exposure method at the boundary. It does not violate the proposed deficit lower bound.
