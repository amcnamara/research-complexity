# Symmetric erasure drift by a monotone reveal coupling

CHECK · `j20-check-bias` · 20 December 2026. **Confirmed** [COINS (1)](j20-coins-bias.md) at `a7b884f84`. Prior exposure comprised the title, ticket, [fixed table comparison](j20-check-smoothing.md) at `41aae7780` and [half-erasure panel review](j20-check-panel.md) at `68c9cff1a`. The review is retrospective. After reading the argument I registered the common-uniform coupling, independent redraw and slow-scale tests.

Use iid fair input signs $X$ and independent potential labels with fixed crossover $`0\lt q\lt1/2`$. Bob observes each label with probability $`p=p_n\to1/2`$ and a blank otherwise. Let $P$ be the input and observation law. The target $`Q=(1+f)P`$ on input and ternary report is simultaneously permutation invariant, $`|f|\le C`$, with nonnegative density and all proper report projections correct given the input. Score vanishing joint input-report TV, integrating out actual observations. Interactive protocols may use public and private coins with worst cost $`o(n)`$ bits and no free signaling by timing.

A sequence of such simulable targets with $`\liminf\mathrm{TV}(P,Q)\gt0`$ exists exactly when $`\sup_n n|p_n-1/2|\lt\infty`$. This decides existence. It does not classify every symmetric perturbation at bounded drift. The half-erasure argument alone cannot replace $p$ by a drifting value in the proper-projection constraints.

## Status factors and their limits

Write $`r=p/(1-p)`$, $B$ for blank count, $`h=(-1)^B f`$ and $`\rho=1-2q`$. At any blank the expected value of $h$ after replacing that blank by the potential label is $`h/r`$, by proper averaging in one site. Independent extensions compose by multiplying the factors. Below half this yields $`|h|\le Cr^B`$ and $`2\mathrm{TV}(P,Q)\le C(2p)^n`$ regardless of communication.

Take $`f=(-r)^B/(2\max(1,r^n))`$ at positive rows. Its density is bounded between half and three halves and each one-site mean perturbation vanishes. At a fixed pivot Alice sends her input sign. Bob copies all other observed letters and samples the pivot using its actual row multiplied by the three candidate densities. With exterior perturbation value $a$ at display, the normalization is $`(1-p)(1-ra)+p(1+a)=1`$. No label except the pivot input is needed beyond the observed word. This exact private scheme gives

```math
\mathrm{TV}(P,Q)=\tfrac14(2\min(p,1-p))^n.
```

The status factors normalized to unit maximum multiply across disjoint groups of extensions, as do their mean absolute values. The displayed distance has positive lower limit under bounded drift and converges to $`e^{-2|b|}/4`$ when $`n(p-1/2)\to b`$. Finitely many exceptional lengths can use the reference.

Above half, boundedness alone is insufficient. Indeed $`r^{-2}`$ lies between $`\rho^2`$ and one for large length, so choose $`\theta`$ with $`\cos^2\theta+\rho^2\sin^2\theta=r^{-2}`$. Use phase $`-1`$ at blank and $`e^{\mathrm i\theta w}/[r(\cos\theta+\mathrm i\rho x\sin\theta)]`$ at displayed sign $w$ with input $x$. These are unit phases with zero row means. Half the better real or imaginary part of their full product gives TV at least $`1/8`$. The following argument needs simulability.

## Uniform hidden shifts

Let $T$ be the two-by-three count table, extending $h$ by zero outside valid tables. The symmetry and reference positivity make it a function of the table alone. For every deterministic integer shift $A$ of norm $`o(\sqrt n)`$ preserving both margins,

```math
\mathbb E_P|h(T+A)-h(T)|=o(1).
```

Here are details of the uniformity check. Fix tapes and communicate both margins, increasing the leaf bound by a polynomial. Use the two positive-input nonblank cells as free coordinates and frequencies $`u\in[-\pi,\pi]^2`$. At a largest frequency $`u_j`$ split off fixed mass $`\beta\gt0`$ uniform on the two rows and columns blank and $j$. All drifting tables have a common floor eventually. Conditional on component positions and all other pairs, the selected sites are independent fair sign pairs. Their character, up to factors of absolute value one on separate parties, is the product of $`\cos\gamma(1+\mathrm i a b\tan\gamma)`$ or its conjugate, $`\gamma=|u_j|/4`$.

