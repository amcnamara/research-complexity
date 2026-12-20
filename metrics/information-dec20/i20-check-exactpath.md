# Independent posterior check using the trace of an inverse

CHECK · `i20-check-exactpath` · start `7fbdd6193` · 20 December 2026

I confirm [RANK](i20-rank-exactpath.md) at `6192b2ea7` with the one-line correction at `6c1011ea1`. At exact ordinary cut rank at most $r$, the posterior estimates hold on average and support requested overlaps on independent random prefix addresses. At exact nonnegative cut rank at most $r$ the paid rational generator has polynomial cost in $`N,q,2^r,1/\varepsilon,\log(1/\beta)`$ and input lengths. Only original words and fresh suffixes at prefixes of those originals are required. Before reading I knew [the approximate obstruction](i20-check-pathquantum.md) at `c32d07a99` and [the frame analysis](i20-check-learnquantum.md) at `394710c32`. I tested unreachable branches, nearly dependent probes, reuse of samples, size of the evaluation graph, hidden persistent storage and accumulation of word error.

## Changing the conditioning

Use the pin's notation. At a cut the density $p$ of the joint law against prefix and suffix marginals $`\pi,\mu`$ is the kernel of conditional expectation from future to past. Jensen bounds the operator norm by one. Its rank on the supports equals ordinary cut rank by invertible diagonal scalings. Thus $`\mathbb E_{\pi\otimes\mu}p^2\le r`$. For each nonnegative true density and positive prediction use the unnormalized loss $`\ell(x,y)=x\log(x/y)-x+y`$. It dominates squared root distance by twice the nonnegative scalar loss at $`(\sqrt{x/y},1)`$ multiplied by $y$.

Write the future as a letter $a$ and remainder $w$. Fix $w$ from its marginal. The true and predicted rows as functions of the prefix $u$ are $`z_a(u)p^+(ua,w)`$ and $`y=z_a(u)v^+(ua,w)`$, taking both zero for null children. Their masses under $`\pi`$ are $d,B$ for this letter. Summing and averaging the row losses gives exactly the next cut loss by homogeneity. Taking $`c=\widehat B+\lambda`$ with $`B\le c\le B+2\lambda`$, dividing the rows by $d,c$ respectively and weighting by $d$ changes loss by

```math
d\log(c/d)+dB/c-B=(c-B)(1-d/c)-\ell(d,c)\le 2\lambda.
```

At zero $d$ the new cost is zero and the change is $`-B`$, also covered. Any zero prediction before clipping has zero true mass. Lifting the floor adds at most $`1/R`$. For true density above $R$ the cap costs at most $`\ell(p,R)\le p^2/R`$ since the old loss is nonnegative. Below $R$ the cap cannot increase loss. Thus the total addition is at most $`2q\lambda+(1+r)/R\le2\theta`$, giving (4). Multiplication by $`z_a`$ commutes with clipping if both endpoints are multiplied too. This gives (3) directly from joint probe and letter averages at $u$ and avoids division by a rare transition.

## Compression and a second stopping proof

For a fixed suffix write $`v=[h]`$, $`h=b\cdot f`$ and $`H=\log(v/q_0)`$. Then $`(h-v)H\ge0`$. One justification in the original pin was false. At $`h=1/(2R)`$ and $`q_0=1`$, the product $`hH`$ is negative below the floor. The corrected $`hH\ge vH\ge-RL`$ suffices. At a gradient zero, taking the inner product with $b$ gives $`\kappa\|b\|^2\le RL=\kappa B^2/4`$. With (6) and its norm bound, each $`|\mathbb E_\pi f_jH|\le\kappa B+\zeta/(10B)\le\zeta`$, and $`\mathbb E_\pi vH\le\mathbb E_\pi hH\le\zeta/10`$. Subtract the two losses. The product-marginal term $`\mathbb E(v-q_0)`$ is bounded by $`\mathbb E(vH)`$ and the other term is minus the true joint mean of $H$. This verifies (7) and (8). A passing validation therefore adds at most $`3\theta`$, giving at most $`8(N-t)\theta`$ by backward induction.

At failure $`|\mathbb E_{\rm joint}H|\ge\theta`$. In $`L^2(\pi)`$ define $`M(u,u')=\mathbb E[H(u',W)/L\mid u]`$ and $`S=\sum_j f_j\otimes f_j`$. The kernel uses measure $`\pi`$ in its second coordinate. Thus its trace uses exactly one factor $`\pi(u)`$ on the diagonal. Its image and all $f_j$ lie in the same conditional expectation range. Inequality (7) bounds $`\|Mf_j\|\le\zeta/L`$, with no transpose on $M$. In particular

```math
 \|M S^{1/2}\|_{\rm HS}^2=\sum_j\|M f_j\|^2\le J\zeta^2/L^2 .
```

For the pin's spectral projection $`P_*`$ above or at one, this bounds $`\|M P_*\|_{\rm HS}`$. By cyclicity it controls the trace of $`P_*M`$ within $`\sqrt{rJ}\zeta/L`$, giving (9) by the trace bound on the remaining rank at most $r$ map. The order matters since $M$ need not be symmetric.

Here is a separate progress argument. Use $`C=(I+S)^{-1}`$. Since $`\sqrt x/(1+x)\le1/2`$ for nonnegative $x$,

```math
 |\mathrm{tr}((I-C)M)|=|\mathrm{tr}(MS^{1/2} S^{1/2}C)|
 \le\frac{\sqrt{rJ}\zeta}{2L}\le\frac{\theta}{2L}.
```

