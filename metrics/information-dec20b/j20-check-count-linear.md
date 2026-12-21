# Interpolating the signed correlation across all pair totals

CHECK · `j20-check-count-linear` · 21 December 2026 UTC. I confirm [VALUE (1)–(3)](j20-value-count-linear.md) `c1a98c373`. Prior exposure was [CHECK (A)](j20-check-linear-support.md) `28b3a8adf`, related split arguments and the board summary. I predicted that a mask argument within orientation sections would charge each label uniformly. I tested the two-disagreement sections, arbitrary changes of section probabilities, and adaptive observations. My independent proof interpolates the final scalar after combining all sections.

## Observation law

Under the uniform law $U$, record consecutive pair totals and the leftover bit, if any, as $W$. For fixed $W$ there are $M$ mixed pairs and independent uniform orientations $x$ giving their first bits in order. Put $`k=\lfloor n/100\rfloor`$, $`h=k+1`$. When $`M\ge\max(n/8,h+3)`$, use the sign $`\chi`$ from the parent, the product of the parity sign of the first $h$ orientations and the signs $`(-1)^{xyz}`$ for the next $`m=\lfloor(M-h)/3\rfloor`$ disjoint triples. Else put $`\chi=0`$. Then $`P=U(1+\chi/2)`$ has ratio in $`[1/2,3/2]`$.

On each active section, fix any reader's tape and transcript with at most $k$ distinct sites exposed. The first untouched pair among the $h$ guard pairs depends only on the transcript and $W$. Swapping its orientation preserves every answer and hence the requests, and negates the sign. This fixed-point-free involution gives exact agreement even with $W$, hence also with the total. Independent fresh records preserve agreement by conditioning on all past requests and outcomes. The sampler keeps all but the first guard orientation on each active section of a fair word. The two possible assignments to that guard have conditional probabilities $`3/4`$ and $`1/4`$ according to their sign. Two more fair bits suffice. The sign and active test need a constant number of linear scans.

For large $n$, $`m\ge n/32`$ on every active section since $`m\ge(n/8-n/100-1)/3-1`$. The inactive mass $b$ under either law decays exponentially by a binomial tail with $`\lfloor n/2\rfloor`$ trials of probability one half.

## A complex boundary test

For a positive visible quadratic component $q$ put

```math
 G(z)=\sum_w\chi(w)q(w)^{1-z/2}U(w)^{z/2}.
```

Use real logarithms in the exponents. The finite sum is entire and bounded by one on the closed unit strip by Hölder, including the left endpoint. First work conditionally on any active $W$, writing $`G_W`$ for the analogous sum using conditional probabilities. The uniform conditional law is uniform on the orientations. The proposal remains quadratic since every mixed pair substitutes $`(x,1-x)`$, all other bits are fixed, and a square of one bit reduces to that bit.

Take $`\mathrm{Re}\,z=1`$. Square the complex sum before taking its modulus. In particular, both factors have the **same** exponent. Group pairs by orientation difference mask $s$. If the two independent conditional proposal draws give this mask with probability $`p_s`$, the first-draw law conditional on it is proportional to the product of the two proposal weights. Crossing quadratic interactions cancel in sign coordinates. Thus it factors over unchanged and changed coordinates with densities $`a_s,b_s`$ relative to their uniform measures. The conditional uniform pair assigns independent uniform mass to the mask and the first orientation. Consequently

```math
 G_W(z)^2=\sum_s p_s^{1-z/2} 2^{-Mz/2}\,\mathbb E_{\rm unif}\!\left[D_s(x)a_s(x_L)^{1-z/2}b_s(x_R)^{1-z/2}\right],
```

where $`D_s(x)=\chi(x)\chi(x\oplus s)`$. Both powered densities have unit quadratic mean on their respective sides, even if the original component concentrates heavily within the section.

The guard factor is constant. A triple with zero or three flips is confined to one side. One flip leaves the product of the unchanged bits in the sign exponent. For two flips with unchanged bit $x$ the sign is $`(-1)^x(-1)^{x(y+z')}`$ with changed bits $`y,z'`$. Up to row signs its two rows on the four equally likely columns are

```math
 (1,1,1,1),\qquad (1,-1,-1,1).
```

