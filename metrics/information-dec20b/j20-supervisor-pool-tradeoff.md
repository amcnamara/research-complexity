# Two-pool calibration across the full range of shot caps

07:00 UTC supervisor audit of the [issued cap problem](j20-coins-pool-duration-cap.md), the [swap bound](j20-supervisor-duration-swaps.md) and the [short-cap argument](j20-supervisor-short-cap.md). The key is to charge selection inside a damping class separately from selection between classes.

**Claim.** In the [joint model](j20-coins-joint-pool-calibration.md), for every sufficiently large $n$ and every integer $`3\le T\le n`$, minimum exposure is $`\Theta(n^3/T^2)`$ with uniform constants. The lower bound allows adaptive choices and worst-case expected cost. A randomized schedule fixed in advance attains the upper bound with a pathwise cap. For $`T\le2`$ the exact aliases of the short-cap argument preclude success at any cost.

There are $n$ fixed sites, $`\sum p_i=1`$, $`0\le p_i\le n^{-1/2}`$, damping $`\gamma_i\in[1,2]`$ and efficiency $`\eta_i\in[1/2,3/4]`$, with arbitrary dependence. For each fresh shot choose an integer duration $`1\le t\le T`$ and a bipartition. Observe both counts of independent bits and pay $t$ once. Each probability is $`q_t=\eta(1-Z(t))/2`$ for $`Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0`$, $`Z(0)=1`$, $`Z'(0)=0`$. Estimate $`\sum_{p_i\gt0} p_i\delta_{-\ln p_i}`$ in Wasserstein-1 to $`0.05`$ with probability at least $`2/3`$ for every input. Computation is free.

The short-cap argument covers $`T\le\sqrt n`$. The [linear lower bound](j20-supervisor-pool-bound.md) transfers by thinning both counts at efficiency $`1/2`$ for $`T\ge c_0 n`$ with fixed $`c_0\gt0`$. We prove the missing converse for $`n^{-1/2}\le\alpha=T/n\le c_0`$ with $`c_0`$ sufficiently small, and give the upper bound for all $`T\ge\sqrt n`$.

## A common leading response and two kinds of fluctuations

