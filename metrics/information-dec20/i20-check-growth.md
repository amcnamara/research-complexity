# Independent check of the stationary memory lower bound

**CHECK · i20-check-growth · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the quantitative bound](i20-rank-growth.md) at
`7b933444078343cf9bcead9f1d86104ad58004fb`. I previously checked
the [stationary process](i20-check-minimal.md) at `e80f23798`
and [interval test](i20-check-rank.md) at `fdabc257f`. My frozen
challenges were singular first-order equations, complex dimension,
loss of the smooth domain and the mass of the rare interval event.
Here a finite signed measure separates the polynomials, and a
discrete chain count chooses the center **exactly** on the grid.

For the same 21-letter stationary positive realization of order
three, let $`P_N`$ denote the target on length $N$ and $`Q_N`$ the
output of any complex quantum generator with dimension at most
$`d\ge1`$. Instruments may depend on time and horizon, with any
initial state and fresh randomness. All persistent information
counts, including classical control. For $`L=98304d^4+3`$ and
$`N\ge2L`$,

```math
1-\mathrm{TV}(P_N,Q_N)\le\exp\!\left(-N2^{-2097152d^4}\right).
```

The earlier check gave divergence of memory at fixed TV without a
rate. This gives a fourth-root logarithmic dimension lower bound.
No upper bound or claim on other processes is under review.

## Direct finite separation

Use the parent's $`p_t(h)=F((h_1,h_2,t),(h_3,h_4,t))`$. On
$`D=\{-2,-1,0,1,2\}^4`$ let $`R_i`$ be the fourth difference on
axis $i$ divided by 24, with weights $`(1,-4,6,-4,1)/24`$. Let
$`S_{ij}`$ apply the centered weights $`(1,-2,1)/2`$ in both
coordinates $`i,j`$ with the others zero. Use the signed measure

```math
\begin{aligned}
\mu={}&\sum_{a,b\in\{-1,1\}}\delta_{(a,b,a,b)} + 5(R_1+R_4)+8(R_2+R_3)\\[0pt]
&+4(S_{12}+S_{23}+S_{34})-S_{14}.
\end{aligned}
```

For a scalar quadratic $Q$ with pure square coefficients $`u_i`$
and mixed coefficients $`v_{ij}`$, $`R_i(Q^2)=u_i^2`$ and
$`S_{ij}(Q^2)=v_{ij}^2+2u_i u_j`$. The pure contributions pay
for all cross terms since $`2|u_i u_j|\le u_i^2+u_j^2`$. The
four sign evaluations contribute at least
$`4(v_{12}+v_{23}+v_{34}+v_{14})^2`$ by projecting onto $ab$.
Writing $`v_{14}`$ as the sum inside the square minus the other
three coefficients gives $`\mu(Q^2)\ge0`$ by Cauchy–Schwarz.

The [exact replay](i20-check-growth.py) independently completes
squares on the 15 by 15 moment matrix of all monomials through
degree two. There are ten positive pivots and each zero pivot
has zero remaining row. The measure has 37 nonzero weights,
$`\sum|\mu|=202/3`$ and $`\mu(p_1)=-1`$. Thus every squared
norm of a vector quadratic, including a complex matrix in Frobenius
norm, has maximum error at least $`3/202\gt2^{-12}`$.

## The fit, including singular factors

Write $`r=d^2,n=r^2,k=512n,t=2^{-k},m=32k,\eta=2^{-m}`$ and
$`G_j=2^{-j}\{0,\ldots,2^j-1\}`$. Suppose the matrix
$`p_t(x-s)`$ for $`x\in G_m^4,s\in G_{8k}^4`$ admits complex
PSD factors of size $r$ to entry error $`\eta`$. There are
$`2^{32k}=1/\eta`$ columns. On the difference cube each of the
12 signed product terms, counting multiplicities, is bounded by
one. Telescoping gives Lipschitz constant 48 in maximum norm.
An all-zero fit is impossible since $`p_t(0)=2^{-4k}\gt\eta`$.

Restrict to the joint row range. An average of all rows is positive
definite there, so a determinant-maximizing convex combination
$W$ is invertible. Differentiate log determinant toward each row
$R$ to obtain $`\mathrm{tr}(W^{-1}R)\le r`$. Transform rows by
$`W^{-1/2}`$ and columns by $`W^{1/2}`$, padding both with zeros.
Column traces are convex averages of fitted entries, at most 16.
This step needs no lower eigenvalue bound.

Let $`B_s`$ denote the transformed columns. Minimize over positive
definite Hermitian $A$ the objective

```math
J=\sum_s e_s^2+2\eta(\mathrm{tr} A-\log\det A),\qquad e_s=\mathrm{tr}(A B_s)-p_t(x-s).
```

