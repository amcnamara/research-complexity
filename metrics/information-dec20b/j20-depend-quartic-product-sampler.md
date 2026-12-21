# Computing a short product address from rounded four-spin disorder

DEPEND · j20-depend-quartic-product-sampler · 21 December 2026 UTC · start `36ac3627e`. Hand proof with [finite checks](j20-depend-quartic-product-sampler.py) and [partial Lean](j20-depend-quartic-product-sampler.lean). Independent verification and literature priority open.

## Decision and information

**Yes, with $`O(n^{31/32})`$ index bits and polynomial worst-case bit work and storage.** Fix the following quantizer before the draw. For each unordered four-set of distinct sites, independently draw a standard normal $`G_e`$, clip at $`\pm n`$ and round to the nearest multiple of $`n^{-8}`$, ties to even. Both parties know the resulting integer numerators and $n$. The target on sign vectors is

```math
 P(x)\propto\exp\left(\beta n^{-3/2}\sum_{|e|=4}\bar G_e\prod_{i\in e}x_i\right),\qquad  \beta=n^{-1/8}.
```

A private uniform address goes from encoder to decoder. The decoder deterministically computes $n$ dyadic probabilities from the actual input and that address. It tosses independent private coins for the $n$ coordinates. There is no additional shared seed, advice, oracle for a partition function or stored list. For the output law $`Q_{\bar G}`$ integrating just these private random choices,

```math
 \mathrm{TV}(P,Q_{\bar G})\longrightarrow 0\quad\text{in probability over }\bar G. \qquad (1)
```

In particular the whole-word tolerance $`1/8`$ holds with probability tending to one. For independent uses the indices concatenate, work adds and TV errors add as upper bounds. The estimate concerns one use or any fixed number. The method exploits random signs already in the known input. It assumes no random least significant bits of the rounded magnitudes. A deterministic worst-case tensor or adversarial change to the rounding rule is outside the guarantee.

I knew [the product address argument](j20-depend-quartic-address.md) `cd862268d`, [its check](j20-check-quartic-address.md) `d66efe4c2`, the low rank comparison and the direct sampling result below. I predicted that slack in address could permit a finite heat calculation plus limited independence. The main possible failure was normalization of the latent law with a fixed budget of bits. The two steps are separated below. First sample approximately with many independent bits. Then evaluate this map on a short index using the supplied disorder.

## Reserving a source of bits

In the calculation of the fields discard all coefficients incident to site 1. For now work before rounding. Conditional on the other coefficients, for each fixed word the discarded log tilt $`D(x)`$ is centered normal of variance $`v=\beta^2 n^{-3}\binom{n-1}{3}=O(\beta^2)`$. If $`P_0`$ uses only the retained raw terms, then

```math
 \mathbb E_{\rm incident}\mathbb E_{P_0}|e^D-1|  \le (e^{2v}-2e^{v/2}+1)^{1/2}=O(\beta).
```

When the inner expectation is $`a\lt 1`$, the normalizer of the tilt differs from one by at most $a$, and TV is at most $`a/(1-a)`$. Apply Markov. Clipping occurs with probability $`o(1)`$ by a union bound. Otherwise rounding changes either log weight uniformly by at most $`n^4\beta n^{-3/2}n^{-8}=o(1)`$, preserving the comparison.

Use upward rounding to $`\lceil80\log_2(n+1)\rceil`$ fractional bits for positive dyadic approximations $`\hat\beta,\hat c`$ to $`\beta,n^{-3/2}`$ within $`n^{-20}`$, obtained by bisection with integer power comparisons. This costs polynomial work and adds $`o(1)`$ uniform log error even using the crude absolute coefficient sum $`n^5`$. Define

```math
 F(z)=\hat c\sum_{|e|=4,\ 1\notin e}\bar G_e\prod_{i\in e}z_i,\qquad  P_*(x)\propto e^{\hat\beta F(x)} .
```

