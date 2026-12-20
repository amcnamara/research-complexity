# A power bound for each fixed number of dense components

MIX · i20-mix-vanishing · [Qualitative precursor](i20-mix-vanishing-rigidity.md) · [First transition](i20-mix-vanishing.md). Handwritten proof. All interaction and field parameters may depend on length without any boundedness condition. The number of components is fixed in this argument.

**Theorem.** For any fixed $M$ there exists $`\epsilon_M>0`$ such that for $`\rho\downarrow0`$, $`n\rho^2`$ bounded, and any mixture of at most $M$ positive visible pairwise laws on the $3n$ signs,

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}
 \le O_M(\rho^{1+\epsilon_M}).
```

The constant may depend on the bound on $`n\rho^2`$. In particular when $`\Delta=n\log(1+\rho^2)-\log2`$ is positive and $`\Delta=\rho^{1+o(1)}`$, even unrestricted dense mixtures require a diverging count. For two components this also rules out a range of fixed powers strictly above one. We do not obtain exponent two or polynomial dependence on $M$.

## Quantitative rigidity on a leaf

A sequence is *power small* in a parameter $`a\downarrow0`$ if its absolute value is $`O(a^\gamma)`$ for some fixed $`\gamma>0`$. A size bounded by $`a^{-o(1)}`$ is called *subpolynomial*. A finite sum of power small errors is power small, also after multiplication by subpolynomial factors. In the subsequence arguments below, for any finite collection of nonnegative numbers varying along a sequence we can pass to a subsequence classifying each as power small or bounded below by $`a^{o(1)}`$. Indeed take subsequential limits of the logarithms of the numbers capped above by one divided by $`\log a`$, allowing infinity for zero. Conversely failure of a uniform power estimate furnishes a sequence bounded below by $`a^{o(1)}`$. All classifications are for fixed $M$.

On any sign cube with uniform law, write $`d_j=e^{p_j}`$ with $`p_j`$ multilinear of degree at most two. Put $`F=\sum_j d_j`$, $`f_j=\min(1,d_j)`$ and $`D_i f=(f_{i=+}-f_{i=-})/2`$. We prove that if

```math
 \mathbb E\min(1,|F-1|)\le a,\qquad
 \max_{i,j}\|D_i f_j\|_2^2\le a ,
```

then $`\max_j\mathrm{Var}(f_j)\le O_M(a^{\gamma_M})`$ for some $`\gamma_M>0`$.

Suppose this fails and take a countersequence with maximum variance at least $`a^{o(1)}`$. Pass to subsequences as just described. Drop labels with power small clipped means. The expected capped error of the remaining sum is still power small by subadditivity of clipping. Every retained $`f_j`$ exceeds a threshold $`a^{o(1)}`$ on a set of probability at least $`a^{o(1)}`$, by taking half its mean.

### Normalized scores have power small influences

Suppress $j$ and let $p$ have scale $`s=\max(1,\|p\|_2)`$, $`u=p/s`$. On the threshold event just described, $f$ and its versions after any specified one or two bit flips differ by at most $`O(a^{1/4})`$ except with probability $`O(a^{1/2})`$ by the influence bounds and a union bound. Also $`d\le1+a^{1/2}`$ outside an exceptional set of probability $`O(a^{1/2})`$ from the original sum, including after the flips. Hence on a set of probability at least $`a^{o(1)}`$ the four logs on a specified two-bit square differ by power small amounts, uniformly over the choice of the two indices. The alternating difference is four times the corresponding quadratic coefficient up to sign. Thus the maximum absolute quadratic coefficient of $u$ is power small.

If some $`\|D_i u\|_2\ge a^{o(1)}`$, normalize this affine function by its second norm. Its linear coefficients remain power small, but it is power close to zero with probability at least $`a^{o(1)}`$ by the single flip estimate. If the variance is power small, its constant tends to modulus one, contradicting Chebyshev. Otherwise divide by the standard deviation. The centered sum of variance one now has power small maximum coefficient. Replacing independent signs by Gaussians costs power small error against bounded smooth tests of bounded third derivative by the one-coordinate Taylor argument below. This also excludes probability $`a^{o(1)}`$ inside a power small interval anywhere on the line. For clarity, majorize the interval by a smooth cutoff supported in its enlargement by $`a^\eta`$, with third derivative $`O(a^{-3\eta})`$, choosing $`\eta>0`$ smaller than one third of the replacement error exponent. Use the bounded Gaussian density. This proves the influence assertion.

### Replacing signs by Gaussians

For tests with bounded derivatives to order three, the joint law of the normalized scores changes by at most power small error times the derivative bound when independent signs are replaced by standard Gaussians. In each coordinate the affine increments have mean and second moments matched. Their expected cubed norms are bounded by a constant times the $`3/2`$ power of the sum of that coordinate's influences across labels. This follows by expansion of the fourth moment of an affine form of independent signs and Gaussians, which is at most three times its squared second moment. Its second norm is unchanged by partial replacements. Sum the third-order Taylor remainders using total influence at most $2M$ and the power small maximum. This elementary replacement is a degree-two instance of the method of [Mossel, O'Donnell and Oleszkiewicz, Annals of Mathematics 171 (2010)](https://annals.math.princeton.edu/2010/171-1/p05). The estimate holds also for uniformly bounded Lipschitz tests, by smoothing at a sufficiently small positive power of $a$. Scaling the bound and Lipschitz constant by subpolynomial factors preserves a power estimate.

We need a quantitative small-ball fact for a standard Gaussian input and a quadratic polynomial of second norm one. The probability of absolute value at most a power small radius is power small. Here are details by contradiction. Diagonalize the quadratic part and write the result as a constant plus independent centered terms $`\alpha_i G_i+\beta_i(G_i^2-1)`$. A power small variance is handled by Chebyshev. If some $`|\beta_i|\ge a^{o(1)}`$, condition on all other inputs. The set of values of $`G_i`$ landing in an interval of radius $r$ has total length $`O(\sqrt{r/|\beta_i|})`$ by completing the square. If all quadratic coefficients are power small but some $`|\alpha_i|\ge a^{o(1)}`$, the same conditioning works by monotonicity and derivative at least $`|\alpha_i|/2`$ in absolute value on $`|G_i|\le\log(1/a)`$ for sufficiently small $a$. The excluded Gaussian tail is power small. In the remaining case all coefficients are power small and the standard deviation is at least $`a^{o(1)}`$. Normalize by it and replace the centered independent terms by centered Gaussians of the same variances. Their summed absolute third moments are power small by expansion or Hölder and the Gaussian fourth moments. The same smooth interval test used above gives a contradiction.

All retained $`s_j`$ must be subpolynomial. Otherwise pass to a subsequence with some $`1/s_j`$ power small. The normalized score has norm one, but on the clipped threshold event, except for power small probability, the original log is bounded by $`O(1+\log(1/a))`$. This gives a power small interval at zero of probability at least $`a^{o(1)}`$ for the normalized score, impossible by replacement with a smooth enlarged interval and the Gaussian estimate.

It follows that clipped variances and the expected capped sum error for the **original** scores change by power small amounts under Gaussian replacement. The tests $`\min(1,e^x)`$, its square, and $`\min(1,|\sum_j e^{x_j}-1|)`$ are bounded Lipschitz with constants depending only on $M$. Thus on Gaussian inputs the expected capped sum error is power small and at least one clipped variance is at least $`a^{o(1)}`$.
### Rotation and a finite determinant

Rotate two independent Gaussian inputs by evaluating every score at $`G\cos\theta+G'\sin\theta`$. On each realization the scores are real trigonometric polynomials of degree at most two. We can select deterministic realizations with all three properties below.