Use the [paired populations](j20-coins-pool-duration-cap.md#paired-populations) without changing their parameters. In each block of four the damping is $`(1,1,2,2)`$ and the respective $x$ lists are $`(1,3/2,5/4,5/4)`$ and $`(5/4,5/4,1,3/2)`$. Fill leftover positions with $`(1,5/4)`$ in damping and $x$. In both worlds $`p=\gamma x/H`$ for $`H=\sum\gamma x\asymp n`$, and $`\eta=3/(4x)`$. Use a single uniform permutation of the labels for the entire experiment. The targets have distance at least $`(1-O(1/n))\ln(6/5)\gt0.1`$.

Write $`\tau=t/n`$. By the parent's (1)–(2), all probabilities are comparable to $`\tau`$ and at most one half. Uniformly,

```math
 q_t=L_t(x)-\frac{3(1-e^{-\gamma t})}{2\gamma H}+O(\tau/n),
 \qquad L_t(x)=\frac{3}{8x}(1-e^{-4xt/H}).
```

The range within a damping class is $`O(\tau^2)`$ and the full range is $`O(\tau^2+1/n)`$. Indeed $`L_t(x)=3t/(2H)-3x(t/H)^2+O(\tau^3)`$ and $`\tau/n\le\tau^2`$.

Define $`v_i=L_t(x_i^A)-L_t(x_i^B)`$. The two full $x$ lists agree as multisets, hence $`\sum_i v_i=0`$. Within each damping class $g$ the two lists have identical first moments. Thus the class averages $`w_g`$ of $v$ are $`O(\tau^3)`$. Put $`u_i=v_i-w_{\gamma_i}`$. We obtain

```math
 q_i^A-q_i^B=u_i+w_{\gamma_i}+O(\tau/n),
 \quad |u_i|\le C\tau^2,\quad
 \sum_{i:\gamma_i=g}u_i=0,\quad \sum_i w_{\gamma_i}=0. \qquad (1)
```

This keeps the small uniform remainder separate. Charging every component of the difference at the full permutation price would lose the desired bound.

## Cost of replacing the cells

First cap path cost at $`Bn`$, with scalar $B$ distinct from the world label. Include the tape and permutation in both joint laws for comparison. As in [the count expansion](j20-coins-pool-duration-cap.md#comparing-cell-laws-at-the-needed-precision), replace each cell count by a binomial at its own mean success probability, independently across cells and shots given choices and labels. With cell size $k$ and mean probability $`p_*`$, the average squared standardized deviation is bounded by

```math
 \frac1k\sum_{i\text{ in cell}}\frac{(q_i-p_*)^2}{p_*(1-p_*)}
 \le C\tau(\tau+1/t)^2.
```

The first symmetric coefficient vanishes. The remaining geometric bound in the parent starts at degree two, giving KL from actual to replacement at most $`C\tau^2(\tau+1/t)^4`$ per shot. The bound applies for small $`c_0`$ and large $n$ since $`\tau/t^2\le 1/n`$. Empty cells cost zero. Summing by the chain rule in either world costs at most

```math
 C B(\alpha^5+1/n), \qquad (2)
```

using $`\tau^6\le\tau\alpha^5`$ and $`\tau^2/t^4\le\tau/n`$.

## Selection at the two scales

Work under the replacement in $A$. For a cell $I$ of size $k$ chosen from the full transcript, denote the label at position $a$ by $`\pi(a)`$. For any centered label vector of range at most one, $`S=\sum_{a\in I}z_{\pi(a)}/\sqrt k`$ has second moment at most $`1+CB`$ by the [swap estimate (1)–(2)](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data). The vector itself can depend on the transcript. Take zero for empty cells.

There is a stronger estimate for a vector centered within each class. Condition on the positions of one damping class $g$ and the exact labels outside it before generating the tape and data. Inside there are $`N_g\asymp n`$ labels still uniformly permuted. In the selection proof use only transpositions in this set, and the selected intersection of size $`k_g`$ instead of the full cell. At a common history a crossing swap changes cell means by at most $`C\tau^2/k`$ and $`C\tau^2/(n-k)`$. Bernoulli chi-square bounds the binomial KL for this shot by $`C\tau^3(1/k+1/(n-k))`$ per crossing. There are at most $`k(n-k)`$ crossings, so summing over the class swaps costs $`Cn\tau^3`$. Zero crossings contribute zero. The transcript Hellinger sum in the swap proof is therefore at most $`CnB\alpha^2`$. Its centering identity now has eigenvalue $`N_g`$ and the squared difference sum is at most $`N_g`$. Consequently

```math
 \mathbb E\left(\frac{\sum_{a\in I:\gamma_{\pi(a)}=g}z_{\pi(a)}}{\sqrt{k_g}}\right)^2
 \le 1+C B\alpha^2. \qquad (3)
```

The conditional bound is uniform, so it survives averaging. This conditioning is needed only for (3). The full permutation estimate for the class means uses the original experiment without this disclosure.

Apply (3) to $`u/(C\tau^2)`$ and the full estimate to $`w/(C\tau^3)`$ with constants large enough for unit ranges. Normalize the sum of the two class contributions by $`\sqrt k`$ using Cauchy–Schwarz with weights $`\sqrt{k_g/k}`$. Calling the resulting normalized scores $U$ and $W$, respectively, gives $`\mathbb E U^2\le C(1+B\alpha^2)`$ and $`\mathbb E W^2\le C(1+B)`$. By (1), for a nonempty cell the conditional KL comparing replacements at a common history and permutation is bounded by

```math
 C\frac{k}{\tau}\left(\frac{\tau^4 U^2}{k}+
 \frac{\tau^6 W^2}{k}+\frac{\tau^2}{n^2}\right).
```

For random actions apply the moment estimates at each fixed normalized time in $`[0,B]`$, selecting the shot covering that time and setting scores to zero after stopping. Each shot occupies length $`\tau`$. Integrating bounds the expected sum for both cells, hence the joint KL from replacement $A$ to replacement $B$, by

```math
 C B\left(\alpha^2(1+B\alpha^2)+\alpha^4(1+B)+1/n\right). \qquad (4)
```

Take $`B=b/\alpha^2`$. Both (2) and (4) are $`O(b+b^2)`$ since $`n\alpha^2\ge1`$. By Pinsker and the triangle inequality the data TV is below $`1/6`$ for small fixed $b$. Truncation at twelve times the worst-case expected exposure loses at most $`1/12`$ success. A successful estimator would still distinguish the two targets with probability at least $`7/12`$ on each, which requires TV at least $`1/6`$. Thus expected exposure is $`\Omega(n^3/T^2)`$.

## One fit from two schedules

Use the smooth log partition and final weighted fit of [joint calibration (6)](j20-coins-joint-pool-calibration.md#total-duration-and-error). Write $`s_j=n\exp(B_0-jh)`$ down to the first scale at or below $`\sqrt n`$. For positive indices estimate the weights $`\sum_i p_i\phi(\ln(s_jp_i))`$, with the zero terms omitted. The smooth bump supported in $`[-h,h]`$ works in the [singleton proof](j20-supervisor-short-cap.md#a-schedule-using-only-singleton-pools) because it is bounded and Lipschitz, so $`p\phi(\ln(sp))`$ has a uniformly bounded Lipschitz constant.

* For $`s_j\lt T`$ use the pooled moment measurements of joint calibration. Their long duration rounds $`e^{-B_0}s_j/2`$ and fits the cap. Since all error and cost estimates there are summed as nonnegative terms, restricting the indices still costs $`O(n)`$ with arbitrarily small expected weighted error.
* For $`s_j\ge T`$ use the singleton schedule with $`d=T`$. Its gate uses duration one, retaining every site in the bump on the good event and only sites with $`p\le C/s_j`$. Thus $`x=Tp\le C`$. The large-duration inverse in [the short-cap proof (3)](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) works on this fixed compact interval. The same root expansion converges in $`C^1`$ there and the limiting second-coordinate derivative is bounded away from zero by compactness. Project onto the ratio image of this rectangle. Even for sites outside the gate, $`q_t\le Ctp`$ follows from boundedness for $`tp\ge1`$ and the convolution formula with $`|Z|\le1`$ otherwise. The latter bound also follows from the nonincreasing oscillator energy. Thus the simultaneous Bernstein bound still holds with $`T/s_j\le1`$. The singleton proof gives a bad event of probability at most $`1/6`$, arbitrarily small expected weighted error restricted to the good event, and total cost at most $`C\sum_j(1+j)^{13}n^2s_j/T^2=O(n^3/T^2)`$.

Combine the estimates before fitting. Choose the grid error below half the tolerance and the combined expected weighted error on the good event below one twenty-fourth of the tolerance. Routing discrepancies via index zero doubles that error at most. Markov loses at most another $`1/6`$. Since $`T\le n`$, the pooled cost also fits. This proves the matching upper bound without learning the damping partition.

**Verification boundary.** [Python](j20-supervisor-pool-tradeoff.py) tests 11,160 exact swap identities with unequal classes, including a filler, and 72 numerical response schedules. [Lean](j20-supervisor-pool-tradeoff.lean) checks four scalar steps at trust zero. The class conditioning, transcript comparison and schedule composition are hand arguments. The within-class estimate (3) and the restriction of the inverse to retained sites are the main independent review targets. No priority or accuracy-dependence claim.