Consequently $`\mathbb E_{u'}\|CM(\cdot,u')\|^2=\|CM\|_{\rm HS}^2\ge\theta^2/(4rL^2)=16d`$. The random squared norm is at most one, so a new address exceeds or meets $`4d`$ with probability at least $d$. A feature $f$ within norm $d$ of that column has $`\|Cf\|^2\ge d`$ by contractivity. Upon its addition the inverse formula raises the potential by

```math
 \Delta\mathrm{tr}(I-C)=\frac{\|Cf\|^2}{1+\langle f,Cf\rangle}\ge d/2.
```

Analyze this successful column first within the batch. Other columns only increase the potential. Its ceiling is $r$, so at most $`2r/d`$ successful failed-test batches can occur. The pin's round budget exceeds this. With $`dA\ge100Nr`$ its missed-batch probability bound $`NA^4e^{-dA^2}`$ is below $`1/100`$. No inverse is needed in training.

## Access and precision

* Each gradient has monotonicity constant $`\kappa`$ and Lipschitz constant $`M_0=RJ+\kappa`$ by monotonicity and slope of clipped log. The stated step contracts squared distance by $`1-\kappa^2/M_0^2`$. The total perturbation in norm is at most $`\nu/c=a_*/(8M_0)`$ in the solver notation. Clamping cannot increase distance to the exact zero. The iteration budget and final norm test therefore work for every suffix on the uniform event.
* Freeze later-cut rules before estimating the normalizer. Freeze each list of current probes before sampling its new gradient batch. Conditional on this data the integrands depend on the suffix only through a letter, two coefficient vectors and one normalizer. The pin's sup norm bound follows from summing at most $J$ products with coefficient magnitude at most $`2B`$, clipping endpoints of slopes at most $R$, division above $`\lambda`$ and log slope at most $R$. The proposed grid has polynomial log size. Hoeffding at radius $`\omega/4`$ with the stated record count pays the union bound. Interpolation twice, record perturbation and numerical evaluation add at most $`3\omega/16+\omega/8`$. The grid is never enumerated. A single good event per batch covers the data-dependent iterates.
* Validation takes fresh joint draws with independent repeat estimates at their original addresses. Future probe anchors are fresh too. An anchor stores numbers for the old probes and joint letter records. Evaluating a probe elsewhere uses these stored numbers, with no further queries. Conditional failure bounds add over the deterministic round cap. The indicated $`20N(K+1)`$ allowances plus missed batches give failure below $`1/20`$.
* A query suffix requires just its one tail at each later cut. For each cut evaluate the normalizer and one solver per round using the stored numeric records. Each fitted vector is shared by every anchor in that round. Earlier rules used to construct those records need no reevaluation inside the solver. Therefore the cost is additive over cuts and rounds per sampled suffix. Dyadic rounding of the solver and stored probes bounds operand lengths. Log series for clipped values have ratio in absolute value at most $`1-1/R`$ in the pin's parameterization, hence polynomial term count and bit work. These bounds hold even on failure by clamping and the fixed fallback.

## Transfer to a paid generator

Condition on good posterior training. For a preceding random prefix the sum over letters of expected squared root errors for $`z_a p_t`$ is exactly the expected root error squared under the next prefix law, at most $`8N\theta`$. This includes deterministic zero branches. For all requested functions Markov and a union bound give failure at most $`8NM\theta(32/\xi)^2\lt1/100`$. Feature records contribute another $`\xi/32`$ in root norm. The inner-product perturbation is at most $`\xi/8+(\xi/16)^2`$. Integrating both roots against the same suffix marginal gives the correct adjacent overlap, including the subprobability mass. A separate marginal sample and numerical square roots each cost at most $`\xi/4`$. Estimates may be dependent once the simultaneous error bound is proved.

Use the [checked compilation](i20-check-learnquantum.md#ties-compilation-and-physical-cost) with $`e=(\varepsilon/2)^2/(36N)`$, $`D=\lceil(4r2^r/e)^2\rceil`$. Exact nonnegative rank gives squared tail at most $e$ per cut. Fresh addresses and the uniform overlap event give population loss at most $`2e`$ per cut even at tied modes. The total ideal projection loss is at most $`2Ne`$ and the physical contractions perturb the output vector by at most $`2Ne`$. The word TV bound $`2\sqrt{3Ne}`$ suffices. Rational residual resets and padded inputs fit within dimension $D$. No persistent record or sampled label is free. Time selects each instrument.

For confidence amplification, use independent candidates and fresh original-path validation as in [the overlap score](i20-check-pathquantum.md#whole-word-validation). The candidate count is logarithmic in inverse failure tolerance. Only those rational generators need likelihood evaluation, using polynomial bit work. The winner adds at most $`\varepsilon/2`$ TV with the requested confidence. The approximate-rank hidden-table obstruction supplies neither the exact squared density bound nor a common exact low-dimensional range for the progress argument. No claim for approximate fits, repeated descendants or adversarial rare addresses.

## Reproduction

[Python](i20-check-exactpath.py) uses 510-digit arithmetic for words $`(i,i,i\bmod 2)`$ with probabilities $`((1-a)/2,(1-a)/2,a)`$ at $`a=2^{-800},2^{-1000},2^{-1200}`$. The rare letter is absent from the normalizer records, one probe is duplicated and another differs only there. Taking the geometric mean prediction with a constant coefficient passes (6) yet fails validation in population. The weighted squared residual exceeds 0.000258 and the perturbed update gains more than 0.000258. This checks a hostile local step, without simulating the training budgets. [Lean](i20-check-exactpath.lean) checks the loss increment including zero mass, spectral multiplier and perturbed potential gain at trust zero with standard axioms. Parent Python and Lean replayed. Concentration, resource and operator arguments remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-exactpath.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-exactpath.lean)
```
