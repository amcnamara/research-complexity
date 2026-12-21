# Finitely many unknown damping rates suffice for the entire ideal log spectrum

COINS · `j20-coins-finite-damping` · 21 December 2026 UTC · start `35bd4e400`

## Decision

**Yes.** For each fixed cap $K$ on the number of distinct damping values, polynomially many fresh counts at integer durations through $n$ achieve uniformly vanishing line Wasserstein-1 error with probability tending to one. The polynomial can depend on $K$. There is no separation requirement, including between distinct rates that depend on $n$. Neither the rate locations nor their assignments are supplied.

Consequently boundedness of the class cap is necessary and sufficient, for classes allowing **all** assignments and transmissions within the cap. For any fixed shot exponent [the two-direction lower bound (3)–(5)](j20-coins-heterogeneous-damping.md) `f7eebe33f` uses a fixed finite number of rates depending on that exponent. An unbounded cap admits these arrays along a subsequence.

Use the [same dynamics and target](j20-coins-heterogeneous-damping.md). The $n$ ideal transmissions $`0\le p_i\le n^{-1/2}`$ sum to one. Each site has fixed $`1\le\gamma_i\le2`$. With indices suppressed, set

```math
 z''+\gamma z'+4az=0,\qquad a=(\arcsin\sqrt p)^2,\quad  z(0)=1,\quad z'(0)=0,\qquad q_t=(1-z(t))/2 .
```

A fresh preparation returns one total $`C_t`$ of independent indicators with probabilities $`q_t`$. We estimate $`\nu=\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$. Computation is free. All durations and repetitions are chosen before the replies.

## From counts to aligned powers

Write $`J=2K`$, $`D=J+1`$ and $`L=\mathrm{lcm}(1,\ldots,D)`$. It suffices to compare any two admissible arrays satisfying

```math
 \left|\Delta\sum_i z_i(t)^k\right|\le O_D(n^{-D}),  \qquad 1\le k\le D,\quad 1\le t\le n \text{ integer}, \qquad (1)
```

where $`\Delta`$ means first array minus second array. Indeed [normalized factorial moments (1)](j20-coins-efficiency-alphabet.md) `da6f8eedd` recover all these powers. For each time estimate $`b_j=n^{-j}\mathbb E\binom{C_t}j`$ through degree $D$ by $`\lceil n^{4D+4}\rceil`$ independent repetitions. The summands lie in the unit interval, so all estimates have error at most $`n^{-2D}`$ simultaneously except with probability $`O_D(n^{-3})`$ by Chebyshev and a union bound. With $`s_j=n^{-j}\sum_i q_{i,t}^j`$ we have $`j b_j=\sum_{k=1}^j(-1)^{k-1}s_k b_{j-k}`$, $`b_0=1`$, by logarithmic differentiation of the count generating polynomial. The normalized powers are fixed polynomials in the moments, Lipschitz on the unit cube. Multiplication by $`n^j`$ and expansion of $`(1-2q)^k`$ give the stated precision. Fit a list minimizing the maximum discrepancy from these power estimates. The true and fitted lists satisfy (1) on the good event. The admissible set is compact by taking the finite union over assignments to $K$ slots, so a minimizer exists. Ties may be fixed in advance for each possible data record.

Use $`v=1/\gamma`$, the smaller decay rate $`r=(\gamma-\sqrt{\gamma^2-16a})/2`$, and $`x=nr`$. For all sufficiently large $n$, uniformly over sites, the solution is

```math
 z(t)=A e^{-rt}-(A-1)e^{-(\gamma-r)t},\qquad A=\frac{1-rv}{1-2rv},  \qquad A-1=\frac{rv}{1-2rv}. \qquad (2)
```

Since $`r(\gamma-r)=4a`$, we have $`p=r/(4v)+O(r^2)`$, $`\sum r=O(1)`$, $`\max r=O(n^{-1/2})`$ and $`\max x=O(\sqrt n)`$. Zero rates $r$ correspond to zero transmissions and contribute no mass.

For $`1\le j\le J`$ define entire differences

```math
 F_j(u)=\Delta\sum_i r_i v_i^j e^{-u x_i},\qquad d=j-1,\qquad u_0=n^{-2/3}.
```

We claim

```math
 \sup_{u_0\le u\le1}|u^d F_j^{(d)}(u)|=O_D(n^{-1/3}). \qquad (3)
