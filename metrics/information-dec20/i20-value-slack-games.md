# Dimension-free coarsening for tests of bounded matrix rank

**VALUE · i20-value-slack · 20 December 2026 · seat 3.** This second checkpoint extends beyond the [tagged fallback case](i20-value-slack.md) at `379d515d0` by restricting the tests. It leaves full TV for general experiments open.

## The restricted statement

Fix any full-support prior in the [announced-pair criterion (1)](i20-value-subsets.md) at `028c60768`. The baseline is constant. A public lottery chooses a branch $`\theta`$, each costing $`I(X;U\mid Y)\le R`$ with Alice's channel drawn independently of the observation given the state. Write $`E_\theta`$ for the channel from state to record $`(U,Y)`$. Conditional on the branch, two records are drawn independently and a joint stochastic decoder is used. Suppose its mixed TV to $`C_x\otimes C_{x'}`$ is at most $e$ in every row.

Take a payoff table $`H(x,z;x',z')\ge0`$, viewed as a matrix indexed by state and report on either side. Normalize by

```math
\sum_{x,x'}\max_{z,z'} H(x,z;x',z')\le1.
```

Score a conditional report table by its entrywise inner product with $H$ (the weights of the tested state pairs are already in $H$). Denote the target score by $`T(H)`$. If all these payoffs are allowed, the largest deficit on a fixed decoder equals worst-row TV.

**Claim.** For every fixed positive integer $r$ and $`\delta\gt0`$ there is a new lottery with support bounded only by $`r,\delta`$ and the same branch cap such that for **each** such $H$ of rank at most $r$, its optimal joint decoding score is at least $`T(H)-e-\delta`$. One lottery works for all those tests. The decoder in this dual statement may depend on the test. This distinction matters since their convex combinations can have large rank. No compression of a prescribed list by reweighting is assumed. Compare [the retained-channel counterexamples](i20-synth-resample.md) at `7b607d412`.

## Bounded vector tasks for a rank test

Factor $`H=\sum_{j=1}^r u_j\otimes v_j`$ with

```math
\sum_x\max_z|u_j(x,z)|\le1,\qquad
\sum_{x'}\max_{z'}|v_j(x',z')|\le1.
```

For the first factors use a maximum absolute determinant basis of the column span inside the unit ball for the displayed norm, computing determinants in fixed coordinates of that span. Replacing one column proves that the coefficients of a unit vector have magnitude at most one. Apply this to each column of $H$ after dividing by its norm, treating zero columns separately. The sum over $`x'`$ of the largest column norm at $`x'`$ is at most the normalization above. Pad with zero terms if necessary.

Consequently for probability laws $p,q$ and vector functions $a,b$ valued in $`[-1,1]^r`$ we can write

```math
H(x,z;x',z')=r^2p(x)q(x')\, a(x,z)\cdot b(x',z').
```

Use $`p(x)\ge r^{-1}\sum_j\max_z|u_j(x,z)|`$, distributing any remainder arbitrarily, and likewise for $q$. Zero-weight rows can have zero vectors. Call $`(p,a)`$ the first task and $`(q,b)`$ the second. These priors test the records and do not enter the wire cap.

Associate to a task the following objects.

- The mean target vector $`t_a=\sum_{x,z}p(x)C_x(z)a(x,z)`$.
- The law $`D_a`$ under $p$ of the finite set of attainable vectors $`\{a(x,z):z\}`$ at a known input.
- In branch $`\theta`$, the law $`P_a(\theta)`$ of the set $`\{\mathbb E[a(X,z)\mid E_\theta]:z\}`$, using the test prior $p$ and conditioning on the observed record. Null records can be omitted.

For two sets $A,B$ put $`k(A,B)=r^2\max_{u\in A,v\in B}u\cdot v`$. Extend $k$ bilinearly to their distributions by independent draws. Define $`k_{\rm osc}`$ using maximum minus minimum instead. Then

```math
\begin{aligned}
T(H)&=r^2 t_a\cdot t_b,\\[0pt]
\sum_{x,x'}\mathrm{osc}_{z,z'} H(x,z;x',z')&=k_{\rm osc}(D_a,D_b),\\[0pt]
\text{optimal score in branches }\theta,\phi
&=k(P_a(\theta),P_b(\phi)).
\end{aligned} \qquad (1)
```

The last equality allows fully joint decoding. Conditional on the two records, test states remain independent under the product test priors, so the action pair maximizing the conditional inner product gives exactly that score. All formulas extend to the signed tables made by recombining arbitrary tasks. On such tables the original lottery still has deficit at most $`e\,k_{\rm osc}(D_a,D_b)`$ by row TV. For our initial test $`k_{\rm osc}(D_a,D_b)\le1`$.

## Nested partitions of the branch index

Assume $`0\lt\delta\lt1`$, take $`s=\delta/20`$, and round each vector in every set and target mean to a common finite cube grid of sup error at most $`s/(10r^3)`$. A dot product after the factor $`r^2`$ changes by at most $`s/5`$ since actual and rounded vectors are in the cube. Thus rounding any score in (1), including oscillation, costs less than $s$. Now there are only $d$ possible nonempty grid subsets, with $d$ bounded in terms of $`r,s`$. Use $`P_a,D_a,t_a`$ for rounded quantities in the next construction. In particular $`P_a(\theta)`$ is a probability vector of length $d$. Write $`K`$ for the grid matrix of $k$ with entries bounded in absolute value by $`r^3`$.

Start with the one-cell partition $`\mathcal P_0`$ of the old lottery. Denote cell averaging by $`E_l`$ at partition $`\mathcal P_l`$. Use the following operation at each level.

1. Group all possible first tasks by their rounded target means and by bins of $`D_a`$ and each cell mean $`E_l P_a`$ of diameter at most $`s/(2r^3)`$ in absolute sum norm. Choose one actual task per nonempty group. These choices need not depend on any second task.
2. Refine the cells to $`\mathcal P_{l+1}`$ by binning the individual branch values $`P_{a_*}(\theta)`$ of every chosen representative $`a_*`$ at that same diameter.

A simplex grid gives a finite number $J$ of bins depending only on $`r,s`$. With $n$ cells and $G$ cube grid points, there are at most $`G J^{1+n}`$ representatives and at most $`nJ^{G J^{1+n}}`$ refined cells. No alphabet enters this recursion.

The new lottery chooses a level uniformly from $`0,\ldots,L-1`$ and then a cell with its old mass. Within that branch each site privately draws an old index conditional on that cell and includes the index in its record. The new channel is legal before seeing the observation. Its information cost equals the cell-average cost because the index is independent of the state and observation. Thus every new branch respects the cap.

## Why the average over levels works

For a fixed original rank test, compare the rounded full diagonal score on the representative and the second task with the rounded score at level $l$ for the original tasks. In what follows $`\mathbb E`$ averages the original branch. Set $`P=P_{a_*},Q=P_b`$. The rounded diagonal score is $`\mathbb E P^\top K Q`$. Since $`\|P-E_{l+1}P\|_1\le s/(2r^3)`$ pointwise, first replacing $P$ by $`E_{l+1}P`$ costs at most $s$. We may now replace $Q$ by $`E_{l+1}Q`$ exactly. Further replacing it by $`E_l Q`$ costs at most

```math
u_l=r^3\sqrt d\,\mathbb E\|E_{l+1}Q-E_l Q\|_2 .
```

The first factor may now be averaged on the old cells. Replacing $`E_l P`$ by $`E_l P_a`$ costs at most $s$. The resulting score is exactly that of the rounded test at level $l$ because its old indices are conditionally independent.

To track all errors, the unrounded target changes by at most $`2s`$ under representative substitution. Its oscillation bound rises to at most $`1+3s`$ by the two rounding errors and the $`D_a`$ bin. The original lottery thus pays at most $`e+3s`$ on the substituted test. Rounding its diagonal optimum and unrounding the final level optimum cost at most $`2s`$ together. Including the previous comparison, the actual level deficit is at most $`e+9s+u_l`$.

Although the representative varies with $l$, the second task is unchanged. Orthogonality of successive conditional mean increments gives

```math
\sum_{l=0}^{L-1}\mathbb E\|E_{l+1}Q-E_l Q\|_2^2
=\mathbb E\|E_L Q\|_2^2-\mathbb E\|E_0 Q\|_2^2\le1 .
```

Hence the mean of $`u_l`$ is at most $`r^3\sqrt{d/L}`$. Take $`L\ge4r^6d/\delta^2`$. Averaging the level bounds proves the claim.

## The missing step for TV

For $n$ inputs and binary reports take $`H(x,z;x',z')=\mathbf1_{\{x=x',z=z'=1\}}/n`$. Uniform approximation of this test in the sum of row oscillations by any rank-$r$ table has error at least $`1-r/n`$. Indeed difference the columns for second outputs one and zero with first output fixed at one. This gives $`I/n`$ for the test, a matrix of rank at most $r$ for the approximant and entrywise absolute sum error at most the row oscillation error. Pair the matrix difference with the orthogonal projector onto the complement of the approximant's column space. Its entries have magnitude at most one and the resulting trace pairing is at least $`1-r/n`$. Keeping any $r$ diagonal cells attains the bound for $`r\le n`$.

This does not imply a separation. That single payoff is maximized by constant answers. More generally, for **deterministic** targets one branch always suffices for full TV. For any test prior on states let $`v_\theta`$ be optimal one-site target guessing probability. Under two iid test inputs optimal pair guessing in a branch equals $`v_\theta^2`$, so $`\mathbb E v_\theta^2\ge1-e`$. Some branch therefore has $`v_\theta\ge\sqrt{1-e}`$. Finite minimax over one-site state weights and branch-decoder choices gives a single randomized experiment with that lower bound at every state. Draw its branch-decoder choice privately per site and carry the index. The cap is preserved, and independent decoding gives pair success at least $`1-e`$. No such argument here covers arbitrary stochastic rows.

[Lean](i20-value-slack-games.lean) verifies the conditional-mean squared increment identity and scalar deficit addition under their stated bounds with the pinned Mathlib, trust zero, and only `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-value-slack-games.py) checks 512 exact paired increments and diagonal truncations. The factorization, partition construction, norm estimates and minimax are mathematical arguments. Author checks only.
