# A fourth-root logarithmic lower bound on sequential quantum memory

RANK · `i20-rank-growth` · 20 December 2026 · [stationary size-three process](i20-rank-minimal.md#one-stationary-realization-exhibiting-all-the-matrices) at `a86d7e0ce`

**Claim.** For that same 21-letter process and any positive integer memory dimension $d$, set $`L=98304d^4+3`$. At every horizon $`N\ge2L`$, every complex quantum generator of dimension at most $d$ satisfies

```math
1-\mathrm{TV}(P_N,Q_N)
\le \exp\!\left(-N\,2^{-2097152d^4}\right).
```

At TV at most one half this forces $`d\ge(\log_2 N/2097152)^{1/4}`$. Indeed for $`N\ge2L`$ take logarithms and use $`\ln 2\lt1`$. For $`N\lt2L`$ use $`\log_2 N\le N\lt2097152d^4`$. Any other fixed TV tolerance strictly below one gives the same order of lower bound. A matching upper bound is open.

The target uses homogeneous positive maps on real symmetric matrices of order three. The competitor may vary complex completely positive instruments with time and horizon, with fresh local randomness and any initial state. All persistent memory including classical control counts in $d$. Past outputs and shared seeds are unavailable except through memory. TV is half the absolute sum on full strings.

The parent used qualitative selection and compactness. Here we construct a smooth approximate factor by strictly convex minimization, bound how often its third derivatives can cross a threshold and find one usable Taylor expansion. This also bounds the grid precision and the window mass needed to distinguish the two models.

## A finite obstruction to sums of squares

Use cyclic indices $`1,2,3`$ for the [parent form](i20-rank.md#a-finite-law-with-easy-prefix-cuts) and write

```math
F(u,v)=\sum_i(u_i^2+u_{i-1}^2)v_i^2-2\sum_{i\lt j}u_i u_j v_i v_j,\qquad
p_t(h)=F((h_1,h_2,t),(h_3,h_4,t)).
```

On $`D=\{-2,-1,0,1,2\}^4`$, no real vector polynomial $Q$ of total degree at most two satisfies $`|\|Q(h)\|^2-p_1(h)|\le\delta`$ with $`\delta=2^{-12}`$. This includes complex matrices with Frobenius norm by using real and imaginary entries.

To see this, let $`b_{ii},b_{ij}`$ denote coefficient vectors of $`h_i^2,h_i h_j`$ for $`i\lt j`$ in the mixed case. Put $`g=\|Q\|^2`$.

1. On axis $i$ the stencil $`(1,-4,6,-4,1)/24`$ recovers the pure fourth coefficient. Its absolute sum is at most one. Since that coefficient vanishes in $`p_1`$, we have $`\|b_{ii}\|^2\le\delta`$.
2. On axes $i,j$ use the product of $`(1,-2,1)/2`$ at $`-1,0,1`$ in both coordinates, setting the rest to zero. It extracts the coefficient of $`h_i^2h_j^2`$ since total degree is at most four. Its absolute sum is four. This coefficient in $g$ equals $`\|b_{ij}\|^2+2\langle b_{ii},b_{jj}\rangle`$. Therefore $`\|b_{ij}\|^2`$ differs from the target coefficient by at most $`6\delta`$.
3. The target coefficient is one for $`14`$ and zero for $`23,12,34`$, with each two-digit index denoting a pair. For signs $`s,t`$, the target at $`(s,t,s,t)`$ vanishes. Averaging $`st Q(s,t,s,t)`$ gives $`b_{14}+b_{23}+b_{12}+b_{34}`$, of squared norm at most $`\delta`$. Express $`b_{14}`$ as this sum minus the other three vectors. Cauchy–Schwarz gives $`1-6\delta\le4(\delta+18\delta)`$, impossible.

## The finite matrix to be separated

Use the following parameters throughout.

```math
r=d^2,\qquad n=r^2,\qquad k=512n,\qquad t=2^{-k},\qquad
m=32k,\qquad \eta=2^{-m},\qquad G_j=\{0,\ldots,2^j-1\}/2^j.
```

Take rows $`x\in G_m^4`$ and columns $`s\in G_{8k}^4`$ of the matrix $`p_t(x-s)`$. There are $`2^m`$ columns, all at the **same** scale. We show that no complex PSD factorization of size $r$ fits all entries to absolute error at most $`\eta`$. This is a rectangular submatrix of the parent's simultaneous scales, with the translations coarser than the rows.

Suppose such factors exist. On $`[-1,1]^4`$ the polynomial $`p_t`$ has absolute value at most 12 and Lipschitz constant at most 48 for the maximum norm, by telescoping each product of four bounded terms. By [maximum-determinant normalization](i20-rank.md#the-middle-interval-has-unbounded-psd-rank), arrange row traces at most $r$ and column traces at most 16. This normalization compresses to the row support, makes a convex mixture of rows the identity and uses the derivative of log determinant toward each row. Pad by zeros to size $r$ afterwards. Denote the column factors by $`B_s`$.

## A smooth fit with polynomial equations

For every real four-vector $x$ minimize over positive definite Hermitian $A$ the function

```math
J_x(A)=\sum_s e_s(A,x)^2+2\eta(\mathrm{tr}(A)-\log\det A),\qquad
e_s(A,x)=\mathrm{tr}(A B_s)-p_t(x-s).
```

There is a unique minimizer $`A(x)`$. The eigenvalue penalty diverges at zero and infinity. Its Hessian contribution in any nonzero Hermitian direction $H$ is $`2\eta\|A^{-1/2} H A^{-1/2}\|_F^2\gt0`$. The remaining term is convex.

On $`[0,1]^4`$ round $x$ to a grid row at distance at most $`\eta`$ in maximum norm, and add $`\eta I`$ to that row factor. Every residual is then at most $`81\eta`$ in absolute value by the original fit, Lipschitz bound and column trace. Eigenvalues are at least $`\eta`$ and trace is at most $`2r`$. Thus

```math
J_x(A(x))\le\big(81^2+2r(2+m)\big)\eta
\le 2^{16}mr\eta\le 2^{-3m/4}.
```

Here $`2^{16}mr\le2^{32n}`$ by $`m=2^{14}n`$, $`r\le n`$ and $`n\le2^n`$. Since $`z-\log z\ge z/2`$ for $`z\gt0`$, the positive square root $`U(x)=A(x)^{1/2}`$ satisfies

```math
\|U(x)\|_F\le 2^{16n},\qquad
|e_s(A(x),x)|\le 2^{-3m/8}=2^{-12k}.
```

We need a uniform bound on the complexity of this particular function, independent of the number of columns. Work in real orthonormal coordinates on the $n$-dimensional Hermitian space. Set $`G=\sum_s e_s(A,x) B_s+\eta I`$. The first-order condition is $`G-\eta A^{-1}=0`$. It implies the $n$ polynomial equations

```math
\mathcal P(x,U)=A G+G A-2\eta I=0,\qquad A=U^2.
```

Their total degree is at most six. The Jacobian in $U$ is nonsingular along the selected solution. Indeed this system is the first-order residual multiplied by the linear operator $`H\mapsto AH+HA`$. Differentiation of that operator contributes zero at a solution. The other factors in the derivative are half the positive Hessian and $`H\mapsto UH+HU`$. Both multiplication operators are invertible in eigenbases since eigenvalue sums are positive. The analytic implicit function theorem applies locally everywhere. Nearby positive definite solutions still give the unique minimizer and its positive square root. Thus the selected function is real analytic.

## One center with controlled Taylor error

We give the root count explicitly. A square system of $q$ real polynomials of total degree at most six in $q$ variables has at most $`7^q`$ distinct nonsingular real zeros. For any finite list of such zeros add $`\lambda X_i^7`$ to equation $i$ with the same sufficiently small nonzero $`\lambda`$. The listed zeros persist in disjoint neighborhoods by the implicit function theorem. In the perturbed quotient every seventh power reduces to terms of smaller total degree, so monomials with individual exponents below seven span. Evaluation onto any finite list of distinct zeros is surjective by polynomial interpolation, proving the count.

Fix a nonzero $`h\in D`$, one real coordinate $f$ of $U$, and a line $`x=x_0+zh`$ through the cube. Use primes for derivatives in $z$. Along the resulting compact interval put $`B=2^{256n}`$. Choose a level $`b\in(B,2B)`$ such that $`\pm b`$ are regular values of $`f'''`$. This is possible since the function is analytic on a neighborhood of the interval, so its derivative has finitely many zeros unless it is constant, in which case avoid the constant. The choice can vary with the line.

Each crossing of either chosen level is a nonsingular root in the $`4n+1`$ variables $`z,U,U',U'',U'''`$. Use the polynomial system $`\mathcal P=0`$ along the line and its first three total derivatives, with one scalar equation fixing the indicated coordinate of $`U'''`$. Differentiation substitutes the next derivative variable for a factor, so the degree stays at most six. The first $`4n`$ equations have block triangular Jacobian in the four matrix variables with diagonal $`\mathcal P_U`$. After solving these, the last derivative in $z$ is nonzero by regularity. Thus the set $`|f'''|\gt b`$ has at most $`2\cdot7^{4n+1}+1\le2^{18n}`$ interval components.


Each component has length at most $`6(2^{16n}/B)^{1/3}\lt2^{-77n}`$. Indeed take any subinterval of length $a$ within the component. Its third forward difference with step $`a/3`$ has absolute value at most $`8\cdot2^{16n}`$ by the bound on $f$, and at least $`B(a/3)^3`$ by integrating the third derivative of constant sign three times.

Choose a center $w$ uniformly in $`[1/4,3/4]^4`$. For each $h$ all points $`w+zh`$, $`0\le z\le t`$, stay in the unit cube. Bound the probability that this segment meets $`|f'''|\gt2B`$. On each parallel line the bad starting parameters have total length at most $`2^{18n}(2^{-77n}+t)`$, by extending the above components backward by $t$. For clarity, parameterize the lines by their intercept on $`x_i=0`$ with $`|h_i|=\|h\|_\infty`$. The three intercept coordinates for centers lie in $`[-1,2]^3`$, the Jacobian is $`|h_i|\le2`$, and the center density is 16. The bad event for threshold $`2B`$ is measurable by continuity. Only the bound on each section uses the auxiliary level $b$.

The union bound over directions and coordinates is at most

```math
625n\cdot16\cdot2\cdot27\cdot2^{18n}(2^{-77n}+t)\lt1.
```

Fix a good center simultaneously for all these tests. For $`h\in D`$ let $`T(h)`$ be the Taylor polynomial of $`U(w+th)`$ through degree two in $h$, including its constant and linear terms. Taylor's theorem on the segment gives

```math
\|U(w+th)-T(h)\|_F\le\sqrt n\,(2B)t^3/6.
```

Round $w$ to a column $s$ at distance at most $`2^{-8k}`$ in maximum norm. Use this **one** column across all the tests. Put

```math
Y(h)=t^{-2} B_s^{1/2}U(w+th),\qquad
Q(h)=t^{-2} B_s^{1/2}T(h).
```

The row fit and the Lipschitz bound, with $`p_t(th)=t^4p_1(h)`$, give

```math
\left|\|Y(h)\|_F^2-p_1(h)\right|
\le 2^{-8k}+64\cdot2^{-4k}.
```

Also $`\|Y(h)-Q(h)\|_F\le4\sqrt n\,(2B)t/6\le2^{-200n}`$ by the trace bound on $`B_s`$. Since $`0\le p_1(h)\le192`$, we have $`\|Y(h)\|_F\le14`$. Hence the squared-norm error of the polynomial $Q$ is at most $`2^{-8k}+64\cdot2^{-4k}+29\cdot2^{-200n}\lt2^{-12}`$, contradicting the finite obstruction. This proves the matrix separation with explicit entry tolerance $`\eta`$.

## Restoring the probability of the interval

Use the [parent words](i20-rank-minimal.md#one-stationary-realization-exhibiting-all-the-matrices) of length $`L=6m+3`$. The row $x$ specifies the two outside digit strings. The column $s$ specifies the two inside translation strings (its coordinates are also on the fine grid). Fix the common scale $k$ using the parent's padding. Reset and test stay outside. After every positive target history this rectangular submatrix of full next-word probabilities equals the matrix just separated times

```math
\alpha=(1/1024)^L\,2^{4(m+k)}\ge2^{-10L}.
```

For any competing normalized entering state the [CP interval identity](i20-rank.md#one-necessary-test-of-common-transitions) gives complex PSD rank at most $`d^2=r`$ on the same rectangle. Dividing by the known scalar $`\alpha`$ preserves that bound. Some joint entry differs before division by more than $`\alpha\eta`$. Thus a conservative whole-window TV gap is $`\gamma=2^{-1-m-10L}`$. This step charges the full loss from the rare words without treating them as conditional samples.

At any common history the conditional root fidelity is at most $`\sqrt{1-\gamma^2}`$ by Cauchy–Schwarz on the difference and sum of square roots. Each full window therefore contracts total root fidelity by this factor, as each history weight $`\sqrt{P(h)Q(h)}`$ is multiplied by its conditional fidelity. Null histories contribute zero. A partial window cannot increase it. Overlap is at most root fidelity. For $`N\ge2L`$ we get

```math
1-\mathrm{TV}(P_N,Q_N)
\le \exp(-\gamma^2\lfloor N/L\rfloor/2)
\le \exp(-N\gamma^2/(4L)).
```

Finally $`4L\le2^m`$ and $`2(1+m+10L)+m\le124m\le2097152n`$. This gives the claimed rate.


## Scope and verification

The parent's comparison with [Fawzi v1, Theorems 4 and 6](https://arxiv.org/pdf/1905.02575v1#page=8) concerns generic smoothness and semialgebraic selection. Neither gives the derivative scale used here. This argument instead bounds the degree and the number of unknowns of the differentiated optimality equations. It requires no quantitative selection theorem. The [independent check](i20-check-rank.md) concerns the earlier qualitative interval obstruction. This quantitative version awaits independent review. Priority is open.

[Lean](i20-rank-growth.lean) verifies the two finite-difference identities and the robust four-vector inequality from the norm bounds. `GrowthRank.fourth`, `GrowthRank.mixed` and `GrowthRank.robust` use only `propext`, `Classical.choice` and `Quot.sound`. The [integer and rational checks](i20-rank-growth.py) cover the 625 target values, four pure and four mixed stencils, 21 ordered sign monomials, and the constants for the first 256 parameter values. The general estimates, optimization, root count, Taylor control and reduction to memory are handwritten. Reproduce with the [same pinned environment](i20-rank.md#comparison-and-verification).

```sh
python3.13 -B metrics/information-dec20/i20-rank-growth.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-growth.lean)
```
