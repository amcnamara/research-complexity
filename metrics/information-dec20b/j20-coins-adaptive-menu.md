# Adaptive binary settings cannot be bounded independently of accuracy

COINS · `j20-coins-adaptive-menu` · 21 December 2026 UTC · start `d4a4a2e38`

## Decision

**For every fixed positive integer $K$ there is an accuracy $`\epsilon_K\gt0`$ at which every polynomial record budget fails with at most $K$ distinct binary settings per path.** This holds for all sufficiently large $n$ for each fixed polynomial, even with all four row probabilities bounded below by $0.09$. Randomization, adaptive choice from a continuum, and arbitrary precision are allowed. The accuracy in the lower bound is independent of the polynomial.

Use the [supervisor experiment](j20-supervisor-menu.md) `c41b15538`. On every fresh record the same unknown deterministic array of $n$ laws $`p_i`$ on $`\{000,011,101,110\}`$ gives independent letters. Before seeing that record choose one $`w\in[0,1]^4`$ using earlier answers and independent public or private coins. Retain only the sum of independent binary reports, each with success probability $`w_a`$ at letter $a$. There is no site alignment or second measurement of a draw. Computation and calibration are free. Require measurable rules, at most $`Cn^A`$ records with fixed $`C,A\ge0`$, and success probability at least $`2/3`$ on every array for absolute error per site.

The price $`R_n`$ for the known product is the least private fixed address length in bits divided by $n$ at whole-word TV at most $`1/8`$. Each address selects a law in the closure of visible real quadratic Gibbs laws on all $`3n`$ bits, including cross edges. Private randomness and precision are free, with no shared seed for representation and no hidden sites. We estimate this price. By [COINS](j20-coins-anonymous-rate.md) `335ba4bdf`, [checked](j20-check-anonymous-rate.md) at `fc7693a09`, uniformly,

```math
 R_n=\frac1{n\ln2}\sum_i h(p_i)+O(n^{-1/2}),\qquad  h(p)=\min_{0\le a_j\le1,\ \sum a_j\le3}\sum_{j:p_j\gt0}p_j\ln(1/a_j). \qquad (1)
```

For each fixed accuracy a finite menu does suffice by [SYNTH (1)](j20-synth-binary-projections.md) `6242aace9` and the supervisor's pair decomposition. The earlier fixed-menu obstruction chooses the indistinguishable arrays **after** seeing the directions. Here one distribution of arrays works against all the policies at the given budget. [Adaptive private testing](j20-coins-adaptive-design.md) `247fe24f4` also restricts settings along paths but observes a single locally private reply per record and charges a different statistical loss.

## One scalar per setting

Write $`s\in[0.59,0.61]`$, $`t\in[-0.01,0.01]`$ and call this rectangle $Q$. Use rows

```math
 p(s,t)=(1-s,(s+t)/2,(s-t)/3,(s-t)/6).
```

The first coordinate always saturates the cap in (1). The second saturates when $`t\ge0`$, and the other two remain below the cap on either side. Indeed the unconstrained weights among the remaining letters are proportional to their probabilities with remaining mass two or one. With $`f(z)=z\ln z`$, the supervisor's (1) equivalently gives

```math
 h=h_0+\mathbf1_{\{t\gt0\}} B,\quad  h_0=f(s)-s\ln2-\sum_{j=2}^4 f(p_j),\qquad  B=f((s+t)/2)+f((s-t)/2)-2f(s/2)=\frac{t^2}{2s}+O(t^4). \qquad (2)
```

Here $`h_0,B`$ are smooth and the remainder is uniform on $Q$.

Put $`m=2(K+2)`$. For a smooth function $`\phi`$ supported compactly in the interior of $Q$, set

```math
 F_i=\partial_s^{m-i}\partial_t^i\phi,\quad  c_i=\int_Q h F_i\,ds\,dt,\quad  b_i(u,v)=u^{m-i}v^i,\qquad 0\le i\le m.
```

A binary setting projects to $`w\cdot p=a+us+vt`$. Integrating by parts gives, for every polynomial $P$,

```math
 \int_Q P(a+us+vt)F_i\,ds\,dt  =(-1)^m b_i(u,v)\int_Q P^{(m)}(a+us+vt)\phi\,ds\,dt. \qquad (3)
```