I checked [Beckner, Inequalities in Fourier Analysis, Lemmas 1 and 2, printed pp. 166 and 168](https://www1.cmc.edu/pages/faculty/MONeill/Math%20138/papers138/Beckner.pdf#page=9). The single-pair complex operator has norm one from exponent $`l=1+\tan^2\gamma`$ to its conjugate, and the product bound applies since $`1\lt l\le2`$ off zero. Thus on a rectangle of conditional probability $a$ with $k$ selected positions, Hölder costs $`a^{1/l}(\cos\gamma)^k`$. Summing over at most $`N=\exp(o(n))`$ leaves, dropping the extra conditioning by convexity and averaging the binomial count bounds the mean absolute conditional characteristic function by

```math
N^{\sin^2\gamma}(1-\beta+\beta\cos\gamma)^n\le \exp(-c n\|u\|^2).
```

This includes zero and the edges of the frequency square. The leaf loss is absorbed uniformly because $`\sin^2\gamma\le2(1-\cos\gamma)`$. Fourier inversion with the translation multiplier gives expected maximum cell-probability difference $`O(\|A\|_1 n^{-3/2})`$. Sum within distance $`K\sqrt n`$ of the mean in the two coordinates and bound both exterior masses in expectation by $`O(K^{-2})`$. This gives expected conditional TV tending to zero.

Given a blank the input is fair, and given a display it has mean $`\rho`$ times that sign. The score $`xy-\rho|y|/2`$ therefore loses at least $`\rho/2`$ in conditional expectation on each edit. Fix observations and tapes, then union bound over leaf reports before enforcing the leaf. Conditional independence and concentration exclude a positive edit fraction because reference and simulated average scores converge to the same mean up to vanishing error by domination and TV. Disclose old and new letters, positions and corresponding inputs up to a deterministic sublinear threshold with vanishing overflow. This costs sublinear worst bits by subset enumeration. Conditional on the enlarged transcript and margins, the simulated table is the original plus a known shift except on overflow. Hence its distribution, then the target, is smooth under the same hidden translations. Reference smoothness and the bound on $f$ give the displayed estimate by comparing the two translated densities. Blank parity is unchanged.

For shifts preserving only total count the **reference law** is still smooth. The count law after appending a fixed cell $i$ to $`n-1`$ draws has likelihood ratio $`T_i/(nP_i)`$ relative to the usual count law, with first mean absolute discrepancy $`O(n^{-1/2})`$ uniformly by the atom floor. Two such appended laws are translates by one move. Triangle inequality handles $`o(\sqrt n)`$ moves. This statement alone gives no smoothness of the function $h$.

## Monotone coupling and a redraw

Take $`\delta=p-1/2\gt0`$ along a subsequence with $`n\delta\to\infty`$. Put

```math
L=\min(n\delta,1/\delta),\qquad s=\lfloor\delta^{-1/2}L^{1/4}\rfloor,\qquad m=\lfloor\delta^{-1}L^{1/4}\rfloor .
```

Then $`s/\sqrt n,s\delta,m/n,\sqrt m/s`$ vanish and $`m\delta`$ diverges, even at arbitrarily slow growth of $L$.

For $`0\le t\le s`$ add $t$ reveals to blanks on either the positive or the negative input row. Denote the two increments by $`P(t,U),N(t,V)`$ where the displayed positive counts have laws $`\mathrm{Bin}(t,1-q),\mathrm{Bin}(t,q)`$. Each update changes $h$ by $`o(1)`$ in second norm uniformly. Indeed the new second moment agrees up to $`o(1)`$ by total-preserving reference translations independent of the original table. The conditional first moment given the original table is $`r^{-t}h(T)`$ except at insufficient blanks of negligible probability, and $`r^{-t}\to1`$ uniformly.

Couple the two counts using **the same** independent uniforms for their Bernoulli trials. Thus $`D_t=U-V\sim\mathrm{Bin}(t,\rho)`$. Let $`E(j)`$ move $j$ displays from negative to positive in the positive input row. The tables $`T+P(t,U)`$ and $`T+E(D_t)+N(t,V)`$ have equal margins. Fix both counts, translate the reference to the first table and apply hidden smoothness. To compare the second table to $`T+E(D_t)`$, undo the reference translation by $`E(D_t)`$ at each fixed pair of counts before averaging, then use the negative-row update. This preserves the needed marginal even though the counts are dependent. Triangle inequality proves $`\mathbb E|h(T+E(D_t))-h(T)|=o(1)`$.

Let $`a_t(T)=\mathbb E h(T+E(D_t))`$ over the independent walk alone and $`g=s^{-1}\sum_{t=0}^{s-1}a_t`$. The Bernoulli recurrence telescopes exactly,

```math
s\rho\big(g(T+E(1))-g(T)\big)=a_s(T)-a_0(T).
```

So $g$ approximates $h$ in first mean and has translation increment bounded by $`2C/(\rho s)`$ on the full lattice.

Given the input and reveal set select the first $m$ positive-input displays. On success condition also on all other displayed labels. Draw an independent copy of the selected labels to produce $`T'`$. On failure, of vanishing probability, keep the original. Both tables have the reference law. Their change is $`E(j)`$ with $`\mathbb E|j|\le\sqrt{2m}`$, hence $`\mathbb E|h(T)-h(T')|=o(1)`$ by the smoothing bound and approximation. Yet the conditional mean on success is $`r^{-m}h(T_0)`$ where $`T_0`$ blanks the selected sites. Therefore

```math
\mathbb E h(T)^2\le C\,\mathbb E|h(T)-h(T')|+C^2r^{-2m}+o(1)=o(1).
```

This implies vanishing TV. Any unbounded absolute drift admits a subsequence diverging on one side, precluding a positive lower limit.

[Python](j20-check-bias.py) checks 3,279 coupled paths, 180 exact averaged walk translations and 3,888 conditional pivot rows with both directions of drift. [Lean](j20-check-bias.lean) checks the walk telescoping, redraw variance identity and pivot normalization at trust zero with standard axioms. The parent checks replayed, including six Lean declarations. Archive comparisons covered Beckner, drifted walks and blank extension. The probability and limiting arguments are handwritten. Neither an asymmetric extension nor priority is assessed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-bias.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-bias.lean)
```
