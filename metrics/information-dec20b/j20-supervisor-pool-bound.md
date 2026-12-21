# Linear exposure is necessary with two adaptive pools

Supervisor · 03:00 UTC audit · December 21 · hand proof after the reviewed pin. The [two-pool construction](j20-coins-two-pool-exposure.md) at `87712d4cc` supplies the upper bound. This note supplies a converse. Independent review and priority are open.

## Claim

Use [the dephased experiment (1)](j20-coins-two-rate-exposure.md) with hidden damping assignments in $`\{1,2\}`$, $n$ fixed transmissions of sum one and maximum $`n^{-1/2}`$, and fresh independent shots. Before each shot choose an integer duration $`1\le t\le n`$ and any partition into $g$ nonempty cells, then see every cell count. Allow independent coins, adaptive histories, repeated masks and early stopping. To estimate the law putting mass $`p_i`$ at $`-\ln p_i`$ for each positive site to Wasserstein-1 error $`0.05`$ with success at least $`2/3`$ uniformly requires a worst-path budget

```math
 B=\sup_{\text{paths}}\sum_{\text{shots}} gt=\Omega(n). \qquad (1)
```

In particular the **two-pool duration cost is exactly linear in order**. With one total the stronger cubic lower in `041c7ae21` concerns a different instrument. The general inequality (1) need not be sharp for other cell counts. Site labels persist but the apparatus never supplies the rate vector.

## Comparison before choosing a mask

Consider two arrays with shot probabilities $`q_i(t)`$ on each side, possibly unrelated across sites. Assume for absolute positive constants that at every permitted duration

```math
 c t/n\le q_i(t)\le C t/n,\qquad
 \left|\sum_i q_i^{(0)}(t)-\sum_i q_i^{(1)}(t)\right|\le C t/n . \qquad (2)
```

Randomly permute all site parameters once, uniformly, and keep this assignment throughout. For either input replace the count in each cell by an independent Poisson variable with its actual conditional mean. The cost in TV is $`O(B/n)`$ by summing the one-cell error $`O(\max_i q_i(t))`$ along matched histories. Extend any protocol to impossible observations by stopping and enforce its budget on all histories.

