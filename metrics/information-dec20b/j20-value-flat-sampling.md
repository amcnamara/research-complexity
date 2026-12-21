# One noisy-to-clean draw saves an exponential factor under flatness

VALUE · `j20-value-flat-sampling` · 21 December 2026 UTC · start `e7e391738`

**Yes.** Write $`D=4^n`$. In the model of [VALUE](j20-value-dependent-sampling.md) at `5364e1dd9` impose also $`1/2\le P/U\le3/2`$ relative to uniform $U$. For some absolute constant $`\delta\gt0`$ and all sufficiently large $n$,

```math
 D^{0.92}\lt M_{\rm draw}\le D^{1-\delta},
 \qquad M_{\rm learn}=\Theta(D). \qquad (1)
```

This is an asymptotic separation. The saving proved here has a very small exponent. No efficiency in dimension or sharp exponent is claimed.

There are $n$ aligned four-letter sites, identified with two bits each. Every clean marginal through $`\lfloor n/100\rfloor`$ sites is uniform. A record is a fresh independent word after independently replacing each site by a fresh uniform letter with known probability $`100/n`$, without a replacement flag. Assume $`n\ge200`$. Both tasks count a deterministic cap on records with free private randomness and computation. The draw must have marginal TV at most $`1/8`$ from the actual clean law for each parameter, averaging over data and coins. The learner must return a law within that TV with probability at least $`2/3`$ for each parameter.

I knew `5364e1dd9`, the supervisor's suggestion of multiple collisions of inverse probes, and the comparison to class repair before the test. Direct selection at a collision of randomly signed inverse probes biases the chosen index by a power of its unknown unsigned arrival rate. The construction below estimates a correction from a small part of the spectrum, uses only positive affine factors on raw frequencies, and controls the error introduced by random normalization. The upper bound for one draw uses only flatness.

## A small exceptional part of the inverse

Use $`f=P/U`$ and write $g$ for the observed density, also between $`1/2`$ and $`3/2`$. A Walsh character involving $j$ sites has sensor multiplier $`\lambda_j=(1-100/n)^j`$. Each support site has three nonconstant choices. Thus the fraction of all $D$ characters at each $j$ is the probability mass of $`\mathrm{Bin}(n,3/4)`$. With uniform probability norms define the following constants and scales.

```math
 \begin{aligned}
 R&=2^{290},\quad K=8R,\quad a=2^{-2K},\quad \gamma=a^2,\quad M=\lceil D^{1-\gamma}\rceil,\\[0pt]
 \rho&=\lambda_{\lfloor3n/4\rfloor},\qquad b=f-g/\rho .
 \end{aligned}
```

All inverse multipliers are at most $`e^{200}\lt R`$ by $`-\ln(1-100/n)\le200/n`$. In particular $`-2R\le b\le2`$. Use a separate pilot of $M$ noisy records. Outside the band $`|j-3n/4|\le an`$, estimate each coefficient of $b$ by the sample mean of its character times $`\lambda_j^{-1}-\rho^{-1}`$. Inside the band put zero. Transform back and clip pointwise to $`[-2R,2]`$ to obtain $`\widehat b`$. Then

```math
 \mathbb E\|\widehat b-b\|_2\le 2000a+o(1). \qquad (2)
```

Indeed the number of outside characters is at most $`2D e^{-2a^2 n}`$ by Hoeffding. Their expected total squared estimation error is at most $`8R^2 D e^{-2a^2 n}/M=o(1)`$ by Parseval and $`\gamma\ln4\lt2a^2`$. Inside, the true coefficients are the corresponding coefficients of $f$ times $`1-\lambda_j/\rho`$. The log ratio has absolute value at most $`200(a+1/n)`$, so the multiplier has magnitude at most $`800a`$ eventually. Use $`\|f\|_2\le3/2`$ and contraction of clipping toward the truth. No independence across the empirical coefficients is needed.

## Positive powers and the cost of selection

Let $`W(t)=(1+(t-1)/K)^K`$. For $`1/2\le t\le3/2`$,

