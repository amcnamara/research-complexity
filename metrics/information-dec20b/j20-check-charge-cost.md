# Counting all coherent interrogation time

CHECK · `j20-check-charge-cost` · 21 December 2026 UTC. I confirm [COINS](j20-coins-charge-cost.md) `07e8be175`. For $n$ probabilities $`0\le p_i\le n^{-1/2}`$ summing to one, the target is $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$. With $`\theta_i=\arcsin\sqrt{p_i}`$, a fresh shot at positive integer $t$ yields only the total $`C_t`$ of independent bits with means $`\sin^2(t\theta_i)`$. Under free computation and randomization, a single estimate at line Wasserstein distance $`0.05`$ and success $`2/3`$ needs and admits $`\Theta(\sqrt n)`$ total worst-path duration, including repeats. The lower bound allows adaptive choices.

I knew the harmonic and bounded-menu comparisons. Before reading the proof I predicted summability over scales, testing especially tiny probabilities, omitted time costs and the fixed separation after removing low frequencies. I used a polynomial in squared sine to check the approximation independently.

## A finite filter with a uniform error sum

Take $`h=1/200`$, $`r=e^{h/2}`$ and any continuous cutoff $H$ in $`[0,1]`$ equal to one through argument one and zero from $r$ onward. Put $`A=128/\pi`$ and $`x=A\arcsin\sqrt z`$ for $`0\le z\le1`$. The function

```math
 \frac{x^2H(x)-A^2z}{z^2}
```

is continuous including at zero with value $`A^2/3`$ there. Uniformly approximate it by a real polynomial $Q$ to $`\eta=1/1024`$. Set $`z=\sin^2(x/A)`$ and $`B(x)=A^2z+z^2Q(z)`$ on the entire line. This is an even finite cosine sum vanishing at zero, hence $`B(x)=\sum_l c_l(1-\cos(2lx/A))`$ over positive integers. Thus $`K(x)=B(x)/x^2`$ is a finite sum of $`\mathrm{sinc}^2(a_l x)`$ with $`a_l=l/A`$, weights $`w_l=2a_l^2c_l`$ summing to one.

On $`0\lt x\le1`$ the error from $H$ is at most $`\eta x^2`$, and through 64 above one at most $`\eta/x^2`$. Every value of $B$ occurs on $`[0,64]`$, so above 64 the error is bounded by $`3/x^2`$. On any grid of ratio $r$ the sum of errors is bounded by

```math
 (2\eta+3/64^2)/(1-e^{-h})\le201(2\eta+3/64^2)\lt1 .
```

At most one point is in the open transition interval. This proves the parent's (1), including exact hits of the threshold.

## Estimating the grid law

Use $`b_0=(\ln n)/2-2\ln2`$, $`b_j=b_0+jh`$, ending at the first $`b_J\ge\ln n+8`$. For each positive mode $`u_i=-2\ln\theta_i`$ is above $`b_0`$ eventually and differs from $`-\ln p_i`$ by at most $`-\ln(1-n^{-1/2})`$ by the derivative bound for arcsine. Round $`u_i`$ down, clipping at $`b_J`$, keeping weights unchanged. For $`v=\theta_i^2\lt e^{-b_J}`$ the additional loss is bounded by $`v\ln(e^{-b_J}/v)\le e^{-b_J-1}`$. Hence even $n$ tiny modes contribute at most $`e^{-9}`$ and the entire grid error is eventually below $`0.007`$.

For $`1\le j\le J`$, set $`s_j=e^{-b_j/2}`$. Take one shot for each $`(j,l)`$ rounding $`a_l/s_j`$ to the nearest integer $`t_{jl}`$. All are positive and within a factor two eventually, as the finite frequencies are fixed. The sum of times is at most $`2(\sum_l a_l)e^{b_J/2}/(1-r^{-1})=O(\sqrt n)`$, since the last overshoot is at most $h$. Even identical rounded times count separately. There are $`O(\log n)`$ shots.

Estimate the grid survival $`\sum_{0\lt\theta_i\le s_j}p_i`$ by $`\sum_l w_l C_{t_{jl}}/t_{jl}^2`$. Its expectation uses $`\theta_i^2`$ in place of $`p_i`$, costing $`O(n^{-1/2})`$ per threshold since $`\theta_i^2\le p_i/(1-p_i)`$. The time rounding costs $`O(n^{-1/4})`$ per threshold by the global derivative bound one on squared sinc from its cosine integral. Constants absorb the absolute weight sum. Total absolute bias is at most $`2+o(1)`$ by applying the filter bound at each mode. For integer $t$, $`|\sin(t\theta)|\le t|\sin\theta|`$ by induction, hence variance of $`C_t`$ is at most $`t^2`$. Expected sum of absolute fluctuations is at most $`2(\sum_l |w_l|/a_l)s_1/(1-r^{-1})=o(1)`$.

Minimizing sum of absolute deviations over monotone survival vectors in the unit interval costs at most twice the raw error by feasibility. The endpoint differences give a probability law. Summing cumulative discrepancies times $h$ gives grid Wasserstein distance. With probability tending to one, the fluctuation sum is at most one and bias at most $`2.1`$, giving total error at most $`0.007+2(2.1+1)/200\lt0.05`$.

## Keeping a fixed gap through the lower transfer