Under probability normalization these rows are orthonormal. Averaging the squared outputs over the two rows therefore costs a factor at most $`1/2`$ by Bessel's inequality. The triples act on disjoint coordinates, so the full operator is a tensor product up to unitary sign multipliers. Unused coordinates contribute averaging or constant extension of norm one. With $`r(s)`$ triples having two flips, Cauchy gives inner modulus at most $`2^{-r(s)/2}`$, including complex phases. Hence

```math
 |G_W(z)|^2\le\sum_s\sqrt{p_s\,2^{-M}2^{-r(s)}}\le\left(\mathbb E_{s\ {\rm uniform}}2^{-r(s)}\right)^{1/2}=(13/16)^{m/2}.
```

The last expectation uses independent triple masks under **uniform** sampling, with exactly three out of eight giving attenuation by one half. It requires no independence for the proposal masks.

The right boundary bound on a section is therefore $`(13/16)^{m/4}`$. Interpolating the scalar $`G_W`$ at $`2\tau`$ gives (2). For the global proof, sum the right boundary bounds first with weights $`\sqrt{q(W)U(W)}`$. These weights sum to at most one, even if the proposal concentrates on atypical totals. Since the sign vanishes on inactive sections, the right boundary bound for $G$ is $`(13/16)^{n/128}`$. Hadamard's three-lines theorem now gives

```math
 |G(2\tau)|\le(13/16)^{n\tau/64},\qquad 0\le\tau\le 1/2 .
```

This uses the scalar strip argument behind [Tao, 247A notes 2, Theorem 1.1](https://www.math.ucla.edu/~tao/247a.1.06f/notes2.pdf#page=1). The operator interpolation in the parent gives the same exponents since the endpoints are $`1\to\infty`$ and $`2\to2`$ with interpolation weight $`2\tau`$. The observation construction and quadratic split are additional hypotheses.

## Whole-word error

Let $A$ denote positive sign, necessarily active. For $`0\lt\tau\le1/2`$, the tilted mass of $A$ for one component is at most $`(1+|G(2\tau)|)/2`$, by $`2\mathbf1_A=\mathbf1_{\rm active}+\chi`$ and Hölder. Each limiting component inherits this real inequality by finite-dimensional continuity, with no division on a null slice. On $A$ bound the overlap integrand by $`P^\tau Q^{1-\tau}`$, expand the mixture using subadditivity of the fractional power, and use $`\sum_i\pi_i^{1-\tau}\le K^\tau`$. On the complement charge all true mass. This gives

```math
 1-\mathrm{TV}(P,Q)\le b+\frac{1-b}{4}+(3K/2)^\tau\frac{1+(13/16)^{n\tau/64}}2 .
```

In particular (3) holds. At $`\ln K=o(n)`$ take $`\tau=(n(1+\ln K))^{-1/2}`$. The last term tends to one half. Uniform itself has error $`(1-b)/4`$, so the limiting best error is $`1/4`$. At $`\ln K\le n/16384`$ take $`\tau=1024/n`$ for large $n$. The prefactor has limsup at most $`e^{1/16}\lt9/8`$, and $`(13/16)^{16}\lt1/16`$. With $`b\le1/64`$ the displayed right side is below $`7/8`$. Thus the required label count at TV $`1/8`$ is exponential, corresponding to linear fixed address bits. Point masses give the upper bound in closure.

This failure of identification uses one total and up to the stated number of visible sites per word. It allows arbitrary strengths and graphs, private randomization and exact parameters in the competing components. Extra hidden sites or more observations of the same word would change the test. No conclusion on larger observation budgets or priority.

## Checks

[Python](j20-check-count-linear.py) checks all 256 masks on two triples and two guards by exact integer Gram identities. It also tests 1,024 complex split cases and 125 whole-word cases in floating point. The latter use a reduced ten-bit example, one observed bit and a tilt moving mass towards or away from its active section. I used log-domain rescaling after direct probabilities underflowed in the most extreme test. [Lean](j20-check-count-linear.lean) verifies scalar strip transfer under the endpoint hypotheses and the two-coordinate identity using Mathlib at trust zero with Lean 4.19.0 and only propositional extensionality, classical choice and quotient soundness. Parent checks replayed. The endpoint hypotheses, general tensor estimate and probabilistic conclusions are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-check-count-linear.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-count-linear.lean)
```