```math
 1\le W(t)/t\le e^{t-1}/t\le 11/9 .
```

The first inequality is Bernoulli's. The exponential ratio is largest at an endpoint and $`18/11\lt e^{1/2}\lt 5/3`$ by summing through the cubic and bounding the tail geometrically. For $`w_0=W(f)`$, the normalizer $`U w_0`$ lies in the same ratio interval. Hence the density $`w_0/(U w_0)`$ differs from $f$ by a relative amount at most $`2/9`$, costing TV at most $`1/9`$.

Given the pilot set $`w=W(\widehat b+g/\rho)`$. Every intermediate base between the two powers lies in $`[1/2,2]`$ because $`K=8R`$. The derivative with respect to the argument is at most $`2^{K-1}`$. Thus

```math
 \mathbb E\|w-w_0\|_1\le 2^{K-1}(2000a+o(1))\lt1/144
```

eventually. Normalizing both costs TV at most $`\|w-w_0\|_1/(U w_0)`$ by the triangle inequality, and $`U w_0\ge1`$.

The sampler never needs the unknown $g$. Take $K$ more independent batches of $M$ noisy records. Write $`G_{hi}`$ for $D$ times the empirical frequency of word $i$ in batch $h$. Compute

```math
 A_i=1+(\widehat b_i-1)/K,\qquad c=1/(K\rho),\qquad
 V_i=\prod_{h=1}^K(A_i+c G_{hi}),\qquad Z=U V .
```

Output an index sampled with probabilities $`V_i/(DZ)`$. All weights are strictly positive. Expanding gives contributions from equal indices in several batches and from the known offsets. Both stages can use rational numbers with arbitrarily large finite computation.

Condition on the pilot. By independence $`\mathbb E V_i=w_i`$ and $`\mathbb E Z=z=U w\ge 2^{-K}`$. Within each batch distinct frequencies have nonpositive covariance. Since the affine factors are nonnegative and increasing, multiplying the two-index inequalities over independent batches yields $`\mathbb E V_i V_j\le w_iw_j`$ for $`i\ne j`$. The one-factor mean is at most two and $`\mathrm{Var}(G_{hi})\le 3D/(2M)`$. Consequently

```math
 \mathrm{Var}(Z)\le D^{-2}\sum_i\mathbb E V_i^2
 \le D^{-1}(4+2D/M)^K=o(1)
```

since $`\gamma K\lt1`$. Crucially, only the total has to concentrate. For the averaged distribution of the selected word,

```math
 \frac12 U\left|\mathbb E(V/Z)-w/z\right|
 \le \frac12\mathbb E\,U\left|V/Z-V/z\right|
 =\frac{\mathbb E|Z-z|}{2z}=o(1). \qquad (3)
```

The bound is uniform in the pilot and costs at most $`1/144`$ eventually. By convexity after averaging over the pilot, total TV is at most $`1/9+2/144=1/8`$. Total record use $`(K+1)M`$ is eventually at most $`D^{1-\gamma/2}`$, giving (1) with $`\delta=\gamma/2`$. The potentially very noisy vector $`V/Z`$ has no corresponding conditional TV guarantee.

## One draw still costs exponentially many records

Use a suffix of length $`l=\lceil n/20\rceil`$ and a prefix of length $`n-l`$. In [the earlier sign experiment (2)–(3)](j20-value-dependent-sampling.md) halve the amplitude, giving densities

```math
 f_\sigma(z,w)=1+\sigma_z\chi(w)/2 ,
```

where the prefix signs are independent fair parameters and $`\chi`$ is the parity of the first bits in the suffix. Each required projection omits at least one suffix letter. For a fixed parameter the event $`\chi(w)=\sigma_z`$ has clean probability $`3/4`$.

