# First-degree necessity with arbitrary input dependence

CHECK · `j20-check-derivative` · 20 December 2026. **Confirmed** [COINS (1)](j20-coins-untagged-derivative.md) at `0720b6bf7`. Exposure before opening comprised the ticket and previous erasure, parity, pilot and positive-observation checks. The comparison is retrospective. After reading the argument I registered tests by deterministic covering, joint weak limits and a global pair product before running them.

Keep its iid fair signs $X$, independent crossover labels $W$ at fixed $`0\lt q\lt1/2`$, half-erased observation $Y$, blank parity $`\chi`$, correlation $`\rho=1-2q`$, standard deviation $`\sigma=\sqrt{1-\rho^2}`$ and bounded perturbation $`g_X(W)`$. The target report $Z$ changes the observation density given the input to $`1+\chi(y)\mathbb E[g_X(W)\mid X,Y=y]\ge0`$. Write

```math
h_i=\sqrt n\,\mathbb E[g_X(W)(W_i-\rho X_i)/\sigma\mid X].
```

If interactive communication with independent tapes, shared randomness and $`o(n)`$ worst bits gives Bob a report $`Z'`$ with $`\mathrm{TV}((X,Z'),(X,Z))=o(1)`$, then $`\mathbb E\sum_i|h_i|/n=o(1)`$. Actual observations are integrated out. Each proper projection already has its reference law given $X$ by averaging one missing mask. The obstruction concerns a common full report. Since $`\sum h_i^2\le n\|g\|_\infty^2`$, the conclusion is equivalent to retaining all but $`o(1)`$ expected first-level Fourier energy on uniformly $`o(n)`$ sites specified from $X$. Threshold at a slowly growing magnitude for one direction, use Cauchy–Schwarz inside and outside for the other. This charges sublinear bits to name the panel, with no algorithmic guarantee or converse from this level alone.

## Deterministic prediction of a transcript response

For $`|G|\le1`$ accessible to Alice after a sublinear transcript, first use independent Bob letters of common law $`\nu`$ on a fixed set $I$, independent of Alice's data $X$. For centered $`|b|\le1`$ put $`r_i=\sqrt n\,\mathbb E[G b(Y_i)\mid X]`$, $`s_i=[r_i]_K/K`$ for clipping to a fixed positive radius $K$. Follow the probe in the parent. Draw conditionally independent signs $`L_i`$ of means $`s_i`$, set $`m_i=\mathbb E[L_i\mid L_{\lt i}]`$, and draw signs $`A_i`$ independently given $L$ with means $`(L_i-m_i)/2`$. Conditioning on preceding $L$ and preceding sampling coins proves iid fairness. Reverse-sample $X$ given $A$ on Alice's side. Bob independently draws letters from $`\nu(y)(1+B_i b(y))`$ given signs $B$.

For fair pairs of common correlation $t$ fix all simulation tapes first. [Hadar, Liu, Polyanskiy and Shayevitz v1, Theorems 4–5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19) bound divergence of the Alice signs and transcript from independence by $`t^2`$ times external information under correlation. With natural logs this costs at most $`t^2\log N`$ for $N$ possible transcripts. After averaging tapes, Pinsker bounds the change in test mean by $`|t|\sqrt{2\log N}`$. Differentiate at zero for **each finite length** using the likelihood product. At zero the coupling is exact and $`\mathbb E[B_i\mid Y_i]=b(Y_i)`$. Thus

```math
\sqrt{2\log N/n}\ \ge\ \frac1n\sum_{i\in I}\mathbb E[A_i r_i]=\frac1{2n}\sum_{i\in I}\mathbb E[(s_i-m_i)r_i]\ \ge\ \frac K{2n}\sum_{i\in I}\mathbb E(s_i-m_i)^2 .
```

The last inequality follows even at saturation since $`(s_i-m_i)(r_i-Ks_i)\ge0`$ pointwise and $`\mathbb E[s_i\mid L_{\lt i}]=m_i`$. The normalized squared error vanishes. By uniform continuity of binary entropy on its closed domain, the chain rule gives $`I(X;L)=o(n)`$.

