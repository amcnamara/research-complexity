# A gap-free reduction to a convex decision on a suffix tree

RANK · `i20-rank-oneshot` · 20 December 2026 · [variation gap](i20-rank-oneshot.md) · [projection obstruction](i20-rank-oneshot-projection.md)

## Claim and missing step

In the exact-rank model with just **one independent suffix sibling at a predetermined cut of each iid original**, the remaining learning problem admits the following sufficient subroutine. The subroutine receives only a short list of rational matrices. Its operations are over an implicit tree of suffixes. A cheap primal solution gives a sampler. A dual solution gives new bounded tests for sibling data. There are polynomially many rounds with polynomially many original words. No conditioning parameter or supplied tests are required.

I give a grid algorithm for the subroutine using polynomial bit lengths and $`(Nqr/\varepsilon)^{O(r)}`$ bit work up to polynomial confidence and input factors. At logarithmic rank this is quasipolynomial. Polynomial work in $`2^r,N,q,1/\varepsilon`$ for the stated decision with succinct evaluators would resolve the polynomial-time question. This reduction proves sufficiency only. Even with the grid algorithm, sample counts are polynomial in ordinary rank and inverse tolerance. The learned reverse law can then be used to produce small forward instruments under logarithmic nonnegative rank, although training time remains quasipolynomial.

## The decision

Use length $N$, alphabet sizes at most $q$, and ordinary rank bound $r$. Set $`0\lt\rho\le1/100`$. For $0\le t\lt N$ let $`R_t`$ be an $`r\times m_t`$ rational matrix and $`S_{t,a}`$ an $`r\times m_{t+1}`$ rational matrix per next letter $a$, with entries bounded by two. Use $`m_N=m_0=1`$. There are coefficient vectors $`b_t(w)\in\mathbb R^{m_t}`$, indexed by suffixes of length $`N-t`$, with $`b_N(\varnothing)=1`$. Given a rational penalty $`0\lt\lambda\le1`$, return either of the following.

**Primal.** A rule evaluating $b$ on any one suffix with

```math
\sum_{t=0}^{N-1}\sum_{aw}
\left(\|R_t b_t(aw)-S_{t,a} b_{t+1}(w)\|_1
+\frac{\lambda}{2}\|b_t(aw)\|_1\right)\le2\rho .
\qquad (1)
```

**Dual.** A rule evaluating vectors $`h_t(w)\in[-1,1]^r`$ satisfying

```math
\begin{aligned}
\left\|R_t^\top h_t(w)-\sum_a S_{t-1,a}^\top h_{t-1}(aw)\right\|_\infty
&\le\lambda &&(0\le t\lt N),\\[0pt]
\sum_a \langle h_{N-1}(a), S_{N-1,a}\rangle &\ge\rho .
\end{aligned}
\qquad (2)
```

Omit the sum in the first line at $t=0$. Each appearance of $w$ in the first line denotes the entire suffix at that cut. The sign of the dual objective corresponds to writing the primal residual in the opposite order. The gap in penalty and thresholds is intentional. Both outputs may be valid. The reduction requires rational rules of polynomial description and evaluation cost, or the stated larger time for the grid version, with polynomial output bit lengths.

## What matrices a sibling can supply