Here is a short proof of the needed [Poisson approximation bound](https://doi.org/10.1017/S0305004100061806) up to constants. Write $W$ for the Bernoulli sum, $`\lambda`$ for its positive mean, $Z$ for a Poisson variable of that mean, and $h$ for an indicator. Solve $`\lambda f(k+1)-kf(k)=h(k)-\mathbb E h(Z)`$ from $`f(0)=0`$. Multiplying by the Poisson masses and summing below $k$ gives, for $`k\ge1`$,

```math
 \lambda\Pr(Z=k-1)|f(k)|\le\min\{\Pr(Z\lt k),\Pr(Z\ge k)\}.
```

Both $`\mathbb E[(\lambda-Z)\mathbf1_{Z\lt k}]`$ and $`\mathbb E[(Z-\lambda)\mathbf1_{Z\ge k}]`$ equal $`\lambda\Pr(Z=k-1)`$. Use the first when $`k\le\lambda`$ and the second otherwise. Thus $`|k-\lambda||f(k)|\le1`$, and the recursion gives $`|\Delta f(k)|\le2/\lambda`$. Removing indicator $i$ to form $`W_i`$, the expectation of the left side of the recursion at $W$ equals $`\sum_i q_i^2\,\mathbb E\Delta f(W_i+1)`$. This proves the asserted cell bound.

Now compare both Poisson experiments to the same reference. Include the permutation and tape in each joint experiment, hiding the permutation from the policy. In the reference use mean $`k\bar q_0(t)`$ in every cell of size $k$, where the bar is the full array average. **Take KL from this reference to the permuted experiment.** Only under the reference does the mask selected by a given history remain independent of the permutation. Do not charge an average against uniform permutations after conditioning on an actual data history.

For a fixed cell let $Y$ be its permuted mean in the comparison experiment and $`a=k\bar q_0(t)`$. The population variance $v$ uses denominator $n$. Sampling without replacement gives variance $`k(n-k)v/(n-1)`$ since two distinct draws have covariance $`-v/(n-1)`$. The mean mismatch is at most $`Ckt/n^2`$. Consequently

```math
 \mathbb E D(\mathrm{Pois}(a)\Vert\mathrm{Pois}(Y))
 \le\mathbb E\frac{(Y-a)^2}{Y}
 \le\frac{n}{ckt}\left(k C^2 t^2/n^2+C^2 k^2t^2/n^4\right)
 =O(t/n). \qquad (3)
```

The first inequality uses $`\ln u\le u-1`$. Sum over cells and use the chain rule with the permutation fixed inside the conditional divergence, then average under the reference. The joint KL is $`O(B/n)`$ on either side. Discard the permutation and use Pinsker and the Poisson replacements. The two real transcript laws have TV at most $`C'(\sqrt{B/n}+B/n)`$. This argument requires no assumption of independence between the masks at different times.

## Two positive arrays

Simplify the [three-node construction (4)](j20-coins-two-rate-exposure.md) to two nodes because (2) allows a larger mean error. Put $`N=\lfloor n/16\rfloor`$. For node $x$ and damping # Linear exposure is necessary with two adaptive pools

Supervisor · 03:00 UTC audit · December 21 · hand proof after the reviewed pin. The [two-pool construction](j20-coins-two-pool-exposure.md) at `87712d4cc` supplies the upper bound. This note supplies a converse. Independent review and priority are open.

## Claim

Use [the dephased experiment (1)](j20-coins-two-rate-exposure.md) with hidden damping assignments in $`\{1,2\}`$, $n$ fixed transmissions of sum one and maximum $`n^{-1/2}`$, and fresh independent shots. Before each shot choose an integer duration $`1\le t\le n`$ and any partition into $g$ nonempty cells, then see every cell count. Allow independent coins, adaptive histories, repeated masks and early stopping. To estimate the law putting mass $`p_i`$ at $`-\ln p_i`$ for each positive site to Wasserstein-1 error $`0.05`$ with success at least $`2/3`$ uniformly requires a worst-path budget

```math
 B=\sup_{\text{paths}}\sum_{\text{shots}} gt=\Omega(n). \qquad (1)
```

In particular the **two-pool duration cost is exactly linear in order**. With one total the stronger cubic lower in `041c7ae21` concerns a different instrument. The general inequality (1) need not be sharp for other cell counts. Site labels persist but the apparatus never supplies the rate vector.

## Comparison before choosing a mask

Consider two arrays with shot probabilities $`q_i(t)`$ on each side, possibly unrelated across sites. Assume for absolute positive constants that at every permitted duration

```math
 c t/n\le q_i(t)\le C t/n,\qquad
 \left|\sum_i q_i^{(0)}(t)-\sum_i q_i^{(1)}(t)\right|\le C t/n . \qquad (2)
```

Randomly permute all site parameters once, uniformly, and keep this assignment throughout. For either input replace the count in each cell by an independent Poisson variable with its actual conditional mean. The cost in TV is $`O(B/n)`$ by summing the one-cell error $`O(\max_i q_i(t))`$ along matched histories. Extend any protocol to impossible observations by stopping and enforce its budget on all histories.

Here is a short proof of the needed [Poisson approximation bound](https://doi.org/10.1017/S0305004100061806) up to constants. Write $W$ for the Bernoulli sum, $`\lambda`$ for its positive mean, $Z$ for a Poisson variable of that mean, and $h$ for an indicator. Solve $`\lambda f(k+1)-kf(k)=h(k)-\mathbb E h(Z)`$ from $`f(0)=0`$. Multiplying by the Poisson masses and summing below $k$ gives, for $`k\ge1`$,

```math
 \lambda\Pr(Z=k-1)|f(k)|\le\min\{\Pr(Z\lt k),\Pr(Z\ge k)\}.
```

Both $`\mathbb E[(\lambda-Z)\mathbf1_{Z\lt k}]`$ and $`\mathbb E[(Z-\lambda)\mathbf1_{Z\ge k}]`$ equal $`\lambda\Pr(Z=k-1)`$. Use the first when $`k\le\lambda`$ and the second otherwise. Thus $`|k-\lambda||f(k)|\le1`$, and the recursion gives $`|\Delta f(k)|\le2/\lambda`$. Removing indicator $i$ to form $`W_i`$, the expectation of the left side of the recursion at $W$ equals $`\sum_i q_i^2\,\mathbb E\Delta f(W_i+1)`$. This proves the asserted cell bound.

Now compare both Poisson experiments to the same reference. Include the permutation and tape in each joint experiment, hiding the permutation from the policy. In the reference use mean $`k\bar q_0(t)`$ in every cell of size $k$, where the bar is the full array average. **Take KL from this reference to the permuted experiment.** Only under the reference does the mask selected by a given history remain independent of the permutation. Do not charge an average against uniform permutations after conditioning on an actual data history.

For a fixed cell let $Y$ be its permuted mean in the comparison experiment and $`a=k\bar q_0(t)`$. The population variance $v$ uses denominator $n$. Sampling without replacement gives variance $`k(n-k)v/(n-1)`$ since two distinct draws have covariance $`-v/(n-1)`$. The mean mismatch is at most $`Ckt/n^2`$. Consequently

```math
 \mathbb E D(\mathrm{Pois}(a)\Vert\mathrm{Pois}(Y))
 \le\mathbb E\frac{(Y-a)^2}{Y}
 \le\frac{n}{ckt}\left(k C^2 t^2/n^2+C^2 k^2t^2/n^4\right)
 =O(t/n). \qquad (3)
```

The first inequality uses $`\ln u\le u-1`$. Sum over cells and use the chain rule with the permutation fixed inside the conditional divergence, then average under the reference. The joint KL is $`O(B/n)`$ on either side. Discard the permutation and use Pinsker and the Poisson replacements. The two real transcript laws have TV at most $`C'(\sqrt{B/n}+B/n)`$. This argument requires no assumption of independence between the masks at different times.

## Two positive arrays

Simplify the [three-node construction (4)](j20-coins-two-rate-exposure.md) to two nodes because (2) allows a larger mean error. Put $`N=\lfloor n/16\rfloor`$. For node $x$ and damping \gamma`$ choose
```math
 r=x/n,\qquad p=\sin^2(\sqrt{r(\gamma-r)}/2).
```
Place $`4N`$ nodes at 4 and $N$ at 16. The first list assigns rates 2 and 1 respectively. The second reverses the rates. In each list distribute the remaining mass equally over the remaining sites at rate one. Since $`p=\gamma x/(4n)+O(n^{-2})`$, the two node masses both tend in total to $`3/4`$. The two filler transmissions are comparable to $`1/n`$ and differ by $`O(n^{-2})`$. All sites satisfy the cap eventually.

At the nodes, the response formula gives
```math
 2q_t=1-e^{-xt/n}-\frac{x}{n\gamma}(1-e^{-\gamma t})+O(t/n^2).
```
Indeed $`r/(\gamma-2r)=x/(n\gamma)+O(n^{-2})`$, and replacing both exponentials in the amplitude correction by their values at zero slow rate costs $`O(t/n^2)`$. The first term and slow exponential match node by node. The transient difference cancels since $`4\cdot4=16`$. For the fillers, the slow rate as a function of transmission has bounded derivative at zero, and differentiating the response with respect to that rate costs $`O(t)`$. This proves the mean bound in (2). At every site $`r\asymp1/n`$, and the time derivative
```math
 2q'_u=\frac{r(\gamma-r)}{\gamma-2r}\,e^{-ru}(1-e^{-(\gamma-2r)u})
```
is $`O(1/n)`$ and bounded below by a constant times $`1/n`$ for $`t/2\le u\le t`$. Integration proves the size bounds.

After subtracting $`\ln n`$ from log locations the two node supports tend to $`-\ln\{2,4\}`$ and $`-\ln\{1,8\}`$ respectively, with the logarithm applied elementwise. Give the first pair test value $`0.3`$ and the second $`-0.3`$ and interpolate linearly with constant extensions. This is one-Lipschitz since $`\ln2\gt0.6`$. Filler contributions cancel in the limit. The test gap tends to $`0.45`$, more than twice the tolerance. Uniform success would therefore distinguish the two permuted laws with TV at least $`1/3`$. The transcript bound proves (1).

## Verification and limits

I checked the matching upper directly. The probability in (3) of `87712d4cc` averages **after** the same mask has been used for the batch. The rates have distinct ratios, so (6) is a contraction. At argument $s$ the geometric inversion sums noise with ratio $`(R_1/R_2)^{5/4}`$. In (8) the integrated polynomial error decays as $`\min(z,1/z)`$, summable on the entire grid. Rounding down the log positions preserves the survival comparisons at grid points. Including clipping and the fitted survival vector costs at most $`7/200+e^{-9}`$. The guarantee is asymptotic and the constants may be large.

[Python](j20-supervisor-pool-bound.py) checks 3,720 cell and permutation combinations and 245 numerical node-time combinations. In a two-step adaptive control the same squared error costs $`17/10`$ with reference histories and $`163/80`$ with actual histories. [Lean](j20-supervisor-pool-bound.lean) verifies transient cancellation, variance algebra and the cell scaling inequality at trust zero. The probabilistic and asymptotic steps are by hand. Run `python3.13 -B metrics/information-dec20b/j20-supervisor-pool-bound.py` and replay Lean from `lean/` with the pinned Mathlib paths.