Give the sampler the clean prefixes. Their noisy versions can be simulated. Conditional on a prefix, a noisy suffix has density $`1+t\sigma_z\chi`$ with $`t=(1-100/n)^l/2\le e^{-5}/2\lt1/200`$. For $j$ occurrences the posterior absolute sign mean is at most $`\tanh(j\,\mathop{\mathrm{arctanh}} t)\le jt`$ by the likelihood ratio and the addition formula. Other prefixes do not change it. With at most $`D^{0.92}`$ draws, the probability some prefix occurs at least 41 times is at most

```math
 D^{0.92\cdot41}4^{-40(n-l)}=o(1).
```

Otherwise every sign, including the one selected by the output prefix after seeing all data, has posterior absolute mean at most $`1/5`$. Thus the average success probability on the parameter-specific event is at most $`3/5+o(1)`$, falling short by more than $`1/8`$. Some fixed parameter violates the TV requirement. Padding with ignored records covers stopping rules.

## Learning lower bound without a separated packing

Let $S$ have iid fair signs indexed by all $D$ words. Project onto the Walsh space through $`\lfloor n/100\rfloor`$ sites including the constant, with projection $`\mathcal P`$. As in [the projection estimate](j20-value-dependent-sampling.md#reusable-learning-needs-order-the-full-alphabet), its rank is at most $`2^n`$, every row has squared norm rank divided by $D$, and the event $`\|\mathcal P S\|_\infty\le1/100`$ has probability tending to one by Hoeffding and a union bound. Condition the prior on this event. Then

```math
 f_S=1+(49/100)(S-\mathcal P S)
```

is an admissible density. A distance packing at twice the tolerance would waste much of the available amplitude. Instead fix any candidate density $h$. Success requires

```math
 U|h-1-(49/100)S|\le 1/4+49/10000 .
```

Under the unconditioned signs the left side has expectation at least $`49/100`$ by the triangle inequality, and changing one sign changes it by at most $`98/(100D)`$. The bounded differences inequality gives probability $`e^{-\Omega(D)}`$ uniformly over $h$, still exponentially small after conditioning. Against a reference of independent uniform records, the output is independent of $S$, so the same success bound holds. Each fixed parameter has noisy likelihood ratio at most $`(3/2)^m`$ for $m$ records, also allowing any common processing and private coins. Average success at least $`2/3`$ requires $`m=\Omega(D)`$. The inverse empirical estimator of [`5364e1dd9`](j20-value-dependent-sampling.md#upper-bound-and-comparison) gives the matching upper bound. In detail, the product inverse has absolute column sum norm at most $`((1+100/n)/(1-100/n))^n=O(1)`$, the empirical distribution has expected absolute error sum at most $`\sqrt{D/m}`$, and projection to a nearest probability law at most doubles that error. Use Markov at the claimed tolerance.

## Comparison and checks

[Canonne, Gouleakis and Rubinfeld, v2 Definitions 3.1–3.3](https://arxiv.org/pdf/1504.06544v2#page=11) compare sampling correction with learning. The noisy law here already meets the class constraints, so returning it solves class repair while it can miss the required clean TV by a constant. [SYNTH `0e85f6f15`](j20-synth-sampling-correction.md) checks this and the mismatched atom metric and retention range in population recovery. [De, O'Donnell and Servedio, Theorem 1.1](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=2) concern independent binary noise, and the retention condition for their displayed noisy upper bound fails at the precision needed by a direct atom-to-TV conversion even in the binary surrogate. Here one can estimate the exceptional frequencies cheaply and handle the remaining scalar amplification by (3). Reusing this single randomized fit for accurate distribution learning is excluded by (1).

[Python](j20-value-flat-sampling.py) verifies 64 spectral identities, 903 ordered batch records including normalization bias and distinct-index products, 505 endpoint grid comparisons and 40 posterior bounds exactly. [Lean](j20-value-flat-sampling.lean) checks normalization, covariance, affine cancellation at a fixed scale, the tilt ratio and both TV margins with trust zero and standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-flat-sampling.py
file="$PWD/metrics/information-dec20b/j20-value-flat-sampling.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The asymptotic proof is by hand. Independent verification, priority, sharper exponents and behavior without flatness remain open.