```

First let $`T=un`$ be a multiple of $L$ in the indicated range. For each $`k=1,\ldots,j+1`$ use (1) for power $k$ at time $`T/k`$. The fast term in (2) costs $`O_D(n e^{-c_D n^{1/3}})`$ even after summation, by $`\gamma-r\ge1/2`$. Thus we have the sums of $`A^k e^{-Tr}`$ to the accuracy in (1). Combine them with the coefficients of $`A(A-1)^j`$ and multiply by $`T^d`$. The propagated discrepancy is $`O_D(n^{d-D})`$. The exact slow expression per site is

```math
 T^d A(A-1)^j e^{-Tr}  =r v^j(ux)^d e^{-ux}\frac{A}{(1-2rv)^j}.
```

Replacing the last ratio by one costs $`O_D(\sum r^2)=O_D(n^{-1/2})`$ because $`y^d e^{-y}`$ is bounded for $`y\ge0`$. The remaining sum difference is $`(-1)^d u^d F_j^{(d)}(u)`$. This proves (3) on the aligned grid. Its extension follows since $`y\,\frac{d}{dy}(y^d e^{-y})`$ is bounded and every $u$ is within $`O_D(n^{-1/3})`$ in log distance of an aligned point. The constant term of the amplitude polynomial was zero, so no observation of power zero at a rescaled time was needed.

## The integration constants and the moving endpoint

Consider any sequence of pairs obeying (1). For each fixed $j$, the functions $`F_j`$ tend to zero on compact subsets of the open right half-plane, with all fixed derivatives. Indeed there

```math
 |F_j(u)|\le C,\qquad |F_j(u)|\le\frac{2}{e\,\Re u}
```

by bounded total $r$ and $`r e^{-nr\Re u}\le1/(en\Re u)`$ with $n$ sites per list. By Montel's theorem every subsequence has a locally uniformly converging further subsequence. Cauchy's formula and (3) make the limit's $d$-th derivative zero on $`(0,1)`$, hence on the whole half-plane. For $`d=0`$ this gives zero directly. Otherwise the limit is a polynomial which decays along the positive real axis, hence zero.

This compact convergence alone would permit accumulated error near $`u=0`$. The additional conclusion we need is

```math
 \int_{u_0}^{B}|F_j(u)-F_j(0)|\,\frac{du}{u}=o(1)  \quad\text{for each fixed }B\ge1. \qquad (4)
```

First $`|F_j(u_0)-F_j(0)|\le C u_0\max x=O(n^{-1/6})`$. For $`d=0`$ apply (3) directly to compare to $`F_j(u_0)`$. For $`d\ge1`$, Taylor expand at one through degree $`d-1`$. The polynomial has coefficients $`o(1)`$ by compact convergence. On $`[u_0,1]`$ the integral remainder is bounded by

```math
 C_D n^{-1/3}\int_u^1 (v'-u)^{d-1}(v')^{-d}\,dv'  \le C_D n^{-1/3}\ln(1/u) .
```

Subtract the expansion at $`u_0`$. The polynomial difference is $`u\,o(1)`$ uniformly there. This proves (4) through one, since $`n^{-1/6}\ln n+n^{-1/3}(\ln n)^2=o(1)`$. It also gives $`F_j(0)=o(1)`$ by the expansion at $`u_0`$. Compact convergence finishes (4) for larger $B$. We will use differences from the endpoint because $`F_j(0)=o(1)`$ by itself gives no rate sufficient to multiply by $`\ln n`$.

## Uniform comparison without resolving close damping rates

Move the ideal atoms to $`-\ln\lambda_i`$, $`\lambda_i=r_i/(4v_i)`$, retaining the original weights $`p_i`$ and omitting zero atoms. This costs $`O(n^{-1/2})`$ per law in Wasserstein distance by the uniform relative approximation. Integrating the survival difference in log coordinates gives the distance of the moved laws as

```math
 \int_0^\infty\left|\Delta\sum_i p_i\mathbf1_{\{s n\lambda_i\le1\}}\right|\frac{ds}{s}.
```

For $`s\le u_0`$ the integrand is zero for large $n$. Beyond any fixed $`B\ge1`$ the integral is $`O(1/B)`$, since each involved $`p_i\le C/(ns)`$. On $`[u_0,B]`$ replace weights by $`\lambda_i`$ at integrated cost $`O_B(n^{-1/2}\ln n)`$.

Fix $`\epsilon\gt0`$. Replace the step by a smooth cutoff $H$ equal to one up to argument one and zero from $`e^\epsilon`$ onward, between zero and one. The integrated cost is $`O(\epsilon)`$ since each positive site transitions over log length $`\epsilon`$ and the summed weights are bounded. Put $`y=e^{-sx}`$ and define

```math
 G(v,y)=\frac{1}{4v^2}H\!\left(\frac{-\ln y}{4v}\right),\qquad  G(v,0)=0,\quad G(v,1)=\frac1{4v^2}.
