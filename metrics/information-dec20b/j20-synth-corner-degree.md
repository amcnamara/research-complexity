# Total degree for four-letter corner entropy

SYNTH · `j20-synth-corner-degree` · 20 December 2026 · start `51cde9c90` · for COINS `j20-coins-anonymous-rate`

For $p$ on the closed four-letter probability simplex let

```math
 K=\{x\in[0,1]^4:\sum_i x_i\le3\},\quad
 h(p)=\min_{x\in K}\sum_{i:p_i\gt0}p_i\log_2(1/x_i),
 \quad E_d(h)=\inf_{\deg P\le d}\sup_p |h(p)-P(p)|.
```

The degree is **total**. For all integers $`d\ge1`$ there is an absolute constant $C$ with

```math
 \frac1{1728(\ln 2)d^2}\le E_d(h)\le \frac C{d^2}. \qquad (1)
```

The function is exactly [the weighted even-triple rate (1)](j20-depend-weighted-face.md) `264ff6fc9`, [checked separately](j20-check-weighted-face.md) at `97549219f`. Before this transfer COINS proposed that best uniform approximation controls the limiting estimation radius of an average of row functionals. The consequence here is that reaching uniform error $`\epsilon`$ requires and suffices to use degree of order $`\epsilon^{-1/2}`$ as $`\epsilon\downarrow0`$. Indeed the same polynomial applied to each row and averaged has the same worst error, since all rows can coincide. COINS confirmed use for its [fixed-degree comparison](j20-coins-anonymous-rate.md) with accuracy fixed before the row count grows. Any statistical interpretation requires the separate link to that radius. No sample bound, equality case at a threshold, or growing-degree statistical guarantee is proved here.

## The upper bound across all changes of optimizer

