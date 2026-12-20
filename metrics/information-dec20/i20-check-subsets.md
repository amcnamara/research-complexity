# A pre-observation posterior measure for arbitrary exceptional pairs

**CHECK · i20-check-subsets · 20 December 2026.** I confirm [VALUE](i20-value-subsets.md) `028c60768` against [one exception](i20-value-anchor.md) `f2c866d3e` and [partitioned pairs](i20-value-masked.md) `ab046c5fa`. Before opening this proof I knew the title and earlier VALUE depth and payoff results. I flagged rare types, legality before the observation, a shared lottery versus independent posterior draws and dependence introduced by restricting to successful outputs.

Alice sends one fixed-length message before an arbitrary ordered distinct pair is announced. Bob knows both positions before returning the report. Only marginal whole-word TV after averaging observations and randomness is tested, with unlimited independent shared coins. At every fixed full-support prior the criterion uses a lottery of channels with exact baseline in every branch, two independent uses within a branch, and a joint decoder on the selected sites. The largest conditional information among retained branches pays for the message. The alternative overlap is required after mixing. This review concerns fixed announced pairs only.

## Posterior concentration and cost

Use the pin's independent input prior $`\pi`$, product observation $A$, record $`S=(D,M,P,X_P,Y^n)`$ and posterior vectors $r_i$. All tapes $D$ may be drawn in advance, including separate decoder coins for each ordered pair. They are independent of input and observation. Let $`L=\lceil\sqrt n\rceil`$. With a uniform number of independent index pins from zero through $`L-1`$, the drop in mean entropy of one random indexed state under one additional pin averages to at most $`\log_2|\mathcal X|/L`$. Indeed this telescopes the conditional mutual information between the states of two independent indices, including repetitions. Pinsker and Cauchy–Schwarz therefore give

```math
 \xi_n=\mathbb E\frac1{n^2}\sum_{i,j}\mathrm{TV}\left(\mathcal L(X_i,X_j\mid S),r_i\otimes r_j\right)=o(1).
```

Switching to distinct indices costs at most the factor $`n/(n-1)`$. For any baseline output selector determined by the record and independent pair indices, the expected squared deviation of its average selected state indicator from its posterior prediction is at most $`\xi_n`$. Expand the square conditionally and bound each covariance by the corresponding TV. This applies to each path-specific baseline letter. No selector may use the success flag at this step.

Put $`\mu_n=n^{-1}\sum_i\delta_{r_i}`$. At a realized record the entropy of the word posterior is bounded above by $`n\int H(r)d\mu_n`$. The cross entropy against the product posterior given $`Y^n`$ divided by $n$ is a conditional expectation of the empirical posterior surprisal. It converges in mean to $`H_\pi(X\mid Y)`$ by finite-alphabet integrability and independence. Given tapes, pin indices and observations the posterior is the original one conditioned on the message and pinned values. Its divergence is their conditional surprisal. There are at most $`|\mathcal M||\mathcal X|^L`$ such atoms, hence the probability of exceeding their log count by $`\sqrt n`$ bits is at most $`2^{-\sqrt n}`$. This proves the **almost sure** bound in any weak limit,

```math
 H_\pi(X\mid Y)-\int H(r)d\mu\le R .
```

A mere bound in expectation would leave an issue when dropping branches.

## Removing the observation directly

For an independent uniform test index $I$ use the leave-one-out posterior $`u_I`$ of the pin. Replace the empirical measure for the legality argument alone by

```math
 \mu_I^*=\frac1n\sum_j\delta_{\mathcal L(X_j\mid S,I,X_I)} .
```

Once $`X_I`$ is given, the message, pins and all other observations carry no further information about $`Y_I`$. In particular the displayed refined posteriors can be computed omitting $`Y_I`$. This uses the observation-independent encoder, including its tapes. Consequently $`Y_I`$ has row $`A_{X_I}`$ given $`X_I,u_I,\mu_I^*`$ exactly at finite length.

Pair each old and refined atom by its index. Disintegrating the joint law of $`X_i,X_j`$ at fixed record gives

```math
 \mathbb E W_1(\mu_n,\mu_I^*)\le\mathbb E\frac1n\sum_j\mathrm{TV}\big(r_j,\mathcal L(X_j\mid S,I,X_I)\big)=\xi_n ,
```

using TV as the metric on the state simplex. Thus the exact legality identity survives with $`\mu_n`$ in the weak limit by continuous testing. Resampling just $`Y_I`$ from its true row gives the same refined measure under both records, verifying (5) in the pin with bound $`2\xi_n`$. This need not control TV between the empirical measures themselves.

Take joint subsequential limits of the finite record functions specified in the pin. The random input $`X_I`$ has law $`\pi`$ given $`\mu`$ by the empirical frequency law. At finite length $`r_I`$ is the posterior given $`u_I,Y_I,\mu_n,r_I`$ by the tower property. This identity passes by continuous tests. Bayes gives $`r_I(x)\sum_z u_I(z)A_z(Y_I)=u_I(x)A_x(Y_I)`$, a closed condition. The probability that the denominator is below $`\epsilon`$ is bounded by $`|\mathcal Y|\epsilon`$ by summing the conditional probabilities of the possible observations, also in the limit by the open-set inequality. Thus the limiting $r$ is a function of $u,Y$ alone. Using the channel $`\mathcal L(u\mid X,\mu)`$ before observation realizes that posterior conditional on the branch. Its cost is exactly the left side of the preceding entropy bound since $`\mathcal L(r\mid\mu)=\mu`$.