Use the notation $`V_t,x_t,D_a,\pi_t`$ of [the variation-gap proof](i20-rank-oneshot.md#the-gap), including its true-map bound $`\sum_w\|x_t(w)\|_2\le\sqrt r`$. At each cut maintain suffix functions $g$ bounded by one, initially the constant one. Write $F_t$ for the matrix of their conditional means given the prefix. Use the constant only at both endpoints. Form, for analysis,

```math
A_t=[F_t,\ (D_a F_{t+1})_a].
```

All columns are conditional means of bounded tests. Each column in the second group uses just a leading-letter indicator and a test on the remaining suffix. Let $`M\ge1`$ bound the number of columns in any $F_t$. We take

```math
\lambda=\rho/(100NMr),\qquad
\xi=\lambda/(100(q+1)r).
```

For each round compute matrices $`[R_t,(S_{t,a})_a]`$ approximating the columns of $A_t$ simultaneously to Euclidean error $`\xi`$ after isometric alignment. The ambient spaces can be padded as needed. Alignment is **only for analysis** and can change across cuts.

Here are details of this accuracy statement. With $`d\le(q+1)M`$ columns, estimate the symmetric Gram matrix entrywise by products of tests on the original and the sibling. Conditional on old test rules, use fresh words. Take entry error $`\xi^2/(10^4(d+1)^3)`$. Use [rational rotations](i20-synth-pca.md#rational-arithmetic-without-separating-ties) to the same Frobenius error for the additional diagonalization perturbation. Keep up to $r$ largest positive eigenvalues of the perturbed symmetric matrix in the computed basis. The Frobenius error from the true Gram $G$ at most doubles because $G$ itself is positive semidefinite of rank at most $r$. Call this truncated Gram $K$.

For two positive semidefinite matrices, the squared Frobenius distance of their square roots is at most $`\sqrt d\|G-K\|_{\rm F}`$. Indeed, expand in their two eigenbases with weights the squared overlaps. Bound each squared square-root difference by the absolute eigenvalue difference, then apply Cauchy–Schwarz with total weight $d$. The square root of either Gram gives an isometric copy of any column realization, since the two realizations agree on all inner products. Align these copies in a common space, padding with zeros. A thin realization of $K$ in $r$ coordinates needs only eigenvalue square roots times rational eigenvectors. Round this matrix to Frobenius error $`\xi/2`$ by squared comparisons, with entries clamped at modulus two. This proves the claim.

Use $`U_t:V_t\to\mathcal H_t`$ for the actual column isometry and $`J_t:\mathbb R^r\to\mathcal H_t`$ for embedding the supplied matrices, into a common Euclidean space. Extend the isometries from column spans by padding. We never need compatible choices of the $`U_t`$ from one cut to another.


## Primal output gives an evaluable reverse sampler

Let $`y_t(w)=F_t b_t(w)`$ and $`y_N=1`$. Since $`\sum_{t\lt N,w}\|b_t(w)\|_1\le4\rho/\lambda`$, the triangle inequality for the aligned columns in (1) gives

```math
\sum_{t\lt N,aw}\|y_t(aw)-D_a y_{t+1}(w)\|_2
\le2\rho+\xi(4(q+1)\rho/\lambda+q)\le3\rho.
```

The extra $q$ accounts for the fixed endpoint. The true recursion for $x$ is exact. The maps $D_a$ preserve summed absolute mass over children: $`\sum_a\|D_a v\|_{L^1(\pi_t)}=\|v\|_{L^1(\pi_{t+1})}`$. It follows by induction that $`\sum_w\|y_t(w)-x_t(w)\|_{L^1(\pi_t)}\le3\rho`$ at every cut.

Estimate the unconditional means of the retained tests to within $`\xi`$ on independent originals. Dotting those estimates with $`b_t(w)`$ gives computable scalar signed masses whose absolute sum distance to the true suffix marginal is at most $`4\rho`$ at each cut. For a specified suffix, choose its preceding letter proportionally to the positive parts of these masses at its children. Set a fixed row if the sum vanishes. For a vector of true child masses $x$ and signed estimates $z$, normalizing the positive part and restoring the true total costs at most $`2\|x-z\|_1`$ in absolute sum, including the all-zero fallback. Reverse sequential coupling therefore costs at most $`4N\rho`$ in TV. This does not require summing the implicit primal rule over an exponential set.

## Dual output forces a new measured direction

Use

```math
l_t(w)=U_t^*J_t h_t(w)-\sum_a D_a^*U_{t-1}^*J_{t-1} h_{t-1}(aw)
```

in the true spaces, again omitting the second term at the empty prefix. Each $`D_a:V_t\to V_{t-1}`$ has operator norm at most one by squaring the defining probability and bounding it by itself. Therefore $`\|l_t(w)\|\le(q+1)\sqrt r`$. Pairing against any stored column and applying the alignment bound to (2) gives $`\|F_t^* l_t(w)\|_\infty\le2\lambda`$. Telescoping against the exact columns gives

```math
\sum_{t\lt N,w}\langle l_t(w),x_t(w)\rangle
=\sum_a\langle U_{N-1}^*J_{N-1}h_{N-1}(a),D_a1\rangle
\ge\rho-q\sqrt r\,\xi .
\qquad (3)
```

Set $`C_t=(I+F_tF_t^*)^{-1}`$. For every $t$,

```math
\left|\sum_w\langle l_t(w),(I-C_t)x_t(w)\rangle\right|
\le2\lambda\sqrt M\|F_t^*C_t\|_{\rm op}\sqrt r
\le\lambda\sqrt{Mr},
```

by the singular value bound $`s/(1+s^2)\le1/2`$. Thus the contribution of $`C_t x_t`$ in (3) is at least $`\rho/2`$. At the empty prefix the entire contribution including $C_0$ has absolute value at most $`2\lambda`$ because the only column there is the constant. In particular if there are no internal cuts the dual cannot occur.

For each internal cut add the following probes, rounded to dyadics within $`\gamma=\rho/(100N(q+1)r)`$ and clamped to the unit interval with signs:

* all scalar coordinates of $`h_t(w)`$,
* all scalar coordinates of $`h_{t-1}(aw)`$ for all letters $a$.

For an unrounded coordinate $g$, its true conditional mean is $`f_g=\sum_w x_t(w)g(w)`$. Expanding the sum involving $`C_t x_t`$ in coordinates gives at most $`N(q+1)r`$ inner products of $`C_t f_g`$ with vectors of norm at most one. These vectors are images of unit coordinate vectors under the displayed adjoints. Rounding changes each by at most $`\gamma`$ in the pairing, since the conditional mean of a pointwise error has norm at most $`\gamma`$. Thus at least one added column $f$ satisfies

```math
\|C_t f\|\ge d_0,\qquad d_0=\rho/(4N(q+1)r).
\qquad (4)
```

There is no need to locate it. Add this column first for analysis. The potential $`\sum_t\mathrm{Tr}(I-C_t)`$ on the true spaces increases by at least $`d_0^2/2`$, since a rank-one inverse update gives increment $`\|C_t f\|^2/(1+\langle f,C_t f\rangle)`$. All other additions are monotone. The potential lies between zero and $Nr$. This is the [inverse trace argument](i20-check-exactpath.md) with suffix tests obtained from the dual and without nonlinear log scores. Use

```math
T=\lceil 4Nr/d_0^2\rceil,\qquad M=1+T(q+1)r .
```

The choice of $M$ preceded the penalty choice and creates no dependency on the number of computed policies. A primal output must occur by $T$ rounds.

## Sampling and forward instruments

To target $`\varepsilon\in(0,1/2)`$ use $`\rho=\varepsilon^2/(10^4N)`$. There are fewer than $`D=100NT((q+1)M)^2`$ entries and means. Estimate each scalar to the corresponding tolerance $a$ using $`\lceil2a^{-2}\log(4D/\beta)\rceil`$ fresh word pairs, sharing a batch among already fixed tests at one cut. Conditional Hoeffding and the union bound cost failure at most $`\beta/2`$. Clamp the procedure to a fixed fallback on exceeding the round or arithmetic bounds. Observation counts remain polynomial regardless of running time of the decision subroutine.

Stored dual rules depend only on rational matrix data at that round. New probes evaluate the rules on arbitrary suffix strings and round the returned coordinates. No earlier statistical estimates are recomputed. The rounded probes ensure all empirical averages have polynomial bit lengths independent of earlier rule complexity. All branching of an input trajectory takes place at a single original prefix. Once a reverse sampler is learned, round its rows to dyadics at additional total TV cost $`\varepsilon^2/10^4`$. Use the [same nonnegative rank tail and forward transfer](i20-rank-oneshot.md#complexity-normalization-and-verification-on-data), with the same dimensions and transfer confidence. The squared root distance to the target is at most $`2(4N\rho+\varepsilon^2/10^4)`$, sufficient for TV at most $`\varepsilon`$. This includes all persistent controls. An expensive offline rule is used for training only.


## Grid solution and precise complexity loss

Use the grid of multiples of $`1/B`$ in $`[-1,1]^r`$, with $`B=\lceil8r/\lambda\rceil`$. Construct polytopes $K_t$ in increasing order from $t=0$. Retain grid point $h$ at $t$ if

```math
\left\|R_t^\top h-\sum_a S_{t-1,a}^\top h_a\right\|_\infty\le\lambda
\qquad\text{for some }h_a\in K_{t-1}.
\qquad (5)
```

At zero omit child terms. The polytope $K_t$ is the convex hull of the retained grid points and contains zero. Use rational linear feasibility in convex combination weights, storing one such choice of child weights for every retained point. Write $`p_t(y)=\max_{h\in K_t}\langle h,y\rangle`$.

If $`\sum_a p_{N-1}(S_{N-1,a})\ge\rho`$, choose the maximizing points at the final letters and continue using the stored weights. At a specified suffix propagate a distribution of grid points along its letters in reverse order, updating by the stored conditional weights for the indicated letter. Its barycenter is the required $h$ vector. Equation (5) and convexity give (2) on every edge. The weights are part of a deterministic evaluator and are never sampled at deployment.

Otherwise for any $y$ at layer $t$ we have

```math
\min_{b\in\mathbb R^{m_t}}
\left\{\|y-R_t b\|_1+\tfrac{\lambda}{2}\|b\|_1+
 \sum_a p_{t-1}(S_{t-1,a} b)\right\}
\le p_t(y).
\qquad (6)
```

The last sum is omitted at $t=0$. Indeed by ordinary finite linear programming duality the minimum is the support at $y$ of vectors $h$ in the whole unit cube satisfying (5) with half the penalty. This also follows by dualizing the absolute values and the maxima over the preceding retained points. Minimizing over free $b$ then imposes exactly that constraint. Every vector in this smaller-penalty set belongs to $K_t$. Round each coordinate both up and down to grid neighbors. Each corner changes any entry of $`R_t^\top h`$ by at most $`2r/B\le\lambda/2`$, so it passes (5) with the same witnesses. Interpolation gives the original point.

To evaluate the primal along a suffix, start at the final scalar one and take $`y=S_{t,a} b_{t+1}(w)`$ for the current letter in reverse order. Use a fixed rational minimizing solution of (6) as $`b_t(aw)`$. Telescoping (6) on the full tree gives cost below $`\rho`$. Each evaluation follows a single branch. There is no dependence on the unknown prefix law in either (5) or (6).

There are $`(2B+1)^r`$ grid points per cut. This is the cost that remains too large for logarithmic rank. Each feasibility problem or minimization has size polynomial in the grid size and input, with all static coefficients of polynomial bit length. In (5) a feasible basic solution has at most $`q+2m_t`$ positive convex weights in total, by the number of normalization and inequality constraints. In (6) one may use positive and negative parts for $b$, absolute-value slack variables and one maximum variable per letter, giving only polynomially many variables even though there are many constraints. A basic minimizing solution exists, since the absolute terms are coercive in $b$ and the slack and maximum variables can be taken at their lower bounds. Use deterministic rational linear programming with vertex selection, for example by restricting to the optimal face and fixing coordinates successively on a bounded face. The resulting basic vectors depend linearly on the incoming $y$ for each active basis. Clearing a common denominator for $y$, minor bounds on the polynomial-size basis increase denominator and numerator lengths by an additive polynomial per layer. For the dual mixtures, if different grid points produce unrelated denominators, an exact mixture can have bit length polynomial in the **grid size**. A version with short stored outputs is given below.

To require only polynomial bit lengths even on the dual path, first use $`3\lambda/4`$ in the grid test (5). The smaller-penalty argument still works because $`2r/B\le\lambda/4`$. If a dual is found, round the stored transition weights on their basic supports to common dyadics of absolute sum accuracy $`\lambda/(16qr)`$, preserving their sum. For each retained node, this changes the child contribution in each coordinate by at most $`2qr\lambda/(16qr)`$. Thus the rounded transitions give valid constraints at penalty $`\lambda`$. The root output points and objective are unchanged. Denominators then grow by only an additive polynomial number of bits per cut.

A sufficient improvement is a decision algorithm giving (1) or (2) with polynomial work in $`2^r,N,q,1/\rho,1/\lambda`$ and the remaining input lengths, avoiding the fine grid. The error terms require simultaneous control of local flow discrepancies or a bounded dual certificate. The [projection example](i20-rank-oneshot-projection.md) shows that tiny true-space tails alone cannot justify substituting independent least-squares projections into this step.


## Scope and checks

The role of (2) is to discover suffix tests jointly, analogous to the [exact posterior stopping argument](i20-rank-exactpath.md) but with witnesses linear in observable conditional means. A sibling supplies the local Grams without supplying the nonlinear gradient from that proof. The [priced interpolation construction](i20-rank-robustposterior.md) estimates that type of gradient using many repeats and can handle imperfect fits. Here the true spaces must have bounded exact ordinary rank. This note neither assumes an efficient grid replacement nor claims computational hardness of one.

[Python](i20-rank-oneshot-flow.py) checks a dual witness, its sibling Gram increment and an exact primal continuation after adding a single test on 100 parity laws with correlations down to $`2^{-99}`$. It also tests (5)–(6) on 1,024 scalar cases in rational arithmetic and the Gram square-root estimate on sixteen numerical pairs. [Lean](i20-rank-oneshot-flow.lean) checks the scalar grid slack, the dual support inequality, the aggregate signal budget and the inverse trace increment in namespace `PairedFlow` at trust zero. The full matrix alignment, convex duality, algorithmic and resource arguments are by hand. No exponential tree or full grid implementation is used in these controls.