1. The angular average of the capped sum error is power small.
2. The trigonometric coefficients are subpolynomial.
3. Some clipped exponential differs by at least $`a^{o(1)}`$ between angles zero and $`\pi/2`$.

Indeed the probability of the third property is at least $`a^{o(1)}`$ using independence, boundedness and the variance lower bound, taking the threshold to be the square root of that variance. The expected angular error is power small by rotational invariance. Expected squared coefficient magnitudes are subpolynomial by Parseval and the norm bounds. Markov at a fixed multiple of the corresponding expectations divided by the lower probability bound permits both other conditions on the same realization.

Write these deterministic trigonometric polynomials as $`p_j(\theta)`$. Their capped sum error is uniformly power small because it has subpolynomial Lipschitz constant. Indeed the maximum of a nonnegative Lipschitz function on the circle is controlled by its mean plus a constant times the square root of the mean times the Lipschitz constant. Consequently $`\sum_j e^{p_j}=1`$ up to a uniform power small error.

Pass to a subsequence classifying all pairwise differences of Fourier coefficients, including differences from zero. In each positive frequency identify coefficients differing by a power small amount and set each such class to one representative, choosing zero for its class. Conjugate the changes for negative frequencies. This preserves the uniform power small sum error because each exponential is bounded. Now combine scores differing only by constants, using the log sum of their constant multipliers. Each original exponential in a combined group is a constant fraction of its new group exponential after the adjustments. Hence the variation at the two selected angles persists in at least one nonconstant group. The nonconstant group polynomials have pairwise distinct positive-frequency parts, each nonzero. Every nonzero difference of positive-frequency coefficients, including from zero, has magnitude at least $`a^{o(1)}`$.

Let $`p_1,\ldots,p_m`$ be the nonconstant group polynomials. The first $m$ derivatives of their exponential sum are uniformly power small. Indeed derivatives up to any fixed order are bounded by subpolynomial quantities by the coefficient bounds and bounded exponentials. Apply the first-order finite difference estimate with step a sufficiently small positive power of $a$ successively, beginning with the uniformly small error after subtracting the constant. Thus the matrix

```math
 B_{ij}= e^{-p_j}\frac{d^i}{d\theta^i}e^{p_j},
 \qquad 1\le i,j\le m
```

