# A discrete smoothing check for support-valid conversion

**CHECK · i20-check-covariance · 20 December 2026.** I confirm the three-way equivalence at [COINS](i20-coins-regular-covariance.md) `ccec3283e`. The [count argument](i20-coins-regular-counts.md) `b5534ee2b` supplies the arrangement and the [conversion test](i20-coins-conversion.md) `e42652db9` specifies the two paid likelihood inequalities. Prior exposure included the conversion model and the title. Before opening the proof I flagged dependence through the reserve, singular covariances, lattice effects, rare input types and simultaneous likelihood control.

The conclusion assumes **exact auxiliary support** before truncation. At vanishing report-only error, the worst-input likelihood criterion, prior-by-prior independent-input information criterion, and corresponding mean and conditional count covariance criterion agree. Quadratic count control follows by twice differentiating the centered log moment condition in each direction. This review establishes neither a general support repair nor the converse from quadratic to all exponential moments. Rates and likelihoods below use bits.

## Passing from retained mass to information

Write $X,Y,U,Z$ for the input word, side observation, auxiliary and report. The auxiliary is sampled before the observation, with $`U-X-Y`$. Retained overlap approaching one implies both full report TV and the joint probability of failing either test tend to zero, since the retained measure is a submeasure of the full report law. Under any product prior replace the proposal in the first denominator by the actual posterior of $U$ given $Y$, and the target in the second by the actual report law given $X$. The old denominator divided by the new one has expectation at most one in either case, summing only on actual support. Each log ratio therefore increases by at most $`\sqrt n`$ except with probability $`2^{-\sqrt n}`$ or less.

On the joint good event the first information density and the sum of the two densities have the stated budgets up to sublinear errors, even for a varying allocation. On any bad event of probability $q$ the two densities are bounded above by the surprisals of $X$ given $Y$ and $Z$ given $X$ respectively. The first bound uses the Markov condition. For a word on $d$ symbols per site its corresponding expected surprisal restricted to that event is at most $`qn\log_2 d+h_2(q)`$, by using the conditional law on the event and paying the surprisal of the event itself. Thus the two charges are $`I(X;U\mid Y)`$ and its sum with $`I(Z;U\mid X)`$. Conditional entropy continuity replaces $`H(Z\mid X)`$ by $`nh_B(\pi)+o(n)`$ at prior $`\pi`$.

## From information to conditional covariance

Remove one reference report in each active state row and omit forbidden cells. Center the count vector $C$ by its target conditional expectation given the input, writing the result as $`D=\sum_i d_i`$. For an independent Bernoulli sample of rate $`\theta`$ add the indices and sampled input letters to form $`U'`$. The index pattern costs zero conditional information by independence. The letters cost at most $`n\theta\log_2|\mathcal X|`$. Drawing reports by the original decoder preserves conditional entropy given $`X,U'`$. The decoder now knows

```math
 W=\theta^{-1}\sum_{i\ {\rm sampled}}d_i,\qquad G=\mathrm{round}(W)\mathbf1_{\{\|W\|\gt L\sqrt n\}} .
```

The ideal centered second moment is $`n\Sigma_\pi`$ and independence under the ideal law gives $`\mathbb E\|W\|^4=O_\theta(n^2)`$. By truncation and bounded rounding, $`\mathbb E\|G\|^2=O_\theta(n/L^2)+O(1)`$. Hence the directional second moments of $`D-G`$ exceed the ideal target by at most an arbitrarily small multiple of $n$ at large fixed $L$. At every fixed word pair, including an extreme outlier, averaging only the sample gives

```math
 \mathbb E\|D-G\|^2\le 2(\theta^{-1}-1)\sum_i\|d_i\|^2+2(L\sqrt n+O(1))^2 .
```

This follows by splitting at $W$. Thus a joint TV perturbation of size $`o(1)`$ costs $`o(n)`$ in directional moments for fixed parameters. The expected conditional covariance of $`C-G`$ given $`X,U'`$ is bounded by these second moments in every direction. This avoids multiplying the TV error by a squared block length.

Fix small $`\rho\gt0`$, take $`\theta\le\rho`$, then choose the additive covariance slack below $`\rho\lambda_{\min}(\Sigma_\pi)/2`$ in nonzero reduced dimension. This eigenvalue is strictly positive since a nonzero row form is nonconstant on positive cells including its reference. Choose one sufficiently large core length $n$ before increasing the repetition number $m$. The quota per active row is $`ml_x`$ with $`l_x=\lceil(1+\rho)n\pi_x\rceil`$. Round the multiplicities of the fixed positive prototypes $`(X,U')`$ to within one of their expected counts, preserving total $m$. Given the long input and arrangement the core blocks are independent. Their conditional means summed over blocks are predetermined by multiplicities, regardless of order. Write $`\mu=(l_x B_x)_x`$ and let $`a_m`$ be that sum for $`C-G`$. The proposed reserve is