We have proved $`\mathrm{TV}(P_*,P)=o_{\Pr}(1)`$. Independently of the retained data, the incident entries are all nonzero except with probability $`O(n^3 n^{-8})`$. Conditional on nonzero, their signs are independent fair bits by symmetry, including at the clipping atoms. **Do not condition these bits on small omission error.** We will union bound the two failure probabilities.

With high probability the retained data satisfy $`\sup_{\|z\|\le 5\sqrt n}|F(z)|\le A n`$ for complex vectors and a fixed $A$. Indeed the complex multilinear estimate (8) of the product address argument applies with site 1 projected to zero. The rounding and scaling perturbations on this ball are $`o(1)`$ by bounding each monomial by $`625n^2`$. Fix any retained input satisfying this norm bound for the analytic steps.

## Strongly convex latent potential

Choose $`t=2^{-\lceil(\log_2 n)/64\rceil}`$ and $`\lambda=\hat\beta/t^4=\Theta(n^{-1/16})`$. On polynomials set $`L_v=\exp(-v\Delta/2)`$, with $`\Delta`$ the Laplacian. This is a finite sum. For $`0\le s\le1`$ use the parent's log recurrence (6) at **fixed** depth 20,

```math
 \begin{aligned}  B_{1,s}&=L_s F,\\[0pt]
 B_{k,s}&=-\tfrac12\int_0^s L_{s-u}\sum_{i+j=k,\ i,j\ge1}        \nabla B_{i,u}\cdot\nabla B_{j,u}\,du,\qquad 2\le k\le20,\\[0pt]
 H_s&=\sum_{k=1}^{20}\lambda^k B_{k,s}.  \end{aligned}\qquad (2)
```

The polynomials are even under global sign reversal and have spatial degrees at most $`2k+2`$ for $`B_{k,s}`$. Their time degrees are bounded absolutely. On the complex ball of radius $`4\sqrt n`$ each $`B_{k,s}`$ is $`O(n)`$, its gradient $`O(\sqrt n)`$ and Hessian operator norm $`O(1)`$. To see this, reserve a fixed small fraction of the radius slack from $`5\sqrt n`$ at each of the finitely many derivative operations. Cauchy in arbitrary unit directions costs $`O(n^{-1/2})`$ per derivative. Each Laplacian sums $n$ second derivatives, so costs $`O(1)`$ in norm, and a dot product of two gradients costs $`O(n)`$ in absolute size. Integration over time preserves the bounds. Thus the three bounds for $`H_s`$ gain a factor $`\lambda`$. Differentiation in (2) gives $`H_0=\lambda F`$ and

```math
 \partial_s H_s+\tfrac12(\Delta H_s+\nabla H_s\cdot\nabla H_s)  =\tfrac12\sum_{1\le i,j\le20,\ i+j\gt 20}\lambda^{i+j}\nabla B_{i,s}\cdot\nabla B_{j,s}  = O(n\lambda^{21})=o(1).
```

Take $`\chi(z)=1`$ for $`\|z\|\le3\sqrt n`$, zero at and beyond $`4\sqrt n`$. On the intervening real annulus put $`u=(\|z\|^2/n-9)/7`$ and $`\chi=1-10u^3+15u^4-6u^5`$. This is $`C^2`$, with gradient $`O(n^{-1/2})`$, Hessian $`O(1/n)`$ and Laplacian $`O(1)`$. For real $`\|y\|\le\sqrt n`$ and standard normal $g$, differentiate $`M(s)=\mathbb E[(\chi e^{H_s})(y+\sqrt s\,g)]`$ using Gaussian integration by parts. Compact support justifies the derivative, including the right limit at zero. The residual contributes at most $`O(n\lambda^{21})M(s)`$ in absolute value. The other terms are the expectation of $`e^{H_s}(\Delta\chi/2+\nabla\chi\cdot\nabla H_s)`$, exponentially small since $`\|g\|\ge2\sqrt n`$ is required and $`|H_s|=O(n\lambda)`$ there on the annulus. Integrating the two differential inequalities from $`M(0)=e^{\lambda F(y)}\ge e^{-O(n\lambda)}`$ gives relative error $`o(1)`$. Replacing $`\chi e^{H_1}`$ by $`e^{\chi H_1}`$ changes the expectation by an exponentially small amount by the same tail estimate. Hence

