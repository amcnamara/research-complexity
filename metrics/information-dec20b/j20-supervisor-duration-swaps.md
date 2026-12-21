# Short shots force an inverse duration cost

05:00 UTC supervisor audit of [the issued duration converse](j20-coins-pool-duration-cap.md) at `4a0ecfb0a`. The paired populations and the two binomial replacements are inherited. The estimate below controls adaptive selection by exchanging two hidden labels.

**Claim.** With integer cap $`1\le T\le n`$, worst-case expected exposure is $`\Omega(n^2/T)`$ for Wasserstein-1 error $`0.05`$ and success $`2/3`$. The same holds for worst-path cost. At $`T=\Theta(n)`$ the [joint construction](j20-coins-joint-pool-calibration.md) matches. Attainability for shorter caps remains open in general.

Use the parent's experiment with fixed sites, arbitrary adaptive bipartitions, both counts, fresh independent bits and cost $t$ for a shot of length $t$. Transmission masses sum to one and are at most $`n^{-1/2}`$. Damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$ are hidden and allowed to depend on the masses. Estimate the distribution of negative log mass under size-biased sampling.

## Selection after seeing the data

Write $`\tau=t/n`$, $`\alpha=T/n`$. First impose a path budget $`Bn`$ with $B$ allowed to grow. For $`\alpha`$ below a fixed small constant, the parent's (1)–(3) give two populations $A$ and $`B'`$ separated by more than $`0.1`$. Each has a uniform hidden permutation $`\pi`$. In each intermediate experiment draw independent binomials of the actual cell sizes and respective mean response probabilities. The KL cost of replacing real data by intermediate data is at most $`CB\alpha`$ in each world, including the permutation. This follows by summing the parent's uniform $`C\tau^2`$ bound along each path. Constants below are independent of the budget.

Let $`P_\pi`$ denote the full intermediate transcript law in $A$ given the permutation, including the independent random tape. Pad stopped paths. For each unordered pair of positions let $`\pi'`$ swap their labels. At any common history the action agrees in these two laws. Only swaps crossing the split affect the next observation. For cells of sizes $k$ and $`n-k`$ a crossing changes their means by at most $`C\tau/k`$ and $`C\tau/(n-k)`$. All means lie between $`c\tau`$ and $`C\tau\le1/2`$. The binomial KL bound from the Bernoulli chi-square divergence charges at most $`C\tau(1/k+1/(n-k))`$ per crossing. Summing over $`k(n-k)`$ crossings costs $`Cn\tau`$. Empty cells contribute zero. The chain rule takes every expectation under the same $`P_\pi`$ for fixed $`\pi`$. With densities $`f_\pi`$ against a common measure and uniform permutation average,

```math
 H=\mathbb E_\pi\int\sum_{a\lt b}(\sqrt{f_\pi}-\sqrt{f_{\pi'}})^2
 \le\mathbb E_\pi\sum_{a\lt b}D(P_\pi\Vert P_{\pi'})\le CnB. \qquad (1)
```

At fixed transcript choose any cell $I$ of size $k$ and any centered vector $z$ of population values of range at most one. Both may depend on the transcript alone. Put $`S_\pi=k^{-1/2}\sum_{a\in I}z_{\pi(a)}`$, zero for an empty cell. For $`\Delta S=S_\pi-S_{\pi'}`$, summing over crossings gives $`\sum_{a\lt b}\Delta S=nS_\pi`$ by centering and $`\sum_{a\lt b}(\Delta S)^2\le n`$ by the range bound. Thus for $`X=\mathbb E_\pi\int f_\pi S_\pi^2`$, exchanging the two permutations yields

```math
 2nX=\mathbb E_\pi\int\sum_{a\lt b}\Delta S\,(S_\pi f_\pi-S_{\pi'} f_{\pi'}).
```

Write $`s=S_\pi`$, $`s'=S_{\pi'}`$, $`u=\sqrt{f_\pi}`$, $`v=\sqrt{f_{\pi'}}`$. Split the bracket as $`(s-s')uv+(su+s'v)(u-v)`$. The first contribution is at most $n$ by $`2uv\le u^2+v^2`$ and symmetry. Cauchy–Schwarz bounds the second by $`2\sqrt{nXH}`$ since $`(su+s'v)^2\le2s^2u^2+2(s')^2v^2`$. Consequently

```math
 2X\le 1+2\sqrt{XH/n}\le 1+X+H/n,\qquad X\le 1+CB. \qquad (2)
```

This estimate is uniform over selection rules. Treating a cell chosen from the data as fixed in advance can underestimate its second moment.

## Charging a variable number of shots

Compare the intermediate laws including the same permutation. At the current duration let $`d_i=q_i^A-q_i^{B'}`$. The parent's (1) gives $`|d_i|\le C\tau^2`$ and $`|\bar d|\le C\tau/n`$. Take $`z_i=(d_i-\bar d)/(2C\tau^2)`$. The difference of the cell means is $`\bar d+2C\tau^2 S_\pi/\sqrt k`$ for a nonempty cell. Hence its conditional divergence is bounded by

```math
 C\frac{k}{\tau}\left(\bar d+2C\tau^2 S_\pi/\sqrt k\right)^2
 \le C'(\tau^3 S_\pi^2+k\tau/n^2).
```

Lay out shots end to end in normalized time on $`[0,B]`$. At each deterministic time select the covering shot and its first cell from the transcript, taking zero after stopping. Apply (2) and integrate, then repeat for the other cell. For each side $`\mathbb E\sum \tau S_\pi^2\le CB(1+B)`$. This handles random durations and stopping without maximizing over realized shots. By the chain rule the joint intermediate divergence is at most $`C(\alpha^2 B(1+B)+B/n)`$. Pinsker and the two replacements give for the actual data laws

```math
 \mathrm{TV}\le C\left(\sqrt{B\alpha}+\alpha\sqrt{B(1+B)}+\sqrt{B/n}\right). \qquad (3)
```

Take $`B=b/\alpha`$. Then $`B/n=b/T\le b`$ and $`\alpha^2 B(1+B)=b\alpha+b^2`$. A sufficiently small fixed $b$ makes (3) strictly below $`1/6`$. For caps above the small fixed fraction $`\alpha_0 n`$, a path budget below $`\min(\alpha_0,b/\alpha_0)n`$ already forces all shots within the small-cap regime, giving the claimed order there too.

Truncating at twelve times a uniform expected budget loses at most $`1/12`$ success. The separated targets would still permit a binary test with success at least $`7/12`$ under both priors, forcing TV at least $`1/6`$. This proves the expected-cost version as well.

**Verification.** The [exact test](j20-supervisor-duration-swaps.py) checks 521,536 swaps on balanced populations of sizes four, six and eight. A separate noisy-label channel chooses the mask from all replies and beats the blind second moment at every tested size. This tests the selection inequality independently of the physical model. [Lean](j20-supervisor-duration-swaps.lean) checks the density split and scalar absorption at trust zero. The probability argument is by hand. Independent review and priority remain open.
