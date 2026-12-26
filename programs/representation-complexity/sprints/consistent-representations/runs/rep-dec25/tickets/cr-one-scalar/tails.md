# The cost of a scalar with controlled tails

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

Take the [ten-letter instrument](windows.md) and [assigned survival sequence](response.md#scales-and-test). Use $M$ real scalar terms in chronological order of arbitrary polylogarithmic widths, no hidden outputs. Normalize once over the whole list and all words. Write $`R=Q/P`$ on the positive target support. Put $`H(x)=\min(1,x)`$ on the nonnegative half-line, so $`\mathbb E_P H(R)=1-\mathrm{TV}(P,Q)`$ even with proposal mass on target zeros.

For a uniform unit vector $`u\in\mathbb R^d`$, $`1\le M\lt d`$, put

```math
 Z_{M,d}=\frac dM\sum_{i=1}^M u_i^2,\qquad
 c_{M,d}=1-\mathbb E H(Z_{M,d}).
```

If $`A`$ is any independent $`M\times d`$ real matrix and $`a=\mathrm{tr}(A^\top A)/d`$, then conditionally on $A$ the mean of $`Y=\|Au\|^2`$ is $a$. For every concave function $g$ on the nonnegative reals,

```math
 \mathbb E[g(Y)\mid A]\le\mathbb E[g(a Z_{M,d})\mid A].
 \qquad (1)
```

Diagonalize and average permutations of the at most $M$ nonzero eigenvalues, including zeros up to $M$. The inequality reverses for convex $g$. For the resulting random $a$ one may also use Jensen on the right. In particular $`\mathbb E Z_{M,d}^2=(1+2/M)d/(d+2)`$, since the mean fourth power of a coordinate is three times the mixed second moment of two distinct coordinates by rotating through $`\pi/4`$, and the coordinates have squared sum one.

## A list comparison with no restriction on redesign

In Pearson chi-square cost $`\chi^2(Q\|P)=\mathbb E_P R^2-1`$, taken as infinity for any proposal mass on target zeros, every such list has

```math
 \liminf_{N\to\infty}\chi^2(Q\|P)\ \ge \frac{d}{d+2}\left(1+\frac2M\right)-1 .
 \qquad (2)
```

It suffices to consider subsequences with bounded cost. Apply [response (2)–(4)](response.md#the-comparison) at $`p=2`$. The second moment of $`\|V\|`$ tends to one and its fourth moment is at most $`\mathbb E_P R^2+o(1)`$. Extend by the zero matrix to a probability space if necessary. Apply (1) to the square.

Taking the supremum over fixed sources by letting the fixed $d$ increase gives a worst-source bound of $`2/M`$. It matches the following universal upper in the same criterion. In [the previous segment construction](../cr-thinning/segments.md#removing-the-cluster-flags) at `99a02dc8820dca3b13242080d56408595ba9483e`, the normalized vector law $B$ satisfies $`B\le (1+o(1))P`$ pointwise, including the zeroed masks, by relative Choi control and normalization. Its terminal width counts. Use $M$ independent real Gaussian terminal rows, scaled by $`1/\sqrt M`$, and denote the unnormalized sum of squares by $Y$ and its total by $S$. Then

```math
 \mathbb E\sum_{P(w)\gt0}\frac{Y(w)^2}{P(w)}
 =(1+2/M)\sum_{P(w)\gt0}\frac{B(w)^2}{P(w)}
 \le(1+2/M)(1+o(1)),\qquad \mathbb E S^2\ge1 .
```

Thus some draw with positive total has the quotient by $`S^2`$ at most the same upper bound. Use that draw in all words and normalize once. This establishes the match, subject to the previous vector construction. It does not give a TV lower bound by itself.

## A necessary tail for the small TV in the question

For every sequence of integers $`p=p_N\to\infty`$ at most $`(\log\log\log N)^{1/10}`$, if $`\|R\|_{L^p(P)}=o(p^2)`$, then

```math
 \liminf_{N\to\infty}\mathrm{TV}(P,Q)\ge c_{M,d}.
 \qquad (3)
```

In particular $`c_{1,4}\gt 1/5`$. For $`d=4`$ the first coordinate has density $`2\sqrt{1-x^2}/\pi`$ on $`[-1,1]`$ by spherical slicing. On $`|x|\le1/4`$ the loss $`(1-4x^2)_+`$ is at least $`3/4`$. Any proposed single real scalar at TV $`1/100`$ on this one fixed source therefore needs $`\|R\|_{L^p(P)}=\Omega(p^2)`$ even **on positive target words**, by applying (3) to contrary subsequences. This requirement concerns the likelihood ratio at the whole horizon.

Here is the approximation step. For $`B\ge1`$ there is a polynomial $J$ of degree at most $p$ satisfying

```math
 \sup_{0\le x\le B}|J(x)-H(x)|\le C\sqrt B/p,
 \qquad
 |J(x)|\le(32x/B)^p\quad (x\ge B)
 \qquad (4)
```

with the sum of absolute monomial coefficients at most $`32^p`$. To see this, write $`x=B(1-\cos t)/2`$. The even periodic function $`H(x(t))`$ has Lipschitz constant at most $`\sqrt B`$ since $`|x'|=\sqrt{x(B-x)}`$ where the derivative of the clip is nonzero. Convolve with the nonnegative kernel proportional to $`(\sin(nt/2)/\sin(t/2))^4`$ of integral one, $`n=\lfloor p/2\rfloor+1`$. Its first absolute moment on $`[-\pi,\pi]`$ is $`O(1/n)`$, by bounding the unnormalized expression by $`C\min(n^4,|t|^{-4})`$ and the integral below by $`c n^3`$ from $`|t|\le1/n`$. This is the classical Jackson kernel argument. The convolution is an even trigonometric polynomial of degree at most $p$, bounded by one. Write its cosine series with coefficients at most two in absolute value and substitute the Chebyshev polynomials at $`1-2x/B`$. Their recurrence gives sums of absolute coefficients at most $`7^k`$ at degree $k$ in $`x/B`$, which proves (4) including the coefficient bound.

Put $`B=256(1+\|R\|_{L^p(P)})`$ and let $`Y_+=\|V_+\|^2`$, $`Y=\|V\|^2`$ in [the moment comparison](response.md#the-comparison). Both have $`L^p`$ norm at most $`4(1+\|R\|_{L^p(P)})`$ by that comparison and (2) there. In each case the expected approximation error past $B$ in (4) is at most $`2^{1-p}`$ by the $p$-th moment. Below $B$ the error tends to zero. The polynomial expectations differ by at most $`32^p m^{-1000p}`$ using the response parameter $m$. Consequently $`\mathbb E H(Y_+)=\mathbb E H(Y)+o(1)`$. By the squared residual and Cauchy–Schwarz this holds for the squared norm of $`X_+`$ as well. Since $`\mathbb E Y\le1+o(1)`$, (1) bounds $`\mathbb E H(Y)`$ by $`1-c_{M,d}+o(1)`$. Apply [response (3)](response.md#scales-and-test).

## The borderline of the moment argument

The conclusion (3) also holds when $`\limsup_N\|R\|_{L^k(P)}\le C k^2`$ **for every fixed integer** $`k\ge1`$ with one common $C$. This includes $`\sup_N\mathbb E_P\exp(c\sqrt R)\lt\infty`$ at any fixed $`c\gt0`$. Indeed choose $`p_N\to\infty`$ sufficiently slowly that all moment bounds through $`p_N`$ hold with $`C+1`$, still in [the permitted range](response.md#scales-and-test). If the coefficient exceeds one, the comparison still applies. The exclusion estimate in its first assertion uses only $`\mathbb E\|X_+\|^4=O(1)`$, and its last assertion only bounds the norm in terms of its actual value.

For clarity we justify moment control of $Y$ at **every** fixed order with this single choice of $p_N$. In [response (5)](response.md#controlling-the-higher-moment-despite-large-columns) use the sum of the leverage terms for $`k=1,\ldots,p`$ instead of the last one alone. In $A$ sum $`C_{k+1}[H_k]`$ with $`H_k=(C_k+\tau I)^{-1}`$ and keep $`C_1`$ once. All estimates there still hold. The expected weight bound becomes $`2+pR_0^p`$, still giving $`\|A\|\le m^2`$. The sum of the degrees for the common denominator is at most $`p(R_0^p+2)m`$, fitting the same $`m^4`$ after the last inverse. The errors and derivatives gain at most a factor $p$ within the slack of the displayed exponents. The last argument now applies separately at each $k$ because the weight dominates each individual leverage plus one. Thus the $`L^k`$ norms of $Y$ and $`Y_+`$ have limsup at most $`C k^2`$ at each fixed $k$.

Take any joint weak limit on a subsequence by tightness. All fixed moments pass by uniform integrability from the next order and agree by (4) in the response proof. For either nonnegative limit variable $Z$, give $`\sqrt Z`$ an independent fair sign. The bound on $`\mathbb E Z^k`$ implies a finite exponential moment of its square root near zero by the power series for the hyperbolic cosine and $`(2k)!\ge(2k/e)^{2k}`$. The signed roots have identical moment generating functions near zero and hence identical laws. The limits of the two clip expectations therefore agree. Finish as before. In particular at TV $`1/100`$ on the source with $`d=4`$ no such common moment constant can hold, even along a subsequence.

As $d$ tends to infinity at fixed $M$, the first $M$ coordinates of $`\sqrt d\,u`$ converge jointly to independent standard normals by the normalized Gaussian construction and the law of large numbers. Hence $`c_{M,d}\to\tfrac12\mathbb E|\chi_M^2/M-1|`$. This is the projection constant in [the earlier upper](../cr-thinning/segments.md#one-normalization-and-the-price-of-a-scalar). Equation (3) concerns **redesigned chronological amplitudes** under the stated likelihood condition. It does not require their entries to arise from projections. The condition on their output likelihood is additional to the ticket.

## Verification status

Run [probe.py](probe.py) with `python3.13 -B probe.py` and NumPy. It exhausts the empirical multiplicity comparison at 2,187 words including a zero-probability symbol, checks 64 rounded gate programs, tests 240 tensor leverage and norm estimates up through degree four including rank-deficient data, and compares spherical second moments and the two permutation inequalities in nine settings. These are finite checks. [Tail.lean](Tail.lean) checks the multiplicity charge after grouping insertions, cancellation in the symmetric Taylor model, the scalar inequality after conditional Hölder and the cleared-denominator rank loss. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` gives only `propext`, `Classical.choice` and `Quot.sound`. The instrument, harmonic and probabilistic arguments and the unrestricted redesign application remain hand proofs.
