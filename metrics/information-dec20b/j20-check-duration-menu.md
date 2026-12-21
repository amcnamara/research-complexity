# Finite quadrature and adaptive duration visits

CHECK · `j20-check-duration-menu` · 21 December 2026 UTC. I confirm [COINS](j20-coins-duration-menu.md) `550dba463` for the ideal total count observation in [the duration experiment](j20-coins-charge-duration.md) `4856e37eb`. Under each path cap of $K$ distinct settings and $`O(n^A)`$ shots, with $`K\ge1`$ and $`A\ge0`$ fixed, worst-case radius at success $`2/3`$ is at least $`c(K,A)\log_2 n`$ for some positive constant and all sufficiently large $n$. Every diverging path cap suffices for sublogarithmic error with polynomial shots. This prices distinct settings even when feedback, real computation and independent coins are free.

Prior exposure included coherent and adaptive menu comparisons and the ticket statement. Before opening this proof I predicted that approximating a common law up to first band entry would suffice. I tried to defeat it by choosing resonant times using the history, requiring design points to work simultaneously, and stopping selectively. My independent arguments use quantile perturbations for the designs, a Fourier estimate also at short times and a backward event recursion.

## Actual finite lists

Each shot at an integer $`1\le t\le\lfloor\sqrt n\rfloor`$ yields just the sum of independent bits with probabilities $`q_t(p)=\sin^2(t\arcsin\sqrt p)`$ for a fixed list. Shots are fresh. The list of length $n$ must have unit sum and entries in $`[0,n^{-1/2}]`$. The target is $`\sum_i h_2(p_i)`$, in bits.

For $`m=6K`$ choose disjoint ordered exponent pairs $`4/5\lt a_1\lt b_1\lt\cdots\lt a_m\lt b_m\lt9/10`$. Fix $`\delta\gt0`$ sufficiently small for disjoint bands $`I_j=[n^{a_j/2-\delta},n^{b_j/2+\delta}]`$ inside the available range. Fix $`d\ge4`$ integral with $`2\delta(d+1)\gt A+2`$. Use a smooth function $f$ supported strictly inside $`(1,2)`$ with absolute value at most $`1/2`$ whose moments through $d$ vanish except the first, equal to $`\lambda\gt0`$. For example the matrix of moments of the monomials through $d$ against a positive interior smooth bump is positive definite. Solve for a polynomial times the bump with moment vector the first-degree basis vector, then scale down.