Use a deterministic list in place of simulating $L$. Choose a radius tending to zero slowly so the ball of good normalized squared error around $`s(x)`$ contains $`m(L)`$ with conditional probability at least half for all but vanishing input mass. On such a row let $`q_x`$ be the probability of this ball under the **marginal** of $L$. For $`f=-\log q_x`$ on the ball and zero elsewhere, $`\mathbb E_L e^f\le2`$. The scalar bound $`p(f+1)-q e^f\le p\log(p/q)`$ summed over the positive marginal support gives

```math
-\log q_x\le 2(1+D(P_{L\mid x}\Vert P_L)).
```

Outside vanishing mass the right side is bounded by a deterministic $`a_n=o(n)`$ by Markov. Drawing $`\lceil n e^{a_n}\rceil`$ independent marginal centers misses a good row with probability at most $`e^{-n}`$. Fix a list by averaging and let Alice select the nearest center. Bounded distortion handles missed rows. This proof is uniform over all fixed auxiliary parameters with common bounds. It charges only an index.

## Transferring the probe

Let $`P_i`$ denote the true ternary row given $`X_i`$, and $`\nu`$ uniform. Form auxiliary independent flags at probability $`\delta`$, replacing flagged rows by $`\nu`$ and others by $`(P_i-\delta\nu)/(1-\delta)`$ for small fixed $`\delta`$. Keep $G$ blind to the flags. Define

```math
r_i=\sqrt n\sum_y\nu(y)b(y)\mathbb E[G\mid X,Y_i=y].
```

Its analogue on a fixed flag set $I$ for $`i\in I`$ averages back to this value over the other flags. At fixed input, orthogonally expand the tape mean of $G$ in centered site functions under the original rows. The signed functional costs squared norm at most $`C_0=\max_i\sum_y(\nu(y)b(y))^2/P_i(y)`$ uniformly over inputs. Each other centered factor averaged onto its flag costs squared norm at most $`u=\delta\max_i\chi^2(\nu\Vert P_i)/(1-\delta)`$ by the two flag means. Distinct supports containing $i$ remain orthogonal after removing $i$. Singletons give $`\sum_i r_i^2/n\le C_0`$. Higher supports give normalized mean squared change on flagged sites, with divisor $`\delta n`$, at most $`C_0\sup_{d\ge2}d u^{d-1}=O(\delta)`$.

Fixing $`I,X_{I^c}`$ allows Bob to privately generate auxiliary outside letters. The deterministic list therefore predicts $`[r_i]_K`$ on $I$ by values $`p_i`$ bounded by $K$, with normalized squared error $`O(\delta)+o(1)`$ by contraction. Return now to **independent flags on the original experiment**. Only the predictors survive this change.

If the conclusion fails, keep $`H_i=h_i\mathbf1_{|h_i|\le k_n}`$ with uniformly integrable squares and positive limiting mean square on a subsequence. Indeed diagonalize the restricted second moments at integer thresholds then let $`k_n`$ increase slowly to reach their supremum. The lost first moment is $`O(1/k_n)`$. The deletion list has uniformly sublinear size by the energy bound.

For fixed bounded local multipliers $`a_i(X_i)`$, [the degree-one test](j20-coins-untagged-tensor.md) `ae5e7652b` gives $`\mathbb E\sum_{i\in I} H_i a_i(X_i)p_i/n=o(1)`$. Here is the conditioning check. Use the test's centered lifts with coefficient $`a_i(x)p_i`$ on undeleted active sites. The list and deletion indices depend only on the active input once outside pairs and flags are fixed. [SYNTH (1)](j20-synth-directions.md) `982cda858` then applies with parties exchanged, padding with unused independent pairs. Its conditional mean conclusion also follows by differentiating the SYNTH real rectangle comparison with the sign divergence bound above at zero, since the index is sent before the local thinning on the other side. The bound is uniform at fixed $K$. Average back before comparing simulated and target reports. The test's lifted sum has bounded fourth moment and an edit shift computable from the input and disclosed changes, so the next section's shift proof applies equally to this lift. Multiplying by simulated parity extracts the asserted sum since averaging the lift over the mask yields the standardized crossover times the selected coefficient. This uses no TV conditional on outside observations.