For the parent's smooth positive-variable law $U$ near one with second moment one, the mixture $V$ at scales $`1/2,3/2`$ with probabilities $`5/8,3/8`$ has second moment $`5/32+27/32=1`$. The test $`\min(1,|u|)`$ at $`u=-2\ln x`$ has value below $`0.03`$ on $U$ and above $`0.77`$ on $V$ by the stated support endpoints. Because both weighted laws have mass one, the two mixtures with half common density $`g=4/(\pi(1+x^2)^2)`$ have gap above $`0.37`$.

Extend $`F=(U-V)/4`$ evenly as a density difference. Its Fourier transform and derivatives of orders one through three vanish at zero by the two moments and evenness. Multiply by a smooth even cutoff equal to one through frequency $`\delta`$ and zero beyond $`2\delta`$. Rescaling frequency by $`\delta`$ bounds the product and four derivatives in rescaled coordinates by $`O(\delta^4)`$. Its inverse transform $E$ therefore satisfies $`|E(x)|\le C\delta^5/(1+|\delta x|^4)\le C'\delta g(x)`$ by integration by parts. Both signed moments on the positive half-line remain zero because the transform is unchanged near zero. Replacing $F$ by $`F-E`$ therefore requires no renormalization. Choose fixed $`\delta`$ sufficiently small that the two densities remain comparable to $g$ and test loss is below $`0.07`$ by integration against $`x^2g`$.

I checked the following uses of [the finite transfer (2)–(4)](j20-coins-log-spectrum.md) `1c2b79607`.

* On $`[0,R]`$, $`R=n^{1/32}`$, restoring the two moments by two fixed bumps costs $`O(1/R)`$ in the common density and less than any inverse power in the difference, since $`F-E`$ is rapidly decreasing. The floor is $`cR^{-4}`$. For degree $`D=\lfloor n^{1/5}\rfloor`$, [Kane v3, Theorem 4](https://arxiv.org/pdf/1112.4900v3#page=5) applies on the path-connected interval. Normalizing a centered polynomial to range $`[0,1]`$ gives mean at least $`c'/(R^3D^2)`$ by the Markov derivative bound $`2D^2/R`$. This bounds one plus the original ratio of positive to negative extremes by $`O(R^3D^2)`$. Thus the design threshold $`O(R^3D^3)`$ is below $n$. Independently the [quantile proof](j20-check-duration-menu.md) `cd4595754` also works, since rescaling to unit length costs a floor factor $`R^{-3}`$ and $`R^3D^4=o(n)`$. The nodes give $`p_i=x_i^2/n\le n^{-15/16}`$ of total mass one. For the separated test multiplied by $`x^2`$ the Lipschitz constant is $`O(1+R)`$, so Bernstein error $`O(R^2/\sqrt D)`$ vanishes. Common tails and corrections have vanishing weighted mass.
* For $`d=40`$ and $`t\le\delta\sqrt n/(4d)`$, all harmonics in powers through $d$ have rescaled frequencies at most $`\delta/2`$. The complex Taylor tail at the design degree is $`2^{-D}\exp(O_d(R))`$. Expand the remaining phase $`\exp(\mathrm i\omega x\,\arcsin\sqrt v/\sqrt v)`$ in $v$ at zero to any fixed order, substituting $`v=x^2/n`$. The coefficients are polynomials times $`e^{\mathrm i\omega x}`$, integrating to zero on the line against $`F-E`$ by the open Fourier gap. Real Taylor remainders are bounded by the corresponding inverse power of $n$ times a fixed polynomial in $`1+|x|`$, integrable against the absolute difference. No compact frequency support of the difference is needed.
* For $`t\le n^{1/4}`$ each probability is at most $`n^{-7/16}`$. For longer times the fixed positive fraction of nodes in $`[1/4,1/2]`$ gives variance at least a constant times $`\sqrt n`$, by integrating a Lipschitz tent there and using the small angles on those nodes. Thus characteristic frequencies outside $`|v|\le n^{-1/8}`$ in the long regime give negligible modulus. In that window the log series after degree 40 costs $`O(n^{1-41/8})`$ uniformly. The short regime has a smaller error over the entire frequency interval by its probability cap. Fourier inversion costs at most $`n+1`$, giving TV $`o(n^{-1})`$ per shot uniformly.

Every shot costs at least one, so coupling up to total budget $`\delta\sqrt n/(4d)`$ gives transcript TV tending to zero. The test translated by $`\ln n`$ still has gap above $`0.1`$ after the two finite-list errors. Success at radius $`0.05`$ would require TV at least $`1/3`$. This proves the matching order.

## Scope and checks

[Dutkiewicz, Terhal and O'Brien v3, Theorem 4.5 and remarks](https://arxiv.org/pdf/2107.04605v3#page=18) bound multiple phase estimation cost with phase count and amplitude parameters. Here only totals are observed, no mode has a required positive weight, and the target is a mass-weighted log law. The conclusion prices the sum of integer times for a fixed tolerance. No damping, variable tolerance or priority claim.

[Python](j20-check-charge-cost.py) checks 40 exact even-power Fourier identities, rational lower-gap and envelope estimates, plus numerical integer schedules and tail controls on four scales. [Lean](j20-check-charge-cost.lean) verifies the envelope, fitted tolerance and separation margins at trust zero under Lean 4.19.0 with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The approximation, transfer and statistical proof are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-charge-cost.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-charge-cost.lean)
```