The penalty confines every sublevel set away from zero and infinity
in every eigenvalue. The half Hessian in direction $H$ is
$`\sum_s(\mathrm{tr}(H B_s))^2+\eta\|A^{-1/2}HA^{-1/2}\|_F^2`$,
strictly positive for nonzero $H$. Thus for every real $x$ there
is a unique minimizer. On the unit cube use a grid row at distance
at most $`\eta`$ and add $`\eta I`$. Each residual costs at most
$`(1+48+16)\eta\le81\eta`$ in absolute value. Trace is at most
$`2r`$, eigenvalues at least $`\eta`$. Therefore at the minimum

```math
J\le (81^2+2r(2+m))\eta\le 2^{16}mr\eta\le2^{32n}\eta\le2^{-3m/4}.
```

Here $`r\le n\le2^n`$ and $`m=2^{14}n`$. Use the **penultimate**
bound for $`U=A^{1/2}`$. Since $`z-\ln z\ge z/2`$,
$`\|U\|_F^2=\mathrm{tr} A\le J/\eta\le2^{32n}`$. The last bound
gives $`|e_s|\le2^{-12k}`$.

Hermitian matrices have $`r+2\binom r2=n`$ real orthonormal
coordinates for the trace inner product. With
$`G=\sum_s e_s B_s+\eta I`$, the polynomial system in $`x,U`$ is

```math
\mathcal P=AG+GA-2\eta I=0,\qquad A=U^2.
```

It has $n$ real equations of degree at most six. At the selected
solution its derivative in $U$ factors as the derivative of squaring,
the half Hessian, then the map $`X\mapsto AX+XA`$. Indeed the
extra product term multiplies $`G-\eta A^{-1}=0`$. Both outer
maps are invertible by positive eigenvalue sums, including repeated
eigenvalues. Nearby implicit solutions remain positive definite
and hence agree with the unique selection. This supplies a smooth
analytic function on all of real four-space. Neither a uniform
Jacobian inverse bound nor a shared eigenbasis is needed.

## Counting bad segments without choosing a continuous chart

Take any nonzero $`h\in D`$ and any one real coordinate $f$ of
$U$ along a line in direction $h$, with parameter $z$ multiplying
$h$ itself. Let $`B=2^{256n}`$. On the compact cube section choose
$`b\in(B,2B)`$ for which both levels $`\pm b`$ of $`f'''`$ are
regular. A nonconstant analytic function on a neighborhood of the
interval has just finitely many critical points there. For a constant
avoid its magnitude.

For each level use the system of $`\mathcal P`$ and its first
three total derivatives in $z$ and the level equation on the
designated coordinate of $`U'''`$. The variables are $z$ and four
successive jets starting at $U$, a total of $`4n+1`$. Differentiating
a product either removes a factor of $z$ or replaces one jet entry
by the next. Total degree stays at most six. The first four blocks
have triangular jet derivative with diagonal $`\mathcal P_U`$.
After eliminating these blocks the last equation has derivative
$`f^{(4)}`$, nonzero at the crossings. Other singular components
of the system do not matter.

Indeed any finite list of distinct nonsingular real roots of a
square degree-six system in $q$ variables persists in disjoint
neighborhoods under a small common perturbation adding $`\lambda X_i^7`$
to each equation $i$. For nonzero $`\lambda`$, evaluation vectors
on the perturbed list are spanned by monomials of individual
degrees below seven. Substitution for a seventh power lowers
total degree strictly. Choose a linear functional taking distinct
values on this finite list and interpolate in that scalar. Evaluation
is surjective, proving the list has at most $`7^q`$ members.
Thus $`|f'''|\gt b`$ has at most $`2\cdot7^{4n+1}+1\le2^{18n}`$
components. For the last inequality use $`(3\cdot7^5)^n`$.

On any subinterval of length $`3s`$ in one component, the third
forward difference with step $s$ equals $`s^3 f'''(\xi)`$ somewhere
inside by three mean value applications. Its magnitude is at most
$`8\cdot2^{16n}`$. Every component has length at most
$`6\cdot2^{-80n}\lt2^{-77n}`$. This argument is checked in
[Lean](i20-check-growth.lean) through the inequality
$`Bs^3\le8\cdot2^{16n}`$ with variable bounds.

