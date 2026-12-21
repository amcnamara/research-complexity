# Exact reversal at the second saturation boundary

CHECK · `j20-check-adaptive-menu` · 21 December 2026 UTC. I confirm [COINS](j20-coins-adaptive-menu.md) `941e38525`. For each fixed positive $K$ there is a fixed positive accuracy such that for each polynomial record bound and all sufficiently large arrays, each measurable learner using at most $K$ distinct binary settings per path fails on some deterministic array. The worst-array success requirement is $`2/3`$. The row floor can be $`0.09`$. The threshold size may depend on the polynomial. The accuracy need not.

I had reviewed anonymous prices and earlier readout lengths. Before opening the proof I knew the ticket description and titles of the COINS and SYNTH count arguments. I predicted that matching sufficiently many moments could simulate adaptive transcripts by conditional coupling. I tested whether nearly constant settings expose extra information, whether finite rows can match real moments exactly and whether directions chosen from past data can span the price.

The [fixed-menu proof](j20-supervisor-menu.md) `c41b15538` lets the arrays depend on a whole predetermined list. Here a random path can have any such list. A single distribution on arrays must work against a continuum of possible settings. The task is estimating private bits per site to simulate the product at whole-word TV $`1/8`$ with arbitrary visible quadratic components in closure, including cross edges. By [the price check](j20-check-anonymous-rate.md) `fc7693a09` this is the row average of $`h/\ln2`$ up to a uniform $`O(n^{-1/2})`$. Only independent fresh words are observed, through one anonymous binary total per word. At each site the setting specifies an independent random bit conditional on the letter. The setting is fixed before that word. Computation and real calibration are free.

## Response rank by distributional derivatives

Use the rectangle and rows of the parent,

```math
 Q=[0.59,0.61]\times[-0.01,0.01],\qquad p=(1-s,(s+t)/2,(s-t)/3,(s-t)/6).
```

The smallest entry is at least $`0.58/6`$. The first mass exceeds $`1/3`$ and is largest. After allocating one to it, the next largest gets a proportional allocation $`(s+t)/s`$ before capping. Hence the second cap is active exactly on the positive side of $t$ with equality at zero. Writing $`f(x)=x\ln x`$, the price in nats is smooth apart from the added term

```math
 \mathbf 1_{t\gt0}\left(f((s+t)/2)+f((s-t)/2)-2f(s/2)\right).
```

This follows by subtracting the proportional cost on the last three entries from the proportional cost on just the last two. The jump of the second transverse derivative is $`1/s`$. Value and first derivative agree at the join.

Let $`m=2K+4`$. On the interior consider the distributions $`D_i=\partial_s^{m-i}\partial_t^i h`$ for $`4\le i\le m`$. Their highest singular terms at the join are

```math
 \frac{(-1)^{m-i}(m-i)!}{s^{m-i+1}}\,\delta_0^{(i-3)}(t).
```

Indeed the third transverse derivative first produces a point mass. Further derivatives of piecewise smooth terms only create lower orders. These distributions are linearly independent. In a proposed relation take the largest index with nonzero coefficient. Vanishing off the join kills the locally integrable part. Against a test with transverse factor $`t^{i-3}`$ times a cutoff equal to one near zero and a nonnegative nonzero longitudinal bump, only that largest singular order survives.

Consequently the map from real smooth compactly supported tests $`\phi`$ to $`(D_i(\phi))_{i=4}^m`$ is onto. A proper subspace of the finite target would have a nonzero annihilator. Fix **one** test whose image is one at $`i=K+4`$ and zero elsewhere. As $m$ is even, putting $`F_i=\partial_s^{m-i}\partial_t^i\phi`$ for all $`0\le i\le m`$ gives $`c_i=\int hF_i=D_i(\phi)`$ on the specified indices. The shifted matrix $`(c_{r+j})_{2\le r,j\le K+2}`$ is exactly the reversal matrix. This gives a direct alternative to the scaled limit (4). For the parent's particular test, scaling by $`\delta^{i-2}`$ picks precisely this highest singular order, with sign $`(-1)^{m-i+i-3}=-1`$. The surviving jet of the transverse cutoff has order $`K+1`$, as claimed there.

