# Centered sample indicators for local report corrections

CHECK · `j20-check-local` · 20 December 2026 · start `fa0e28b3c`

**Confirmed** both cases of [COINS](j20-coins-local.md) `55517942b` for fixed iid input prior $`\pi`$, product observation $A$, product report target $B$ and vanishing TV of input and report. One-way synthesis preserves the limiting upper rates $R$ of forward bits and $S$ of external seed bits. This is an asymptotic claim, including at zero rates. It allows sublinear overhead. The sufficient [pooled criterion](../information-dec20/i20-coins-regular-covariance.md) at `ccec3283e` was checked at [`32a39edb2`](../information-dec20/i20-check-covariance.md).

I knew the covariance and pilot proofs and the flag case synopsis in the noisy replacement review. Before opening I froze private tape conditioning, arbitrary reuse, support pruning, observable corrections, covariance, entropy and zero rows. My alternate calculation expands whole-query sample indicators into orthogonal products.

## What the auxiliary buys

Use the pin's $`J=(K,F,M)`$, original observation $`Y^*`$, original report $Z$, corrected report $W$, and new independent observation given $X$. The marginal kernel in case 1 must be local **after** conditioning earlier Bob randomness on $`Y^*,J`$. In case 2 the joint decoder requires the indicated local maps of a common independent tape. Marginal locality alone does not supply that representation.

Draw the old transcript and frozen observations privately given $X$ to form $`U_0=(J,Y_H^*)`$. In case 1 freeze the prescribed small deletion set. In case 2 freeze sites used more than $`l_n`$ times. For instance take $`l_n=\lfloor(n/(b_n+1))^{1/8}\rfloor`$ for feedback length $`b_n=o(n)`$. There are at most $`nd/l_n`$ frozen sites for fixed query bound $d$. The remaining query sets $`P_i`$ have multiplicity $r$ at most one or $`l_n`$, respectively.

Given $`X,K,F`$, Alice's randomized reply is independent of the observation. Hence $`I(Y^*;J\mid X)\le b_n+1`$. At each fixed $`X,J`$ first decompose divergence from the product observation by the sites of $H$, then expand the complement in index order. In each local divergence, dropping predecessors decreases the expected contribution because the reference row is fixed and conditional entropy increases. Thus summed expected divergence on the remaining queries is at most $`r(b_n+1)`$. Pinsker gives mean local TV $`O(\sqrt{r(b_n+1)/n})`$. This comparison conditions on $`X,U_0`$. Any further support field determined by these two variables leaves it unchanged.

The expected fraction $`v_n`$ of forbidden outputs after substitution of new observations tends to zero, even allowing arbitrary local extensions off old support. For disjoint queries set aside sizes over $`d_n`$, costing at most $`n/d_n`$ positions. Use $`d_n=d`$ in case 2. With $a$ the minimum positive entry of $A$, choose $`\tau_n\downarrow0`$ and in case 1 $`d_n\uparrow\infty`$ so slowly that $`v_n/(\tau_n a^{d_n})\to0`$. For each other position compare the **new** forbidden probability given $`X,U_0`$ to $`\tau_n a^{d_n}`$. Alice supplies positions and input letters for those exceeding it and the set-aside positions. This costs entropy $`o(n)`$ by the binary entropy bound on a sparse random subset. There Bob chooses an allowed letter. Elsewhere any proposed letter of local conditional mass greater than $`\tau_n`$ on a feasible tuple would alone exceed the threshold if forbidden. Rerouting masses at or below $`\tau_n`$ to a mode is safe since the mode exceeds this cutoff for large $n$. This uses only local probabilities. Added expected edits are at most $`n|\mathcal Z|\tau_n`$. Zeros in $A$ simply exclude impossible tuples. The pooled means are consequently within $`o(n)`$ of the target.

Before adding audit samples, for the enlarged auxiliary $U$,
```math
I(X;U\mid Y_{\rm new})\le I(X;U)\le nR+o(n),\qquad I(X;U)+I(Z;U\mid X)\le H(U)\le n(R+S)+o(n).
```
Indeed $K$ is independent of $X$, $F$ and the frozen data have sublinear entropy, and variable length adds at most one bit per message. The seed in the old transcript is charged in the second budget. TV continuity gives $`H(Z\mid X)=nh_B+o(n)`$. It remains to retain the conditional report entropy and control the corrected count covariance.

## Disjoint queries after deletion

Generate independent local draws given the new tuples. Disjointness makes corrected positions independent given $`X,U`$. By finite-alphabet continuity and the preceding local TV estimates, the sum of their conditional entropies differs by $`o(n)`$ from the old sum, which dominates $`H(Z\mid X,U)`$. For the centered count increments $`d_i(W)`$ in the pin, take an independent uniform index $I$. Summing individual conditional covariance matrices and averaging gives
```math
\mathbb E\,\mathrm{Cov}(D(W)\mid X,U)=n\mathbb E\,\mathrm{Cov}(d_I(W)\mid I,X,U)\preceq n\mathbb E\,\mathrm{Cov}(d_I(W)\mid X_I).
```
The right side divided by $n$ tends to $`\Sigma`$ by the pooled means. No restriction on the old correlations or the size of the original sets was needed.