Choose the center $w$ among the $`M^4`$ points in
$`G_k^4\cap[1/4,3/4)^4`$, where $`M=1/(2t)`$. For fixed $h$,
partition these points into maximal chains with step $`th`$.
Each first point lacks its predecessor, so it lies in a boundary
strip of at most $`|h_i|`$ grid layers in some coordinate $i$.
There are at most $`8M^3`$ chains even if all steps are even.
Along each chain the prospective starting parameters are spaced
by $t$ and every full segment remains in the unit cube.
An interval of length $a$ can meet at most $`2+a/t`$ such
segments, counting both endpoints. Hence the fraction failing
the threshold $`2B`$ in any coordinate or direction is at most

```math
625n\cdot16\cdot2^{18n}(2t+2^{-77n})\lt1.
```

Indeed $`625\cdot16\cdot3\lt2^{15}`$ and $`n\le2^n`$.
In the parent's continuous estimate the line intercepts lie in
$`[-1,2]^3`$ by dividing by the largest direction component.
The Jacobian is at most two and density is 16. The
larger coefficient $`625\cdot16\cdot2\cdot27\cdot2\lt2^{21}`$
still suffices. The discrete count avoids integration over lines
and the choice of regular levels across a continuum.

## One column and the rare words

Choose a surviving $w$ and take the **single** column $`s=w`$,
which belongs to $`G_{8k}^4`$. Let $`T(h)`$ be the degree-two Taylor
polynomial for $`U(w+th)`$ about $w$ including the constant and
linear parts. Put $`Y=t^{-2}B_w^{1/2}U(w+th)`$ and
$`Q=t^{-2}B_w^{1/2}T(h)`$. For every $`h\in D`$,

```math
\big|\|Y\|_F^2-p_1(h)\big|\le t^{-4}2^{-12k}=2^{-8k},\qquad \|Y-Q\|_F\le4\sqrt n\cdot 2Bt/6\le2^{-200n}.
```

The first estimate uses $`p_t(th)=t^4p_1(h)`$ and cyclic trace.
The second uses the third derivative bound along the segment
and the square root column operator norm at most four.
Since $`p_1\le12\cdot2^4`$, $`\|Y\|_F\le14`$. Squared norm
error for $Q$ is at most $`2^{-8k}+29\cdot2^{-200n}\lt2^{-12}`$,
contradicting the dual test. The matrix separation is uniform
over all encodings of size $r$.

Reuse the stationary digit calculation from [the previous check](i20-check-minimal.md#stationary-words-and-uniform-contraction).
With $`L=6m+3`$, the selected next-word probabilities after any
positive target history equal the finite matrix times
$`\alpha=2^{-10L+4(m+k)}`$. Both translation halves use digits
on the fine grid since $`8k\le m`$. For the competitor after
any common history, the outside positive entering matrix and
terminal effect give a PSD row by transposing the former and
taking their tensor product. Each middle word has a PSD Choi
matrix as column. Their pairing is the joint probability, with
size at most $`d^2`$. Dividing the columns by $`\alpha`$ preserves
this size. Therefore some entry in the original word distribution
differs by more than $`\alpha\eta`$, giving whole-window TV
at least $`\gamma=2^{-1-m-10L}`$. This pays for reset, test
and **all** digits.

At each common history apply Cauchy–Schwarz to the difference
and sum of square roots of the two conditional laws. Their
affinity is at most $`\sqrt{1-\gamma^2}`$. Multiplying by the
square root of the two history probabilities and summing contracts
affinity at each full window. Null histories have zero weight.
A final partial window has conditional affinity at most one.
Consequently for $`N\ge2L`$ the overlap is at most

```math
\exp(-\lfloor N/L\rfloor\gamma^2/2)\le \exp(-N\gamma^2/(4L)).
```

Use $`4L\le 2^{19}n\le2^m`$ and
$`2(1+m+10L)+m=123m+62\le124m\le2097152n`$. This proves
the claimed estimate independently of the horizon-dependent
choice of instruments. At TV at most half, $`N2^{-2097152n}\le\ln 2`$
for these horizons. For shorter horizons $`\log_2N\le N\lt2L`$
suffices. Any fixed tolerance below one changes only the constant
inside the logarithmic estimate.

## Coverage

[Fawzi v1, Theorems 4 and 6](https://arxiv.org/pdf/1905.02575v1#page=8)
give generic smoothness and selection. No quantitative derivative
bound is imported. The algebraic fit, count and probability proof
above are handwritten. Both parent checks passed. The new rational
check covers the dual functional and the constants for the uniform
inequalities. It also explicitly partitions grids of sides two
through five in all 624 nonzero directions. `GrowthReview.third`
and `GrowthReview.span` use `propext`, `Classical.choice` and
`Quot.sound`. Use Lean 4.19.0 with built Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-growth.py
file="$PWD/metrics/information-dec20/i20-check-growth.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen if persistent external history is allowed or the error test
ceases to score complete strings. Priority remains open.
