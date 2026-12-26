# Local contrast at one fixed setting

MIX · cr-single-setting · external test · candidate

Take [Elgendy and Chan, Section II, (3)–(4)](https://arxiv.org/pdf/1704.03886v2#page=3), [journal record](https://doi.org/10.1109/TCI.2017.2781185), with one jot per illumination parameter and independent counts conditional on a stationary scene. Use eight jots at known baseline $`\lambda`$, each with a shift $`\alpha V_i`$. Choose the vector $V$ once from law $A$ or $B$ of [the eight-stream comparison](blocks.md), then take $m$ frames at fixed exposure. The task is **testing the law of the scene**. There is no pooling, steering, calibration channel or change to the scene. The risk is average over the specified random scene in each hypothesis, with equal prior weights for the two hypotheses.

Use the common integer $`b=1+\lfloor\lambda\rfloor`$ on every frame. This borrows the rounding rule of [Proposition 5, (16)](https://arxiv.org/pdf/1704.03886v2#page=5), applied to the known baseline. Let $`\mathrm{TV}_{\rm bit}`$ and $`\mathrm{TV}_{\rm count}`$ denote total variation between records for the two laws with either threshold bits or all counts. For $`m\ge4`$, $`\lambda`$ sufficiently large, $`\alpha\gt0`$ and $`\rho=m\alpha^2/\lambda`$ at most a sufficiently small absolute constant,

```math
                 c\rho^2\le\mathrm{TV}_{\rm bit}
                \le\mathrm{TV}_{\rm count}\le C\rho^2.                \qquad (10)
```

The gain in optimal success over guessing is half the corresponding distance. Thus even the **bit** retains this order of local testing advantage. The upper bound follows directly from (1), and only one of the eight jots is needed for the lower bound.

## A bounded witness in four groups

Write $`p(z)=\Pr\{\mathrm{Pois}(z)\ge b\}`$ and $`p_0=p(\lambda)`$. For $`|z-\lambda|\le\sqrt\lambda`$,

```math
 p'(z)=e^{-z}\frac{z^{b-1}}{(b-1)!}\asymp\lambda^{-1/2},\qquad
 p''(z)=p'(z)((b-1)/z-1)=O(1/\lambda).
```

Indeed Stirling at $`k=b-1`$ gives a central mass of order $`1/\sqrt k`$, and the log ratio at $z$ versus $k$ is $`k\log(z/k)-(z-k)=O(1)`$ throughout the interval. Integration on each half puts $`p_0`$ in a fixed compact subinterval of $`(0,1)`$.

At the first jot make four disjoint groups of $`s=\lfloor m/4\rfloor`$ frames. In each group take the indicator of at least $`j=1+\lfloor(s-1)p_0\rfloor`$ ones. With $`F(u)=\Pr\{\mathrm{Bin}(s,u)\ge j\}`$,

```math
                  F'(u)=s\Pr\{\mathrm{Bin}(s-1,u)=j-1\}.
```

On $`|u-p_0|\le c_0/\sqrt s`$ for small fixed $`c_0`$, this is comparable to $`\sqrt s`$. At $`p_0`$ use Stirling for a binomial atom within one of its mean. The logarithmic derivative of the atom is $`((j-1)-(s-1)u)/(u(1-u))=O(\sqrt s)`$ on the interval, so its ratio stays bounded above and below and $`|F''|=O(s)`$. The bounded small sizes satisfy the same estimates directly, including $`F(u)=u`$ for $`s=1`$.

For $`v=V_1`$ with $`|v|\le2`$, small $`\rho`$ ensures that both arguments stay inside the above intervals. Since $`s\asymp m`$, Taylor expansion gives

```math
 F(p(\lambda+\alpha v))-F(p_0)=a v+O(\rho),\qquad
 a=\alpha F'(p_0)p'(\lambda)\asymp\sqrt\rho.
```

Subtract $`F(p_0)`$ from each group indicator and multiply the four centered values. This statistic has absolute value at most one. Conditional independence given the **persistent** scene makes the conditional mean the fourth power of the last display's left side. Its expectation under $A$ minus that under $B$ is

```math
            a^4(4-1)+O(\rho^{5/2})\gtrsim\rho^2.
```

The difference of expectations is at most twice the total variation. This proves (10). Replacing the scene by an independent redraw each frame would break the fourth-power calculation.

## What this comparison can predict

* For an isolated stationary jot with **unknown** mean $`u\in[0,A]`$, absolute error $`1/A`$ and uniform success $`2/3`$, the [scalar comparison (10)](../cr-fixed-sensor/stationary.md) at `601ed49db6e15160d7b17e94aabb261c13238d3d` gives $`\exp(A+o(A))`$ worst expected exposures even optimizing over the single threshold. It uses widely separated regimes near zero or near $A$. Here the known baseline is always local to the unknown means. The objective only tests two mixture laws. Neither claim assumes the other.
* [Elgendy and Chan, Propositions 3–5](https://arxiv.org/pdf/1704.03886v2#page=5) concern a scalar signal-to-noise criterion. [Dvir, Torem, Gupta and Schechner, (24)–(25)](https://arxiv.org/pdf/2601.07599#page=4) exhibit the fixed-bin saturation penalty in a variance bound. Neither scalar analysis gives (10) for these dependent coordinates. The [prescribed-density window](../cr-photon-prior/thresholds.md#one-bit-suffices-at-the-calibrated-threshold) at `6dfde4f664b55652568079dd60abc664bc1421e7` likewise suggests calibrating within order $`\sqrt\lambda`$ but uses a support loss and random designs.
* For the oscillator, [the exchange argument](large.md#dominating-an-adaptive-comparison-by-fixed-observations) already gives the simulator **full counts** near its chosen baseline. Its contraction bound applies before the simulator forms the requested bits. It would be invalid to invoke (10) to claim a matching oscillator upper bound. Simulating an adaptive record from two independently observed blocks with all other parameters supplied for free gives only one direction. Actual measurements have two pools covering the population, charge the duration, and reveal neither the latent layout nor the other site parameters.
