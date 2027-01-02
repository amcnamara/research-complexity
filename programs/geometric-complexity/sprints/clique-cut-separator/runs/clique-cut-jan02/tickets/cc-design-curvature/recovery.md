# The price of a shared summary of the surviving cut

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [checks](recovery.py) · [arithmetic](Recovery.lean)

The [paid branch](payment.md) can remove a high-rank matrix in one step. What limits it is certifying the difference. This note allows arbitrarily many signed-coefficient quadratic payments, arbitrary separate sets of inspected labels, and **one common summary** that can be updated on insertion. A positive genuine family forces exponentially many summary values when few labels may be inspected per payment. For ordinary counts there is also an obstruction without any degree bound on the payments.

## One family with many tests in the mean window

Take $s$ slots, $s$ options, $s$ markers and $s$ fillers. Partition $`mp\le s`$ of the options into $m$ cells $`C_i`$ of size $`p\ge2`$. Leave the other options unused initially. Give mass one to each **whole** cell. Give mass $`s^4`$ to every single marker and every consecutive pair of markers on a cycle. Complete each pattern uniformly with fillers to $s$ labels. The total mass is $`W=2s^5+m`$. Mix the normalized law with fraction $`\rho\in\{0,s^{-16}\}`$ of the uniform law on all $s$-sets. This is a genuine pair array. In the second case all masks have positive probability. The signed grid requires only a common clearing. Even clearing the atom denominators uses $O(s)$ bits by the three filler binomials, the uniform binomial, $W$ and $`s^{16}`$. Generate entries by counting the completions through a given pair. Any legal cancellations can be used.

Select all markers, no fillers and an arbitrary subset $X$ of the $mp$ active options. Use normalized losses times $`W/(1-\rho)`$. These cuts read

```math
    P(X)=\sum_{i=1}^m g(|X\cap C_i|)+e(X),\qquad
    g(j)=(j-1)(j-2)/2,\qquad
    0\le e(X)\le\epsilon=\frac{W\rho s^2}{1-\rho}.                 \qquad (1)
```