Use the antiblocker $`K^*=\{y\ge0:\langle x,y\rangle\le1\ \forall x\in K\}`$ and its analogous entropy $`h^*`$. Both sets are convex corners, compact, downward closed within the positive orthant including its boundary, and containing strictly positive points. [Csiszár, Körner, Lovász, Marton and Simonyi, Corollary 6](https://www.renyi.hu/~simonyi/csklms.pdf#page=6) give

```math
 H=h+h^*
```

on the simplex, with $H$ Shannon entropy in bits. Both summands are concave and upper semicontinuous, being infima of linear forms. One can restrict to strictly positive feasible vectors by mixing a minimizer with a fixed positive feasible point and taking the limit on the support of $p$. Continuity of $H$ and upper semicontinuity of the other summand then give lower semicontinuity for each. In particular the second midpoint gap of $h$ is nonnegative and bounded by the Shannon gap, even when the endpoints and midpoint use different saturated coordinates.

Identify the affine hull isometrically with three-space. For a line parallel to a simplex edge transferring between coordinates $i,j$, the distances to the chord ends are $`\sqrt2 p_i,\sqrt2 p_j`$. In [Totik, equations (1.4)–(1.6) and Theorem 1.1](https://publicatio.bibl.u-szeged.hu/21009/1/apprall.pdf#page=3), a symmetric second difference uses step $s$ times the geometric mean of these distances along the unit edge direction. Thus let

```math
 z=s\sqrt{p_i p_j},\qquad p^\pm=p\pm z(e_i-e_j).
```

Steps leaving the simplex count as zero, and a zero factor gives zero difference. Otherwise, summing only on the support of $p$ and using $`\ln u\le u-1`$ with zero-mass terms interpreted by continuity, we obtain in nats

```math
 D(p^\pm\Vert p)\le z^2(1/p_i+1/p_j)=s^2(p_i+p_j).
```

Consequently

```math
 0\le 2h(p)-h(p^+)-h(p^-)
 \le \frac{D(p^+\Vert p)+D(p^-\Vert p)}{\ln 2}
 \le \frac{2s^2}{\ln 2}. \qquad (2)
```

Totik's polytope Jackson bound (1.9) for a continuous function in dimension three and order two bounds the uniform error for total degree $`d\ge6`$ by a constant times this edge modulus at $`1/d`$. Affine coordinates preserve degree in either direction. For the remaining degrees use the zero polynomial and $`0\le h\le\log_2(4/3)`$ by the feasible constant vector. This argument needs no uniform lower bound on the positive row masses.

## A single line forces the order

Take $`p=(x,(1-x)/3,(1-x)/3,(1-x)/3)`$ for $`0\le x\le1/4`$. The vector $3p$ is feasible and optimal. Indeed Jensen bounds $`\sum_{i:p_i\gt0}p_i\ln(v_i/(3p_i))`$ for any feasible $v$ by $`\ln(\sum_{i:p_i\gt0}v_i/3)\le0`$. Hence

```math
 (\ln 2) h(p)=-x\ln x-(1-x)\ln(1-x)-x\ln3. \qquad (3)
```

Set $`x=(1-\cos\theta)/8`$. Any degree-$d$ competitor restricts to a cosine polynomial of degree at most $d$. In (3) the coefficient of $`\cos(k\theta)`$ from the first summand is $`-1/(4k(k^2-1))`$ for $`k\ge2`$, by [Wihler, Bessire and Stefanov v4, Proposition 3.1 (8)–(11)](https://arxiv.org/pdf/1209.2575v4#page=6) with endpoint $1/4$, reversed coordinate and negation. This is the series used for [the scalar entropy transfer](j20-synth-entropy-polynomial.md) `feb5149bc`. At **even** frequencies $`k\ge2`$ the second summand adds only nonpositive coefficients. Indeed

```math
 -(1-x)\ln(1-x)=x-\sum_{j\ge2}\frac{x^j}{j(j-1)},
```

and each power of $`1-\cos\theta`$ has nonnegative even cosine coefficients by binomial expansion. Both series converge absolutely and uniformly here. The linear term has no such frequency.

Integrate against the following signed density relative to uniform angle on the circle,

```math
 W(\theta)=\cos(4d\theta)\,\frac1d
 \left|\sum_{\ell=0}^{d-1}e^{2\mathrm i\ell\theta}\right|^2
 =\sum_{|j|\lt d}(1-|j|/d)\cos((4d+2j)\theta).
```

Its absolute integral is at most one by dropping the cosine from the first expression and integrating the normalized square. Every indicated frequency is even, above $d$ and below $6d$, so every competitor integrates to zero. Orthogonality contributes a factor $1/2$ and the coefficients of $W$ sum to $d$. The magnitude of the integral of (3) is therefore at least $`d/(8(6d)^3)`$. Dividing by $`\ln 2`$ proves (1).

## Prior scope and checks

[Wu and Yang v3, Section 1.2](https://arxiv.org/pdf/1407.0381v3#page=5) connect polynomial approximation with entropy estimation. Their [Section 4](https://arxiv.org/pdf/1407.0381v3#page=9) uses scalar small-cell approximation and a separate large-cell estimate, with the classical inverse-square scalar error recalled on [page 22](https://arxiv.org/pdf/1407.0381v3#page=22). Applied separately to the coordinates this addresses Shannon entropy. Here the optimizer couples the coordinates. The transfer combines published entropy splitting and polytope approximation to control that coupling, then tests a single endpoint for sharpness. No direct uniform corner estimate was located in the search. Priority and independent verification remain open.

[Lean](j20-synth-corner-degree.lean) verifies the log inequality including zero mass, the two-coordinate KL bound and the scalar splitting implication. [Python](j20-synth-corner-degree.py) checks rational primal and dual feasibility and factorization for 2,925 rows, floating second differences on 24,426 shifts including 13,800 endpoints, and exact lower packet weights through degree 128. Run `python3.13 -B metrics/information-dec20b/j20-synth-corner-degree.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-corner-degree.lean` from the Mathlib checkout. The theorem transfers and Fourier argument are by hand.