```math
 \mathbb E e^{(\chi H_1)(y+g)}=(1+o(1))e^{\lambda F(y)}\quad\text{uniformly}. \qquad (3)
```

Give $`(x,z)`$ weight $`\exp((\chi H_1)(z)-\|z-tx\|^2/2)`$ relative to uniform signs and Lebesgue measure. By (3) at $`y=tx`$ and homogeneity, the visible law is within $`o(1)`$ TV of $`P_*`$. Given $z$ it is the product $`Q_z`$ with means $`\tanh(tz_i)`$. Its latent marginal $`\pi`$ has potential

```math
 V(z)=\tfrac12\|z\|^2-\sum_i\log\cosh(tz_i)-(\chi H_1)(z).
```

The Hessian is $`I+O(t^2+\lambda)`$ in operator norm **globally**, by the cutoff derivative bounds. Eventually $`I/2\preceq\nabla^2 V\preceq 2I`$. Evenness gives $`\nabla V(0)=0`$. Integration by parts gives $`n=\mathbb E_\pi Z\cdot\nabla V(Z)\ge\mathbb E_\pi\|Z\|^2/2`$. Also $`\pi\{\|Z\|\gt 3\sqrt n\}=e^{-\Omega(n)}`$ as an upper bound. Relative to standard Gaussian the unnormalized weight is between $`e^{-O(n\lambda)}`$ and $`e^{O(n\lambda)+t^2\|z\|^2/2}`$, so the exponential moment of $`\|g\|^2`$ at $`1/4`$ suffices.

## A deterministic map of a long binary string

First use a uniform string of length $B$ defined below. Put $m$ equal to the least power of four at least $n$, $`h=1/(2m)`$, $`K=16m\lceil\log_2(n+1)\rceil`$. Start at zero and compare to the ideal recursion with independent Gaussian vectors

```math
 Z_{r+1}=Z_r-h\nabla V(Z_r)+g_r/\sqrt m,\qquad 0\le r\lt K .
```

