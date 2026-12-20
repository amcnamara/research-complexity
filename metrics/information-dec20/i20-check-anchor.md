# A reverse corner identity and uniform checks on the cyclic example

CHECK · `i20-check-anchor` · 20 December 2026 · start `43d276c7a`. I confirm [DEPEND](i20-depend-sign-anchor.md) `4ff023b29`. Prior exposure included the adaptive and grouped-component reviews. Before reading I flagged the normalization at the anchor, simultaneous sign failures, rare residues after conditioning and possible reliance on restrictions on the competitors.

The moment hypothesis is on the target. It gives an exponential label bound against mixtures of unrestricted visible unary and pairwise laws, including limits, at fixed whole-word TV below one. The cyclic example passes this test. It also admits a shorter proof from the product inequality, so it does not separate the criterion from all product comparisons. The unrestricted sign question remains open.

## Change the conditioning to the opposite corner

Use natural logs. After pins, write $Y$ for the remaining exterior, $`p_t(Y)`$ for the full triple row in translated coordinates with anchor zero, and $`u_t=\mathbb E p_t`$ for the coarse row. The conditional floor is $s$. Write $`\pi(t)=(-1)^{|t|}`$, $`\Delta=\sum_t\pi(t)\log p_t`$ and $`|\Delta|\ge d`$. Put $`b=111`$. Form $`R_t`$ by exponentiating just the six nonconstant proper terms of the log ratio to zero, as in the pin. Then

```math
p_0R_t=p_t\quad(t\ne b),\qquad p_0R_b=p_b e^\Delta .
```

The anchor-conditioned law $`\Lambda`$ weights the exterior by $`p_0/u_0`$. For the alternating log contrast $`B_a`$ of $`\mathbb E_\Lambda R_t`$, all denominators $`u_0`$ cancel. The only changed entry has negative parity. Consequently

```math
\Delta(u)=B_a+\log\mathbb E[e^\Delta\mid X_i=b,\ \text{pins}].
```

Here the opposite is in translated coordinates. With predicted sign $`\tau`$ also translated, let $e$ be its error before conditioning on that corner. The error afterwards is at most $`e/s`$. Replace wrong values of $`\Delta`$ by $`\tau d`$. Both old and new exponential values lie in $`[s^4,s^{-4}]`$. Their conditional means differ by at most $`s^{-5}e`$, so the log changes by at most $`s^{-9}e`$. This proves the stronger version of (2),

```math
\tau\Delta(u)\ge\tau B_a+d-s^{-9}e .
```

The error estimate is simultaneous for all anchors if ties are resolved once. For independent groups of the six coefficients under the anchor law, each group omitting at least one position, the log moments split into proper functions, so $`B_a=0`$. Replacing that joint law by the product of group marginals costs at most $`8s^{-24}`$ times TV in this alternating sum. Indeed recombination keeps each ratio in $`[s^{12},s^{-12}]`$ by the bounds on the three unary and three pair log coefficients. Pairwise independence of the groups would not suffice, as the pin's linked-sign example confirms.

## The shared mass pays for successful tests

For $r$ triples, let $`\eta`$ be the average disagreement of signs in two independent completions at fixed free probability $p$, keeping the tested triple free. Conditional on the number free, the mask is uniform including that triple. The average optimal sign error is nondecreasing with the free count by nested uniform sampling and the option to ignore extra observations. Given a posterior sign probability $u$, disagreement $`2u(1-u)`$ dominates this error. Since at least $`pr/3`$ triples are free with probability at least one half eventually, for every $`m\le pr/3`$ the mean majority error is at most $`2\eta`$.

Use the pin's success statistic $`F_m`$ for the existence of an anchor satisfying $`\tau B_a\ge-d+g`$, $`0\lt g\lt d`$. On success and $`e\le gs^9/2`$ the coarse row has contrast at least $`g/2`$ in magnitude and minimum mass at least $s$. The discarded probability is at most $`4\eta/(gs^9)`$ by Markov. In [the pinned inequality](i20-depend-pinning.md) `87f82b25a` take the same $`\mu=\min(P,Q)`$ at all masks, as in [the adaptive review](i20-check-adaptive.md) `b6a928229`. Writing $`a=\sum\mu`$, $`k=s(1-1/\cosh(g/4))/16`$, and $`b_m`$ for mean conditional total correlation per free site, one obtains

```math
a\log K\ge m\left[2k\left(\sum_x\mu(x)F_m(x)-4\eta/(gs^9)\right)-b_m\right]-2.
```

Indeed the geometric-mean bound on each conditional section costs only $`\sqrt K`$ before taking twice the log. The entropy of splitting off the shared mass and $`-a\log a`$ cost less than two together. This implies (3), including minimization over retained mass. No section is conditioned on success of a target-dependent choice of anchor.

If $`G_m`$ is the average conditional entropy of the free set per free triple, the chain rule gives $`b_m=(m-1)(G_m-G_{m-1})`$ for $`m\ge2`$ and $`b_1=0`$. Thus $`\sum b_m/m\le\log8`$. Uniform mean success tending to one on every fixed linear interval up to $`pr/3`$ gives $`\sum\mu F_m\ge a-o(1)`$. Taking the lower endpoint sufficiently small but linear ensures some scale with $`b_m\lt ka`$ for fixed positive lower bound on $a$. This forces $`\log K=\Omega(r)`$. Conversely for sublinear log count, averaging the displayed inequality divided by $m$ with harmonic weights from $A$ to $`pr/3`$, where $`1+\log K=o(A)`$ and $`A=o(r)`$, forces vanishing success probability under normalized shared mass. Since success already allows any anchor, cancellation is then necessary at every anchor with high probability.

