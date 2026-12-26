# Simultaneous comparisons and rank

Use [the dense directional requirement](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/proof.md#directional-model-and-theorem) for native HALF-CLIQUE on $`n=\binom v2`$ edge bits with target $`h=\lceil v/2\rceil`$. An increasing rank $`0\le R\lt K`$ is shared on the cube. Each raw entry has a rank, a conjunction of present edges, and a weight name in $`\{0,\ldots,n\}`$. At its actual rank a yes has some enabled entry named at most its weight. On a no every enabled entry at its actual rank has name at least its weight. At every yes of rank $i$ there are at most $`b-1`$ true tests from one pool whose simultaneous truth implies $`R\ge i`$ everywhere. Include the chosen conjunction as one more test by counting its required edges. Count the full entry list in the pool size $`N\ge1`$.

A test compares a sum with a lower threshold. For independent choices of labelled pair cutoffs $`a_{ij}`$ in each test it can use

```math
\sum_{i\lt j} f_{ij}\left(d_i,d_j,x_{ij}, c_{ij},
\sum_{z\ne i,j}x_{iz}x_{jz}[d_z\ge a_{ij}]\right).
\qquad (5)
```

Here $`c_{ij}`$ is the full codegree. Each real summand is nondecreasing under adding edges anywhere on the cube. The maps and thresholds can be asymmetric and can differ from test to test. The cutoff is common across $z$ within a summand. More strongly the obstruction holds for any such increasing summands depending on the bit, the two endpoint degrees and the entire multiset of degrees of common neighbors. This allows adding several summands with different cutoffs at a given pair.

**Claim.** Set $`d=\lfloor v/256\rfloor`$. For positive integer budgets with

```math
2^{24} b^2\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor\frac{d}{2^{24} b^2}\right\rfloor,
\quad\text{we have}\quad K\gt dT .
\qquad (6)
```

The claim is for all sufficiently large $v$, with no ordinary circuit hypothesis. In particular $`Kb^2=\Omega(n)`$, since $`T\ge d/(2^{25}b^2)`$.

In fact retain any $`p\ge1`$ whole pairs of [list (4)](mirror.md#exact-count-of-edges) in order, renumbered starting at zero. Allow the pool and rank to depend on this choice. Even with $p$ rank values, the following weaker requirement is impossible. At retained pair $`(a,c)`$ of new index $i$, each yes of weight $a$ and rank $i$ has at most $b$ true tests such that every no at weight $c$ preserving them has strictly larger rank. The directional model implies this for the first $K$ pairs if $`K\le dT`$, since equality would preserve the name at most $`a\lt c`$ and a smaller rank is excluded by the lower cut.

## Orders fixed before the roles

For each test, block $r$ and step $j$, use [the four reference comparisons](profile.md#four-special-comparisons). At every labelled pair take the positive part of the high value minus the low value, giving an array $`\Delta`$ for direct changes and one array $`w^i`$ for each side $i$. These depend only on the test and $`r,j`$. In particular an adaptive history of which rows were advanced cannot change the arrays. Use symmetric array entries in the two orientations, since the reference degrees are equal. Permute labels uniformly over **all** graph roles once.

**Side arrays.** Condition only on the set of $`2d`$ labels on a given side's main and companion rows. Their split is uniform. Apply [the separate removal bounds in (8)](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/split.md#stronger-bound-when-the-two-budgets-are-separate) to the corresponding $`w^i`$. Except with probability at most $`8(2d+1)2^{-d/(512b)}`$, after **every** removal of up to $T$ main rows and $`2b(T-1)`$ companions, fewer than $`m=\lceil d/(8b)\rceil`$ remaining main rows are bad. For a remaining nonbad main row $a$ with other remaining main rows $F$, at least $`2b`$ remaining companions $p$ satisfy

```math
2\sum_{z\in F}w^i_{pz}\ge\sum_{z\in F}w^i_{az}.
\qquad (7)
```

In particular the column set is identical in the loss and both payments. This is why a large cost concentrated on one column does not invalidate the estimate.

**Direct arrays.** Order all $n$ pairs by decreasing $`\Delta`$, breaking ties by label. Take the first $`k=\lfloor d^2/(16b)\rfloor`$. The [matching exposure argument](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/proof.md#prepare-both-orders-of-payment-before-assigning-labels) gives a failure bound

```math
\exp(-3k/(8v))+\exp(-(1-\ln2)dk/(4n))
```

for obtaining more than $bT$ members of this prefix in the current matching. In detail, the first term bounds the chance that all $`2d`$ slot labels together touch over half the prefix, using $`v\ge64d`$. Until this happens each next exposed matching edge hits the prefix with conditional probability at least $`k/(2n)`$. Count all subsequent trials as hits after any violation. The lower tail to half the resulting mean bound costs the second term. Here $`v\le282d`$, $`n\le2^{16}d^2`$, $`k\ge d^2/(32b)`$ and

```math
dk/(4n)\ge d/(2^{23}b)\gt bT.
```

Thus the matching failure is $`\exp(-\Omega(d/b))`$. Take a union bound over all three events for all $NdT$ choices of test and step, including different arrays at successive steps within a block. Condition (6) makes total failure tend to zero. Fix one successful labelling. Nothing requires independence among tests, steps or the events.

## One response to all tests

At a retained equality use the at most $b$ selected tests. At most $`b(m-1)\lt d/8`$ fresh main vertices on each side are bad for any selected array. Fewer than $T$ have already advanced, so over $`d/2`$ choices remain on each side. Exclude the top $k$ pairs of each selected direct order, costing at most $`bk\le d^2/16`$ possibilities. Choose a remaining cross pair $e$ for deletion.

For each selected test take one unused fresh matching edge from its prefix, and on each side two unused companions satisfying (7) for the chosen endpoint. Each prefix has more than $bT$ matching edges and at most $`bT-1`$ have been used in this block at the time of selection. On either side each test has at least $`2b`$ choices and at most $`2b-2`$ earlier selections this step. Fill with arbitrary fresh choices to exactly $b$ matching edges and $`2b`$ companions on each side. Carry out the [prescribed advances and temporary deletion](mirror.md#maintaining-the-bank).

For each test separately the loss on $e$ is at most $`\Delta_e`$. The selected matching gain is at least that large by the prefix order. On each side the total loss to the other fresh main vertices is bounded by the right side of (7). The two companion rows each pay at least half that sum. All pairs used in these payments are distinct for this test. [All remaining pairs](profile.md) keep at least their old value. Consequently every selected sum weakly increases on **one and the same heavier no**. This includes the chosen guard when applying the directional hypotheses.

## Passing omissions

Begin with the first yes. Maintain rank at least the number of retained pairs already passed. At equality on a retained pair the response forces strict increase on the no, preserved by restoring $e$. At an overshoot or any omission spend exactly the same numbers of advances without a deletion. At the end of each block complete the remaining advances, including the support edges. These changes are monotone and reach the next prescribed weight. After the last retained pair this demands rank at least $p$ in $`\{0,\ldots,p-1\}`$, a contradiction.
