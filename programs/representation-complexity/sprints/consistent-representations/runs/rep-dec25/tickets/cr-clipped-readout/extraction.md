# Checking the passage to one rotation table

RANK · `cr-clipped-readout` · 26 December 2026 UTC · retrospective hand audit

This checks [sign (4)](../cr-one-scalar/sign.md#a-smaller-unresolved-test) and its prerequisites at `df3d8cad01933a853e6ec470a04a2b2ced04c849`. I worked on that source. This is neither an independent review nor a verification of its other conclusions. I find the extraction consistent, with the quantitative substitution below. It is **necessary** for the proposed word scalar. Realizing it for one table alone gives no construction on words.

## The insertion budget

Use the ten [fixed letters](../cr-one-scalar/windows.md#a-fixed-stationary-instrument) in memory dimension ten, $`d=4`$, $`D=5`$. Summing the eight active Choi matrices costs at most $`1/(8D)`$ in operator norm by the sum of raw squared Kraus norms and the stated choice of $`\gamma`$. The separator consumes half the depolarizing map, leaving $`I/(4D)`$ at the Choi level before the active letters, so the completion is positive. The unobserved map is depolarizing also after visible erasure. A pair of signs adds the requested signed digit times one half after halving the buffer. Input cycles per row and buffer cycles per digit restore the orientation. The least significant digit is loaded first, so the final coefficients are the desired truncated and saturated binary fractions.

With [the prescribed parameters](cuts.md#the-prescribed-table), let $J$ count trials separated by one unobserved gap in the count experiment. Use the entire observed exterior including gaps when restricting a scalar. The trial length $L_0$ and probability prefactor obey

```math
 L_0=3+(T+2)(2+81b)\le s_N/100,\qquad
 \rho=r_N^{L_0}\gamma^{2(L_0-2)}/4\ge N^{-1/50}
```

eventually. Indeed $`L_0\log(1/r_N)\le(\log N)/100`$ and $`L_0|\log\gamma|=o(\log N)`$. The little-oh length hypothesis in [windows](../cr-one-scalar/windows.md#simultaneous-empirical-control) does **not** hold at this precision. Use the explicit replacement in [screen](../cr-one-scalar/screen.md#the-test). Here are the needed estimates.

There are at most $`10^{L_0}=N^{o(1)}`$ programs, and $`J=N^{1-o(1)}`$. The free gaps give independence of the trials for the target counts. Chebyshev at tolerance $`t=N^{-1/5}`$ in relative frequency (count divided by $J$) and a union bound give failure probability $`N^{-3/5+o(1)}`$. Omitting the inserted trial changes each frequency by at most $`1/J\lt t`$. Use the same accepted exteriors at tolerance $`2t`$ for every insertion. An accepted word contributes at most $`J(p_w+3t)`$ times to the insertion sum for program $w$ with target marginal $`p_w`$. A word passing all global tests contributes at least $`J(p_w-t)`$ times there. Both counts refer to summing over the possible deleted trial. The two separators give $`P(z,w)=P_{-j}(z)p_w`$ at each trial $j$ and exterior $z$.

For a normalized proposal $`Q=f^2`$ define $`F=f(z,w)/\sqrt{\rho P_{-j}(z)}`$ on accepted positive-mass exteriors, with measure $`P_{-j}(z)/J`$. The upper count applied to $Q$ bounds the integral of $`F^2`$ by $`p_w/\rho+3t/\rho`$, even at target zeros. Put $`s=\sin h`$. Matrix rounding perturbs the final norm by $`O_T(2^{-b})`$, so the center has $`p_w/\rho=O_T(2^{-2b})`$ and every displaced word has $`p_w/\rho=s^2(1+o(1))`$ uniformly. In particular

```math
     (2^{-2b}+3t/\rho)/s^2
       \le (2^{-2b}+3N^{-9/50})/s^2=o(1).
```

For the displaced programs apply the lower count to $`\min(P,Q)`$. Dividing by $`p_w`$ costs relative count error $`t/p_w=o(1)`$ and leaves at least $`1-\mathrm{TV}(P,Q)-o(1)`$ overlap. Thus $`X=F/s`$ has integrated second moment at most $`1+o(1)`$ at displacement and $`o(1)`$ at center, and displaced clip at least $`0.99-o(1)`$. The lower bound uses the uniform multiplicative comparison of $`X^2`$ with $`Q/P`$ there. This is an insertion argument under the full law. Conditioning a TV estimate on a single rare event would not justify it.

## Width and the rescaled residual

The proposal is one real chronological scalar with all physical bonds at most $W$, enlarged to at least $`\lceil\log N\rceil`$. For a fixed trial each prefix of the rotation slots is a physical interval. Its functions of the other rotations, probe and exterior have span dimension at most $`R_0=W^2`$ from the two boundaries, also after the exterior scaling. For $`K=(2R_0)^{20}`$, the [representative construction](../cr-one-scalar/windows.md#rank-before-observations) first removes trials of integrated independent-input energy above $K$. The average is at most two by the uniform insertion bound. At each step a good representative has bad extensions of Haar probability at most $`1/K`$ by its defining next-energy threshold. At most $`R_0`$ representatives are tested in a step. The resulting failure probability including discarded trials is at most $`(3+TR_0)/K`$. The failure rule is based only on the trial and the rotation labels. Each endpoint experiment averaged over the independent Haar probe frame has the independent rotation marginal, so the lost clip is $`o(1)`$.

The choice of bases and bounded coefficients is made before the probe and direction. Maximum volume bounds each substitution coefficient by one. A bad step gives a zero transition. One obtains $`F=a^\top B`$ on success, zero on failure, with column norm at most $`R_0^{T+1}`$ on **all labels**, and integrated $`\|a\|^2\le R_0 K^{T+2}`$ per retained trial, averaging over exterior and probe. Use the convention of zeroing all unused labels. The same transitions work at both endpoints.

Here is my check of the delicate scaling in [the regression](../cr-one-scalar/segments.md#fitting-a-linear-response-before-quantizing). Write $`l=(2R_0)^{100(T+2)}`$, $`\lambda=l^{-120}`$, $`C(v)=\mathbb E_v BB^\top`$, $`J_0=(C+\lambda I)^{-1}`$, $`Z=\lambda I-\lambda^2 J_0`$. The [harmonic bound](../cr-one-scalar/response.md#smoothing-conditional-moments) has degree dimensions of order $`(j+1)^3`$ on the four-sphere. For the exact covariance series, the first three circle derivatives past degree $l$ have norm bounded by

```math
 R_0^{1+2T}\sum_{j\gt l}(2j+1)j^3
          \left(\binom{j+4}4-\binom{j+2}4\right)^{(1-T)/2}
         \le l^{-10000}.
```

Indeed each of the $T$ Haar updates costs $`R_0^2`$ times inverse square root of the harmonic dimension by Bessel, point evaluation costs its square root, and a circle restriction has at most $`2j+1`$ Fourier coefficients of frequencies at most $j$. Thus use the exact smooth version with derivatives through third order bounded by $`l^6`$. Null sets before selecting this version cost zero after frame integration.

To select good frames use the positive truncation (add $`l^{-9000}I`$) **only for derivative bounds**. Along each circle entries of the corresponding $Z$ are rational trigonometric functions with nonzero denominators and degrees below $`l^4`$ by the adjugate formula. For the first two derivatives use $`l^6`$ as a degree bound. An entry takes values of magnitude at most $`\lambda`$. Split into monotonicity intervals at derivative zeros. The fraction with first derivative above $`l^{-85}`$ in magnitude is $`O(l^6\lambda l^{85})`$. To bound the second derivative on the remaining set, split the first derivative into monotonicity intervals and restrict its values to $`[-l^{-85},l^{-85}]`$ on each. This gives fraction $`O(l^6 l^{-85} l^{53})`$ above $`l^{-53}`$. Constants on intervals cause no issue. Haar invariance puts a random frame at a uniform angle. Take the union over entries and coordinate directions and normalized pair sums, then polarize. Replacing the truncation by $C$ costs $`o(l^{-100})`$ in the second derivative of $Z$ by the inverse difference identity and the tail bound, each inverse costing $`l^{120}`$. Thus outside measure $`o(1)`$ one has $`\|Z''\|\le l^{-50}`$ for every direction. Also exclude $`\|a\|\gt l^2`$ by its integrated bound. These exclusions are independent of the direction.

At a retained frame put $`v=J_0 C'a`$ at the center. Then $`\|v\|\le l^{162}`$ and $`A=v^\top B`$ is a train with the required polylogarithmic width and full sup. Set the row to zero on the excluded set. To see why the exact version matters, average the quadratic forms of $`C(y(\pm h))`$ at $`a/s\mp v`$, with $`y(t)`$ the unit-speed great circle from the center. The result is

```math
 \frac{a^\top C a}{s^2}
    +a^\top(C''/2-C'J_0C')a-\lambda\|v\|^2
    +O(h l^{400}).
```

This follows by Taylor, $`h/s=1+O(h^2)`$, and $`(C+\lambda I)v=C'a`$. Twice differentiating gives $`Z''=2\lambda^2 J_0(C''/2-C'J_0C')J_0`$. Therefore the middle form is at most $`l^{-50}(\|a\|^2+\lambda^{-2}\|C\|a^\top C a)`$. Since $`s^{-2}`$ dominates all fixed powers of $l$, and both forms being averaged are nonnegative, the plus residual squared is bounded after integration by four times the center energy of $X$ plus $`o(1)`$. No harmonic truncation error was divided by $`s^2`$. This gives vanishing mean squared difference from $X$ on retained successes. Since $A$ vanishes on failures and exclusions, its displaced second moment is at most $`1+o(1)`$ and its displaced clip averages at least $`0.99-o(1)`$ by the 2-Lipschitz bound.

## Selecting a common table

For every fixed trial, exterior, probe and direction, the center and displaced second moments of $A$ differ by $`o(1)`$ uniformly. One can now use just [three consecutive blocks](cuts.md#conditioning-and-harmonic-estimate) on $`A^2`$, with middle rank at most $`R_0^4`$ and polylogarithmic full sup. At center the linear form in the independent direction $`u\in S^3`$ has coefficients independent of $u$. For fixed coefficients the expected clip is a concave function of the conditional mean square, since after rotation the output is twice its root mean square times the first coordinate of $u$. Pad the subprobability space by zero. Jensen and the integrated center second moment bound the mean center clip by

```math
   1-\int_{-1/2}^{1/2}(1-4t^2)\frac{2\sqrt{1-t^2}}{\pi}\,dt+o(1)
    =1-\frac{3\sqrt 3}{4\pi}+o(1).
```

Substitute $`t=\sin\theta`$. Discarding tuples with displaced second moment above ten costs at most $`0.10+o(1)`$ in mean gap. The remaining integral is at least $`3\sqrt3/(4\pi)-0.11-o(1)\gt0.30`$ eventually. Hence at least one fixed tuple has the claimed strict gap, displaced second moment at most ten and center second moment at most ten plus a vanishing error. Only this last selection fixes the direction and the one table. There is no phase restriction, no extra output and no measurement of a hidden variable in the conclusion.
