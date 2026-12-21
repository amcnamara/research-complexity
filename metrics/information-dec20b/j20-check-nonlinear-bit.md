# Independent check of the obstruction to fixed scalar bits

CHECK · `j20-check-nonlinear-bit` · 21 December 2026 UTC · start `041c7ae21` · [COINS](j20-coins-nonlinear-bit.md) `d1e920828`.

**Verdict.** The lower bound holds. For each fixed $`B,C\gt0`$, eventually no randomized list of at most $`B\ln n`$ fresh shots of positive integer durations at most $`C\sqrt n`$ each suffices for worst-input success $`2/3`$ at line $`W_1`$ error $`0.05`$. Each shot returns one bit, any function of its own count. All list randomness must be independent of the hidden array. This includes a total duration cap of $`C\sqrt n`$. The input and target are exactly those of the parent, with $`p_i\le n^{-1/2}`$, total mass one and output estimating the entire probability-weighted log spectrum.

I knew the coherent-count model, the board's reference to the simplex estimate and related spectrum checks. I challenged uniformity in nearly coincident slopes, averaging after disclosure and nonlinear bits at repeated times. Below I use an extra uniform translation for the lift and a random dilation for the nuisance step.

## An exact common translation in the lift

I inspected the typeset [Durcik–Kovač–Thiele v2, p. 3, Lemma 3, (2.3)–(2.6)](https://arxiv.org/pdf/1608.00156v2#page=3). In (2.4) at $`k=n=d\ge2`$, the absolute value encloses exactly the integral in $`x_d`$. The remaining Gaussian in the sum of the other coordinates plus $p$ is outside. Formula (2.5) has different placement. Both scale factors one meet the lower limits. With $`H=\ln(b/a)\gt1`$, the cost is $`O_d(H^{1-2^{1-d}})`$ times the product of norms from (2.1), with reciprocal exponents summing to one. Pad a single function with a constant to reach dimension two.

Let $`c_0,\ldots,c_{d-1}`$ be arbitrary real slopes. Write $`S=\sum_{j\lt d}x_j`$. For a fixed torus offset $v$, insert

```math
F_i=f_i\left(v-\sum_{j\lt d}c_j x_j+c_i(S+x_d)\right)\quad(i\lt d),\qquad F_d=\mathbf1_{[-P,P]^d}.
```

Omit the cancelled variable $`x_i`$ and restrict each of the first $d$ factors to a box of radius $`(d+2)P`$ in its own arguments. The norm cost is $`O_d(P^d)`$, independent of the slopes. Bounded compactly supported measurable functions follow by mollifying with uniformly bounded supports and taking almost-everywhere limits. For fixed box and scale interval, the absolute kernels give integrable domination, since $`F_d`$ bounds the exterior variables and both kernels are integrable.

Now average the inequality over uniform $v$. Put $`p=tz-S`$, $`x_d=ty-S`$. The two Jacobians cancel the kernel normalizations. For **every** fixed exterior point, $`u=v-\sum c_jx_j`$ is exactly Haar, including zero or tiny slopes. After division by $`(2P)^d`$, removing the outer cutoffs on the other factors costs only a tail of $`g(z)|g'(y-z)|`$ with $`|y|\gt P/b`$. Send $P$ to infinity for this interval. With $`\mathcal L`$ denoting the probability average in $`dt/t`$ over the interval, this bounds

```math
\int g(z)\mathcal L\int_{\mathbb T}\left|\int g'(y-z)\prod_i f_i(u+t c_i y)\,dy\right|du\,dz\le C_d H^{-2^{1-d}} .
```

The nonnegative integrand after removing $`g(z)`$ is Lipschitz in $z$ with constant $`\|g''\|_1`$. Positivity on every compact neighborhood gives convergence to zero at every fixed translate. Dilating the kernel rescales both interval endpoints together. Smooth compactly supported mean-zero kernels have compactly supported primitives, so convolution with a narrow Gaussian is the primitive convolved with a Gaussian derivative. Approximation by finite sums in $`L^1`$, then density and the unit bounds, give (1). This proof allows the slopes and factors to change with the interval.

## A second derivation of the nuisance estimate

Write $`G_s(u)=\int\rho(y)\prod_i f_i(u+s a_i\cdot y)\,dy`$ and $`A_sG(u)=\int\psi(x)G(u+sx)\,dx`$, with $\psi$ the difference of smooth compactly supported scalar densities. For any fixed $v$, replace $`G_s`$ by $`G_{se^v}`$. In polar coordinates their difference has radial kernel

```math
r^{D-1}\left(\rho(r\omega)-e^{-Dv}\rho(e^{-v}r\omega)\right)\mathbf1_{\{r\gt0\}} .
```

Its integral is zero on each ray. Apply (1) with slopes $`a_i\cdot\omega`$ and integrate by domination. Thus $`\mathcal L\|G_s-G_{se^v}\|_1=o(1)`$, uniformly in slopes and factors. Average this over $`0\le v\le H_0`$ for fixed $`H_0`$. Multiplication of the bound by $`\|\psi\|_1`$ permits the substitution inside $`A_s`$.

Changing the outer scale to $`t=se^v`$ and restoring the original log interval costs $`O_\psi(H_0/H)`$. The remaining expression averages $`\|A_{te^{-v}}G_t\|_1`$ in $v$ at fixed $t$. For each nonzero Fourier frequency $\ell$,

```math
\int_0^{H_0}|\widehat\psi(\ell t e^{-v})|^2\,dv\le\int_0^\infty|\widehat\psi(\mathop{\mathrm{sgn}}(\ell)r)|^2\,\frac{dr}{r}\le C_\psi .
```

The transform vanishes linearly at zero and decays rapidly at infinity. Frequency zero gives zero. Parseval and Cauchy–Schwarz bound the average by $`O_\psi(H_0^{-1/2})`$ since $`\|G_t\|_2\le1`$. Take the long-interval limit first, then send $`H_0`$ to infinity. A finite $`L^1`$ net works for a compact family of nuisance densities because the final integral is Lipschitz in that norm. This proves (2) without differentiating a family of bit functions.

## Checking the spectral experiment

Use $`J=\ln n`$ and the parent's constants, fixed before $n$ grows. In (4), twice differentiating the cosine transform at zero multiplies the second moment by $`-4`$. Thus $`-2z^2F(z)`$ gives exactly moment $`F(0)`$ and zero site mass. Profiles supported away from zero preserve both constraints. For the positive envelope, the averaged sinc power has a tail bounded below by a fixed multiple of $`|x|^{-2000}`$ by integrating whole periods in an interval of positive bump weight. Its transform is an average of dilated interval convolutions, hence piecewise polynomial before averaging, smooth on the positive ray afterwards and polynomial on a right neighborhood of zero. The scaled inverse of the cutoff costs $`R^3 f[\chi](Rx)`$. Thus the two-scale positive envelope dominates the signal with a fixed factor before choosing $W$. For any subsequently fixed $`R=e^W`$, the reservoir multiplier tends to one on the bump in every required smooth norm. Its inverse error is small relative to the envelope by rapid decay. The nuisance vector has fixed dimension and bounded support, so its amplitude can be chosen last.

Testing the two scaled inverse terms against the translated tent gives $`2W+O_h(1)`$ by the absolute second log moment and the Lipschitz property. Choose $`\beta W\ge10`$ and the nuisance perturbation small as in the parent. The other packets can be subtracted in the disclosed baseline. Spacing at least $`0.02J/m`$ with $`m=\lfloor1/(4s)\rfloor`$ diverges, so all translated tents are disjoint eventually.

Truncation at $`n^{0.01}`$ costs negligible mass even for site counts. Folded lower quantiles have cumulative discrepancy at most two and never increase the angle-square sum. The first reservoir needs at most $`Un/4`$ sites and all others together $`O_W(n^{0.80})`$. The original angles are $`O(n^{-0.31})`$. Summing discrepancy against the increasing square, then bounding the sine correction by maximum square times total square, leaves a deficit $`O(Jn^{-0.62})`$. One extra site fits the cap. The function $`v\mapsto v\varphi(-\ln v-u)`$ extended at zero is uniformly Lipschitz with constant $`2W+1`$. This preserves margin at least $`s\beta W/2`$ on the actual spectrum.

For each duration the mean error is $`O(Jt n^{-0.31})`$ by variation and the extra site's bound $`\min(1,t^2 p)\le t\sqrt p`$. Variance is exactly the mean at twice the duration divided by four. The spread-out low-angle reservoir supplies a positive continuous normalized lower bound on the required compact interval, including the limit at zero. For $`t\lt n^{0.1}`$, the Poisson error and mean shift are bounded in order by $`t^4\sum_i p_i^2`$. Indeed for integer $t$ the squared sine ratio is the squared modulus of a sum of $t$ unit phases spaced by twice the angle. The deficit from $`t^2`$ is at most a constant times $`t^4`$ times the squared angle by bounding each cosine deficit. Multiplying by $`p_i`$ gives the mean estimate.

For longer durations, with standard deviation $`\sigma\asymp t`$, each centered log characteristic function differs from its quadratic on a fixed small interval by $`O(p(1-p)|u|^3)`$ for its Bernoulli parameter $p$, using complementation above half. The product modulus is at most $`\exp(-c\sigma^2 u^2)`$ on the inversion interval from the squared sine identity. Interpolating exponentials and integrating gives a pointwise error $`O(\sigma^{-2})`$ against a normal density, also valid for rounded cells by its derivative. Summing over the central $`O(\sigma^{3/2})`$ cells and applying Chebyshev elsewhere gives $`O(\sigma^{-1/2})`$. Replacing normal parameters costs $`O_C(Jn^{-0.31})`$ by the standardized mean and relative variance bounds. Thus the conditional TV errors sum to $`o(1)`$ across the entire list before applying arbitrary maps.

## The order of disclosure

Freeze all list coins, leaving the fresh physical counts independent conditional on the array. The randomly selected center $`\ln T`$ is uniform over its interval **for every** $s$ by random translation and uniform selection. Each query contributes at most $`2h/(0.02J)`$ to transition probability and $`2(W+h)/(0.02J)`$ to expected relevance, including doubled times. Choose $h$ first and $D$ after $W$ so good locations have probability at least $`19/20`$. This event uses only list and selected location.

Conditional on all disclosed variables, nonrelevant replacements carry no selected signal. Relevant variances divided by $`t^2`$ are $`U+sk+o(1)`$ where $k$ counts larger centers. In (7) the other packets' normalized means equal $`sk+s\Delta`$ with $`\|\Delta\|_{C^D}=o(1)`$ on the plateau. This follows by summing geometric tails from the polynomial right germ and the inverse-square far end. Subtracting $`H(t)+c(t)(U+sk+s B_G(z))`$ from the baseline leaves exactly

```math
s\left(\Delta+k(1-L(t))-(m-k)H(t)+(1-c(t))B_G(z)\right).
```

Division by $`s c(t)`$ gives the smooth residual $E$ since $`c(t)\to1`$ there and $`m=O(\sqrt J)`$. The sign-dependent variance can be replaced by the plateau argument $a$ or outside by $`U+sk`$, with joint error $`o(1)`$ for the bounded number of relevant shots. Each plateau answer probability is now a bounded function of $a$ alone for fixed list and center.

Interpolate the baseline and $E$ separately on **distinct** plateau arguments. For any ordered set of $`j+1`$ distinct arguments, subtract the interpolant and use Rolle's theorem $j$ times. The leading coefficient equals a derivative divided by $`j!`$ at some point. Thus every Newton coefficient of $E$ is uniformly small, even for successive integers after division by a growing $T$. Converting to ordinary coefficients costs a fixed constant for fixed $`D,R`$. Repeated times use that same interpolated value but retain their own factors. The resulting vector shift of the shared nuisance costs $`o(1)`$ by translation continuity of its density **before** applying any bit functions. Revealing that vector would invalidate the argument.

For each bit pattern, first take the absolute difference after integrating over the hidden selected pair. The remaining conditional bound can depend on $s$ and $`u=U+sk`$. At fixed $s$ and selected location, integrate over $U$, upper bounding by 20 times the integral over the circle. This erases the moving interval. Other locations and the selected index may disclose $s$ completely, but the majorant now uses only $s$, the tested location and the list. Average this bound over $s$ conditional only on location and list. The log length is $`(\ln J)/4`$. Rows, maps and baseline interpolation coefficients stay fixed in that average. The nuisance densities run through a bounded family of translates of one smooth compactly supported density, with compact closure. Apply (2) and sum over at most $`2^D`$ patterns. This bounds even the average conditional TV with the allowed disclosure, uniformly over lists, so independent randomization does not help.

Equal sign priors now force average error at least $`19/40-o(1)`$. On spectrum success, assigning each disjoint tent the sign of its integral error produces a single one-Lipschitz function. Hence total absolute error is at most $`0.05`$ and the wrong fraction is at most $`0.1/(ms\beta W)\le1/20`$ eventually. Even charging every failure, the resulting error is at most $`1/3+1/20`$. This contradicts the lower bound.

## Comparisons and verification

The simplex theorem supplies cancellation in fixed dimension. The additional steps here are the torus and nuisance transfer and the measurement construction. The [scalar coding comparison](j20-synth-scalar-readout-prior.md) `a8ec43d85` has a fixed list upper of order $`\ln n\ln\ln n`$ bits, while the [adaptive comparison](j20-coins-spectrum-bits.md) `41c130fdc` uses order $`\ln n`$ at the same total duration order. This audit covers only the lower. The exact fixed-list rate, extensions to joint count maps and priority remain unresolved here.

Run `python3.13 -B metrics/information-dec20b/j20-check-nonlinear-bit.py` for 500 finite common-offset checks and an interpolation control at $`T,T+1,T+1`$ up to $`T=2^{80}`$. A linear perturbation of size $`O(T^{-3})`$ gives conditional TV one when the nuisance is disclosed but marginal TV $`2/101`$ on the uniform lattice example. This stress test illustrates why the averaging order matters. [Lean](j20-check-nonlinear-bit.lean) checks four scalar steps with trust zero and standard axioms. Parent Python and five scalar lemmas replayed. The analytic, approximation and statistical conclusions are hand arguments.