All have mean between $7/5$ and $8/5$ for large $s$, by the two dominant equal masses. They are reduced under the heavy test of [the construction](payment.md#what-is-selected), since even $2a$ heavy labels would give mean at least two. Call a cut with one or two options per cell a tie, referring to the original input. The perturbed readings there are at most $`\epsilon=O(s^{-9})`$.

## The claim

For each cell choose one anchor $`a_i`$ in it and put $`A=\{a_1,\ldots,a_m\}`$. Take any finite list of real multilinear quadratic functions $`P_j(X)`$ on the active options of this fixed input. Coefficients and the list can be chosen after seeing everything in the input. Assume only the following.

* At the calibration ties below all $`P_j`$ are nonnegative and their sum is at most $`\epsilon`$.
* At each isolated defect $`A\setminus\{a_i\}`$ the total of the payments is at least $1/2$. For the conclusion with just $l$ chosen defects assume this only for those $l$.

These conditions hold for the full accounting in [identity (1)](payment.md#legal-payments). They also allow leaving part of the positive loss to another proof. Put no bound on the number of payments or on their coefficient precision.

On the active Boolean cube suppose every payment can be read from a common state $S(X)$ with $K$ possible values and at most $t$ adaptive queries of individual membership bits of $X$. Grant free computations and knowledge of the array, the payment index and all parameters of the proof. The state is arbitrary except that $`S(X\cup\{a_i\})`$ for an absent anchor is determined by $S(X)$ and $i$. This includes sums of any vector weights, any number of counts, and any coarser statistic obeying this update rule. There is no assumption about how the first state was generated.

**Result.** If $`2t\lt p-1`$, then for all sufficiently large $s$

```math
                 \log_2 K\ge \frac{l}{2}\left(1-\frac{2t}{p-1}\right)\log_2 p .            \qquad (2)
```

For the [paid lift](payment.md) the common state is its $q$ counts of selected rare labels. Reading the named labels costs $t=b$ probes and also gives counts off those labels by subtraction. The heavy selection is fixed on these cuts once the active options are rare, which holds for polylogarithmic $a$ since active singletons are $`O(1/W+\rho)`$. Hence $`K\le(s+1)^q`$. For $p=4b+2$, $`m=\lfloor s/p\rfloor`$ and $l=m$, (2) rules out even polylogarithmic $q,b$. It rules out arbitrary input-dependent partitions with those budgets, including a choice of the best possible partition for this input. This makes the polynomial and quasipolynomial versions of that sufficient branch incomplete.

## Recovering a count from two evaluations

Here is a small common calibration set $`\mathcal T`$ of ties, independent of the payments.

1. Include $A$. For each $`v\in C_i\setminus\{a_i\}`$ include $A$ with $`a_i`$ replaced by $v$ and with $v$ simply added.
2. For each $i$ and each $w$ in another active cell, use one option per cell, choosing a nonanchor in $`C_i`$ and a point distinct from $w$ in its cell. Use anchors elsewhere. Include the four readings with $`a_i,w`$ independently added or omitted.

There are at most $`1+2s+4s^2`$ tests. For one payment $`P_j`$ let $`E_j`$ be the sum of its readings on these tests, and let $`\lambda_{ji}=P_j(A\setminus\{a_i\})`$. Write $`\Delta_i P_j(X)`$ for the change upon adding $`a_i`$ when it is absent. This change is affine in the other bits.

At $`A\setminus\{a_i\}`$ the change differs from $`-\lambda_{ji}`$ by at most $`E_j`$. The coefficient of a different option $v$ in the same cell differs from $`\lambda_{ji}`$ by at most $`2E_j`$, by the first set of tests. Indeed it is the second difference on $`a_i,v`$ with the single defect entry having positive sign and all three other entries in $`[0,E_j]`$. The coefficient of an option $w$ in another cell has magnitude at most $`2E_j`$ by the four tests in step 2. Each coefficient is independent of all choices outside its two positions by quadraticity. Moving from the anchored setting to any other one changes each remaining bit by at most one. Consequently for **every** $X$ omitting $`a_i`$,

```math
   \left|\Delta_i P_j(X)-\lambda_{ji}(|X\cap C_i|-1)\right|
                        \le (1+2s)E_j .                             \qquad (3)
```

For each paid defect the sum of the $`\lambda_{ji}`$ over $j$ is at least $1/2$. The sum of the $`E_j`$ is at most $`|\mathcal T|\epsilon`$. Since $`4(1+2s)|\mathcal T|\epsilon\lt1/2`$, choose one payment $j(i)$ with $`\lambda_{ji}\gt4(1+2s)E_j`$. This argument costs no factor for the list length. The indices and constants can be given to the reader for free. By (3) the count on $`C_i`$ is recovered by rounding $`1+\Delta_i P_{j(i)}(X)/\lambda_{j(i)i}`$ to the nearest integer. The intervals even tolerate errors of at most $`\lambda_{j(i)i}/16`$ in each of the two evaluations.

Only two readings of the **same** payment are used for each count. When all anchors are absent, both needed states are determined by the starting state. A probe of an inserted position is answered directly. All other probes read the original word. Thus all $l$ counts are recoverable from the state with at most $2tl$ probes, even permitting adaptive interleaving. This is the geometric step that forces a count query. The argument uses access to payment functions on the active cube, though their sign and magnitude conditions were needed only on the stated tests.
## Counting the necessary states

This is the standard simultaneous block-count argument for systematic indexes. Compare [Golynski, equation (2), p. 7 of the report](https://cs.uwaterloo.ca/research/tr/2006/CS-2006-03.pdf#page=7) and the [journal version](https://doi.org/10.1016/j.tcs.2007.07.041). Here the blocks to be counted follow from (3).

Take the $p-1$ nonanchor bits in each of the $l$ cells independently fair. Set all others to zero. For one **guessed** state run the reader for all $l$ answers as a deterministic tree, halting an inconsistent path after the query budget. At a leaf the unread bits are still independent fair bits since the state was fixed before the random choices. If $`u_i`$ bits are unread in cell $i$, the probability of correct answers at the leaf is at most

```math
            \prod_i 2^{-u_i}\binom{u_i}{\lfloor u_i/2\rfloor}
                           \le\prod_i (u_i+1)^{-1/2}.
```

The last bound follows by induction from zero in steps of two for even indices, using the ratio $(u+1)/(u+2)$, and from the next even index for odd ones. Since $`\sum u_i\ge l(p-1-2t)`$ and $`\log(u+1)\ge u\log p/(p-1)`$ on the interval, the upper bound is at most $`p^{-l(1-2t/(p-1))/2}`$. Average over leaves, then sum over the $K$ guesses. At least one guess succeeds for each word. This proves (2). The count is unchanged if the state is a tuple of several summaries updated separately. Use the range of the tuple.

## A simpler swap obstruction for nonlinear payments

Suppose instead there are $q$ common count classes partitioning the active labels, up to fixed labels outside this cube. Give every payment the counts and at most $t$ adaptive membership probes. It may compute **any** function. Require all payments nonnegative on the ties in (1) and their sum there at most $`\epsilon`$. At every cut with one cell empty and the others having one or two selections, require a sum at least $1/2$. If $`p\gt t`$ and $`(t+1)\epsilon\lt1/2`$, then

```math
                             q(t+1)\ge m.                           \qquad (4)
```

Indeed call a count class rich if it meets at least $t+2$ of the input cells. If $`q(t+1)\lt m`$ there is an input cell touched only by rich classes. Choose $t+1$ distinct recipient labels there. For each choose a donor in its count class from a different input cell, with no donor cell reused. This is possible greedily. Leave the recipient cell empty, choose each donor and one other point in its cell, and choose one point from each remaining cell. Each of the $t+1$ separate donor-to-recipient swaps gives a tie with the same common counts. The changed coordinate pairs are disjoint.

Each payment on the defective word leaves one of these pairs uninspected. Its entire adaptive transcript and value agree with that tied neighbor. Sum over all the neighbors using nonnegativity. The total payment at the defect is at most $`(t+1)\epsilon`$, a contradiction. The inspected coordinates may differ completely across payments. This includes sums of locally activated charges if reading the activation and contribution together uses at most $t$ probes beyond the counts.

## Exact limitation and escape

In the quadratic case there is a further elementary bound for disjoint count classes. If $`p\ge 2t+2`$, the proof of (3) forces a majority class for each paid cell, provided that each payment uses a **fixed** set of at most $t$ exceptional labels outside which it is invariant within the common classes. For the chosen payment of cell $i$ the coefficients from its anchor to other members exceed those to outsiders by (3) and its coefficient bounds. Excluding the anchor and the exceptional labels, transposing labels in a count class preserves these coefficients. Thus the classes meeting the remaining part of this cell cover at least $p-1-t$ members and together contain at most $t$ outsiders among active labels. At least one class has a strict majority from this cell. No such class can serve two cells. In particular $`q\ge l`$.

Every result here concerns a common summary of cut bits. Its **number of values** need not be the number of physical inequalities. The construction in [payment.md](payment.md#one-physical-lift) explicitly checks count vectors. An implicit proof or different summaries per payment can escape. Even this example admits a short positive test if separate counts are allowed. Give one payment a count of each whole cell in turn and the count of selected fillers. The conditional formula in [the positive branch](payment.md#coverage-and-a-genuine-change-of-finite-differences) applies to any cell size. Single-marker and marker-pair patterns need at most two named labels besides the filler count. Use a total selected count for the uniform law. Coefficient matching and separate sign enumeration cost polynomially many inequalities for this specified layout, without enumerating the product of the cells' count ranges. For a known fixed layout the center and smoothing are covered. The general question of generating sufficient separate counts on every genuine input remains open.

[recovery.py](recovery.py) checks positive smoothed examples with 55 and 91 calibration ties, 99,840 insertion readings in total, 17,537 remaining-bit profiles and 7,560 probe sets against disjoint swaps. [Recovery.lean](Recovery.lean) covers the choice of a payment, within-cell and cross-cell coefficient estimates, extension, interval separation and the sum over swaps. The summary model, input and counting deductions are hand proofs.