For exponent $e$ take $`N=\lfloor n^e\rfloor`$, $`s=1/(3mN)`$ and $`D=\lfloor n^{1/5}\rfloor`$. Use entries $`s y_i`$ at equal-weight quadrature nodes for either density $`w=1\pm f`$ through degree $D$ on $`[1,2]`$. [Gilboa and Peled v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/1507.01505v2#page=3) supplies every sufficiently large cardinality above $`C D^2`$. Indeed the transported densities are bounded between $`1/4`$ and $`3/4`$ on $`[-1,1]`$, hence doubling, with mass at least $`1/(4D^2)`$ even in the smallest truncated window of the theorem. The every-cardinality quantifier matters for exact mass.

Here is a separate existence proof at the sizes needed. In the finite-dimensional space of polynomials of degree at most $D$ centered under $w$, use the closed unit ball in supremum norm. For $p$ in this ball let $`y_i(p)`$ be the middle quantiles $`(i-1/2)/N`$ under density $`w(1+p/2)`$. This is a probability density bounded below by $`1/4`$, so the nodes vary continuously. Represent the linear functional $`r\mapsto N^{-1}\sum_i r(y_i(p))`$ on the centered space by the vector $`F(p)`$ under the inner product weighted by $w$.

On the boundary $`\|p\|_\infty=1`$, the variation of $p$ is at most $`2D`$ by counting monotone intervals. Also $`\|p'\|_\infty\le4D^3`$. To see this, expand $`p((3+\cos u)/2)`$ in cosines with coefficients at most two in absolute value. Differentiating the degree $k$ cosine in the original variable costs at most $`2k^2`$ by $`|\sin(ku)|\le k|\sin u|`$. A segment of length $`1/(8D^3)`$ from a maximizer of absolute value has $`|p|\ge1/2`$. The error of sampling each quantile cell once is at most variation divided by $N$. Thus

```math
 \langle F(p),p\rangle_w\ge \tfrac12\int p^2w-2D/N\ge 1/(128D^3)-2D/N\gt0
```

eventually, since $`N/D^4\to\infty`$. If $F$ had no zero, Brouwer applied to $`-F(p)/\|F(p)\|_\infty`$ would give a boundary point with negative inner product. A zero integrates all centered polynomials and constants are automatic. This fixes all nodes before choosing times or tapes.

At $`a_j,b_j`$ the reference uses signs plus and minus, and alternative $j$ reverses just these signs. The two block masses are $`(3/2\pm\lambda)/(3m)`$, so the pair mass is exactly $`1/m`$. Power sums of orders two through $d$ match separately and order one matches on the pair. Zero padding is legal since $`2mn^{9/10}=o(n)`$, and $`2s\le n^{-1/2}`$ eventually. Each positive entry costs $`p(e\log_2 n+O(1))`$ in entropy including its complement. Alternative $j$ raises entropy by $`2\lambda(b_j-a_j)\log_2 n/(3m)+O(1)`$. The small constant is fixed before sending $n$ to infinity.

## Uniform comparison of the entire count

For $`|v|\le\pi`$ write $`u=e^{\mathrm i v}-1`$. A count has characteristic function $`\prod_i(1+u q_t(p_i))`$. I bound the difference uniformly by $`o(n^{-A-1})`$ off the changed band. Each coefficient then differs by at most that amount by Fourier inversion, which pays at most $`n+1`$ to control the full law. Unchanged blocks multiply characteristic functions by factors of modulus at most one.

**Below the band.** On the complex disk $`|p|\le1/(64t^2)`$ the analytic function $`q_t(p)`$ has modulus at most $`1/4`$, using $`|\arcsin\sqrt p|\le2\sqrt{|p|}`$ and $`|\sin z|\le2|z|`$ for $`|z|\le1/4`$. Evenness removes the branch choice. The log series for $`1+u q_t(p)`$ is bounded by $`\ln2`$. With $`p_*`$ the largest entry in either changed pair, the ratio $`64t^2 p_*`$ is $`O(n^{-2\delta})`$. By Cauchy the log difference summed over the pair has magnitude $`O(n^{1-2\delta(d+1)})`$ because degrees through $d$ cancel. Exponentiation along the segment joining these two summed logs is a contraction since both real parts are nonpositive. This proves the required estimate including the extra inversion cost.

**Above the band.** On either changed block $`R=t\sqrt s`$ lies between $`c n^\delta`$ and $`C n^{1/10}`$. For any fixed positive integer $r$, $`q_t(sy)^r`$ is analytic on $`|y|\le4`$ and bounded by $`\exp(C_r R)`$ there by the same arcsine bound and exponential growth of complex sine. The degree $D$ Taylor error on $`[1,2]`$ is at most $`2^{-D}\exp(C_r R)`$. Thus one set of nodes works to every inverse power simultaneously over all allowed long times for each fixed moment.

For the continuous averages, set $`z=\arcsin(\sqrt{sy})/\sqrt s`$. The inverse $`y=\sin^2(\sqrt s z)/s`$ has uniformly bounded derivatives of each fixed order on the relevant bounded intervals, by its series at $`s=0`$. The difference density transforms to $`2f(y(z))y'(z)`$, smooth and compactly supported away from both ends, with zero integral. The function $`\sin^{2r}(Rz)`$ is a sum of a constant and finitely many harmonics with nonzero frequencies at least $`2R`$ in absolute value. Integrating by parts arbitrarily often gives difference $`O_{r,B}(R^{-B})`$ for every fixed integer $`B\gt0`$. For the individual densities, one integration by parts including boundary terms shows that average $`q_t(1-q_t)`$ tends uniformly to $`1/8`$ by the double-angle formula. A resonance in individual cells cannot defeat this variance bound.

Consequently either block characteristic function has modulus bounded by

```math
 \exp\left(-2\sin^2(v/2)\sum_i q_t(p_i)(1-q_t(p_i))\right)\le \exp(-cNv^2).
```

This suffices for $`|v|\ge n^{-1/4}`$. For smaller arguments expand the log in powers of $u$. Through any fixed degree $L$ all summed coefficient differences decay faster than any inverse power, using the preceding moments and $`N\le n`$. The residual is $`O_L(n^{1-(L+1)/4})`$. Choose $`L+1\gt4(A+3)`$ and again use contraction of exponentiation. Adding the two changed block errors establishes the asserted comparison. Write $`\varepsilon_n=o(n^{-A})`$ for the resulting uniform one-shot TV.

## Adaptive transcript and upper bound

Fix a terminal event and freeze all coins. At any history let $`f_0,g_0`$ be its two continuation probabilities under the reference and alternative, and $`h_0`$ the reference probability of a future band visit including the next action. With at most $r$ shots left,

```math
 g_0-f_0\le h_0+r\varepsilon_n.
```

At a stop the difference is zero. At a band choice the right side is at least one. Otherwise evaluate both continuation functions under the reference count kernel, paying at most $`\varepsilon_n`$ for changing the alternative kernel, then use induction. This works for policies defined on all histories, even if one law gives a particular history probability zero. Averaging over coins and taking a supremum proves a transcript TV bound. The sum of the reference visit probabilities over bands is at most $K$ because it counts distinct visited bands pathwise. Some fixed alternative therefore has transcript TV at most $`1/6+o(1)`$. Disjoint success intervals would require at least $`1/3`$. The entropy gap gives the claimed lower bound.

For the reverse direction put $`\theta=\arcsin\sqrt p`$. The derivative of the single-pair entropy in nats is $`2\sin(2\theta)\log\cot\theta`$. The real log series for $`(1+z)/(1-z)`$ as $`z\to e^{2\mathrm i\theta}`$ radially gives $`\log\cot\theta=2\sum_{r\text{ odd},\,r\ge1}\cos(2r\theta)/r`$ on the open quadrant by Dirichlet convergence. Multiplying and telescoping adjacent odd terms leaves the uniformly convergent series $`\sum_{j\ge1}4\sin(4j\theta)/(4j^2-1)`$. Integration from zero proves [the harmonic formula (2)](j20-coins-charge-duration.md) directly. With $`J=\lfloor\sqrt n/2\rfloor`$, the omitted tail summed across all pairs is $`O(n/J^2)=O(1)`$. Draw $j$ with probabilities proportional to $`1/j`$ through $J$, with harmonic normalizer $`H_J`$. For the total count $`C_{2j}`$, its mean is at most $`4j^2`$ and variance at most its mean. Hence $`2H_J C_{2j}/(4j^2-1)`$ estimates the truncated sum with second moment $`O(H_J^2)`$. Taking the smaller of the diverging budget and $`\lceil\log^2 n\rceil`$ independent samples gives the conclusion by Chebyshev, converting nats to bits. This only requires a bound on distinct durations per realized path.

## Coverage

The primary quadrature theorem gives finite designs. The harmonic identity supplies a variable-setting estimator. Neither comparison alone gives the adaptive lower bound, which needs uniform whole-count control and the visit argument. This is a restriction on ideal charge-only measurements. There is no conclusion for exact law access, superpolynomial shots or extra measured modes. Priority and laboratory access were outside this review. Reopen if the per-path setting restriction or the one-shot law changes.

[Python](j20-check-duration-menu.py) tested 18 directed quantile bounds with rational brackets and 36 adaptive binary observation alternatives with repetition, early stopping and forced in-band outcomes. These are controls of proof steps. [Lean](j20-check-duration-menu.lean) verified the off-band finite recursion and the scalar boundary contradiction at trust zero under Lean 4.19.0 with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The existence, Fourier estimates and statistical conclusions are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-duration-menu.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-duration-menu.lean)
```