```math
 \mathrm{round}(m\mu-a_m)-\sum_b G_b .
```

The decoder knows $`a_m`$ from the fixed construction and $`G_b`$ from sampled inputs and generated core reports. No full core input is supplied. The proposed mean on every allowed cell, including the residual reference cell, is target quota mean minus expected core count up to bounded rounding. Thus all means are positive and linear in $m$ once the core TV error is small relative to the smallest fixed active cell times $`\rho`$. Even if one block cannot absorb its correction, the pooled failure probability decays exponentially by bounded independent summands at fixed $n$. On failure use a support-valid assignment. The resulting moment changes are bounded by a constant times $`m^2`$ times that probability. Before failure handling the quota count is a constant plus the sum of the corrected core counts, so its covariance is at most $`mn(1+\rho/2)\Sigma_\pi+O(1)I`$. The quota target dominates this for large $m$. Outside the quota use independent target reports. On atypical types send the entire input in the auxiliary and use the exact target. Averaging now gives the required mean and covariance inequalities. A zero-dimensional reduced space needs no correction.

For a long word of length $N$ choose $`m=\lfloor N/((1+4\rho)n)\rfloor`$. Under the independent prior, conditional on the type, input is uniform. After conditioning on the permutation and auxiliary list the compatible assignments to core positions of each auxiliary value are uniform. Their log count gives at least $`mH(X\mid U')-o(N)`$ conditional input entropy by multinomial bounds. Revealing the long observation subtracts at most $`mI(X;Y\mid U')+o(N)`$ by subadditivity on the output of the product observation channel with the empirical prototype distribution. Noncore inputs are already known. The resulting first charge on this type is at most

```math
 N h_A(t)-mn h_A(\pi)+mI(X;U'\mid Y)+o(N).
```

For the second charge the full conditional output entropy is at least the core entropy $`mH(Z\mid X,U')-o(N)`$ because projecting to the core is deterministic given the arrangement. This step allows the reserve to depend on the core. A sufficiently small neighborhood of $`\pi`$, sublinear type cost, vanishing atypical probability and the noncore fraction at most $`4\rho+o(1)`$ give normalized slack $`O(\rho)+o(1)`$.

## Covariance to likelihood via an extra multinomial draw

Here is a separate smoothing proof for the count step. Use the same quotas with the original test-3 prototypes, setting the mean slack below $`\rho\pi_x B_x(z)`$ on all active allowed cells and the relative covariance slack below $`\rho/2`$. Write $`S_m`$ for the independent core sum with rounded multiplicities. Let $V$ be the probability-weighted conditional covariance per core block, and $`\Sigma`$ the covariance of the target with lengths $`l_x`$. Then $`G=\Sigma-V`$ is positive definite on the reduced coordinates. Empty dimension is deterministic. Choose the independent reserve by rounding

```math
 m\mu-\mathbb E S_m+\sqrt m\,Z_G,\qquad Z_G\sim N(0,G)
```

to nearest integers, with an allowed fallback on failure. This yields a finite output distribution. Infeasibility has vanishing probability since every full reserve mean is linear in $m$ and positive. For proving TV ignore that event at vanishing cost. Integer core counts commute with rounding. The scaled centered core converges weakly to $`N(0,V)`$ by the finite collection of independent group central limit theorems, even for singular $V$. Adding $`Z_G`$ gives density convergence pointwise to the density of $`N(0,\Sigma)`$ by testing with bounded continuous translates of the Gaussian density. Integration of the minimum with the limiting density gives TV convergence. Undo centering and scaling and round. This proves closeness to a rounded Gaussian.

For the discrete target consider one row count $T$ from $l$ draws of probabilities $p$ on its support. With $`T'`$ from $`l+1`$ draws, the likelihood ratio for $`T+e_i`$ relative to $`T'`$ is $`T'_i/((l+1)p_i)`$, by exchangeability of the last letter. Hence for distinct allowed cells

```math
 4\,\mathrm{TV}(T+e_i,T+e_j)^2\le \mathbb E\left(\frac{T'_i/p_i-T'_j/p_j}{l+1}\right)^2=\frac{1/p_i+1/p_j}{l+1}.
```