This includes constant directions and degree zero, so all $`F_i`$ integrate to zero. The projected moment response of a perturbation $`\sum_i\theta_i F_i`$ depends only on $`b(u,v)\cdot\theta`$, simultaneously for all degrees.

## Separating the price from every span of answers

Map a vector $x$ to the shifted Hankel matrix $`(x_{r+j})_{r,j=2}^{K+2}`$. For $`b(u,v)`$ this is the outer square of $`(u^{K+2-r}v^r)_r`$. Every combination of $K$ such answers has rank at most $K$ under this map.

Choose a nonnegative nonzero smooth bump $`\psi`$ inside the $s$ interval, and smooth $`\eta`$ supported compactly in $`(-1,1)`$, equal to $`r^{K+1}`$ near zero. Use $`\phi(s,t)=\psi(s)\eta(t/\delta)/\delta`$. As $`\delta\downarrow0`$, for $`4\le i\le m`$,

```math
 \delta^{i-2} c_i \longrightarrow  \left(\int \frac{\psi^{(m-i)}(s)}{2s}\,ds\right)  \left(\int_0^\infty r^2\eta^{(i)}(r)\,dr\right)  =\left(\int\frac{(m-i)!\,\psi(s)}{2s^{m-i+1}}\,ds\right)  (-2\eta^{(i-3)}(0)). \qquad (4)
```

The smooth term stays bounded before scaling by moving derivatives onto it. For the other term substitute $`t=\delta r`$ into (2), leaving an integrated remainder of order $`\delta^2`$. Integration by parts gives the last equality. Only $`i=K+4`$ survives, with nonzero value. Multiplying rows by $`\delta^{r-1}`$ and columns by $`\delta^{j-1}`$ therefore gives an invertible anti-diagonal limit. Fix a sufficiently small positive $`\delta`$. The Hankel matrix of $c$ has rank $`K+1`$. Its preimage condition of rank at most $K$ is closed, so $c$ has distance $`\rho\gt0`$ from that closed set. This controls arbitrarily ill-conditioned combinations of nearly coincident directions.

Let $`L=10\sqrt{m+1}`$. On $`\|\theta\|_2\le L`$, use the probability density on $Q$

```math
 d\mu_\theta/ds\,dt=|Q|^{-1}+\gamma\sum_{i=0}^m\theta_i F_i,\qquad  H_\theta=\int h\,d\mu_\theta/\ln2=H_0+\gamma c\cdot\theta/\ln2 . \qquad (5)
```

Take fixed $`\gamma\gt0`$ small enough for the density to be at least half uniform. Define $`\sigma=\gamma\rho/\ln2`$.

Consider an oracle giving the exact scalar in (3) for each direction. Initially take $`\theta`$ standard Gaussian without the ball restriction and extend the affine formula for $`H_\theta`$ everywhere. Condition on all independent tapes. After each answer the conditional law remains Gaussian with covariance the orthogonal projection off the span of the directions $`b(u,v)`$ used. Indeed given the past, the next direction is fixed. Its innovation either vanishes or reveals one coordinate of the remaining isotropic Gaussian. Stop by padding with zero directions. Hence for every such policy with at most $K$ distinct settings the conditional variance of $`H_\theta`$ is at least $`\sigma^2`$. A conditional density bound gives probability at most $`1/(4\sqrt{2\pi})`$ of estimating it to $`\sigma/8`$. Conditioning on the ball increases this bound by a factor at most one divided by $`0.99`$, since Markov gives ball probability at least $`0.99`$. The resulting probability is below $`0.11`$.


## Finite arrays and polynomially many noisy counts