Each setting has affine probability $`a+us+vt`$. Its polynomial responses against the perturbation depend only on $`b\cdot\theta`$, with $`b_i=u^{m-i}v^i`$, by integrating the derivatives onto the polynomial. This holds also for constant affine probabilities. The shifted matrix of $b$ is an outer square, including at zero coefficients. A linear combination of $K$ directions has a singular shifted matrix. Reverse its rows and take a null vector scaled to maximum absolute coordinate one. At that coordinate the difference from the identity applied to the vector has absolute value one. Thus the maximum entry discrepancy is at least $`1/(K+1)`$. This also lower bounds Euclidean distance of $c$ from every such span, regardless of conditioning. The argument uses the classical derivative rank principle in [Teitler, Proposition 1.2](https://arxiv.org/pdf/1604.07691#page=4). The response of this particular price comes from the jump calculation.

## Finite deterministic arrays

Take the parent's ball of radius $`10\sqrt{m+1}`$ and perturb the uniform density by $`\gamma\sum_i\theta_i F_i`$. The integral is unchanged by compact support, and sufficiently small fixed positive $`\gamma`$ retains half the uniform density everywhere. Denote the measure by $`\mu_\theta`$. Its price average in bits is affine with gradient $`\gamma c/\ln2`$. This choice precedes any polynomial budget.

For fixed degree $D$, [Kane, January 2011, Theorem 4 and definitions on pp. 4–5](https://cseweb.ucsd.edu/~dakane/Designs.pdf#page=5) applies to the path connected rectangle with Borel measure and span of the monomials through $D$ and the continuous function $h$. The centered dimension $M$ is fixed. The ratio $B$ of the positive maximum to absolute negative minimum, maximized over nonzero centered functions, is bounded uniformly. Otherwise compactness of parameters and normalized functions would give a nonzero one-sided centered function, impossible by the density floor. Thus $`n\gt(M-1)(B+1)`$ suffices with equal weights.

Here is an independent way to see why irrational mixture weights cost no approximation error. Write $G$ for the vector of a basis of these functions modulo constants. All components are continuously differentiable, including across the join. The expected vectors lie uniformly inside the convex hull of $`G(Q)`$ by compactness and full support, since a supporting equality would give a constant combination. Directional derivatives of $G$ at interior points span the full target, or a nontrivial combination would have zero gradient everywhere inside. Choose $M$ point-direction pairs with independent derivatives. By the inverse function theorem the sum of their values can be moved throughout a ball of fixed radius $r$ about its starting sum $z$, by moving the points.

Reserve $L$ identical copies of these $M$ points. With $`y=\int G\,d\mu_\theta`$, the residual mean $`(ny-Lz)/(n-LM)`$ is still inside the hull for all sufficiently large $n$ at fixed $L$. Write it as a convex combination of at most $`M+1`$ values. Round the corresponding multiplicities down and allocate the deficit to one value. The error in the sum is at most $`2(M+1)\sup_Q\|G\|`$. Fix $L$ beforehand so $`Lr`$ exceeds this bound. Moving each reserve copy by the same correction in value space cancels the whole error. Thus all sufficiently large sizes work. Closed moment fibers in the compact parameter and point product admit the parent's nested-box selection, since projections restricted to fixed closed boxes are compact. This supplies measurable deterministic arrays matching $h$ as well as the moments.

## Conditioning and the price of adapting

First draw a standard Gaussian parameter without truncation. Condition on all independent tapes. Each exact oracle answer $`b\cdot\theta`$ then reveals either nothing new or one scalar of an isotropic Gaussian on the current orthogonal complement. This follows by conditioning sequentially, since at each step the vector is fixed by the past. An orthogonal decomposition of that residual gives independent Gaussian coordinates. Repetitions add no rank. The affine price extended to all parameters therefore has conditional standard deviation at least $`\sigma=\gamma/((K+1)\ln2)`$ given the complete oracle record. Even an estimator using all tapes has success at radius $`\sigma/8`$ at most $`1/(4\sqrt{2\pi})`$. Restricting the prior to the ball costs a factor at most $`1/0.99`$ by the second moment. One must enforce the caps on every path of the extended experiment. Stop with arbitrary output before a violation and use the parent's zero fallback outside the valid range. This does not change valid paths respecting the caps.

For each setting use the exact oracle answer to choose the minimum-norm parameter with that answer, zero if the vector vanishes. This parameter is valid for every valid input. Fresh counts from its array have the required projected moments of the Bernoulli parameters through degree $D$. The simulator can change the auxiliary array from setting to setting since only a single record is drawn on fresh independent coins. Matching moments alone does not imply equal count laws.

To check the error, factor the bit sensor through its normalization to range $`[0,1]`$. Given the normalized count, independently pass the ones and zeros at the original maximum and minimum probabilities, respectively. Constant sensors ignore the array. Affine rescaling preserves exact moment matching, and the normalized probabilities lie in $`[0.09,0.91]`$. For any unit-circle $z$ the two normalized count generating functions have moduli at most $`\exp(-cn|z-1|^2)`$ by multiplying squared moduli. When $`|z-1|\le1/2`$, the log series differ by at most $`C_D n|z-1|^{D+1}`$ after moment cancellation. Interpolating linearly in the logs, then differentiating the exponential, bounds the discrepancy by

```math
 C_D n|z-1|^{D+1}\exp(-cn|z-1|^2)=O_D(n^{-(D-1)/2}).
```

The remaining arc gives exponentially small error. On the $`n+1`$ roots of unity the transform has no aliasing. Parseval bounds the Euclidean discrepancy of probabilities by the maximum transform discrepancy. Cauchy–Schwarz gives TV $`O_D(n^{1-D/2})`$, also valid after the sensor postprocessing. This checks (6) using the discrete step of [SYNTH](j20-synth-direction-oracle.md) `91b829626`, which can also simulate directly without choosing a matching array. [Diakonikolas, Kane and Stewart v1, Lemma 8](https://arxiv.org/pdf/1511.04066v1#page=8) compare moments split at one half. Here the oracle supplies only unsplit moments.

Fix a valid parameter and couple all learner tapes identically. At each matching history couple the two conditional count laws at their common mass. Since the records are fresh, the discrepancy bound holds for each such history, without conditioning the hidden array on an atypical transcript. The first disagreement probability is at most $`O_{C,D}(n^{A+1-D/2})`$ for $`Cn^A`$ records. The same bound controls varying stopping times by appending fixed symbols. The Gaussian argument treats the simulator's sampling tape as independent before the first oracle call. Only the count answers pass to the learner.

Now choose $`D\ge4`$ with $`D\gt2A+2`$. The discrepancy vanishes, and the finite price differs from the affine price by $`O(n^{-1/2})`$. Thus success at $`\sigma/32`$ on all deterministic arrays would give success at radius $`\sigma/8`$ with probability at least $`2/3-o(1)`$ under the restricted prior, contradicting the density bound. The fixed accuracy precedes the exponent choice. Changing the polynomial may change both the hard arrays and the required length.

## Boundaries and checks

[Growing binary menus](j20-synth-binary-projections.md) `6242aace9` permit $`6d-2`$ settings at degree $d$. Their powers span the bivariate forms by interpolation in each letter pair. Combined with the supervisor's pair decomposition and uniform polynomial approximation this permits polynomial records for each fixed accuracy. The obstruction concerns a common bound on settings as accuracy tightens. It gives no verdict for arbitrarily many records, exact full count laws, or a bound only in expectation on the number of settings. No sharp rate or priority assessment.

[Python](j20-check-adaptive-menu.py) uses binomial multiplicities of alternate parities on an affine line crossing the cap. For degrees one through five the two arrays match all tested projections through the specified degree, yet disagree in the next moment and count distribution at three settings, including ranges of $`10^{-16}`$. It checks exact adaptive two-record TV against a common-mass coupling. [Lean](j20-check-adaptive-menu.lean) verifies the reversal discrepancy given a normalized null vector, and the one-step conditional coupling charge, with Lean 4.19.0 at trust zero and only propositional extensionality, classical choice and quotient soundness. Parent checks replayed. The distributional argument, equal-weight realization, statistical transfer and quantifiers are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-adaptive-menu.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-adaptive-menu.lean)
```
