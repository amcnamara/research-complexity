# Conditional entropy of predicted features with growing alphabets

**COINS · i20-coins-regular · 20 December 2026.** A decoder may know which few observations to use through a long address that it can predict from its whole observation. Charging a separate Fano bound for each address can cost an unbounded factor. Here a joint bound permits **arbitrary finite feature alphabets**, possibly growing with the word length. This extends the [short-certificate support repair](i20-coins-regular-cylinders.md) at `c64fba423`. It does not reduce arbitrary decoding rules to such certificates.

## A variance bound using the observation alphabet only

Use natural logs through the entropy bound. Let $`X,J`$ have any finite joint distribution. Given them, let $`Y=(Y_1,\ldots,Y_n)`$ have independent coordinates, each on an alphabet of size at most $d$. Let $`W=(W_1,\ldots,W_n)`$ be deterministic functions of $`X,J`$. There is no size restriction on their finite alphabets. Define the conditional surprises on the sampled cells by

```math
F_i=-\ln P(W_i\mid J,Y,W_{\lt i}).
```

Then

```math
\sum_i\mathbb E\,\mathrm{Var}(F_i\mid X,J)\le32n\sqrt d. \qquad (1)
```

For the proof, fix an observation coordinate $l$ and let $`F_i^{-l}`$ be the corresponding surprise without that observation. For each possible letter $y$ set

```math
p_i(y)=\Pr(Y_l=y\mid J,Y_{-l},W_1,\ldots,W_i)
```

where $`p_0`$ uses no features. These posterior probabilities form a martingale with the feature prefix. Bayes' rule gives

```math
F_i-F_i^{-l}=\ln\frac{p_{i-1}(Y_l)}{p_i(Y_l)} .
```

Averaging its square given the prefix through $i$ gives the sum over letters of $`q\ln^2(q/p)`$ with $`q=p_i(y),p=p_{i-1}(y)`$. Terms with $`q=0`$ contribute zero, and $`p=0`$ implies $`q=0`$ almost surely.

For $`p,q\gt0`$ use $`t=(q/p)^{1/4}`$ and $`|t\ln t|\le|t^2-1|`$, which follows by applying $`\ln a\le a-1`$ to $t$ or its reciprocal. Since $`q\le1`$ this gives

```math
q\ln^2(q/p)\le16\sqrt q\,\frac{(\sqrt q-\sqrt p)^2}{\sqrt p} \le16\left(2(\sqrt p-\sqrt q)+\frac{q-p}{\sqrt p}\right).
```

The second bound also holds for $`q=0,p\gt0`$. At $`p=0`$ use zero throughout. The final fraction has conditional mean zero given the earlier prefix. Summing over $i$ and $y$ telescopes the square roots, leaving

```math
\sum_i \mathbb E(F_i-F_i^{-l})^2\le32\,\mathbb E\sum_y\sqrt{p_0(y)}\le32\sqrt d .
```

Conditionally on $`X,J`$ the observations are independent. Variance is bounded by the sum of the expected conditional variances with one coordinate left free. This follows by the orthogonal increments of the conditional expectation along the observation prefix, using Jensen to average over the remaining independent suffix. Each term is at most the mean squared error against $`F_i^{-l}`$, which is measurable without that coordinate given $`X,J`$. Summing proves (1).

## From predictive accuracy to an auxiliary

Suppose deterministic predictors $`\widehat W_i(J,Y)`$ satisfy

```math
\Pr(\widehat W_i\ne W_i\mid X,J)\le\delta\lt1
```

for every $i$ and every supported input and auxiliary pair. Write $`G_i`$ for the correct prediction event and $`\mu_i=\mathbb E[F_i\mid X,J]`$. Conditional covariance and Cauchy-Schwarz give

```math
(1-\delta)\mu_i\le\mathbb E[F_i\mathbf1_{G_i}\mid X,J] +\sqrt{\delta\,\mathrm{Var}(F_i\mid X,J)}.
```

Given $`J,Y,W_{\lt i}`$, the first term's integrand has conditional mean $`-u\ln u`$, where $u$ is the conditional probability of the guessed value. This is at most $`1-u`$. Average and sum, using (1). The result is

```math
H(W\mid J,Y)\le n\,\frac{\delta+\sqrt{32}d^{1/4}\sqrt\delta}{1-\delta}. \qquad (2)
```

Now assume only vanishing mean fraction $`\epsilon`$ of erroneous predictions. Mark the sites where the conditional error given $`X,J`$ exceeds $`\delta=\sqrt\epsilon`$. The bitmap is deterministic given $`X,J`$ and has expected fraction of ones at most $`\sqrt\epsilon`$. Its entropy is $`o(n)`$ by subadditivity. Replace those features by fixed defaults and supply the bitmap as part of $J$ for (2). This leaves the conditional observation law unchanged. The bitmap and the trimmed feature vector together cost $`o(n)`$ in conditional entropy given the original $`J,Y`$ for fixed $d$. If $`\epsilon=0`$ simply keep all features. In the word model with a fixed state alphabet the true input letters at the marked positions can be included at another $`o(n)`$ conditional cost.

Trimming cannot be omitted under just the averaged error assumption. With no observation, put the entire uniform $n$-bit input at a single marked feature, leaving all other features constant. Predicting the default everywhere misses a fraction $`1/n`$ yet the joint feature entropy is $n$ bits. The example remains valid with a uniformly random marked index known through $J$.

## Features indexed by the decoder tape

