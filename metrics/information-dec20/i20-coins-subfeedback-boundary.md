# Scope of sublinear feedback removal

**COINS · i20-coins-subfeedback · 20 December 2026 · partial handback.** The general comparison remains open. For a fixed iid prior, Alice knows the input, Bob has the finite product observation, and they have private coins and an independent uniform seed. Bob sends one initial word of sublinear worst length. Alice replies in one fixed-length message, then Bob emits one reusable report. Test TV of the input-report pair to the iid target. At limiting upper bounds on forward wire and seed, one-way protocols are a special case. The reverse implication now holds under several distinct hypotheses.

- At minimum wire use [TIMING (8)](i20-timing-side-seed.md#sublinear-feedback-at-minimum-forward-rate), `0c991430b`. At other budgets, guessing feedback preserves the exponent but the [general zero-exponent comparison](i20-coins-zeroexponent.md), `5891178ce`, does not justify vanishing error.
- [Observation counts](i20-coins-subfeedback.md), `1b861fcba`, suffice to decide the type question. Even uniformly over all input words, Bob can be given a new observation whose counts Alice knows. This requires and suffices in the worst example to spend a number of bits growing faster than $`\sqrt n`$ for that stronger interface. An arbitrarily slowly diverging factor suffices.
- [Mask-only feedback](i20-coins-subfeedback-mask.md), `9f1465225`, for erasures needs no additional asymptotic budget when the information about positions beyond the count and seed is $`o(\log n)`$. The rare-family construction there defeats a direct extension by disclosing a sublinear number of predetermined input positions.
- [State-dependent feedback](i20-coins-subfeedback-state.md), `cd1bc5179`, may depend on arbitrary observed values under a small posterior width condition. This uses the iid prior. The refinement below identifies the scale at which a particular estimate in that simulation can fail. It does not bound the optimal performance of other simulations.

Each conversion pays for all transmitted fields including any feedback index Alice now sends, and has no extra seed. The following results make the last two distinctions concrete even with a **single deterministic bit** of feedback.

## Posterior width below the square root

In the [state argument (2)–(5)](i20-coins-subfeedback-state.md#a-bound-for-posterior-increments), let $`a=w/\sqrt n\to0`$ where $w$ bounds the posterior width uniformly over restrictions, seeds and common labels. It suffices to assume that the log of the feedback alphabet size is $`o(\log(1/a))`$. This includes every bounded alphabet. Use

```math
m=\lceil n a^{1/3}\rceil,\qquad N=\lceil a^{-1/6}\rceil,\qquad k=\lfloor c\ln(1/a)\rfloor .
```

Here $m$ is the number of earlier simulated observations per round, $N$ bounds the number of rounds and $k$ is the expansion cutoff. Since $`w\ge1`$, we have $`a\ge n^{-1/2}`$. Therefore $`Nm=O(n a^{1/6})=o(n)`$. The right side of the state bound (3) is at most

```math
2^{2/9}\rho^{-2k} a^{1/9}=O(a^{1/18})
```

for $`2c\ln(1/\rho)\lt1/18`$. At fixed final sampling probability $`\delta\gt0`$, the other two terms in (4) are $`O_\delta(a^{1/6})`$ and $`O_\delta(a^{c\ln(1/r)})`$ with $`0\lt r\lt1`$. Thus their sum times the alphabet size still vanishes. The same final conditioning and diagonal choice of $`\delta`$ prove the result.

## A count that defeats the conditional estimate

Take uniform binary inputs and independent observations through crossover $`1/4`$. Let $`m=\lceil\sqrt n\rceil,\ \theta=2\pi/m`$. The feedback is

```math
F=\mathrm{sign}\,H,\qquad H=\cos\left(\theta\sum_{i=1}^n Y_i\right)
```

with either fixed convention for ties. A counter modulo $m$ suffices. The count simulation applies directly.

Consider instead the [last pilot estimate](i20-coins-subfeedback-state.md#a-final-set-of-actual-input-letters). Fix the input, any earlier simulated positions $J$ and their values, and any final pilot set $T$ disjoint from $J$. Assume $`|J|+|T|=o(n)`$. The remaining ideal observations are independent through the specified rows. This description covers adaptive choices based on the previously simulated letters, the input and independent coins, with no access to untouched observation noise. Write $R$ for the remaining positions outside both sets. All expectations below condition on these fixed data. The estimate in question is TV between the ideal conditional law of $`(F,Y_R)`$ and the product of its conditional marginals.

For $`j=1,2`$, each untouched letter has characteristic function at $`j\theta`$ of modulus $`b_j=(1-\tfrac34\sin^2(j\pi/m))^{1/2}`$, for either input value. With $`l=n-|J|`$ we get

```math
|\mathbb E H|\le b_1^l,\qquad \mathbb E (FH)=\mathbb E|H|\ge\mathbb E H^2\ge(1-b_2^l)/2,\qquad b_j^l\longrightarrow \exp(-3 j^2\pi^2/8).
```

Use the same cosine with each unknown $`Y_i`$ on $T$ replaced by its conditional mean to define $`\widehat H`$, a function of $`Y_R`$ under the fixed data. By the Lipschitz bound for cosine and the sum of conditional variances,

```math
\mathbb E|\widehat H-H|\le\theta\sqrt{3|T|/16}=o(1).
```

Testing with $`F\widehat H`$, of absolute value at most one, proves that the conditional TV is at least

```math
\tfrac12\left(\tfrac{1-b_2^l}{2}-b_1^l-2\theta\sqrt{3|T|/16}\right).
```

Its lower limit exceeds $0.23$. The estimate also survives first allowing sufficiently small fixed $`|T|/n`$ and then sending that fraction to zero. A simulation drawing the feedback independently of the untouched observations cannot pass this **conditional** comparison. Pilot choices are not scored in the actual task. The [count construction](i20-coins-subfeedback.md#making-the-change-without-knowing-the-input) hides its random positions by averaging and attains vanishing TV on the scored variables. Thus a failure at the square-root state scale gives no general converse.

## Reopening condition

A sufficient positive step would simulate the law of the input, feedback and a replacement observation at sublinear forward cost for arbitrary feedback kernels, allowing the pilot choices to be hidden. Another route would replace the whole protocol, preserving only the input-report marginal. For a separation one must produce a finite iid experiment at the same budgets and rule out every one-way redesign at vanishing error. Such a separation would also separate zero exponent from vanishing TV, by guessing the initial word. Neither obstruction to a particular simulation method here rules out a one-way redesign.

## Verification

[Python](i20-coins-subfeedback-boundary.py) computes the conditional TV by exact cyclic convolution at lengths 256, 1,024 and 4,096 for nine choices at each length. At 4,096 the smallest value tested exceeds $0.41$. It compares the bounds numerically. [Lean](i20-coins-subfeedback-boundary.lean) checks the signed test inequality `PilotBoundary.lower` with `propext`, `Classical.choice` and `Quot.sound`. The probability and limiting arguments are handwritten. Independent review and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-subfeedback-boundary.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-subfeedback-boundary.lean)
```
