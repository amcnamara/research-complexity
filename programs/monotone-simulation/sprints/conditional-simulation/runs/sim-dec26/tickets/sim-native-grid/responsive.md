# An obstruction before exposure that disappears afterwards

The [tail construction](tails.md) still fails the necessary [repair test](repair.md). We can make the repairs abundant too. Here is **one and the same** increasing vector, for either complete grids or sparse incidence, with all of these properties.

1. It satisfies the support question. The product of the two normalized part sizes is of order $`1/k`$. For the event $E$ of acceptance with $`P/8`$ distinct present pivotal labels,
```math
D(E)=(1+o(1))(P/k)\ln k . \qquad (17)
```
2. In $E$, a fixed replacement satisfying the [better product](covers.md) on $`\rho P`$ certified pivots still loses an additional $`\Omega_\rho((P/k)\ln k)`$ in conditional log mass. Even adaptive regrouping of the original vertices for [the dispersed test](comparison.md#when-even-choosing-the-classes-after-the-word-fails) fails on almost all of $E$. The [one-sided answer bounds](answers.md) are impossible in either orientation of the original partitions.
3. Nevertheless, for **each** fixed $`0\lt\epsilon\lt1/4`$, the mean of the forced-deletion failure probabilities in (14), over all labels and the uniform word in $E$, tends to zero in both orientations. Thus the unconditioned application of (13) to $E$ does not supply a logarithmic lower bound. The single-deletion and simultaneous repairs are available on almost every pivotal label of almost every word of $E$.
4. One **fixed** preliminary exposure suffices. On the resulting cubes, failure of the repair condition proves the logarithmic order with no guess of the transcript.

The example separates ways of proving the bound at its natural scale. Its mass does not refute the bound.

## Two additional copies

Keep [the extra ranks (16)](tails.md#pool-additional-ranks), including the primary row bundles, two transversals per bundle, private defects and probe lists. Use two more disjoint copies of the same incidence graph. Call them horizontal and vertical. Thus
```math
s=u^2,\quad b=s^2,\quad u=2^\ell,\quad
P=4b^2,\quad k=8b,\quad R=P/k=b/2.
```
There is again one row and one column partition, both of part size $s$. In the horizontal copy assign a row transversal to each primary bundle by a fixed bijection. In the vertical copy assign a column transversal in the same way. In either copy these transversals partition its labels into $b$ sets of $b$ labels. In particular the vertical labels associated with one bundle all lie in **different rows**, and conversely on the horizontal side.

Take $`m=2^{\lceil 2\log_2\ell\rceil}=\Theta((\ln k)^2)`$, eventually even and dividing $s$. In each of these transversals split each star into disjoint batches of size $m$. Sort one wire per label within its batch and give the threshold wire of rank $`m/2`$ to the primary row pool of the associated bundle before sorting that pool. For a bundle $p$ let $`J_p`$ be the number of high batch wires given to it from the two copies. Write
```math
\mu=(2b/m)\Pr[\mathrm{Bin}(m,1/2)\ge m/2],
\qquad \Delta=\lceil\sqrt b/m^{1/4}\rceil .
```
Replace the primary term of the OR by
```math
[H'_p+J_p\ge b/2+\lfloor\mu\rfloor+\Delta+j],\qquad 0\le j\lt u. \qquad (18)
```
The ranks are distinct and valid since the pool length is $`3b/4-su+2b/m`$. No other term of the OR changes. Keep both outputs of comparisons and all unused wires including the second wire per additional label. The weight remains $`2|x|`$ on the full cube. Each required support costs at most $`7b+s\ell\le k`$ in stars. Every other output has support at most $k$, including any AND retained from computing an OR. Positive binary size remains $`O(k^3)`$ since the new batch sorts cost at most $`4b^2m`$ gates and there are still $`O(b)`$ pools of length $`O(b)`$ to sort.

## Mass at the new pivotal cutoff

The threshold is now $`P/8=b^2/2`$. Use the [original regularity estimate](array.md#actual-deficit). A present label in either additional copy can be pivotal only in a batch with exactly $`m/2`$ ones. Under the fair law the events are independent across batches and have probability $`O(m^{-1/2})`$. With probability at least $`1-\exp(-\omega(b\ln b))`$ the fraction of such batches is at most $`m^{-1/4}`$, by the binomial upper tail at $`2b^2/m`$ trials. Thus these copies contribute $`o(P)`$ pivots outside that exception.

As in the [tail count](tails.md#check-mass-and-the-other-obstructions), a regular pivotal deletion in the first copy requires (18) at equality, a private defect and all other OR terms low. There is at most one such active rank per bundle. Each such $`H'_p`$ is at most $`b/2+o(b)`$, uniformly in the batch values. Only $`o(b^2)`$ ones go to row exports in total outside the old exception. Hence $E$ requires $`(1-o(1))b`$ active bundles. Given the two extra copies, in each specified bundle the rank and defect cost at most $`O(1/\sqrt b)`$ summed over $j$. Indeed the per-rank point bound for $`H'_p`$ holds for every target and the independent defect has probability $`1/u`$. These necessary tests are independent across bundles. Sum over at most $`2^b`$ subsets to obtain the lower bound on deficit in (17).

For the reverse inequality require $`|J_p-\mu|\le\Delta/2`$ in every bundle. This has probability $`\exp(-O(b))`$ or greater by independence across bundles and variance at most $`b/(2m)`$ per bundle. Require also one private defect per bundle with no others, independently at constant cost per bundle. At that index prescribe the raw primary count to be
```math
b/2+\lfloor\mu\rfloor+\Delta+j-J_p .
```
It is between $`b/2`$ and $`b/2+o(\sqrt b)`$, so costs $`\Omega(1/\sqrt b)`$ in probability by the central binomial estimate. Conditional on those counts, all first-copy stars are regular with probability tending to one by the same sampling bound as in [the array](array.md#actual-deficit), now with mean shift at most $`s\cdot o(\sqrt b)/b=o(1)`$ per star. All probe and tail terms are then low, and every primary one is pivotal. This gives the required $`b^2/2`$ labels and proves (17).

## The three representation obstructions persist

* For [the product bound (4)](covers.md) retain the notation $m$ of that file just for its exceptional list size, independent of the batch size here. In the counting lemma use $`\tau=\gamma/(256C)`$, $`\xi=\tau^2/14`$, $`A=1/\xi`$ and tiny cutoff $`\lceil12d/(\eta\xi^2)\rceil`$. Then $`\tau Ck=\gamma b/32`$ and $`dP\xi^{-2}`$ divided by that cutoff is at most $`\eta b^2/3`$. The same estimates hold for the fixed exceptional variants. Outside the negligible additional-copy exception, $`\rho P`$ qualifying certified pivotal labels still require $`\Omega_\rho(b)`$ active variants from that fixed list, since forcing down the OR forces every probe low. The other exceptions in that proof cost $`\exp(-\omega(b\ln b))`$ here too. Conditional on both added copies the prescribed rank and defect cost at most $`O(1/(u\sqrt b))`$ each. There must now be $`(1-o(1))b`$ active bundles in total. Dividing by (17) again leaves the additional loss $`\exp(-\Omega_\rho(b\ln b))`$. A list or randomized choice of new systems pays the [same entropy price](covers.md#what-can-be-chosen-adaptively).
* For [adaptive classes](comparison.md#when-even-choosing-the-classes-after-the-word-fails), restrict any classes to the original first copy. At a regular pivotal deletion every primary zero in a regular row of that bundle must be certified, by the [single-insertion argument](tails.md#check-mass-and-the-other-obstructions), keeping $`J_p`$ fixed. Thus (12) and the union over first-copy groupings still apply. The new negligible fraction of pivots off the first copy cannot change this conclusion.
* For [the chain lower bound](tails.md#why-every-orientation-needs-many-answers), set both new copies low. The primary threshold is still above $s$. The same restriction therefore isolates (16), giving $`\Omega(k)`$ charged answers per variant in either orientation, even with arbitrary choices of the free stars at the stated cost.

## Repairs before exposure

Consider typical words of $E$. We need two additional estimates whose failure probabilities under fair bits are $`\exp(-\omega(b\ln b))`$.

First, in each direction at most $`s^{7/4}`$ first-copy stars are irregular. This follows by the binomial bound with irregular probability at most $`2\exp(-\sqrt s/2)`$, since $`s^{7/4}\sqrt s\gg b\ln b`$. In a row experiment discard any first-copy row that is irregular or meets an irregular column, costing at most $`(s+1)s^{7/4}=o(bs)`$ rows. Also discard second-copy rows meeting any private bit, at most $`bu\ell=o(bs)`$.

Second, call an additional batch ready if it has exactly $`m/2-1`$ ones. For each bundle in each additional copy the expected number of ready batches is $`\Omega(b/m^{3/2})`$ by the binomial point estimate. Call a bundle bad if it has fewer than $`c b/m^{3/2}`$ ready batches in either added transversal, for sufficiently small fixed $`c\gt0`$. The bad probability per bundle is at most $`2\exp(-\Omega(b/m^{3/2}))`$ by independence across batches. These events are independent over bundles. The probability of more than $`b^{1/4}`$ bad bundles is $`\exp(-\omega(b\ln b))`$ even summing over $`2^b`$ subsets. For each bad bundle discard all rows touching its primary labels or its two added transversals, at most $`3b\cdot b^{1/4}=o(bs)`$ further rows altogether. Use the analogous discards in a column experiment. All these exceptional probabilities remain negligible after division by (17).

Work with any remaining row $v$ and any label $i$ there. In [the forced-deletion test](repair.md#a-random-experiment-independent-of-the-lists) use the sampling scale $`\sqrt k`$ there, a constant multiple of $s$ here. Conditional on marking $v$, except with probability tending to zero, $`|D_v\cup\{i\}|\le M^{1/2}`$ since its mean is $`O(M^{1/4})`$. These deletions cannot affect a first-copy probe or a high transversal term, since every affected first-copy star was regular and $`M^{1/2}=o(s^{3/4})`$. They do not affect any private term. For (18) they can decrease a count by at most $`M^{1/2}`$, and only in good bundles.

For any good bundle its added **vertical** transversal has at most one label in $v$. Ignore that whole batch if present. Among the remaining ready batches, each has at least $`m/2`$ absent labels. All labels of this transversal outside $v$ are retained independently at probability $`M/k`$ because they lie in different rows. So each ready batch has probability at least $`mM/(4k)`$ of receiving an insertion, independently over these batches for this bundle. Its count then contributes one more to $`J_p`$. The mean number of such gains is $`\Omega(M/\sqrt m)`$, which dominates $`M^{1/2}`$ and $`\ln b`$. The binomial lower tail, summed over all good bundles, shows that with probability tending to one all lost counts are restored or exceeded. No independence between bundles is needed for this step. All other insertions can only help. The entire conjunction is high again.

The estimate is uniform over such $`v,i`$. In the column experiment use the added horizontal transversal. This proves the vanishing mean of $`b_i^*`$ in both orientations, even counting nonpivotal labels. The unforced failures $`b_v`$ are no more likely. The [repair extraction](repair.md#from-a-likely-repair-to-many-disjoint-repairs) therefore applies at these labels for single deletions. For the simultaneous assertion we can check the listed star count directly. A regular first-copy pivot breaks its unique active variant via (18). In its regular row all present labels break that variant by deleting one primary unit. If its column is listed but has few such pivots in the bundle, the general counting argument there applies with just $b$ active variants in place of $`2PM^{1/16}/k`$. This costs $`o(P)`$ exceptions. Thus the same simultaneous-deletion conclusion holds here too.

## A fixed exposure restores the bound

First expose exactly the two added copies. Conditional on their values under the fair law the other $`2b^2`$ labels are independent and fair. Each $`J_p`$ is a constant. A pivotal deletion on a remaining label is unchanged by this restriction at the given word. Outside the exceptional batch count from the mass proof, membership in $E$ requires at least $`(2b^2)/8`$ remaining pivots eventually. No further condition is needed on the exposed values.

On **every** such leaf the argument of [the repair test for the extra ranks](tails.md#check-mass-and-the-other-obstructions) applies uniformly to the remaining event. To see the uniformity, discard words with too many irregular stars, with too many variants needing many irregular column probes, or with too many active bundles whose vertical high ranks could be reached. The bounds for any fixed small fraction of exceptional pivots are $`\exp(-\omega(b\ln b))`$ and use only the fair first copy. The remaining constant fraction of regular pivotal labels each break just one variant. Forbid the listed rows of that variant. As before, a disjoint family as large as required by [the single-deletion test](repair.md#from-a-likely-repair-to-many-disjoint-repairs) would need too many irregular columns. The constants $`J_p`$ cannot supply insertions. Thus on that fraction of labels $`b_i^*\ge\xi`$ in the restricted row test. By (13) and (14) the leaf event has probability at most $`\exp(-\Omega(b\ln b))`$. Average this over the fair transcript and restore the initial batch exception. This recovers the desired order without using (17) as a premise.

The distinction is between certifying the original word and certifying its surviving coordinates after conditioning. No word-dependent choice of which labels to reveal is needed here. The result gives no general method for finding a useful exposure when the roles of the two added copies are mixed with the pivotal labels themselves.