## Cyclic groups, uniformly over pins

Use (4) of the pin. There are $`l^2`$ groups of $l$ triples for odd primes $l$, so $`r=l^3`$. For $`S_0=\sum_j jA_j`$ modulo $l$, only $`j=S_0`$ or $`2j=S_0`$ can have negative gate $`\sigma_j`$. The gate does not depend on its own letter. Changing a triple changes its own parity and at most four other gates, through its first bit alone. The global three column parities contribute only unary terms conditional on the exterior. Thus the full contrast is $`8\lambda\sigma_j`$ and the log range is bounded by $`10\lambda+6\theta`$. Mean disagreement is at most $`4/l`$ since each completion restores the unconditional law.

Fix any mask of size $`m\ge\alpha r`$ and any pin values. Discard tested groups with fewer than $`2l^{3/4}`$ free triples. They account for at most $`2l^{-1/4}/\alpha`$ of the tests. On each remaining group, even fixing the tested letter, the gate is negative with probability $`O(1/l)`$ uniformly. Here is a direct check.

1. Replace the group's gates by positive ones and remove the global tilt. The free first bits outside the test are independent fair bits by summing over the other two bits. At least $`l^{3/4}`$ distinct residues enter the free subset sum. At any nonzero frequency, multiplication permutes residues. At least half the selected residues are at circular distance at least $`l^{3/4}/8`$ from zero after multiplication. The characteristic modulus, a product of absolute cosines, is at most $`\exp(-c l^{1/4})`$ for some absolute positive $c$. Fourier inversion gives $`1/l+O(\exp(-c l^{1/4}))`$ for every residue, including any shift from pins.
2. Restoring the group's interaction costs density factor at most $`e^{8\lambda}`$ from the two possible exceptions. All other groups can retain their original local laws. Restoring the global tilt costs at most $`e^{6\theta}`$ further, independent of how many other gates fail. Thus the estimate holds even on rare pins and at the opposite corner. The same subset-sum argument gives every residue positive probability before tilts, so no gate in a retained group is constant over its free completions.

For the moment test I first compute the coarse row. With global tilt removed, at least $`\alpha l^2-1`$ other groups contain a free triple. In each such group, given all but one free triple, the vector of three column parity signs has an atom floor $`s_0\gt0`$ independent of the pins by the row bound with $`\theta=0`$. Thus the group's parity law contains a uniform draw with probability $`8s_0`$. Groups are independent. A single uniform draw makes the product parity uniform, so its TV from uniform is at most $`(1-8s_0)^{\alpha l^2-1}`$. Averaging the global tilt over this product therefore multiplies each local weight by $`(\cosh\theta)^3+o(1)`$ uniformly, including when the tested group is completely fixed.

Now make just the tested gate positive, leaving all other gates unchanged. Each coarse unnormalized entry changes by a relative $`O(1/l)`$ by the conditional residue estimate and bounded single-gate perturbation. Without the global factor, integrating the remaining exterior gives a row proportional to

```math
e^{\lambda\pi(t)}\,D(t_A),
```

where $D$ is a positive function of the first bit alone. Indeed the tested letter enters other gates only through that bit. Its contrast is exactly $`8\lambda`$. Thus the original coarse contrast is $`8\lambda+o(1)`$. At anchor zero the opposite-corner log expectation is also $`8\lambda+o(1)`$, by the same conditional residue bound. Subtracting gives $`B_{000}=o(1)`$ uniformly on retained tests. This proves the required success estimate directly. The parity refresh also explains the coefficient test in the pin. Under the anchor tilt the three parity signs approach independent biased signs independent of the local exterior. Once the tested gate is made positive, only the first unary coefficient has extra local randomness and the pair coefficients are fixed.

## Distinct product control

There is an independent conclusion without any corner moment calculation. Let $B$ be the independent product with one-triple weight proportional to $`e^{\lambda\pi(t)}`$. The pointwise density $`P/B`$ is bounded by $`\exp(8\lambda l^2+6\theta)`$ by the two gates per group, including normalization. By [the product inequality](i20-mix-order.md) `94e8cc516`, for any mixture of $K$ visible pairwise laws,

```math
1-\mathrm{TV}(P,Q)\le\mathcal A(P,Q)\le e^{4\lambda l^2+3\theta}\mathcal A(B,Q)\le e^{4\lambda l^2+3\theta-cr}\sqrt K,
```

where $`c=\min_t B_1(t)(1-1/\cosh(4\lambda))/16\gt0`$ and $`B_1`$ is one product row. This confirms exponential cost despite simultaneous exceptions. Sublinear log density distortion does not imply TV proximity. Indeed zero-position gates in the untilted independent groups have negative probability bounded below by a constant times $`1/l`$ each by the residue argument. By a binomial lower-tail bound, the probability of fewer than $`c' l`$ such exceptions is $`\exp(-\Omega(l))`$ for some $`c'\gt0`$, even after the bounded global tilt.

The earlier [grouped proposal test](i20-depend-sign-groups.md) `4db1c82a6` places restrictions on component statistics. No such restriction entered here. This verifies the target-only sufficient condition and cyclic application, with no general sign-drift conclusion.

[Python](i20-check-anchor.py) checks 208 exact anchor identities including 11 tested positions permitting both signs. It sums all other groups by parity convolution under explicit pins for primes 3, 5, 7 and 11 with $`\lambda=\theta=\log2`$. [Lean](i20-check-anchor.lean) checks reverse conditioning and the pointwise affinity transfer at trust zero with standard axioms. The parent checks passed. Probability estimates and asymptotics remain hand proofs.

```sh
python3.13 -B metrics/information-dec20/i20-check-anchor.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-anchor.lean)
```
