# A grid that fits inside the common restriction

Let $f,g$ be real polynomials of degree at most $d$ on $N$ Boolean variables. Require $`1\le |f|,|g|\le e^L`$ everywhere, with $`L\ge\sqrt N`$ and $`d\le 10 L`$. We show that along any sequence

```math
 L=o(N^{3/4}/\sqrt{\ln N})                                               \qquad (1)
```

the sign pair cannot compute exact parity by AND, even up to complementing parity. This intermediate statement has no uniformity or symmetry assumption. It gives a quantitative result for [the actual oracle boards](#consequence-for-two-printed-boards) after one common specialization. The three rejecting cells already suffice in the contradiction.

## Parameters and slopes

Use the notation of [the restriction lemma](restriction.md#comparing-exteriors-on-an-interval-of-slopes). Take the following absolute constants and parameters.

```math
 \begin{aligned}
 c&=e^{-1100},\quad A_0=10^{10},\quad K=c N/L,\quad
 \alpha=(100\ln N)^{-1},\\[0pt]
 h&=\lceil A_0\sqrt{L/K}\rceil,\qquad
 s=\lfloor\alpha K/(10^4 h)\rfloor,\qquad
 r=\lfloor s^2/10^8\rfloor .
 \end{aligned}                                                           \qquad (2)
```

Constants are deliberately loose. In particular $h$ is always large, $`s\asymp N^{3/2}/(L^2\ln N)\to\infty`$ by (1), and $`r\asymp N^3/(L^4\ln^2 N)=o(N)`$. The dimension $r$ of the free cube can be far smaller than $L$.

Take coprime ordered denominators $`h/2\lt q,q'\le h`$. There are at least $`h^2/32`$ such pairs for large $h$. Indeed the count of noncoprime pairs is at most

```math
 \sum_{j=2}^h(h/(2j)+1)^2\le 3h^2/16+O(h\ln h)
```

by the first term and integral bound on the reciprocal squares. Solve $`q p'-q'p=1`$ with $`0\le p\lt q`$ using the inverse modulo $q$. Then $`0\lt p'\le q'`$. The intervals from $`1+p/q`$ to $`1+p'/q'`$ have disjoint interiors. Every fraction strictly between the endpoints has denominator at least $`q+q'\gt h`$, by expressing its vector as a positive integer combination of

```math
 u=(q,q+p),\qquad v=(q',q'+p').
```

This uses the inverse of a matrix of determinant one. The two endpoints determine the two reduced denominators.

Subdivide each interval into $`\lceil1/\alpha\rceil`$ equal pieces. The function $`\phi(v_0)=F(K,Kv_0)`$ is convex on $`[1,2]`$, with derivative in $`[0,KL]`$ by differentiation of the finite exponential sum. Some piece $I$ has derivative increase at most $`32 KL\alpha/h^2`$. Choose that piece, let $t$ be its center and use $u,v$ of its parent interval. Its length lies between $`\alpha/(2h^2)`$ and $`4\alpha/h^2`$. The gap from the tangent at $t$ is at most

```math
 128 KL\alpha^2/h^4\le r.                                                \qquad (3)
```

Indeed $`r\ge \alpha^2 K^2/(8\cdot 10^{16} h^2)`$ eventually by (2), and $`h^2\ge 10^{20} L/K`$. Thus the hypothesis for comparing exteriors holds.

## Rounding in the two chosen directions

Write $`z=(K,Kt)=\beta u+\gamma v`$. Round $\beta$ and $\gamma$ **down to even integers** $`\beta_0,\gamma_0`$. For $`0\le i,j\le 3s`$ integral put

```math
 x_{ij}=(\beta_0-i)u+(\gamma_0-j)v .
```

For every vertex $x$ the two component errors from rounding and subtracting are controlled in radius and slope as follows.

```math
 (1-\alpha)K\le x_1\le K,\qquad
 |x_2-tx_1|\le 2(3s+2)\,4/h\le40s/h .
```

Indeed $`K-x_1\le2(3s+2)h`$ and the original interval has width at most $`4/h^2`$. Thus the slope error is at most $`80s/(hK)\lt\alpha/(4h^2)`$. All actual exponent vectors have positive components and slopes in $I$, even if a coefficient in the basis were negative.

For $`s\le i,j\le 2s`$ set $`\epsilon=i\bmod 2`$, $`\eta=j\bmod 2`$. Split $`x=x_{ij}`$ as

```math
 y^-=\tfrac12(x-\epsilon u-\eta v),\qquad
 y^+=\tfrac12(x+\epsilon u+\eta v),\qquad x=y^-+y^+ .                      \qquad (4)
```

Both halves are integer and both doubled halves are grid points. This avoids a coordinate rounding error of order one transverse to an arbitrarily thin interval. For all the halves $y$ we have $`2\le K/y_1\le2/(1-\alpha)\le 2+1/\ln N`$. The degree of $`U_y=f^{y_1}g^{y_2}`$ is at most $`(3K/2)d\le 15cN\le e^{-1000}N`$. There are at most $`2(s+1)^2\le e^r`$ tests eventually.

Keep one restriction from [the lemma](restriction.md). In particular $`|G(x)-A(x)|\le4r`$ throughout the grid for a single linear $A$. Both halves at every tested vertex have relative degree truncation error at most $`e^{-12r}`$ on this restriction.

## A local parity correlation

Let $\chi$ be parity with whichever overall sign gives the desired positive class. Its restriction has degree $r$ as a Walsh character, even when the exterior changes its sign. The product of the two projections of $`U_{y^-},U_{y^+}`$ has degree at most $`2\lfloor r/4\rfloor\lt r`$, hence zero correlation with $\chi$. Subtract this product and use Cauchy–Schwarz, expanding the difference with one unprojected factor in the first term and one projected factor in the second. Then

```math
 \begin{aligned}
 |\mathbb E_R\chi f^{x_1}g^{x_2}|
 &\le 2e^{-12r}\|U_{y^-}\|_2\|U_{y^+}\|_2,\\[0pt]
 \ln\frac{\|U_{y^-}\|_2\|U_{y^+}\|_2}{\mathbb E_R W_x}
 &=\tfrac12(G(2y^-)+G(2y^+))-G(x)\le8r .
 \end{aligned}                                                           \qquad (5)
```

The affine parts cancel exactly by (4). Thus the absolute parity correlation divided by $`\mathbb E_R W_x`$ is at most $`2e^{-4r}\le1/9`$ eventually. No factor $`e^L`$ occurs in (5). Bounding even one leftover score by its supremum could have lost this property.

Up to this point both signs were completely arbitrary. In particular (5) holds without exactness, including on the examples with omitted layers.

## Why three cells suffice

Under the law on the restricted cube of density $`W_x/\mathbb E_R W_x`$ denote probabilities by $`\pi_x`$. For the three nonzero parity types of $x$ set

```math
 C_{10}=(+,-),\qquad C_{01}=(-,+),\qquad C_{11}=(-,-).
```

**Claim.** At some inner vertex $`s\le i,j\le2s`$ of nonzero type $`e=x\bmod2`$, the probability of the sign cell $`C_e`$ is **less** than $`3/8`$. The claim uses arbitrary signs and holds even counting all inputs with that sign pair.

Otherwise at every unit square of the inner grid three vertices prescribe different cells of probability at least $`3/8`$. Indeed the determinant of $u,v$ is odd. Some edge of the square has endpoint laws of total variation distance at least $`1/64`$. If all distances were smaller, transporting the three bounds to the fourth corner along at most two edges would give total mass greater than or equal to $`3(3/8-2/64)\gt1`$.

For an edge $x,x+w$ oriented with increasing index, $`w=-u`$ or $`-v`$. The density ratio on this finite cube is proportional to $`W_w`$, defined by the same formula also at negative exponents. Cauchy–Schwarz gives

```math
 4\,\mathrm{TV}(\pi_x,\pi_{x+w})^2
 \le\exp(G(x+2w)-2G(x+w)+G(x))-1 .
```

Every witnessing edge therefore contributes a forward second difference at least $`\ln(1+1/1024)\ge1/2048`$. These differences are all nonnegative by convexity. Counting at most two uses of each edge, their sum over the inner horizontal and vertical edges is at least $`s^2/4096`$.

On any one row put $`a_i=G(x_{ij})-A(x_{ij})`$ and $`b_i=a_{i+1}-a_i`$. All $`|a_i|\le4r`$ and $`b_i`$ is nondecreasing. Hence

```math
 b_s\ge(a_s-a_0)/s\ge-8r/s,\qquad
 b_{2s}\le(a_{3s}-a_{2s})/s\le8r/s .
```

The row sum telescopes to $`b_{2s}-b_s\le16r/s`$. Columns give the same bound. The total is at most $`32(s+1)r/s\le64r`$, contradicting $`r\le s^2/10^8`$. This proves the claim. It adapts the [earlier tilted curvature argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#why-a-square-of-exponents-costs-curvature) to a short grid on a common actual restriction, with no test at the fourth type.

Now impose exactness. For nonzero type $e$, $`\chi f^{x_1}g^{x_2}`$ is negative on $`C_e`$ and positive everywhere else, since $\chi$ is positive exactly on $`(+,+)`$. Its normalized expectation is $`1-2\pi_x(C_e)`$. Equation (5) forces $`\pi_x(C_e)\ge4/9`$, contradicting the claim. This is the **only** use of correctness in the grid argument.

There is a quantitative version without exactness. At the vertex from the claim, the weighted probability of disagreement of AND with $\chi$ is greater than $`(1/4-1/9)/2=5/72`$, since each error changes the normalized integrand by at most two. No bound on the error of an inexact pair under the uniform law follows without comparing the two laws.

## Consequence for two printed boards

Use the [joint observation protocol](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#the-observations) on at most $n$ marked addresses among $`4^n`$. Give each actual board an unsigned face cap $H$, with the stated supplies, setup and inspection charges. Assume $`q_0,Q=2^{o(n)}`$. If along a subsequence $`\ln H=o(n^{3/4}/\sqrt{\ln n})`$, then the common good top cube exists by the joint failure estimate there. The decoder is a fixed table and both normalized scores are nonzero sums of at most $H$ signed membership units there. A constant table fails parity, and a projection or XOR up to complements has $`H^2\ge3^n`$ by the [one-score test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#normalizing-before-multiplying). The remaining tables reduce by sign and output flips to AND.

Take $`N=\lfloor n/2\rfloor`$, $`L=\max(\ln H,\sqrt N)`$. Uniformly retain $N$ of the $n$ bits and set the others to zero. Each support of size $j$ survives with probability at most $`2^{-j}`$. The chance that either score retains any unit of degree greater than $`10L`$ is at most $`2H\,2^{-10L}=o(1)`$. This step counts the **actual units**, including repetitions. On a success both remaining scores are polynomials of degree at most $`10L`$ in the usual Boolean variables and in Walsh variables by affine substitution. The two margins and magnitude bounds persist. Apply (1)–(5) and the claim to these two polynomials on the same $N$ bits. The contradiction proves

```math
 \boxed{\ln H=\Omega(n^{3/4}/\sqrt{\ln n})}.                             \qquad (6)
```

All dimensions here are asymptotic. The absence of a sequence of vanishing ratios gives the asserted positive constant. The estimate is stronger than the proposed power $`3/5`$. It applies after arbitrary sign and weight redesign under the joint observation protocol.