A unit shift in reduced coordinates is the comparison with the reference cell. By telescoping on the full integer lattice, adding an independent rounded $`\delta\sqrt m`$ times a standard Gaussian changes the target by $`O(\delta+m^{-1/2})`$ in TV for fixed active rows. For each fixed $`\delta\gt0`$ the same smoothing proof as for the core compares this perturbed law in TV to a rounded Gaussian with scaled covariance $`\Sigma+\delta^2 I`$. Let $`\delta`$ decrease after taking the limit in $m$. The continuous Gaussian laws converge in TV by positive definiteness, so the two rounded approximations match. This proves vanishing quota TV at fixed parameters without a local limit for the core. In the signed proof the compact reserve version only needs TV at most $`2\rho`$. Its bounded central comparison and tightness indeed suffice.

## Wrapping the input types and paying for the permutation

Each chosen center has strict quota slack since $`l_x\le(1+2\rho)n\pi_x`$ on active rows. A relative open neighborhood can ensure quotas fit and both $`H(t),h_B(t)`$ exceed their center values by at most $`\rho`$. Inactive rows enter only the outside region. A finite subcover fixes every constant before taking the long-word limit. Constants need not be uniform in the smallest positive cell across all possible centers. Conditional on any input, uniform random compatible arrangements give invariance under input-preserving permutations. Their orbits are the full count classes. Independent outside reports convolve the count law with the same target factor, so the count estimate gives worst-input word TV.

For type $t$, type class $`T_t`$ and multiplicities $`m_j`$, there are exactly $`M_m N!/|T_t|`$ compatible permutation and list pairs with $`M_m=m!/\prod_jm_j!`$. Order the prototypes, then biject the positions within each input letter. The original word, permutation and list recover the ordered prototypes. Guess type and permutation uniformly under the observation-based proposal and propose independent block posterior auxiliaries. For any fixed arrangement the log ratio is

```math
 \log_2|T_t|-\log_2 M_m-\sum_b\log_2 P(U_b\mid Y_b)+O(\log N).
```

Every sampled posterior is positive on its observation support. At fixed prototypes, bounded independent fluctuations and empirical frequencies replace the negative sum by $`m H(U\mid Y)+o(N)`$ with high probability. Since $`\log_2 M_m=mH(X,U)+o(N)`$, the first bound is $`NH(t)-mnH(\pi)+mI(X;U\mid Y)+o(N)`$. For the second test the observation-averaged probability given the arrangement and input is at most the product of the core marginal report probabilities. The negative log of this product is $`mH(Z\mid X,U)+o(N)`$ with high probability. The negative target log is $`Nh_B(t)+o(N)`$ by scaled count tightness and exact support. Thus the second ratio in bits is bounded by $`Nh_B(t)-mH(Z\mid X,U)+o(N)`$. No independence of the two likelihood events is needed.

Choose deterministic upward-rounded bounds $`d_1,d_2`$ by type with enough sublinear slack. The first leading term is nonnegative by $`Nt_x\ge mn\pi_x`$ and entropy concavity. With seed budget $`s=\lceil NS\rceil`$ assign $`a=(d_2-s)_+`$ message bits to supplement it before seeing observations or reports. The required message budget is the maximum over types of $`\max(d_1,d_1+d_2-s)`$. The information bounds therefore give $`NR+O(\rho N)+o(N)`$ bits. Both tests pass together with uniformly high probability. The dropped mass costs at most that failure probability in overlap. Taking successively smaller $`\rho`$ on sufficiently long ranges completes the implication with support maintained.

## Verification

[Exact arithmetic](i20-check-covariance.py) runs with `python3.13 -B metrics/information-dec20/i20-check-covariance.py`. For an allowed cell of probability $`2^{-18}`$ the adjacent TV is still 0.999836 after 43 draws. The second control uses four equiprobable deterministic input-report prototypes, zero conditional core covariance, observations erasing at rate one eighth and a single outside input absent from the prior. Each active row has two allowed equiprobable reports. For $`m=k^4`$ core symbols add $`k^3`$ reserve symbols per row, drawing the total success count from its target restricted to the feasible range. At length 1,729 the count TV is about $`2.32\cdot10^{-13}`$ and rejection about $`1.82\cdot10^{-57}`$ at the script's two budgets. This tests a particular type and an explicit conditional count rule.

All three linked Python and Lean checks passed. [CountSmoothing.adjacent](i20-check-covariance.lean) proves the finite squared variation estimate from density differences under Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` with only `propext`, `Classical.choice` and `Quot.sound`. The probability, entropy and limit arguments here are handwritten. No priority claim.