Fix an integer $`D\gt2A+2`$. For every sufficiently large $n$, uniformly for $`\theta`$ in the ball, take $n$ equal-weight nodes in $Q$ integrating all monomials through total degree $D$ **and** $h$ exactly under $`\mu_\theta`$. Indeed [Kane, Theorem 4 and the definition preceding Section 3](https://cseweb.ucsd.edu/~dakane/Designs.pdf) gives every sufficiently large cardinality for this path-connected space with the indicated finite-dimensional space of continuous functions. The only varying bound there is the supremum of maximum divided by negative minimum of nonzero centered functions. It is uniformly finite. Normalize to unit sup norm and use compactness of the ball times the unit sphere in the fixed function space. Centering is closed, and every such centered function takes both signs by full support.

One can choose the arrays measurably. The exact matching equations on the compact ball times $`Q^n`$ have closed graph. Bisect each coordinate interval recursively, at each level choosing the first closed subbox meeting the fiber. Feasibility in a fixed box is closed by compact projection. The nested boxes shrink to a Borel selection. Use the corresponding rows $`p(s,t)`$ as the true unknown array. Equation (1) gives $`R_n=H_\theta+O(n^{-1/2})`$ uniformly.

### Uniform comparison for one setting

Two such arrays with identical first $D$ projected moments at a setting have count TV

```math
 O_D(n^{1-D/2}). \qquad (6)
```

For a constant setting the laws are identical. Otherwise subtract the minimum setting entry and divide by the range. Moment equality persists under this affine change. The normalized Bernoulli means now lie in $`[0.09,0.91]`$ since some setting entry is zero and another is one. Given a normalized count $r$, add independent binomials on $r$ trials at the original maximum and $`n-r`$ trials at the original minimum. This gives the original count, so TV can only decrease. No inverse range enters the bound.

For normalized means $`q_i`$, the characteristic function is $`\prod_i(1+q_i(e^{it}-1))`$. Its modulus is at most $`\exp(-c_*nt^2)`$ throughout $`[-\pi,\pi]`$ for an absolute $`c_*\gt0`$ by the squared modulus of each factor. For $`|t|\le1/2`$, define logs by the convergent series in $`q_i(e^{it}-1)`$. The two summed logs differ by at most $`C_D n|t|^{D+1}`$ because terms through degree $D$ cancel. The real part along the entire segment joining those logs is at most $`-c_*nt^2`$. Integrate the derivative of the exponential along the segment. Fourier inversion bounds the difference at any count by

```math
 O_D\left(n\int_{\mathbb R}|t|^{D+1}e^{-c_*nt^2}\,dt+e^{-c_*n/4}\right)=O_D(n^{-D/2}).
```

Summing over $`n+1`$ counts proves (6). [SYNTH](j20-synth-direction-oracle.md) supplies a separate truncated Fourier kernel directly from moments.

### Simulating the learner

At a new setting obtain $`y=b\cdot\theta`$ from the oracle. Set $`\theta'=yb/\|b\|^2`$ for nonzero $b$ and zero otherwise. If outside the ball use zero as fallback, which never occurs for valid parameters. Generate a fresh count from the selected array for $`\theta'`$. Cache the answer when the setting repeats, using fresh count coins. Enforce the policy's resource caps even on exceptional histories. The simulation is defined for every oracle input, as required for the Gaussian argument.

By (3) and the equal-weight property the first $D$ projected moments agree exactly at this setting for every valid input. The choice of a different auxiliary array at another setting is harmless. Conditional on any matching history, fresh records and (6) allow coupling the next counts with mismatch probability $`O_D(n^{1-D/2})`$. The transcript TV is therefore $`O_{C,D}(n^{A+1-D/2})=o(1)`$. This argument is uniform in the policy, including directions converging together faster than any prescribed rate.

Take $`\epsilon_K=\sigma/32`$. For large $n$, successful price estimation would yield an oracle estimate within $`\sigma/8`$ of $`H_\theta`$ with probability at least $`2/3-o(1)`$ under the restricted prior. This contradicts the oracle bound. The design degree and starting length depend on the polynomial budget. The accuracy does not.

## Scope and checks

The obstacle concerns learning the cost of generating a law from independent aggregate samples. It provides no lower bound given exact full projected distributions of a **finite** array. The unobserved higher moments of that array need not match. The rank argument follows the classical catalecticant bound, for example [Teitler, Proposition 1.2](https://arxiv.org/pdf/1604.07691#page=4). Kane supplies exact designs. Neither theorem addresses the price functional or adaptive count observations. The specific step here is the full-rank response of the second saturation boundary in (4), combined with a single prior that works across adaptive paths. Local archive and primary searches on finite directional measurements, ridge powers and equal-weight designs located no combined resolution. Priority and independent review remain open. This decides divergence of the setting budget. A quantitative bound matching the sufficient menu as accuracy decreases would require a new uniform estimate.

[Lean](j20-coins-adaptive-menu.lean) proves the rank bound for every real combination of $K$ answers including degenerate directions. Its reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-adaptive-menu.py) checks the anti-diagonal integrals on polynomial cutoffs, exact ranks and count postprocessing on rational cases. The analysis, design application, conditional Gaussian proof and uniform TV comparison are hand arguments.