[Dalalyan and Karagulyan, Theorem 1(a), pp. 4–5](https://arxiv.org/pdf/1710.00095#page=5) corrects the earlier Dalalyan bound used in the initial version of this note. We use their coefficient $`1.65`$ in place of $`\sqrt{5/3}`$, leaving the order unchanged. The theorem applies with curvature $`1/2`$, smoothness $2$, $`h\le2/(1/2+2)`$ and noise scale $`\sqrt{2h}`$. In Euclidean Wasserstein distance,

```math
 W_2(\mathcal L(Z_K),\pi)\le(1-h/2)^K\sqrt{2n}+6.6\sqrt{hn}=O(1).
```

Constant error in this norm suffices. The Hessian of $`\sum_i\log\cosh(tz_i)`$ is bounded above by $`t^2 I`$. The product divergence is its first-order Taylor remainder and Pinsker gives

```math
 D(Q_z\Vert Q_w)\le t^2\|z-w\|^2/2,\qquad  \mathrm{TV}(Q_z,Q_w)\le t\|z-w\|/2 . \qquad (4)
```

Here is one deliberately slow specification of the bit work. Let $`L=\lceil80\log_2(n+1)\rceil`$ and $`B=KnL=O(n^2\log^2 n)`$. All integer ceilings in the parameters can be computed by power comparisons. To fix a deterministic convention use $L$ fractional bits for intermediate dyadic roundings with ties to even. In the exponential evaluations below take Taylor degree $`\lceil8c\rceil+L+4`$ and use exact rational arithmetic before rounding. Indeed $`j!\ge(j/\mathrm e)^j`$ makes the remainder below $`2^{-L-4}`$.

* For each noise coordinate invert a grid distribution on $`[-n,n]`$ of mesh $`a=n^{-8}`$ using its own $L$ bits. Use weights $`e^{-r^2/2}`$ at the grid points $r$, rounded within $`n^{-40}`$ to nonnegative dyadics. Divide cumulative weights by the total and round down to multiples of $`2^{-L}`$. The grid can be scanned twice with no table. Its TV from rounding and clipping a normal to the grid is $`O(n^{-7})`$. Indeed, integrating the unnormalized density over the nearest cells instead of multiplying grid values by $a$ costs $`O(na)`$ in summed absolute error by the bounded derivative, plus exponentially small endpoint errors. The normalizing integral is bounded away from zero. Rounding weights costs $`O(n\cdot n^{-40})`$ after scaling by $a$, and rounding the cumulative probabilities costs $`O(n^9 2^{-L})`$. Coupling through the rounded normal gives mean absolute error $`O(n^{-6})`$ by the diameter $`2n`$, the mesh and the Gaussian tail.
* Evaluate (2) coefficientwise over the rationals once. Time integrals are polynomial operations. There are $`O(n^{42})`$ possible spatial monomials per retained polynomial and a bounded number of time degrees. All multiplications involve bounded degree and fixed recursion depth. Denominators can use common powers of the input denominators, the dyadic scales and bounded integer factors from the fixed integrations. Summing polynomially many such terms has polynomial bit cost. Use the rational polynomial part of $`\nabla V`$ exactly at dyadic iterates. Approximate the hyperbolic tangent to $`n^{-8}`$ and round each update within $`n^{-8}`$ on a dyadic grid. Clip iterates to $`[-n^5,n^5]^n`$ on every input. Exponentials of the form $`e^{-c}`$ for $`0\le c\le\mathrm{poly}(n)`$ suffice for both the grid and the logistic probabilities. Taylor degree $`O(c+\log(n+1))`$ with a sufficiently large constant works by the remainder $`c^{j+1}/(j+1)!`$. Clamp to $`[0,1]`$ before division by $`1+e^{-c}`$. Numerators and denominators have polynomial bit length, and state rounding bounds their growth between iterations.
* On good retained data the drift map $`z\mapsto z-h\nabla V(z)`$ is nonexpansive and fixes zero. With bounded grid noise the norm is at most $`K\sqrt n(n+2n^{-8})\lt n^5`$ eventually, so clipping is inactive. Using independent copies of the above coupling and summing errors gives mean Euclidean distance $`O(Kn(n^{-6}+n^{-8}))=o(1)`$ from the ideal final iterate. Thus the output is coupled to $`\pi`$ with mean distance $`O(1)`$. The product error tends to zero by (4).
* If the computed vector is outside the ball of radius $`4\sqrt n`$, replace it by zero. This has probability $`o(1)`$ under uniform strings by the coupling, Markov at $`\sqrt n`$ and the latent tail bound. Compute each plus probability to within $`n^{-8}`$ on the grid $`2^{-L}`$, using fresh independent blocks of $L$ private bits for the actual output only. This rounding adds at most $`n^{-7}`$ TV.

Denote the resulting dyadic product for fixed string $r$ by $`D_r`$ and its uniform-string average by $`\bar D`$. We have $`\mathrm{TV}(\bar D,P_*)=o(1)`$. For **every** string the actual biases $`b_i`$ obey $`\sum_i b_i^2\le 32nt^2+8n^{-15}\le33nt^2`$ eventually, since $`|\tanh u|\le |u|`$. Consequently, for uniform signs $U$,

```math
 \mathbb E_U (D_r/U)^2=\prod_i(1+b_i^2)\le e^{33nt^2}. \qquad (5)
```

## Evaluating the short address

The encoder sends $`b=\lceil100nt^2\rceil`$ independent fair bits. Use the first $`2B+b-1`$ incident signs in lexicographic order as $`B+b-1`$ diagonal bits of a binary Toeplitz matrix $T$ of size $B$ by $b$ and a $B$-bit offset $u$. There are $`\binom{n-1}{3}`$ available, enough eventually. Use fair independent output if the supply is insufficient or contains a zero. At index $j$ the decoder computes

```math
 r(j)=Tj+u\pmod 2,\qquad Q_{\bar G}=2^{-b}\sum_{j\in\{0,1\}^b}D_{r(j)}. \qquad (6)
```

It evaluates just the indicated term. Storage and bit work for this additional operation are polynomial, even by dense matrix multiplication. Input storage costs $`O(n^4\log n)`$ bits. The only random draws at execution are the $b$ index bits and the $`nL`$ private output bits. In particular a replay at one fixed index and input always produces the same vector of probabilities.

Over the incident signs, conditional on their availability and the retained input, these strings are uniform and pairwise independent. For a nonzero binary vector $d$, $`Td`$ is uniform. With matrix entries indexed by row minus column, the first nonzero column of $d$ uses a new largest diagonal index in every successive row. The offset makes $`r(j)`$ uniform independently of $T$, so $`r(j)`$ is independent of $`r(j)+r(k)=T(j+k)`$ for $`j\ne k`$. This proves the pair assertion.

Center the densities at $`\bar D/U`$ in (6). Off-diagonal terms vanish in expected squared norm by pairwise independence. Thus (5) and Cauchy give

```math
 \mathbb E_{\rm signs}\mathrm{TV}(Q_{\bar G},\bar D)  \le \tfrac12\sqrt{2^{-b}e^{33nt^2}}=o(1),
```

since $`100\ln 2\gt 33`$ and $`nt^2=\Theta(n^{31/32})`$. Markov, the triangle inequality and a union bound with the omission and norm estimates give (1). All probabilities inside TV now condition on the entire supplied disorder. Pairwise independence was only an averaging device across inputs. In particular, simply deleting the signs from the observed input or replacing them by a fixed seed would invalidate this proof. With all bits zero in the matrix and offset, every address would give one product, ruled out on typical retained data by the product lower bound and the omission estimate.

## Resource comparison and checks

The earlier product lower bound $`\Omega(n^{15/16})`$ bits survives rounding by its vanishing-overlap proof and the uniform log perturbation. The matching existential upper there and the soft-covering comparison [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) leave selection and storage of the list free. Here the gap between $`15/16`$ and $`31/32`$ in the bit exponent remains. The polynomial is of very high degree. This is an implementability result with no practical speed claim.

[Parallel Sampling from the Ising p-Spin Model, Theorem 1](https://arxiv.org/pdf/2607.12348#page=3) gives high-temperature word sampling under its disorder convention and parallel work model. It does not require independent coordinates given a short address. The Langevin theorem used above supplies a continuous approximation bound. The input-dependent list and finite-bit conversion require separate arguments. [MIX's profile construction](j20-mix-profile-deployment.md) `8d3e698e6` charges polynomial work for a low-rank observable and allows quadratic visible components. Here there is no low-rank hypothesis, the known coefficients themselves supply the list variation and every implemented conditional law is exactly product. No matching prior implication was located. No priority claim.

The finite replay tests the cutoff, grid inversion, cumulative errors, pairwise addressing and density variance. Lean checks normalization, cumulative error, the rounded bias inequality and cancellation of the off-diagonal sum given the mixed moment identities. The heat, Gaussian and bit-complexity arguments are by hand. From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout,

```sh
python3.13 -B metrics/information-dec20b/j20-depend-quartic-product-sampler.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quartic-product-sampler.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