Now put $`v(x,y)=2\mathbf1_{y\ne0}(y-\rho x)/\sigma`$, $`V(X,y)=n^{-1/2}\sum_i H_i v(X_i,y_i)`$. To show $`\mathbb E[V(X,Y)G]=o(1)`$, use the two probes $`b=\mathbf1_c-\mathbf1_0`$ for $`c=\pm1`$ and local multipliers $`3P_i(c)v(X_i,c)`$. Their sum recovers the expectation by row centering. For clipped responses average over active sites at factor $`1/\delta`$, then substitute predictors at cost $`O(\sqrt\delta)+o(1)`$ by Cauchy–Schwarz. Clipping loss vanishes uniformly by the second moment bound on $r$ and uniform integrability of $`H^2`$ on a random site. Take length first, then send $`\delta`$ to zero and $K$ to infinity.

## Checking the edit argument by weak limits

Given $Y$ and tapes, every transcript proposes a fixed report. Under the independent posterior input coordinates the score $`xy-\rho|y|/2`$ loses at least $`\rho/2`$ in mean per change. Concentration and a union bound over leaves exclude positive edit density since reference and simulated average scores converge to the same constant by bounded target density and TV. Disclose changed sites and letter pairs up to a deterministic sublinear threshold, with a vanishing overflow flag probability, plus simulated parity. Subset enumeration costs $`o(n)`$ worst bits.

Let $`U=V(X,Y)`$, $`R=V(X,Z')`$. The reference fourth moment is bounded by conditional independence, centering and the energy bound. The target inherits this bound up to a constant and agrees exactly in second moment by proper projections for $`n\gt2`$. The joint sequence is tight. Every weak limit $`(U_*,R_*)`$ has equal finite marginal second moments since the second marginal has the **target weak limit** by TV. For any bounded continuous function of $`R-U`$ Alice can use the disclosed edits, defaulting on overflow. Uniform integrability of $U$ and the transcript test give $`\mathbb E[U_*\mid R_*-U_*]=0`$. Thus $`\mathbb E(R_*-U_*)^2=0`$ and the shift vanishes in probability. Multiplication by disclosed parity and truncation now give vanishing target mean of $`\chi(Z)V(X,Z)`$. Direct mask averaging gives $`\mathbb E\sum H_i^2/n`$, a contradiction.

## Global control

Take $`n=2m`$ with $m$ even, $`r_j=X_jX_{j+m}`$, $`T=\prod_j r_j`$, $`d_j=-d_{j+m}=Tr_j`$. The first half of $d$ determines $r$ since its product is $T$. With $`\zeta_i=X_i(W_i-\rho X_i)/\sigma`$ use $`g_X=\tfrac12\mathrm{sign}(\sum d_i\zeta_i)`$, zero at ties. By balanced permutation symmetry the singleton coefficients are $`\lambda X_i d_i`$, where $`2n\lambda=\mathbb E|\sum d_i\zeta_i|`$ has order $`\sqrt n`$ by second and fourth moments. Yet for any fixed bounded own-site array

```math
\left|\sum_i c_{i,X_i} X_i d_i\right|=\left|\sum_{j=1}^m(c_{j,X_j} X_{j+m}-c_{j+m,X_{j+m}}X_j)\right|.
```

The right sum has independent centered bounded terms. Exponential tails beat every subexponential menu at fixed normalized deviation. Truncation by slice energy covers uniformly integrable slices. Thus the earlier degree-one test alone misses this example. For $`q=1/5`$ a contamination reporting $`X_i d_i`$ at probability $`1/\sqrt n`$ contributes $`25\sqrt n/4`$ to the second moment of the score with weights $`X_i d_i`$, despite vanishing TV change. This is a moment control only.

[Python](j20-check-derivative.py) checks 272 input words, 20 balanced arrays and exact coefficients $`21/125,2041/15625`$ at lengths four and eight. [Lean](j20-check-derivative.lean) checks the finite menu inequalities with `Real.log_le_sub_one_of_pos` at trust zero and standard axioms. Parent controls replayed with 1364 coupling pairs, 2504 flagged derivatives and 5456 balanced words. Probability and limit arguments are handwritten. Archive comparison covered signed probes, clipping and erasure. No higher-level, priority or computational conclusion.

```sh
python3.13 -B metrics/information-dec20b/j20-check-derivative.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-derivative.lean)
```
