# One extra suffix suffices conditional on the signed tree decision

CHECK · `j20-check-flow` · 20 December 2026 · start `18746a62c`

**Confirmed conditional implication.** For [RANK (1) or (2)](../information-dec20/i20-rank-oneshot-flow.md#the-decision) at `3bbce4d6a` assume a polynomial-work procedure returning a fixed rational evaluator valid simultaneously on every suffix. Its description, per-suffix work and output bit lengths must be polynomial in $`N,q,2^r,1/\rho,1/\lambda`$ and input lengths. Either answer is allowed when both are valid. Then with exact nonnegative ranks at most $r$ at every full cut, one independent sibling at a predetermined cut of each iid word suffices for learning paid quantum instruments within whole-word TV $`\varepsilon`$ with probability at least $`1-\beta`$. Work and dimension are polynomial at logarithmic rank with inverse tolerance, log inverse failure and input lengths charged. The polynomial decision procedure itself remains a premise.

I previously reviewed the exact posterior, [many-repeat procedure](../information-dec20/i20-check-robustposterior.md) and [reverse compiler](../information-dec20/i20-check-reverse.md). From the assignment synopsis I froze risks from adaptive dual choices, inconsistent cut coordinates, repeated signed losses, rare or unreachable suffixes and recursive evaluator costs. [Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow querying a chosen history at exact ordinary rank. The training here uses only the sampled prefix, at a cut specified independently of its word. This note verifies sufficiency only, with a separate spectral stopping proof. No grid, recursive-list or optimizer claim.

## Aligning the observed columns

At cut $t$ write $`\pi_t`$ for the prefix marginal, $`x_t(w)(u)=P(w\mid u)`$ and $`V_t`$ for the column span in $`L^2(\pi_t)`$. Its dimension is at most $r$ by the ordinary rank bound. For a next letter $a$, set $`D_a f(u)=P(a\mid u)f(ua)`$ with zero on a missing extension. Then $`D_a x_{t+1}(w)=x_t(aw)`$ and $`\|D_a\|\le1`$ by squaring the probability. For an orthonormal basis $`e_j`$ of $`V_t`$,

```math
\sum_w\|x_t(w)\|_2\le\mathbb E_{u\sim\pi_t}\sum_w x_t(w)(u)\sqrt{\sum_j e_j(u)^2}\le\sqrt r .
```

Indeed each column's unit norming functional is bounded at $u$ by this square root. Only positive prefix supports enter.

Use the pin's parameters, in particular
```math
d_0=\frac{\rho}{4N(q+1)r},\quad T=\lceil4Nr/d_0^2\rceil,\quad M=1+T(q+1)r,\quad \lambda=\frac{\rho}{100NMr},\quad \xi=\frac{\lambda}{100(q+1)r}.
```
Let $`F_t`$ collect the conditional means of the stored tests, including one, and form $`A_t=[F_t,(D_a F_{t+1})_a]`$ with $`d\le(q+1)M`$ columns. Each is the mean of a bounded suffix function using at most a leading indicator and the stored tail evaluator. Given the original prefix, the original and sibling suffixes are iid. Their cross products estimate exactly the Gram entries in expectation, including diagonal entries. Evaluating the same suffix twice instead could replace a squared conditional mean by a conditional second moment.

Freeze all current tests before exposing each new batch. Symmetrization preserves simultaneous entry accuracy $`u=\xi^2/(10^4(d+1)^3)`$. The empirical matrix has operator norm at most $d$, so divide it by $d$ and perform [rational rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) to off-diagonal Frobenius accuracy $`u/d`$ before scaling back. This enforces the bounded-input premise even on statistical failure. The total Frobenius perturbation is at most $`(d+1)u`$. Truncating to the largest at most $r$ positive eigenvalues at most doubles this error by nearest rank-constrained PSD approximation. For true and truncated Grams $G,K$, expand in the two eigenbases with squared overlap weights $`p_{ij}`$ and eigenvalues $`g_i,k_j`$. Then

```math
\|G^{1/2}-K^{1/2}\|_F^2\le\sum_{ij}p_{ij}|g_i-k_j|\le\sqrt d\|G-K\|_F.
```

Equal Grams define isometries on the column spans. Extend by padding, then round the thin factor by rational square comparisons to Frobenius error $`\xi/2`$. The true column norms are at most one, so clamping to two is harmless. This gives isometries $`U_t,J_t`$ into a common space at each cut, with corresponding columns of $`U_t A_t`$ and $`J_t[R_t,(S_{t,a})_a]`$ at distance at most $`\xi`$. No orientation is propagated between cuts.

## Why a dual answer must expose an unmeasured direction

Use the true spaces only for analysis. At internal cuts put $`W_t=F_t F_t^*`$ and let $`P_t`$ project onto eigenvalues at most one. Set $`P_0=P_N=0`$. Interpolate $`(I-P_t)x_t(w)=F_t c_t(w)`$ by the minimum Euclidean norm solution. Nonzero singular values used internally exceed one. Both endpoints have the constant column. Therefore $`c_N=1`$ and

```math
\sum_{t\lt N,w}\|c_t(w)\|_1\le N\sqrt{Mr}.
```

Pair the dual answer with this comparison family. Regroup the sum by coefficients. At internal nodes and cut zero the dual constraint costs at most $`\lambda\|c_t(w)\|_1`$, while the terminal coefficient gives the objective. Thus

```math
\sum_{t\lt N,aw}\langle h_t(aw), S_{t,a}c_{t+1}(w)-R_t c_t(aw)\rangle\ge \rho-\lambda N\sqrt{Mr}.
```

After alignment, changing to the true columns costs at most $`\sqrt r\,\xi((q+1)N\sqrt{Mr}+q)`$, where the last $q$ counts repetitions of the terminal scalar. The exact recursion cancels all true columns $x$. With $`e_t(w)=P_t x_t(w)`$ the remaining sum is

```math
\sum_{t\lt N,aw}\langle J_t h_t(aw),U_t(e_t(aw)-D_a e_{t+1}(w))\rangle\ge 0.98\rho.
```

Collect terms at each internal cut and coordinate. They test $`P_t f_g`$ against vectors of norm at most one, since $`f_g=\sum_w g(w)x_t(w)`$ and each isometry and transition is contractive. The functions $g$ are precisely the coordinates of $`h_t(w)`$ and $`h_{t-1}(aw)`$ for each possible preceding letter. The latter are needed even for suffixes never observed. Rounding each within $`\rho/(100N(q+1)r)`$ in sup norm costs at most $`0.01\rho`$ in total, using conditional averaging for each test. There are at most $`N(q+1)r`$ terms. Hence one newly appended column $f$ satisfies $`\|P_t f\|\ge2d_0`$. If there is no internal cut the sum is empty, excluding a dual answer.

### A potential allowing arbitrary threshold crossings

For $`W\succeq0`$ let $`\Phi(W)`$ be the sum of eigenvalues capped at two. In an eigenbasis,

```math
\Phi(W)=\min_{0\preceq H\preceq I}\mathrm{tr}((I-H)W+2H).
```

Indeed each diagonal can minimize separately, and a spectral projection attains the minimum. This potential increases weakly under every PSD addition. Let $H$ be a minimizing high projection after adding $`ff^*`$ and $`P=\mathbf1_{[0,1]}(W)`$. In the old basis every eigenvalue at most one pays at least the corresponding new high diagonal above the old minimum. Consequently

```math
\Phi(W+ff^*)-\Phi(W)\ge \mathrm{tr}(HP)+\|(I-H)f\|^2\ge\tfrac12\|Pf\|^2.
```

For the second inequality use $`\|PHf\|\le\|PH\|_F\|f\|\le\sqrt{\mathrm{tr}(HP)}`$ and the triangle inequality. This includes arbitrary ties and noncommuting projections. Append the detected column first for analysis. The total potential across cuts increases by at least $`2d_0^2`$ per dual answer and is bounded by $`2Nr`$. The stated $T$ forces a primal answer, even when the procedure can adversarially choose between valid answers at every round. No spectral threshold is estimated from data in this proof.

## Primal answer on one common word space

Use the primal coefficients $`b_t`$ and set $`y_t(w)=F_t b_t(w)`$. Define a signed table on **whole** words at each cut by $`B_t(uw)=\pi_t(u)y_t(w)(u)`$, assigning zero on null prefixes. Then $`B_N=P`$. By the definition of the transition, adjacent differences at word $`uaw`$ are exactly $`\pi_t(u)(y_t(aw)-D_a y_{t+1}(w))(u)`$. The penalty bounds the total coefficient norm excluding the terminal scalar by $`4\rho/\lambda`$. Using the alignment and bounding the prefix absolute mean by the quadratic mean gives

```math
\sum_{t\lt N}\|B_t-B_{t+1}\|_1\le 2\rho+\xi(4(q+1)\rho/\lambda+q)\le3\rho.
```

Thus one nonnegative envelope $`\sum_{t\lt N}|B_t-B_{t+1}|`$ dominates every signed word discrepancy simultaneously. Summing out prefixes at any cut and replacing the column means by fresh empirical means accurate to $`\xi`$ costs at most $`3\rho+4\xi\rho/\lambda\le4\rho`$ in absolute sum. Each resulting scalar is evaluated with a single call to the primal evaluator.

For a given suffix use these estimates for its children. Taking positive parts only reduces absolute discrepancy from the true nonnegative masses. Normalizing the result and restoring the true parent mass costs exactly the absolute difference of totals, bounded by the same discrepancy. This remains true for an arbitrary fixed fallback if all positive parts vanish, even at a positive true parent. Each level therefore pays at most $`4\rho`$ TV on average under the **true** suffix law. Replace reverse transitions from the end of the sampling procedure toward its beginning, so every transition being replaced has true input law and the already replaced transitions contract TV. The final loss is at most $`4N\rho`$. No nested consistency of the signed estimates or lower bound on a positive suffix probability is needed.

## Actual access, bits and paid dimension

* Allocate independent batches indexed by round and cut in advance. For $`D=100NT((q+1)M)^2`$ possible scalar estimates, $`\lceil2a^{-2}\log(4D/\beta)\rceil`$ originals per batch suffice at precision $a$, using the smallest required precision within each batch. This follows conditionally on all earlier rules by Hoeffding for products in $`[-1,1]`$, then a union bound. Cut zero means two independent words. Terminal means are known. Only one predetermined sibling is needed per original. Stopping uses a fresh batch for the final means. Use conservative integer ceilings and a deterministic fallback on budget exhaustion.
* Rounded probes and their leading indicators have a common polynomial-length dyadic denominator. Empirical products and the rational rotations therefore have polynomial input and output bit lengths independent of earlier evaluator sizes. The stored dual answers use the numerical matrices alone. Appending a new test stores a rule address, coordinate and optional letter. Each new training evaluation calls a fixed earlier rule once, without retraining or recursively evaluating an older dictionary. Reading and dotting the primal answer and normalizing the positive part use polynomially many rational operations, with denominators bounded by products of polynomially many polynomial-length integers. A single suffix evaluation may depend on the entire specified suffix. No exponentially large table is enumerated.
* For $`\rho=\varepsilon^2/(10^4 N)`$ round reverse rows by flooring to a common dyadic mesh and assigning the deficit to one coordinate, taking mesh at most $`\varepsilon^2/(10^4Nq)`$. Coupling adds at most $`\varepsilon^2/10^4`$ TV. Thus squared root distance is at most $`\varepsilon^2/1000`$. At nonnegative rank at most $r$ take $`D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$. The [target tail estimate](../information-dec20/i20-rank-lifts-nonnegative.md) bounds the summed squared tail by $`\varepsilon^2/1024`$. Apply [the checked compiler](../information-dec20/i20-check-reverse.md) at `cf212a380` with tolerance $`\varepsilon/2`$ and failure $`\beta/2`$. TV is bounded by $`\varepsilon(\sqrt{1/1000+1/1024}+(1/\sqrt8+1/5)/2)\lt\varepsilon`$. The paid dimension is at most $`\lceil64ND_0/\varepsilon^2\rceil`$, including persistent classical control. Position and horizon can select instruments. All additional branching is from the stored learned law during compilation. The deployed instruments have no training records or evaluation oracle. Adding training failure gives at most $`\beta`$ in total.

## Controls

[Python](j20-check-flow.py) uses three sites. The first has probabilities $`(4/5,1/5)`$ and standardized values $`\phi=(1/2,-2)`$. The middle is independent with probabilities $`(1/3,2/3)`$. The last letter has probability $d$ at zero and $`(1-d)(1+z\theta\phi)/2`$ at $`z=\pm1`$. In the basis $`(1,\phi)`$ swap the coordinates only at cut two. Put $`h_2(z)=(z,0)`$, $`h_0=0`$. First take $`h_1=0`$, then $`h_1(bz)=(0,z)`$ after appending the first tests. This second answer cancels the new cut-two coordinate with the preceding-letter terms. Each discovers a different cut. The final primal uses the exact two-column expansions except it negates all masses at cuts zero and one ending in the rare letter. Unused and duplicate coefficients are zero. The residual is $`2d`$. Both reverse steps on that rare branch use fallback, with exact TV $`d(1-4/15)`$. The checks use a column allowance of 100, enough for both appends. The pin's larger allowance only decreases the penalty. The 180 exact cases include 4,096 extra rare-event bits and a null conditional probability. The additional 128 numerical tests check potential gain with ties at both thresholds.

[Lean](j20-check-flow.lean) checks the spectral threshold charge, gain calculation and positive clipping at trust zero with standard axioms. Matrix alignment, adaptive sampling, the conditional reduction and accounting remain hand proofs. Reopen if a proposed procedure only certifies sampled suffixes, uses an implicit rule without bounded evaluation time, or requires a new target query from its evaluator. No polynomial decision construction or priority claim is made here.

```sh
python3.13 -B metrics/information-dec20b/j20-check-flow.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-flow.lean)
```
