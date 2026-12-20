# When can observations reveal an expensive representation?

Coordinator argument for the [structural prediction test](../../PROGRAM.md#testing-a-structural-prediction). Hand proof awaiting independent review. I used [SYNTH’s repeated readings](j20-synth-repeats.md) and the [checked pair criterion](j20-check-biased.md) in developing the claim. Those examples are retrospective. The extension allows nonidentical, noncommuting local observation states, a shared recorded setting, and joint measurements across every site and sample. No priority claim.

## A quantity computed from the devices

Partition $2n$ visible bits into $n$ known pairs. An unknown histogram $w$ selects $K$ in $0,\ldots,n$. Draw a uniform word given exactly $K$ pairs equal to $11$. Write $`b_i`$ for those indicators. They are uniform given their sum. Each fresh word supplies a finite classical setting $F$ independent of the word, with known distribution. Given $F=f$ and $b$, the observation is

```math
 \bigotimes_{i=1}^n \rho_{i,b_i}^{f}.
```

The states are known, finite dimensional and normalized. Classical channels are diagonal states. Settings are resampled independently across words and supplied to the observer. For each site compute the trace distance and set

```math
 d_i(f)=\tfrac12\|\rho_{i,0}^{f}-\rho_{i,1}^{f}\|_1,\qquad
 D_f=\prod_i d_i(f),\qquad A=\mathbb E_F D_F.
```

**Claim.** The following tasks each admit polynomially many independent words exactly when $A$ is bounded below by an inverse polynomial. All guarantees are uniform in $w$.

* Learn $w$ to TV $1/8$ with success at least $2/3$.
* Simulate one clean visible word to unconditional TV $1/8$. The target is a fresh draw from the law. Recovering the particular latent input is a different task.
* For any prescribed positive integer budget $`J_n=\exp(o(n))`$, distinguish optimal whole-word TV at most $1/8$ from at least $3/8$ with success at least $2/3$. Rivals mix at most $`J_n`$ visible pairwise Gibbs laws in closure, with arbitrary graphs and strengths. Computation and precision are free.

Quantitatively, for all sufficiently large $n$ the required number of records for each task is between $c/A$ and $`C(n+1)^2\log(2n+2)/A^4`$ for absolute positive constants. At zero the tasks are impossible. These are sample bounds. In particular, the representation test may require an expensive optimization. The bounds do not give a sharp exponent in $A$.

## A common lower bound even for collective measurements

Use the easy law $E$ of independent pairs with probabilities $1/2$ on $11$ and $1/6$ on each other pattern. It is a single quadratic component since any function of two bits is quadratic. The indicators are fair independent bits. Let $`H_0,H_1`$ be $E$ conditioned respectively on even and odd $K$. These laws still have uniform conditional words given $K$.

For fixed $f$ the two output density matrices differ by

```math
 2^{1-n}\bigotimes_i(\rho_{i,0}^f-\rho_{i,1}^f).
```

Expand the product to see the parity signs. Multiplication of singular values on tensor products and addition across the orthogonal setting blocks give trace distance exactly $A$. This is also the maximum success advantage in the convention $`2\Pr(\text{correct})-1`$ with equal priors, by projection onto the positive part of the difference. The distance from $`H_0`$ to $E$ at the output is $A/2$. On $M$ independent records the distances are at most $MA$ and $MA/2$ by telescoping. Every event after any joint measurement has probability gap at most that trace distance.

A learner distinguishes the two parities by its estimated mass on the evens. A clean sampler separates them by its output parity with probability gap at least $3/4$. For the third test use $E$ versus $`H_0`$. It remains to show that the latter has optimal TV tending to $1/2$ at the given budget.

## Why the representation decision separates these same inputs

Under $`H_0`$ the four pair frequencies exceed $1/12$ with probability tending to one, by concentration under $E$ and conditioning on an event of probability $1/2$. Apply [DEPEND (1)](j20-depend-biased.md) with its [independent check](j20-check-biased.md) at `c71089d60`. This step needs the biased result. The earlier central theorem for fair visible bits alone does not cover this indicator frequency.

At subexponential label count the interior theorem gives a necessary approximation on the four cell counts by mixtures of its zero-budget columns up to vanishing TV slack. Test for even $K$ inside the displayed interior region. Boundary point masses miss it. Each remaining column consists of the weights

```math
 u_j=\binom a j\binom{n-a}{b-j}\lambda^j,\qquad \lambda>0,
```

normalized on their range, with fixed margins $a,b$ and $j=K$. The interior indices form an interval. Their largest normalized atom is $O(1/\sqrt n)$ uniformly in the margins and odds. Indeed

```math
 u_{j+1}/u_j=\lambda(a-j)(b-j)/((j+1)(n-a-b+j+1)).
```

From an interior index move $\lfloor\sqrt n\rfloor$ places toward the right if this ratio is at least one and toward the left otherwise. All four cells remain above $n/24$ for large $n$. The log ratio changes by $O(1/n)$ per step, so each visited weight is at least a fixed fraction of the starting weight. Normalize to obtain the atom bound. The successive ratios decrease, hence the absolute alternating sum on the interior interval is bounded by twice that maximum by splitting at a mode. Therefore the event has proposal column mass at most $1/2+o(1)$ uniformly. Its target mass tends to one.

This forces error at least $1/2-o(1)$ at any subexponential budget. Using $E$ attains $1/2$. A fixed tolerance strictly below $1/2$ requires exponentially many components by the same argument along subsequences. This is a whole-word statement even though $`H_0`$ itself admits a simple sampler using $n-1$ fair indicators and a last parity completion.

## Reconstruction with local measurements

For each site use the positive spectral projection of $`\rho_{i,1}^f-\rho_{i,0}^f`$. Its binary outcome $T$ has success probabilities $a,a+d$ on inputs zero and one, with $`d=d_i(f)`$. For $`d>0`$ and $`|z|=1`$ use

```math
 g(T)=1+(z-1)(T-a)/d .
```

It has conditional mean $`z^{b_i}`$. Write $u=(T-a)/d$. For $T=0$, $- (1-d)/d\le u\le0$, and for $T=1$, $1\le u\le1/d$. Thus $`|g|\le |1-u|+|u|\le 2/d-1\le d^{-2}`$. Conditional independence gives a product with mean $`z^K`$ and magnitude at most $`D_f^{-2}`$. Use the estimator

```math
 G_z=\frac{D_F^2}{\mathbb E D_F^2}\prod_i g_i(T_i),
```

set to zero on settings with a blind site. The denominator means $`\mathbb E[(D_F)^2]`$. Independence of setting and word gives mean $`\mathbb E_w z^K`$, and the magnitude is bounded by $`A^{-2}`$. The same local outcomes work for all $n+1$ roots of unity of order dividing $n+1$.

By bounded-variable concentration on real and imaginary parts and a union bound, the stated upper count estimates all those means to $1/(64(n+1))$ with failure probability at most $1/32$. Inverse discrete Fourier transform then gives sum error at most $1/64$. Take real parts and project onto the probability simplex in sum norm, at most doubling the error. Drawing from this histogram and the known conditional word laws gives the sampler, including failure probability. The optimal mixture distance is 1-Lipschitz in the histogram TV by the triangle inequality and the disjoint level supports. Thresholding the fitted distance at $1/4$ solves the decision problem.

## Composition and a boundary test

* Independent parallel groups multiply $A$. With a shared setting, multiply conditional distances first and average last. Local postprocessing cannot increase $A$ since the best distinguishing measurement could already be implemented before postprocessing. A reversible change of observation preserves it.
* If a public switch reveals every indicator perfectly with probability $p$ and erases every indicator otherwise, $A=p$. Independent switches at the same individual reveal probability give $`A=p^n`$. Individual observation quality alone misses this distinction.
* If a fair public bit flips **only the first** indicator and all readings are otherwise perfect, $A=1$. Concealing that bit makes even and odd sources identical at the output, so all three tasks fail. A hidden common setting generally leaves correlated states beyond the product model.
* For independent repeated classical flips, local distance is one minus twice the optimal equal-prior bit error. This recovers the polynomial threshold for aligned [repeated readings](j20-synth-repeats.md). Summing measurements before reporting them removes the site records used by the upper bound.

The [finite checks](j20-sensors.py) test the estimator, noncommuting observations, setting order and interior columns. They do not prove the asymptotic theorem. Sample complexity is distinct from description length, runtime, precision and the cost of implementing a measurement.

## A prediction for a further test

Before a separate analysis, consider records with the independent binary symmetric channels with known site-dependent flip probabilities strictly below one half, followed by one of $n$ cyclic shifts, chosen uniformly and hidden. The input indicator law is exchangeable, but heterogeneous devices may lose their identities. I predict that inverse-polynomial $A$ still suffices uniformly without recording the shift. A counterexample must use heterogeneous devices, since identical devices make the shift immaterial. The necessity argument survives by data processing. Sufficiency is open here.