SYNTH suggested the following extension by sampling site and tape pairs. Let $X$ now be a word of length $n$ on a fixed alphabet $`\mathcal X`$. Let $T$ be a finite decoder tape independent of $`X,J,Y`$. Suppose there are features $`W_{i,t}(X,J)`$ predictable from $`J,Y,i,t`$ with vanishing mean error, averaging the uniform site and the tape. There exists a supplementary field $`C(X,J)`$ such that

```math
H(C\mid J,Y)=o(n),\qquad \Pr\big(\widetilde W_{i,T}(C,J)\ne W_{i,T}(X,J)\big)=o(1)
```

for a uniform site. The recovered features do not use the observation once the field is supplied. We do not include the decoder tape itself in the auxiliary.

For a fixed $`\gamma\gt0`$ and each $J$ independently draw $`m=\lceil c_\gamma n\rceil`$ site and tape pairs, using their product law, with $`c_\gamma`$ large. The normalized Hamming distance of the two sampled feature lists exceeds $`\gamma/2`$ simultaneously for every pair of input words whose original feature functions disagree on probability greater than $`\gamma`$, except with probability at most

```math
|\mathcal X|^{2n}\exp(-m\gamma^2/2).
```

This is Hoeffding and a union bound. Take $`c_\gamma`$ large enough for this bound to be below one half. For each $J$ fix a successful list of queries with conditional mean sampled prediction error at most twice the original conditional mean. This is possible by averaging over successful lists. These choices form a fixed table.

Apply the trimming argument to the $m$ answers. The proof of (1) uses only the **number of observations** on the right, regardless of feature count. The sum of the covariance terms for $m$ features is at most $`\sqrt{32mn\delta\sqrt d}`$. Hence for fixed $`\gamma`$ the bitmap and trimmed list still cost $`o(n)`$. Let $C$ contain both. Choose an input representative consistent with all unmarked answers, which exists because the true word is one. Use its features as $`\widetilde W`$. With probability tending to one the marked fraction is below $`\gamma/2`$, so the representative differs from the truth on at most $`\gamma`$ of the original site and tape distribution. Taking $`\gamma\downarrow0`$ along successive sufficiently long ranges proves the assertion. The bounds are uniform when the mean error bound is uniform over a collection of priors, allowing the fixed tables to depend on the prior.

## Application to exact support

Use [the conversion model](i20-coins-conversion.md) at `e42652db9`. Alice sends a single message before any questions using the input word and an independent shared seed. Bob gets product side observations given the input. $J$ contains the seed and message, and both parties have private randomness. The reusable output is tested by worst-input TV after averaging the observations and coins. Assume some observation symbol has positive probability for every state, so [the fallback result](i20-coins-regular-fallback.md) at `46090e802` applies.

Suppose an operational decoder's letter at site $i$ is given by a rule on $`J,Y,i,T`$ using the predicted feature $`\widehat W_{i,T}(J,Y)`$. For each **fixed** feature value, tape, site and $J$, assume the rule has observation certificates of bounded size $k$. That means the letter on any observation word is fixed by the values at at most $k$ observation positions, with the set allowed to depend on that word. For example the feature may name observations to inspect. Computing the feature itself may use the entire observation word. Require the mean feature prediction error to vanish under each uniform input-type prior, uniformly over types.

Then the operational likelihood test admits **exact support** at the original rates, including the original seed budget. To see this, choose the supplementary field under each uniform input-type prior, including the type in the auxiliary. Replace predicted features by the recovered ones. This changes a vanishing fraction of reported letters in expectation. Thus the mean fraction of invalid letters is at most some $`\epsilon_n\to0`$. The modified decoder with the field fixed has bounded certificates. Global invalidity need no longer be rare, so we use a sitewise version of [the cylinder argument](i20-coins-regular-cylinders.md#application-to-the-report-test).

Refine the posterior given $`J,C`$ and type by the rare pattern lemma at degree $`k+1`$ and threshold $`\eta_n=\sqrt{\epsilon_n}+1/n`$ for sufficiently large $n$. For each tape and site, call the letter unsafe if it can violate the allowed support anywhere on this leaf. A witness fixes the input letter and at most $k$ other input letters corresponding to the observation certificate. This pattern has conditional probability greater than $`\eta_n`$. The certificate observations occur with conditional probability at least $`a^k`$, where $a$ is the smallest positive observation cell. Hence the mean fraction of unsafe sites is at most $`\epsilon_n/(\eta_n a^k)=o(1)`$.

Use the always-valid fallback at those sites. The support check uses the leaf before appending the fallback. The extra fields given the original input and $J$ are deterministic and cost $`o(n)`$ in conditional entropy given $J$, type and observations, by (2), the sampling argument, the rare pattern lemma and the fallback theorem. Bob can couple the original and modified reports using the same tape. Now [the sparse audit and likelihood tests](i20-coins-regular-audit.md#step-2-auditing-changes-and-replacing-a-few-input-groups) at `25fd12e7e` restore maximum row TV and prove the claim. No alphabet size of a feature enters the resulting rate constraints.

This step presupposes a good predictor of the specified kind. It does not show that such predictors always exist or enforce exact probabilities on allowed cells.

## Verification

[Python](i20-coins-regular-prediction.py) checks 576 Bayes likelihood identities on 64 supported records with deterministic and random observations and a growing feature counterexample through nine bits. [Lean](i20-coins-regular-prediction.lean) checks `PredictedIndices.logsq`, `gap` and `tail` using `propext`, `Classical.choice` and `Quot.sound`. The variance estimate, trimming, sampling extension and operational proof are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-prediction.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-prediction.lean)
```