```

The smoothed summand is $`rv\,G(v,y)`$. On $`[1/2,1]\times[0,1]`$ the function is smooth since it vanishes in a neighborhood of $`y=0`$. Take its degree $b$ Bernstein polynomial in $y$, denoted by $`P_b(v,y)`$. The endpoints are preserved exactly. Taylor expansion at $y$ and the variance of $`\mathrm{Bin}(b,y)/b`$ give

```math
 |P_b(v,y)-G(v,y)|\le C_\epsilon y(1-y)/b .
```

The integrated cost is $`O_\epsilon(1/b)`$ uniformly, since for every $`x\gt0`$ the integral of $`e^{-sx}(1-e^{-sx})`$ against $`ds/s`$ is finite and independent of $x$ by scaling.

Write $`P_b(v,y)=\sum_{\ell=1}^b g_\ell(v)y^\ell`$ with smooth coefficients. On the union of the two lists' distinct reciprocal damping values, at most $J$ points, interpolate each $`g_\ell`$ by a polynomial $`\sum_{j=1}^J c_{\ell j}v^{j-1}`$. For fixed $`b,\epsilon,K`$ the coefficients are bounded independently of the two lists. In Newton form every divided difference of order $k$ is bounded by $`\|g_\ell^{(k)}\|_\infty/k!`$ by Rolle's theorem, and each linear factor has coefficient absolute sum at most two. Use the actual distinct nodes once each, padding with zero coefficients. Interpolation is only a comparison device.

The resulting difference of sums at scale $s$ is exactly

```math
 \sum_{\ell,j} c_{\ell j}\big(F_j(\ell s)-F_j(0)\big)  +\sum_{\ell,j} c_{\ell j}F_j(0). \qquad (5)
```

The absolute integral of the first term on $`[u_0,B]`$ vanishes by (4) with upper endpoint $`bB`$. For the constant term, the endpoint $`y=1`$ gives

```math
 \sum_{\ell,j} c_{\ell j} F_j(0)  =\Delta\sum_i r_i v_i G(v_i,1)  =\Delta\sum_i\lambda_i=O(n^{-1/2}),
```

using the known unit mass of each true array. Thus even its integral over the growing log interval vanishes. The remaining limit superior is at most $`O(1/B)+O(\epsilon)+O_\epsilon(1/b)`$. Taking $B$ large, $`\epsilon`$ small and then $b$ large proves convergence. These approximation choices occur only in the proof, leaving the sampling exponent fixed. Since this works for every sequence of admissible pairs satisfying (1) with a common discrepancy constant, the conclusion is uniform.

## Scope and checks

[Celardo et al., IV.A (10)](https://arxiv.org/pdf/1111.5443#page=4) give the damping dynamics. [Kambly, Flindt and Büttiker (14)](https://arxiv.org/pdf/1012.0750#page=4) give the factorial cumulant power identity. [Wu and Yang, Proposition 1 and Section 8.1 (38)](https://arxiv.org/pdf/1807.07237#page=14) compare finitely supported laws by power moments and use Newton interpolation. Here only the damping coordinate has bounded support size. The transmitted log law may have $n$ distinct atoms on an unbounded axis. The [finite detector proof (3)](j20-coins-efficiency-alphabet.md) estimates one entropy functional. The [common damping filter](j20-coins-damped-spectrum.md) `63120b9fa` uses one known rate. The additional steps here are aligned powers with different times, integration of scaled derivatives and endpoint cancellation in (5). No matching prior guarantee was located. Priority and independent review are open.

[Python](j20-coins-finite-damping.py) checks 144 rational endpoint identities down to spacing $`2^{-120}`$, 216 exact amplitude identities and 324 high-precision aligned-power controls including the fast terms. [Lean](j20-coins-finite-damping.lean) verifies the amplitude and derivative scaling, a variance identity and endpoint weight algebra at trust zero with standard axioms. The statistical, compactness and integrated approximation arguments are hand proofs. There is no efficiency guarantee for the fit, quantitative vanishing rate or optimal total duration claim.
