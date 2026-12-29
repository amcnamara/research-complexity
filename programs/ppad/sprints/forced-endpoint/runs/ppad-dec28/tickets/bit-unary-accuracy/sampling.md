# A uniform check at intermediate accuracies

Use the [same notation and unary model](upper.md) and set $`L=\min\{m,\ln(1/\eta)\}`$ with $L=m$ for zero error. This note gives the uniform bound

```math
\log_2 C_{1,m}(\eta)\ \ge\ \Omega\!\left(
 \sqrt{mL}\,\log(2m/L)\right)
 \qquad(0\le\eta\le 1/3).
\qquad (1)
```

It matches the upper bound up to constants on every range $`L\le m^{1-\delta}`$ with fixed $`\delta\gt0`$. The [random-order test](order.md) is stronger near the exponential regime. The proof below gives an explicit reason that bounding each high-frequency expectation separately can lose a logarithm.

## The earlier injection experiment

Use the [positive-error experiment](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#positive-error) with $`2n`$ a power of four and $`8n\le m`$. Recall the maps $`S(c,t,w)=(t_1,\mathbf1,H(t))`$ and $`P(c,t,w)=(0,R(w),\mathbf0)`$, with padding fixed to zero. The $n$ positions of $t$ have consecutive names starting at $n$. The $`4n`$ positions of $w$ have consecutive names starting at $`4n`$. Half are live $`b_j`$ and half dead $`e_j`$ as in [the split by pair-product parity](order.md), now with $`2n`$ labels of each kind.

Take a uniform injection $`i\mapsto j_i`$ from the positions to the live labels. Row $`b_{j_i}`$ of $H$ copies position $`i+1`$ cyclically. Every unused live row copies a uniform independent position of $t$. Dead rows output zero. Independently at every $i$, row $i$ of $R$ copies $`b_{j_i}`$ with probability $`1-p`$, and copies a uniform dead row otherwise. This is a distribution on printed descriptions. It uses no randomness in the approximant.

Zero is a blue source. Each mutual tail has the form $`(0,t,\mathbf0)`$ with $`t=R(H(t))`$. If no dead name is chosen, both constant words and only these work. Otherwise only the zero word works. The only other endpoint is respectively red or blue, so every sample is promised with mean answer $`(1-p)^n`$.

## Orthogonality before exposing the sample

A character is a sign of a parity of any printed bits. Call the rows of $R$ with nonzero frequency on the low name bits active. Its mean is a polynomial in $p$ of degree at most their number. Fix an integer $`1\le s\le \rho_0 n`$ where $`\rho_0\gt0`$ is a sufficiently small absolute constant. Write $`\rho=s/n`$ and $`D=s\ln(1/\rho)`$. Uniformly on $[0,1]$, every character with at least $s$ active rows has mean bounded in magnitude by

```math
 e^{-cD}
\qquad (2)
```

for some absolute $`c\gt0`$. Here is an argument allowing $s$ much larger than $`\sqrt n`$.

Let $J$ be the live rows of $H$ with nonzero frequency on the varying name bits. Each of these bits belongs to a uniform binary word when that row is unused. Every row of $J$ must therefore be hit by the injection for a nonzero contribution. For $`q=|J|\ge D`$, the probability is at most $`2^{-q}`$ (zero for $`q\gt n`$), as required.

For $q\lt D$, condition on hitting all of $J$. Their assigned positions in the injection are a uniform $q$-subset of $n$. Fix $s$ of the active rows. The chance at least half of these are assigned to $J$ is at most

```math
 2^s(q/n)^{s/2}\le2^s(\rho\ln(1/\rho))^{s/2}.
```

Indeed each particular subset of the required size is included with probability at most $`(q/n)^{\lceil s/2\rceil}`$. This cost is at most $`e^{-D/4}`$ after making $`\rho_0`$ small enough. Outside this event expose the positions and assignments of $J$. All phases from $H$ are then fixed. There are $`k\ge s/2`$ remaining active rows. Their labels are uniform distinct samples from a pool of $`2n-q`$ labels. Inactive rows can be marginalized. Averaging the live versus dead choices first, the contribution of an active row with frequency $`\lambda_i`$ at label $j$ is

```math
 f_i(j)=(1-p)\chi_{\lambda_i}(b_j)
       +\frac p{2n}\sum_h\chi_{\lambda_i}(e_h).
```

These functions have magnitude at most one on the pool, and their means before any labels are removed have magnitude at most $`1/\sqrt{2n}`$ by the pair-product calculation.

### Many remaining factors

If $`k\ge D`$, give $`\lfloor D\rfloor`$ of the factors two distinct candidate labels each, also disjoint from the single candidates of all others. There is room since $`k\le n`$ and $`q+D\le n`$. Draw this allocation uniformly without replacement, then use independent fair choices within the pairs. This yields exactly the desired uniform injection by label symmetry.

Expose the pairs first. After any history, at most $`q+2D\le3D`$ labels are unavailable. The live character in the next pair has each sign on at least a third of the remaining labels since its original bias is at most $`1/\sqrt{2n}`$ and $`D/n`$ is small. Thus the conditional probability of opposite signs exceeds a third. The average of the two $f_i$ values on an opposite pair has magnitude at most $`1/\sqrt{2n}`$. In every other case the magnitude is at most one. Averaging each independent swap and then successively bounding the expected absolute product costs at most $`(5/6)^{\lfloor D\rfloor}`$ for large $n$.

### Fewer remaining factors

If $`s/2\le k\lt D`$, let $M$ be the pool size at any stage of the following procedure, with $r$ functions left. At most $`q+k`$ labels have been removed, $`M-r+1\ge n`$, and the sum of any remaining function on the pool has magnitude at most $`\sqrt{2n}+2D`$. Given the first $`r-1`$ assigned labels, the last function $f$ has conditional mean

```math
 \frac{\sum_{\text{pool}} f-\sum_{i=1}^{r-1} f(x_i)}{M-r+1}.
```

The first term multiplies the bound for $`r-1`$ factors by at most $`(\sqrt{2n}+2D)/n`$. In each subtraction, expose $x_i$ first and bound the two factors at it by one. This removes one label and two functions. The total multiplier on the bound for $`r-2`$ factors is at most $`D/n`$.

Put $`z=\sqrt{D/n}`$. Since $`1\le D\le n`$ the respective multipliers are at most $4z$ and $`z^2`$. Induction from the empty product gives $`(5z)^r`$, using $`4/5+1/25\le1`$. At one factor the subtraction is absent. For small enough $`\rho_0`$,

```math
 (5z)^k\le \left(5\sqrt{\rho\ln(1/\rho)}\right)^{s/2}
 \le e^{-D/8}.
```

Combining the cases proves (2), decreasing $c$ to absorb constant factors.

## Testing the truncation

An affine indicator is an average of signed characters of the printed string, by expanding on the row span of its consistent equations. In an approximant of mass $C$, omit all characters with at least $s$ active rows **from its expectation**. The free constant stays. The resulting polynomial $P$ has degree less than $s$ and

```math
 |P(p)-(1-p)^n|\le\eta+C e^{-cD}
 \quad(0\le p\le1).
\qquad (3)
```

Take $n$ largest admissible, hence $`n=\Theta(m)`$. First assume $`L\le\kappa n`$ with a sufficiently small fixed $`\kappa\gt0`$, and choose $`s=\lfloor\sqrt{nL}/100\rfloor`$. This ensures $`s\le\rho_0 n`$ and $`4L\le n/4`$. If $`C e^{-cD}\le e^{-L}/10`$, then

```math
 P(0)\ge1-1.1e^{-L},\qquad
 \sup_{[4L/n,1]}|P|\le1.1e^{-L}+e^{-4L}.
```

The Chebyshev extremal bound on that interval implies

```math
 1-1.1e^{-L}
 \le(1.1 e^{-L}+e^{-4L})T_s((n+4L)/(n-4L))
 \le(1.1e^{-L}+e^{-4L})e^{0.08L}.
```

For the first inequality, rescale to $[-1,1]$. A larger exterior value in magnitude would let us scale the polynomial down to coincide at that point with the degree $s$ Chebyshev polynomial. Their difference would have a root between every consecutive pair of its alternating extrema and an extra exterior root. For the second inequality take $`u=\sqrt{4L/n}\le1/2`$. The Chebyshev value is bounded by $`((1+u)/(1-u))^s\le e^{4us}`$ from the recurrence. The displayed inequality is false already at $`L=\ln3`$, and the left side increases while the right decreases.

Therefore $`\ln C\ge cD-L-\ln10`$. Taking $`\kappa`$ sufficiently small makes $`L\le cD/2`$ uniformly for large $n$, since $`s\ge\sqrt{nL}/200`$ and $`\sqrt{n/L}\ln(n/L)`$ grows unboundedly as $`L/n`$ decreases. This gives (1). For $`L\gt\kappa n`$ use [the threshold result](order.md), which in fact yields $`\Omega(N)`$ in this range.

## Why (2) has a loss

Take even $s$ and use the same nonzero frequency on the address part of $s$ rows of $R$, ignoring the final parity bit. There are $n$ live labels of each sign. With no other factors the exact expectation is

```math
 (1-p)^s\,(-1)^{s/2}\binom n{s/2}\big/\binom{2n}s .
```

This follows by taking the coefficient of $`z^s`$ in $`(1-z^2)^n`$. A dead choice independently has mean zero. At $p=0$ the magnitude is at least $`(s/(2e^2n))^{s/2}`$ by the elementary binomial bounds. Thus (2) has the right exponential order for this particular truncation test. The character example concerns a moment of the sampling distribution. It gives no upper bound on the optimum mass.