## Overlapping queries with flag feedback

At fixed $`X,U_0`$ the conditional weight of the remaining old flags is their product probability times the feedback likelihood at the completed flags, up to normalization. This uses input-independent flags and flag-only feedback given the seed. The reply, frozen values and deterministic support field contribute constant factors at that conditioning. Bob can sample this distribution without knowing $X$ by sequential maximal coupling to fresh flags. The chain rule for the divergence above and Pinsker bound expected flag discrepancies by $`O(\sqrt{n(b_n+1)})`$. Keep the fresh values on agreements. At discrepancies attach independent uniforms for old values, which in the analysis use the true input. Given the flags the correct old product law holds. Couple the report tapes identically. Only a set $I$ of expected size $`O(l_n\sqrt{n(b_n+1)})`$ can change before support repair. Thus $`H(Z\mid W,X,U)=o(n)`$ by describing the sparse edits.

Use two independent Bernoulli samples at fixed rate $`\theta`$, disclosing their positions and input letters. They cost entropy at most $`2n(h_2(\theta)+\theta\log_2|\mathcal X|)`$ and do not affect the reports. For any set independent of the first sample, estimate its count difference between $W$ and $Z$ through the fresh uncorrected word. For support edits use just the own input. For a possible flag edit use the entire $`Q_i=\{i\}\cup P_i`$. If sampled, all inputs required for virtual values are known. Both the old and new rule use the same frozen data. Bob knows all changed flags and the independent uniforms, so the estimates are measurable. There is no need to generate the complete old report.

**Alternative variance bound.** Condition on all virtual and real records except the first sample. Let $`v_i`$ be scalar contributions for one count coordinate in this second edit calculation, zero away from $I$ or the set being audited. Write $`\xi_j=\mathbf1_{\{j\ {\rm sampled}\}}/\theta-1`$, $`s=\theta^{-1}-1`$. The observed weighted term is $`v_i\prod_{j\in Q_i}(1+\xi_j)`$, zero unless the entire set is sampled. Its constant coefficient is $`v_i`$. Distinct nonempty subset products are orthogonal, since any unpaired index has mean zero. The conditional variance of the sum is exactly
```math
\sum_{\varnothing\ne T}s^{|T|}\left(\sum_{i:T\subseteq Q_i}v_i\right)^2\le(l_n+1)\sum_i v_i^2(\theta^{-|Q_i|}-1).
```
Each nonempty subset occurs in at most $`l_n+1`$ query sets by fixing one of its sites. Apply Cauchy and the binomial theorem. The support edits have singleton sets with multiplicity one. Adding the two errors in squared norm costs at most twice their sum. Therefore (5) holds since $`l_n^2\sqrt{(b_n+1)/n}\to0`$. Compare [Aronow and Samii, v4, equation (7) and Lemma 5.1](https://arxiv.org/pdf/1305.6156v4#page=12) on joint inclusion probabilities. Here the independent variables are sample indicators, even when report errors coincide.

## Protecting the paid synthesis

Let $V$ be the second sample's inverse-weighted old centered count and $`\widehat V`$ the same fresh corrected count minus its estimated edit sum with the same scaling. By (5) their mean squared distance is $`o(n)`$ at fixed $`\theta`$. For $g$ the residual after coordinate clipping at $`L\sqrt n`$, take $G$ to be the estimated full edit sum plus $`g(\widehat V)`$. Since $g$ is nonexpansive, $`D(W)-G`$ differs from $`D(Z)-g(V)`$ in mean square by $`o(n)`$. Under the ideal law independent centered summands give fourth moment $`O_\theta(n^2)`$ for $V$, hence $`\mathbb E\|g(V)\|^2=O_\theta(n/L^2)`$. Cauchy adds only $`O_\theta(n/L)`$ in directional second moments. For **every** fixed word pair, $`D(Z)-V`$ has mean square $`O_\theta(n)`$ over the audit sample and $`V-g(V)`$ is bounded in norm by a constant times $`L\sqrt n`$. Thus old TV error costs $`o(n)`$ at fixed parameters. This protects against rare coherent errors. The unconditional second moment bounds the desired average conditional covariance.

The pooled proof applies with observable $G$ because prototype multiplicities fix the sum of conditional means of count minus correction. Bob subtracts realized corrections in the reserve. Rounding costs $`o(n)`$ in covariance by Cauchy. The reserve slack dominates mean errors on every allowed cell, including restored reference cells. Omit inactive rows and rows with deterministic target from the covariance coordinates. In positive reduced dimension the target covariance is positive definite, so additive slack can be made smaller than any chosen relative slack. Take small sample rate, large clipping constant, then a sufficiently large block and finally many repetitions. Only typical input types near this one prior need the two likelihood bounds. Atypical types can be counted as failures. This yields limiting rates without a free permutation or a second seed.

[Exact tests](j20-check-local.py) cover 576 shared-query cases with 24 equalities and four rare-tail controls. [Lean](j20-check-local.lean) verifies the energy inequality and pruning comparison at trust zero on Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, with `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. Coupling, entropy and pooling are hand arguments. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) concerns joint simulation. This result prices the report alone given the input law. No unrestricted feedback converse or priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-local.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-local.lean)
```
