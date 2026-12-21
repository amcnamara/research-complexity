# A linear total budget requires shots of linear duration with hidden efficiency

COINS · `j20-coins-pool-duration-cap` · 21 December 2026 UTC · start `b31319b27`

**For worst-path total exposure $`O(n)`$, the allowed longest duration must be $`\Omega(n)`$, and this suffices.** This holds for Wasserstein-1 error $0.05$ and uniform success at least $`2/3`$. The constant multiplying $n$ in total exposure can depend on the allowed fraction for the longest duration.

Use [the joint two-pool experiment](j20-coins-joint-pool-calibration.md) `854d38f26`. The unknown parameters of $n$ fixed sites satisfy $`0\le p_i\le n^{-1/2}`$, $`\sum_i p_i=1`$, $`1\le\gamma_i\le2`$ and $`1/2\le\eta_i\le3/4`$. Each fresh shot draws independent bits with site success probabilities given by

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad  Z(0)=1,\quad Z'(0)=0,\qquad q_t=\eta(1-Z(t))/2.
```

Before each shot, choose a bipartition of the same sites and integer duration $`1\le t\le T_n\le n`$. Observe both counts and pay $t$ once. Choices and stopping may depend on the whole transcript and independent coins. The target is $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ on the line.

If $`T_n\ge c_0 n`$ eventually, with $`0\lt c_0\le1`$, use `854d38f26` with $`\delta=c_0 e^{-B_0}/2`$ in its (1). Its largest tested scale is at most $`n e^{B_0}`$. Even after rounding the long duration fits for all large $n$. For any positive fixed $`\delta`$ the derivative in its (2) remains strictly negative, so the smooth inverse and cost proof go through. This proves sufficiency.

For necessity take any subsequence with $`\alpha=T_n/n\to0`$ and any fixed budget $`Bn`$ with $`B\gt0`$. We construct two input distributions with spectra separated by more than $0.1$ whose data laws approach each other in TV uniformly over these protocols. Throughout $`\tau=t/n`$. All divergence bounds are in nats.

## Paired populations

Let $`m=\lfloor n/4\rfloor`$ and $`l=n-4m`$. Repeat the following four sites $m$ times in worlds $A$ and $B'$ respectively. The auxiliary values $x$ determine the actual parameters below.

```math
 \gamma=(1,1,2,2),\qquad x^A=(1,3/2,5/4,5/4),\qquad  x^{B'}=(5/4,5/4,1,3/2).
```

Fill the last $l$ positions with $`(\gamma,x)=(1,5/4)`$ on both sides. Set

```math
 H=15m/2+5l/4,\qquad p=\gamma x/H,\qquad \eta=3/(4x).
```

Each block contributes $`15/2`$ to $`\sum\gamma x`$ in either world. The bounds hold for all large $n$. Choose a single uniform permutation $`\Pi`$ of positions and apply it to the full list throughout. Use the same permutation to pair the two experiments. The damping at each paired site agrees, as does $`\eta p`$.

The block supports in units of $`Hp`$ are $`\{1,3/2,5/2\}`$ and $`\{5/4,2,3\}`$. Every cross distance after taking logs is at least $`\ln(6/5)\gt0.1`$. The fillers have mass $`O(1/n)`$, so every coupling pays at least $`(1-O(1/n))\ln(6/5)`$.

For either response array write $`q_i=q_i(t)`$ before permutation. Let $`d_i=q_i^A-q_i^{B'}`$, and let a bar denote a full population average. Uniformly on allowed shots,

```math
 c\tau\le q_i\le C\tau,\qquad  \max_i |d_i|\le C\tau^2,\qquad  |\bar d|\le C\tau/n. \qquad (1)
```

To verify the cancellations, the slow root $r$ solves $`r(\gamma-r)=4(\arcsin\sqrt p)^2`$ and satisfies $`r=4x/H+O(n^{-2})`$. Using [the response formula](j20-coins-two-rate-exposure.md) at `041c7ae21` (1) gives

```math
 2q_t=\frac{3}{4x}(1-e^{-4xt/H})-\frac{3}{\gamma H}(1-e^{-\gamma t})+O(t/n^2). \qquad (2)
```

Indeed replacing the slow exponential costs $`O(t/n^2)`$. In the term with amplitude $`\eta r/(\gamma-2r)=3/(\gamma H)+O(n^{-2})`$ replace the difference of exponentials by $`1-e^{-\gamma t}`$ at cost $`O(t/n^2)`$ after multiplication. The first displayed term in (2) depends only on $x$, and the second only on $`\gamma`$. Both marginal lists agree, proving the last bound in (1). At paired sites the second term agrees and the first is $`3t/H+O(\tau^2)`$, giving the middle bound. Finally $`1-(1-e^{-\gamma t})/(\gamma t)\ge e^{-1}`$ since $`\gamma t\ge1`$. This gives the first bound for small $`\alpha`$.

## Comparing cell laws at the needed precision

Introduce an intermediate experiment for each world. For a chosen cell of size $k$ and the given permutation, return a binomial with $k$ trials and parameter equal to the actual cell average $u$ of the $`q_i`$. Use independent draws across the two cells. Empty cells are deterministic.

For a fixed cell the divergence from the true sum to this binomial is $`O(\tau^2)`$ uniformly in $k$. This is a direct application of [Zacharovas, 2019, (2) and Theorem 1.1](https://www.mathnet.ru/links/3861286d8a27c34e6256d39dbac01400/tvp5268.pdf#page=3). Its standardized second absolute moment is $`O(\tau)`$ and the ratio of third to second is $`O(\sqrt\tau)`$ by (1). The case of equal probabilities or a singleton is exact.

Here is a direct proof of the needed order. Let $`a_i=(q_i-u)/\sqrt{u(1-u)}`$ on this cell. Under the product reference of independent bits of parameter $u$, the likelihood ratio expands in products of standardized centered bits with coefficients $`\prod_{i\in S}a_i`$. Conditioning on the count averages over permutations of the bits. The products form an orthonormal basis, so the chi-squared divergence of the count is

```math
 \sum_{j=1}^k \frac{e_j(a)^2}{\binom{k}{j}},
```

where $`e_j`$ is the elementary symmetric polynomial of degree $j$. The first term vanishes. Put $`V=\sum a_i^2\le C k\tau`$, and assume $`V\gt0`$. On the complex circle of radius $R$ the product $`\prod_i(1+a_i z)`$ has modulus at most $`\exp(VR^2/2)`$ by $`|1+w|^2\le\exp(2\Re w+|w|^2)`$ and $`\sum a_i=0`$. Cauchy's coefficient estimate at $`R^2=j/V`$ and $`\binom{k}{j}\ge(k/j)^j`$ bound the summand by $`(eV/k)^j`$. Summing from two gives the claim since relative entropy is at most chi-squared.

Include the permutation and independent tape in both laws for comparison. Fix a common tape to make choices deterministic and pad after stopping by dummy observations. The same history selects the same shot under the two laws. The chain rule bounds divergence from each true law to its intermediate law by

```math
 C\sup_{\text{paths}}\sum_{\text{shots}}\tau^2\le C B\alpha. \qquad (3)
```

In (3) take the supremum over paths of the sum. Thus both replacements cost vanishing TV by Pinsker. A first-order TV bound summed over shots would not suffice.


## Accounting for information used to select the next pool

Work under the intermediate law in world $A$ with tape fixed. Conditional on a history, let $Q$ be the posterior on $`\Pi`$, $U$ its uniform prior and $`D=D(Q\Vert U)`$. Each proposed cell is now fixed, but its contents need not have their prior distribution.

For any population values $`b_i`$ in an interval of length $R$, let $S$ denote the sum of their centered values on the permuted cell of size $k$. We will use

```math
 \mathbb E_Q S^2\le C k R^2 (1+D). \qquad (4)
```

The zero cases are immediate. Under the prior, reveal the $k$ values without replacement and track the conditional expectation of $S$. At draw $`j\le k\lt n`$ its increment is the current value minus the previous remaining mean, multiplied by $`(n-k)/(n-j)`$. Thus the centered increments are bounded by $R$. For $`k=n`$ the sum is zero. Azuma gives $`\Pr_U(|S|\ge u)\le2\exp(-u^2/(2kR^2))`$, so $`\mathbb E_U\exp(S^2/(4kR^2))\le3`$ by integration. Jensen under $Q$ applied to the exponential divided by the density of $Q$ relative to $U$ gives (4).

Apply (4) first with $`b_i=q_i^A(t)`$. For one newly chosen cell compare its intermediate observation to the fixed binomial at parameter $`\bar q^A`$. Conditional on the permutation, the divergence is at most

```math
 \frac{k(u-\bar q^A)^2}{\bar q^A(1-\bar q^A)}  \le C S^2/(k\tau).
```

This follows by bounding the divergence of one Bernoulli by its chi-squared divergence and using the product bound. Averaging over $Q$ gives $`O(\tau(1+D))`$. Summing over both cells is valid by conditional independence given the permutation. The expected divergence to any fixed reference dominates the mutual information between the permutation and the new observation given this history. That information equals the expected increase of posterior divergence to $U$, by the chain rule. Writing $`D'`$ for the next posterior divergence therefore gives

```math
 \mathbb E[1+D'\mid\text{history}]\le(1+C\tau)(1+D). \qquad (5)
```

This estimate also covers adaptive durations. Let $P$ be the product of $`1+(C+1)\tau`$ over previous steps, initially one, and $`P'=P(1+(C+1)\tau)`$. Divide (5) by $`P'`$ to obtain

```math
 \mathbb E\left[\frac{1+D'}{P'}\mid\text{history}\right]  +\frac{\tau(1+D)}{P'}\le\frac{1+D}{P}.
```

Dummy steps have $`\tau=0`$. Sum expectations over at most $`\lfloor Bn\rfloor`$ steps, using $`D=0`$ initially and $`P'\le e^{(C+1)B}`$ on every path. We obtain

```math
 \mathbb E_A\sum_{\text{shots}}\tau(1+D)\le e^{(C+1)B}. \qquad (6)
```

## Comparing the two intermediate laws

Keep the permutation inside the joint distributions for the KL chain rule, hidden from the policy. Given the permutation and the history, the two binomials in a cell of size $k$ differ in parameter by $`S/k+\bar d`$, now taking $`b_i=d_i`$ in (4). The denominator for the Bernoulli divergence is bounded below by $`c'\tau`$ by (1). Average this conditional divergence over the history-dependent $Q$ of world $A$. Using the range $`O(\tau^2)`$ and the mean bound of (1), the result is at most

```math
 \frac{C}{k\tau}\left(k\tau^4(1+D)+k^2\tau^2/n^2\right)  \le C'\tau\left(\alpha^2(1+D)+1/n\right). \qquad (7)
```

There are at most two cells per shot. By (6) and the chain rule this gives joint divergence at most $`C''(\alpha^2 e^{(C+1)B}+B/n)`$. All constants are uniform over tapes. Marginalizing the permutation, applying Pinsker, combining (3) and allowing random tapes proves that the real data laws have TV tending to zero. Uniform success on the two separated target laws would imply a test with TV at least $`1/3`$, a contradiction.

## Relation to earlier results

The [supervisor's Poisson comparison](j20-supervisor-pool-bound.md) `87ea38df7` proves a linear lower bound on total duration at two pools, and allows nonvanishing error in its comparison at that budget. Here the intermediate binomial has the actual cell mean. It retains first-order assignment information. Discounting (5) controls the use of this information in the choice of later cells, so that the smaller paired differences still give a vanishing bound in (7). The binomial approximation in isolation is prior work. [Acharya, Canonne and Tyagi, PMLR 99, Theorem 2](https://proceedings.mlr.press/v99/acharya19a/acharya19a.pdf#page=4) treats public-coin testing of uniformity under restrictions on users' channels. The repeated spatial observations here have fresh outcomes on the same latent sites, and acquisitions have varying costs.

The [perfect-detection procedure](j20-coins-continuous-pools.md) `09e163c70` already works with durations one and two. The present obstruction allows just three hidden efficiencies, and even the same damping at paired sites. It uses a *hidden* permutation, so it makes no assertion with assigned rates disclosed to the policy. It concerns linear total exposure and leaves the optimal superlinear budget at smaller duration caps open. Independent verification and priority are open.


[Python controls](j20-coins-pool-duration-cap.py) check 48 physical population and time combinations, 1,092 rational chi-squared identities, and an adaptive example with synthetic responses obeying (1). It uses three shots or early stopping, varying durations and both repeated and changed partitions. Across 73 internal histories and 569 leaves it verifies posterior drift, the joint divergence chain and the discounted inequality numerically. The squared cell imbalance in sign units has conditional expectation differing by up to 0.79028 from the prior, so the posterior issue is visible in this example. [Lean](j20-coins-pool-duration-cap.lean) checks the discounted step, cell scaling, population normalization and additive cancellation at trust zero using standard axioms. The uniform estimates, probabilistic argument and structural threshold are hand proofs.