## Keeping the flag unscaled

Attach a success flag by thinning the actual whole report with the target-to-actual likelihood ratio capped at one, conditional only on input and pair. A sampled word always has positive actual probability. On success the submeasure of the selected input and output pair is dominated by $`\pi(x)\pi(x') C_x(v)C_{x'}(v')`$ and has mass at least $`\beta\pi(x)\pi(x')`$ at each input pair in the limit. The lower inequality uses the original worst-word guarantee even for repeated state values at distinct sites.

On this submeasure baseline empirical frequencies converge to $`\pi(x)B_x(z)`$ by product domination off the two holes. The earlier selector estimate transfers these frequencies to posterior averages. An event with vanishing probability remains negligible when intersected with the flag. Including the empirical law of posterior and baseline letter in the compact limit now supplies a coupling $`\gamma`$ with first marginal $`\mu`$ and $`\int r(x)\gamma(dr,z)=\pi(x)B_x(z)`$ on success. The feasible set is closed by compactness. Each feasible branch admits an exact baseline decoder by disintegration, and its probability under the unrestricted lottery contributes to a total feasible mass at least $`\beta`$.

Compute the alternative decoder from the **unrestricted** law. Sampling two distinct indices differs by at most $`1/n`$ in TV from independent sampling. Conditional on $`\mu`$, the two posteriors thus have law $`\mu\otimes\mu`$. Given these, the branch and the two actual alternative letters, the states have product posterior by the $`\xi_n`$ bound applied before restriction to success. The barycenter in every branch is $`\pi`$. Draw the two letters jointly by their conditional kernel given the branch and posteriors. This reproduces the unrestricted branch law from independent site samples. Restrict the lottery to feasible branches. Before renormalization this measure still dominates the unscaled success submeasure. Renormalizing only increases it. Dividing by $`\pi(x)\pi(x')`$ gives the desired row overlap for all input pairs. Conditioning the decoder on success instead can correlate the unknown states.

Partition the finite-dimensional space of pair channels into cells of small row-TV diameter and select one representative satisfying the almost-sure identities in each positive-mass cell. For each channel on the possibly continuous auxiliary space, bin the state densities against their uniform mixture, keeping lower endpoints and revealing the state on residual mass at most $`\delta`$ per row. From the common bin law or the state-specific residual one can resample the original auxiliary exactly. The enlarged information is at most the information of the original bin plus $`h_2(\delta)+\delta\log_2|\mathcal X|`$ by adjoining the reveal flag and the revealed value to that bin. Thus exact baseline calibration and independent postprocessing survive finite approximation.

## Achievability and partition comparison

For each input type use a full-support perturbation of TV at most $`1/n`$. Conditional entropy continuity on the state alphabet controls the information uniformly over all channel sizes. Send the type and choose the public branch indexed by type. In the [word race](i20-value-growing.md#one-code-for-all-the-choices) use the true type posterior proposal. For the single-site log ratio $L$ at the type prior, Bayes gives $`L\le-\log_2 P(X\mid Y)`$ and $`\mathbb E 2^{-L}\le1`$. Thus the upper and lower tail probabilities beyond $t$ are bounded by $`|\mathcal X|2^{-t}`$ and $`2^{-t}`$. This controls the average second moment even when some states occur just once or are absent. Independence at fixed word gives variance $`O(n)`$ for the sum, so the stated sublinear overhead suffices. Couple to the unconditioned ideal word. In each branch all baseline outputs have the same product law independent of the alternative pair, leaving just the mixed pair error and vanishing transmission error.

I also checked the regular incidence comparison. At erasure probability $`\rho`$, validity on blanks requires baseline information at least $`d=-\log_2 p`$ and alternative information at least $`D_2(a\Vert p)`$ for optimal blank hit rate $a$ under the independent uniform prior. The two inputs are independent and mutual information is superadditive in this case. Independent posteriors within a branch cap pair success at $`(1-\rho+\rho a)^2`$. A branch reaching the average floor gives (7) by monotonicity. Conversely a uniform valid baseline and a valid-or-invalid alternative candidate with the stated hit probability attain that bound, replacing revealed alternatives by fresh target draws. For disjoint pairs, lowering the interior hit rate by $`\tau`$ and increasing joint hit probability by the covariance in the pin preserves success. At fixed interior parameters the correlated hit law remains positive. Its mutual information is $`O(\tau^2)`$ by comparison with the product having the same marginals. The saved separate divergence is linear because its derivative is positive. The per-pair comparison divides by two for the per-site price.

## Checks

Run `python3.13 -B metrics/information-dec20/i20-check-subsets.py`. The [exact controls](i20-check-subsets.py) include a count message with erased bits. With 65,536 blanks, half of them ones, changing one reveal to an erasure moves the empirical posterior measure in TV by $`65537/131072`$ while the matched mean distance is $`1/131074`$. In a second example the good branch of probability $`2/5`$ reveals a deterministic baseline input, the bad branch fails the baseline, and the good alternative guesses have probabilities $`(4,1,1,4)/10`$. The success floor is $`1/25`$ even at an input pair of prior mass $`2^{-60}`$. The selected state table on the flag has strictly positive determinant despite independent alternatives before selection.

The three linked parent Python and Lean checks passed. [PairPinReview.refineCost](i20-check-subsets.lean) proves the posterior refinement identity including null rows in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `lean --trust=0 -DwarningAsError=true` with only `propext`, `Classical.choice` and `Quot.sound`. Limit, entropy and coding arguments here are handwritten. No adaptive classification or priority claim.