maps the vector of exponentials to a uniformly power small vector. Its entries are trigonometric polynomials of bounded degree with subpolynomial coefficients. Multiplication by the adjugate implies $`(\det B)e^{p_j}`$ is uniformly power small for each $j$. For the group with variation at least $`a^{o(1)}`$, its exponential is at least $`a^{o(1)}`$ throughout an interval of length at least $`a^{o(1)}`$ by its derivative bound. Therefore every Fourier coefficient of $`\det B`$ is power small. For example multiply by a fixed power of $`z=e^{i\theta}`$ and interpolate at equally spaced points on that interval, shortening it to at most unit length. The fixed-size Vandermonde inverse costs only a subpolynomial factor.

This is impossible by the leading Laurent coefficient. Add $`p_0=0`$ and the corresponding zeroth derivative row and constant column. Up to fixed powers of the imaginary unit, $`\det B`$ is the Wronskian of $`e^{p_0},\ldots,e^{p_m}`$ with differentiation $`D=z\,d/dz`$, divided by their product. Its highest Laurent term is the product of the leading terms of $`D(p_j-p_i)`$ over $`i\lt j`$.

To verify the last assertion, allow each function to be $`f_i=r_i e^{p_i}`$ for a nonzero rational function $`r_i`$. Factoring out the first function by the product rule gives the Wronskian as $`f_0^{m+1}`$ times the smaller Wronskian of $`D(f_i/f_0)`$ for $`i\gt0`$. After normalization by the product of functions the new factors outside the smaller normalized determinant are

```math
 \frac{D(f_i/f_0)}{f_i/f_0}
 =D(p_i-p_0)+\frac{D(r_i/r_0)}{r_i/r_0}.
```

The rational log derivative is bounded at infinity. Each exponential difference has a nonzero positive-degree term in its exponent, so the first term determines the leading order. The smaller exponents are $`p_i-p_0`$ and all their pair differences are unchanged. Induction starting from one function proves the formula. For our adjusted coefficients the magnitude of the product of leading coefficients is at least $`a^{o(1)}`$, the contradiction. This proves quantitative rigidity.

## A polynomial depth bound

We reuse the [clipped halfspace derivative test](i20-mix-vanishing-rigidity.md#a-tree-making-the-clipped-densities-insensitive-to-each-remaining-bit). At influence exceeding $`\eta`$, taking bucket count $`m=O(\eta^{-4})`$ makes the halfspace Fourier tail norm at most $`\eta/2`$. At least $`\eta^2/4`$ of the clipped function's squared Fourier mass lies on sets containing the selected bit with size at most $`m+1`$. Replace the exponential degree weight of the earlier potential by $`1/(1+|S|)`$. On querying the whole triple the expected increase is now at least $`c\eta^2/(m+2)^2\ge c'\eta^{10}`$, since each selected Fourier set loses at least one index and averaging kills cross terms. The potential remains at most $M$. Truncating at depth $l$ therefore leaves unfinished probability $`O(M\eta^{-10}/l)`$ under uniform.

## The gain estimate

Use the [posterior information bound](i20-mix-vanishing-rigidity.md#charging-information-left-after-a-decision-tree), with $`F=Q/U`$, $R$ of bias $`b=2\rho/(1+\rho^2)`$, and $J$ sampled from the proposal posterior given $`X\sim R`$. It is enough to consider nonnegative gain. Then

```math
 \mathbb E_R[1/F-1+\log F]\le 8t\log M,\qquad t=2\mathrm{arctanh}(\rho).
```

The integrand bounds a constant times $`\min(1,|F-1|)^2`$ by elementary calculus. The likelihood ratios between $R$ and $U$ have bounded second moments in both directions. Thus $`\mathbb E_U\min(1,|F-1|)=O_M(\sqrt\rho)`$.

Take $`\eta=\rho^{1/40}`$ and $`l=\lceil\rho^{-1/2}\rceil`$. The unfinished uniform probability is $`O_M(\rho^{1/4})`$. The conditional expected capped error of the density sum is below $`\eta`$ except on leaves of uniform mass $`O_M(\sqrt\rho/\eta)`$. At all other finished leaves the clipped variances are power small in $`\rho`$ by the rigidity result with $`a=\eta`$. This gives approximation by leaf means with power small uniform first-norm error. The posterior differs from the clipped vector pointwise by at most a constant depending on $M$ times $`\min(1,|F-1|)`$ in first norm. Transfer the bounded error to $R$ by Cauchy–Schwarz, then replace leaf guesses by conditional posterior means at cost at most a factor two. Finite-alphabet entropy is Hölder of exponent one half for fixed $M$ by the scalar bound for $`-x\log x`$. Consequently $`I_R(X;J\mid Y)`$ is power small for the leaf $Y$.

The log gain is at most $`\mathbb E_R\log F\le l g(b)+8t I_R(X;J\mid Y)`$, where $`g(b)`$ is divergence to the fair sign. The first term is $`O(\rho^{3/2})`$, the second is $`\rho`$ times a power small quantity. This proves the theorem. Constants in this proof can deteriorate with $M$ through the determinant and the scale selections. It leaves the shrinking interval below the proved exponent open.
