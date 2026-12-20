# One sibling and a gap in observable variation

RANK · `i20-rank-oneshot` · 20 December 2026 · start `9075e3db2` · [fixed-rank grouping](i20-rank-access.md) · [posterior training](i20-rank-exactpath.md) · [reverse transfer](i20-check-reverse.md)

## What one paired suffix can supply

Consider an unknown law $P$ of $N$ ordered letters, alphabets at most $q$. Each independent training word supplies at most **one fresh suffix** sampled conditionally at each of its own prefix cuts. No further branching, probabilities or repeated queries at a chosen address are available. The positive result below needs only one predetermined cut per independent word.

With an additional quantitative hypothesis (2), one sibling suffices for a polynomial-time classical learner of a paid quantum generator at exact logarithmic nonnegative cut rank. In fact at ordinary cut rank $r$, the first stage learns a signed matrix product and an evaluable reverse sampler in time polynomial in $r$. The tests are **learned** by the algorithm. The conditioning hypothesis concerns the law before choosing any tests. It allows some arbitrarily ill-conditioned directions when their total contribution is negligible.

The proof uses only second moments of adaptively frozen suffix functions. For comparison, the [earlier exact learner](i20-rank-exactpath.md) at `6192b2ea7`, corrected at `6c1011ea1` and checked at `8696a7d39`, estimates nonlinear functions of conditional means by repeated samples. A linked-views example below isolates a failure of replacing that step by paired suffix moments. The general learning question without (2) stays open.

## The gap

At the full prefix cut $t$ write $`\pi_t`$ for the prefix marginal and put

```math
x_t(w)(u)=P(W=w\mid U=u),\qquad
V_t=\mathrm{span}\{x_t(w)\}\subseteq L^2(\pi_t),\qquad
n_t(h)=\sum_w|\langle h,x_t(w)\rangle|.
\qquad (1)
```

Use positive prefix supports. In this note $`\mathrm{span}`$ denotes real linear span. The dimension is the ordinary rank at this cut, at most $r$. The quantity $`n_t(h)`$ is the best correlation of $h$ with a suffix test bounded by one, hence at most $`\|h\|_2`$. Assume $`0\lt\varepsilon,\beta\lt1/2`$, $`0\lt\kappa\le1`$, and choose an integer

```math
H=\lceil 10^6 Nqr/(\kappa\varepsilon)\rceil .
```

At each internal cut assume there is an orthogonal decomposition $`V_t=S_t\oplus W_t`$ with

```math
n_t(h)\ge\kappa\|h\|_2\quad(h\in S_t),\qquad
n_t(h)\le H^{-40}\|h\|_2\quad(h\in W_t).
\qquad (2)
```

Only the bounds are supplied. Either subspace may vary from cut to cut. Equivalently, on the strong space the projections of the conditional means of all bounded tests contain a ball of radius $`\kappa`$, by the support-function criterion. On the weak space all such projections have norm at most $`H^{-40}`$. This formulation prices directions by actual variation of a signed row. In particular it does not give large weight to the count of tiny suffix cells.

For ordinary rank at most $r$ and (2) the signed model has full-word absolute sum error at most $`H^{-3}`$ with probability at least $`1-\beta/2`$. For nonnegative rank at most $r$, the resulting rational instrument learner achieves whole-word TV at most $`\varepsilon`$ with probability at least $`1-\beta`$. Samples, classical bit work, description length and physical memory dimension are polynomial in $`N,q,2^r,1/\kappa,1/\varepsilon,\log(1/\beta)`$ and input bit lengths. Position and horizon may select instruments. There is no free persistent state.

## Transport across a run

For a string $s$ extending a prefix at cut $i$ to cut $j$, define

```math
(D_s h)(u)=P(s\mid u)h(us)
```

with zero for a missing extension. These maps compose and take $`V_j`$ into $`V_i`$ by the definition on columns. For every $`h\in V_j`$,

```math
\sum_s \|D_s h\|_2\le\sqrt r\|h\|_2 .
\qquad (3)
```

Indeed, take unit norming vectors $`e_s\in V_i`$ for all nonzero outputs and use zero otherwise. The left side equals $`\mathbb E[e_s(u)h(us)]`$ under the true joint law of $`(u,s)`$. At each $u$ the square of any such evaluation is bounded by the sum of squared evaluations of an orthonormal basis of $`V_i`$. Its expectation is the dimension. Apply Cauchy–Schwarz. In particular $`\sum_w\|x_t(w)\|_2\le\sqrt r`$ by starting at the final scalar one. The factor in (3) is paid once for a whole run of **true** maps.

## Sibling measurements

A test $`g(w)\in[-1,1]`$ has column $`f_g(u)=\mathbb E[g(W)\mid u]`$. At a cut let $F$ be a matrix of such columns. Products of one test on the original suffix and another on its sibling have mean $`\langle f_g,f_{g'}\rangle`$. We can therefore estimate every entry of any required Gram matrix to $`H^{-100}`$ by independent words. At a particular cut, the old tests are frozen before taking the batch that uses them.

Use the endpoints $`F_0=F_N=1`$. Between them choose at most

```math
m=\lceil10^5 r^2/\kappa^4\rceil\le H^4
```

columns per cut. Work backwards. At the current cut the columns of $`F_+=F_{t+1}`$ are frozen. Denote by $Z$ the concatenation over next letters $a$ of $`D_a F_+`$. Its columns are accessible tests by multiplying each next test by the corresponding first-letter indicator. At most $`H^5`$ columns occur. Use superscript $`*`$ for adjoint with the indicated probability weights.

The target for the current tests $F$ is

```math
\|F^*h\|_2^2\ge \|h\|_2^2\qquad (h\in S_t).
\qquad (4)
```

We show how to construct them after describing the transition under (4).


## The signed recursion

Once $F$ is frozen, estimate $`G=F^*F`$ and $`J=F^*Z`$ using fresh samples, symmetrizing the first estimate. Use

```math
M=(\widehat G+\lambda I)^{-1}\widehat J,\qquad \lambda=H^{-20}.
```

Write $M_a$ for the block corresponding to $a$. Use an arithmetic fallback to a fixed output if the matrix to invert fails positive definiteness. For the empty suffix at the endpoint set $`b_N=1`$. For the suffix $`aw`$ at $t$ let

```math
b_t(aw)=M_a b_{t+1}(w),\quad
Y_t(aw)=D_a F_+ b_{t+1}(w),\quad
e_t(aw)=F b_t(aw)-Y_t(aw).
```

There is no need to store an exponential table. All $b$ values are evaluable by multiplying the matrices along the indicated suffix. Only the measurements of $F$ and $Z$ through Grams are used.

Here and below work on the simultaneous success event for estimates. The operator errors in both estimated matrices are at most $`H^{-90}`$, and $`\|F\|,\|Z\|\le H^3`$. The inverse has norm at most $`2/\lambda`$. By the inverse difference identity,

```math
\|M-(G+\lambda I)^{-1}J\|\le H^{-40}.
```

For a single $`y=Y_t(aw)`$ the exact ridge coefficient $c$ minimizes $`\|Fc-y\|^2+\lambda\|c\|^2`$. By (4) there is a coefficient $z$ of norm at most $`\|y\|`$ giving the correct strong projection, since the map obtained by projecting $F$ onto $`S_t`$ has a right inverse of norm at most one. Every column of $F$ and $Z$ has weak projection bounded by $`H^{-40}`$. Thus for $`b=b_{t+1}(w)`$,

```math
\|Fz-y\|\le H^{-37}(\|y\|+\|b\|).
```

Comparison with this $z$ gives $`\|Fc-y\|+\sqrt\lambda\|c\|\le2(\|Fz-y\|+\sqrt\lambda\|y\|)`$. In fact each separate summand is at most $`\|Fz-y\|+\sqrt\lambda\|y\|`$. Since $`\|y\|\le H^3\|b\|`$, allowing the matrix estimation error gives

```math
\|e_t(aw)\|\le H^{-6}\|b\|,\qquad
\|b_t(aw)\|\le 2\|Y_t(aw)\|+H^{-20}\|b\|.
```

The first bound alone would lose precision when the matrix norm is large. To avoid this loss keep the per-cut sum of coefficient norms bounded. Inductively,

```math
\sum_w\|b_t(w)\|\le 10r,\qquad
\sum_{a,w}\|Y_t(aw)-x_t(aw)\|\le H^{-2}.
\qquad (5)
```

Indeed the second sum expands into defects at later cuts carried by unbroken runs of true maps. Each defect lies in its true column space. By (3) the sum is at most $`\sqrt r N q (10r) H^{-6}\le H^{-2}`$ using the already established coefficient bounds at later cuts. The first assertion follows by the second inequality for coefficients, $`\sum_w\|x_t(w)\|\le\sqrt r`$ and $`10qr H^{-20}\le1`$. Start at $`b_N=1`$. This argument also gives (5) for the present $Y_t$ **before** finding the present frame.

For the final scalar signed output, the same calculation including the defect at cut zero gives absolute sum error at most $`10 N q r^{3/2}H^{-6}`$. This is at most $`H^{-3}`$.

## Discovering the tests

At an internal cut start $F$ empty. Estimate the Gram $`B=Z^*Z`$ and cross matrix $`C=Z^*F`$ afresh for each attempt. Set $`\rho=\kappa^2/(10^4 r^2)`$ and test whether

```math
\widehat C\widehat C^\top-2\widehat B+\rho I
\qquad (6)
```

has a strictly negative direction, using a symmetric estimate of $B$. If none exists stop. Otherwise find such a rational vector $v$ and append the single bounded suffix test

```math
g(aw)=\mathrm{sign}\left(v^\top\widehat B\,\iota_a b_{t+1}(w)\right).
```

Here $`\iota_a`$ inserts coefficients in the block for letter $a$ and fills the other entries by zero. Either sign at zero works. Later coefficients have already been learned. Thus this is a rule on individual suffixes and the Gram matrix estimates suffice to implement it.

**Stopping implies (4).** If (4) fails choose unit $`h\in S_t`$ with $`\|F^*h\|\lt1`$. For every unit $`u\in V_t`$, by (2) and (5),

```math
\begin{aligned}
\kappa|\langle h,u\rangle|
&\le n_t(u)+H^{-40}\\[0pt]
&\le 10r\|Z^*u\|+H^{-2}+H^{-40}.
\end{aligned}
```

We need the sharper error in the second line when multiplying by $`\|F\|`$. Directly from the proof of (5), replace $`H^{-2}`$ by $`e=10Nqr^{3/2}H^{-6}`$. By support comparison of compact convex sets, there is a real $v$ with $`\|v\|\le10r`$ and $`\|Zv-\kappa h\|\le e+H^{-40}`$. Here one compares the singleton $`\kappa h`$ with $Z$ applied to the coefficient ball plus an error ball. Since $`\|F\|\le\sqrt m`$, we have $`\sqrt m(e+H^{-40})\le\kappa/100`$. It follows that

```math
\|F^*Zv\|\le1.01\kappa,\qquad
\|Zv\|\ge0.99\kappa,\qquad
\rho\|v\|^2\le0.01\kappa^2.
```

So this vector makes (6) strictly negative even after estimation. Indeed the perturbation in (6) has operator norm at most $`H^{-80}\le\rho/100`$, by the matrix dimensions and the entry errors. This proves the stopping assertion.

**A negative direction makes progress.** Normalize the direction found by the algorithm to unit norm for analysis. Write $`h=Zv`$. From (6) we have

```math
2\|h\|^2\ge\|F^*h\|^2+\rho/2 .
```

In particular $`\|h\|\ge\sqrt\rho/2`$, and its weak projection has norm at most $`H^3H^{-40}`$. By (2), $`n_t(h)\ge0.99\kappa\|h\|`$. The total absolute error in the signed scalar scores defining $g$ relative to $`\langle h,x_t(aw)\rangle`$ is at most

```math
\|h\|H^{-2} + 10qr H^{-90}\le \kappa\|h\|/10
```

by (5) and the Gram bound. Taking signs loses at most twice this error, so $`\langle h,f_g\rangle\ge\kappa\|h\|/2`$. By Cauchy–Schwarz in the metric $`I+FF^*`$,

```math
\langle f_g,(I+FF^*)^{-1}f_g\rangle\ge
\frac{\langle h,f_g\rangle^2}{\|h\|^2+\|F^*h\|^2}
\ge \kappa^2/12.
```

The determinant on $V_t$ of $`I+FF^*`$ increases by a factor of at least $`1+\kappa^2/12`$ at each addition. After $m$ additions its logarithm would be at least $`m\kappa^2/24`$ but also at most $`r\log(1+m)`$ because each new column has norm at most one. This is impossible by the choice of $m$, using $`\log(1+m)\le 2\sqrt m`$. Thus the algorithm stops. The proof works backwards jointly with (5), with no search over a list of prefixes or over sign patterns on suffix words.


## Complexity, normalization and verification on data

Allow at most $m$ append attempts and one further stopping check per cut, using a fixed fallback on exhausting this budget. For instance there are fewer than $`D=100N(m+2)(q+1)^2(m+1)^2`$ scalar moment estimates. Use $`\lceil 2H^{200}\log(4D/\beta)\rceil`$ independent originals per batch, each with a single sibling at that cut. All entries use bounded signed products. Conditional Hoeffding and the union bound give the simultaneous accuracy with failure at most $`\beta/2`$. An endpoint scalar Gram can be set exactly. Confidence and sample ceilings can use integer upper bounds for logarithms.

All entries are rational. A negative direction in (6) is found by symmetric elimination. Eliminate positive diagonal pivots, returning a negative diagonal witness if present. If all remaining diagonals vanish, a nonzero off-diagonal gives a signed two-coordinate witness, and a zero matrix ends the test. Lift witnesses by solving for the eliminated coordinates to annul the pivot squares. Clearing denominators and bounding minors gives polynomial bit lengths, both here and for the inverses in the signed recursion. Crucially, new observed entries are averages of signs and indicators. Their lengths have no dependence on the precision of the signed scores used in defining those signs. In a matrix product use a common denominator per stored matrix, so bit lengths add along a word up to a polynomial overhead for sums and products. No empirical distribution on all suffix words is formed.

Let $M$ now denote the scalar signed table. Sum all extensions for any specified suffix by multiplying sums of matrices at unrestricted sites. The root sum is at least $`1-H^{-3}`$. Starting there and moving backwards, choose among preceding letters proportionally to the positive parts of their signed child sums. A positive parent has positive normalizer at least the parent sum. Every sampled child stays positive. At unused suffixes define any default probability row. Telescoping bounds the resulting law by $`M_+/(1-H^{-3})`$ pointwise. Since $`\|M_+-P\|_1\le H^{-3}`$, summing positive excess gives TV at most $`2H^{-3}/(1-H^{-3})`$. This step needs time to evaluate one row along a given path. It makes no small memory claim for that classical procedure.

Round reverse rows to dyadics with total TV rounding cost at most $`\varepsilon^2/1000`$, then apply the [reverse sampler transfer](i20-rank-robustposterior-transfer.md) and [direct target projection](i20-check-reverse.md) at `84d24f4d7` and `cf212a380`. With $`D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$, the [canonical tail estimate](i20-rank-lifts-nonnegative.md) gives sum of squared tails at most $`4Nr2^r/\sqrt{D_0}`$. Take transfer tolerance $`\varepsilon/2`$ and failure $`\beta/2`$. The root error squared is at most twice the reverse TV error. These bounds yield TV less than $`\varepsilon`$ on the simultaneous success event. The output uses at most $`\lceil64ND_0/\varepsilon^2\rceil`$ dimensions, including any persistent control. All further sampling in that transfer uses the stored model exclusively. In particular no original address is queried for validation.

### A diagnostic without a known gap

Given correct ordinary rank upper bounds at the cuts, (4) for the full spaces admits a one-sided empirical certificate. At each internal cut check that the final symmetric empirical Gram of $F$ has at least the supplied rank upper bound many eigenvalues strictly above $`1/2`$. This uses rational inertia via symmetric elimination, allowing two-coordinate pivots. If accepted, on the estimation event the rank is full and the lower bound in (4) holds with factor $`1/3`$. In the proof of (5) take the weak error zero and the comparison coefficient of norm at most $`\sqrt3\|y\|`$. The factor two there still suffices. This is a guarantee against false certification on the estimation event. Small estimated rank alone cannot certify the weak-space bound.

For the [fixed bank parity example](i20-synth-affinity.md#checking-the-premise-and-where-it-breaks), a uniform binary word perturbed by a parity with coefficient $`0\lt\gamma\lt1`$ has rank at most two. At a cut crossed by the parity, the two marginals are uniform and for a constant plus prefix parity $`h=a+b\chi`$, $`n_t(h)=\max(|a|,\gamma|b|)`$. Thus $`\kappa=\gamma/2`$ works on the full image. At other cuts the image is constants. The learner needs no knowledge of the parity. A fixed list of a polynomial number of bounded suffix tests may have exponentially small correlation with the unknown parity by Parseval. Learning the directions is substantive even with a gap.


## What this does not certify

**Exact rank without the gap.** Use independent fair blocks, block $i$ having length $i+2$ and a full parity perturbation $`2^{-i}`$ on its uniform law. Every cut has nonnegative rank at most two. Horizons through block $m$ have order $`m^2`$. For any inverse-polynomial choice of $`\kappa`$ there is a block with $`\kappa/4\le 2^{-i}\lt\kappa`$ as soon as $m$ is large. At its internal cut the parity direction violates the full-space lower bound and every unit direction has variation at least $`2^{-i}/2\gt H^{-40}`$. Thus no decomposition (2) works. This law itself has a simple paid classical realization with a parity bit. The example separates the sufficient condition from rank alone.

**Why the previous gradient cannot simply be cross-fitted.** Take independent uniform $B$ on two signs and $I$ on four indices. Use a final bit $Y$ with

```math
P(Y=1\mid B,I)=1/2+B d_I,\qquad
16d=(1,-1,7,-7)\quad\text{or}\quad(5,-5,5,-5).
```

Both nonnegative cut ranks are at most two, by the two rows or two columns. Allow the original final bit, its fresh sibling at cut two, and even the entire earlier sibling $`(I',Y')`$ at cut one on the same trajectory. **Discard the original prefix** $`(B,I)`$. Conditional on $B$, the final pair law has means one half and joint-one probability $`1/4+25/256`$ in both cases, independent of $B$. The earlier sibling is conditionally independent and after averaging $B$ uniform on its eight possibilities. Thus even the linked observation laws agree exactly.

At cut two set the trial prediction to one using the constant feature and the baseline for the suffix $Y=1$ to $`q_0=2P(Y=1\mid B,I)`$. This is exact conditioning from the terminal predictor. All values are inside the clipping bounds for $`R\ge8`$. The constant gradient coordinate in [equation (6) of the exact method](i20-rank-exactpath.md#entropy-compression-at-one-cut), before the common ridge term, is

```math
-\mathbb E\log q_0=
-\tfrac14\log\!\left((1-1/64)(1-49/64)\right)
\quad\text{or}\quad
-\tfrac12\log(1-25/64).
```

These differ, since $`63\cdot15\ne39^2`$. Adding a common small positive normalizer offset while staying inside the clip changes both by the same amount. No estimator from these retained views, even on arbitrarily many independent words, recovers that coordinate to less than half the gap with success probability greater than one half on both inputs. The limitation applies to a gradient rule discarding the prefix and any fresh root words with their prefix labels. Keeping original prefixes distinguishes the laws. This does not give a lower bound for unrestricted one-sibling learning.

The [fixed-rank paired learner](i20-rank-access.md) avoids these nonlinear gradients by grouping suffixes and has width exponential in rank times log precision. The [supplied-probe method](i20-synth-affinity.md) assumes well-conditioned features given in advance and repeated samples at anchors. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) permit conditioning at chosen prefixes. The [priced interpolation method](i20-rank-robustposterior.md) at `9075e3db2` with `45c76f095` handles imperfect fits on a fixed alphabet by repeated samples at original prefixes. None of these comparisons supplies a rank-only proof with one sibling at logarithmic rank.


## Checks

[Lean](i20-rank-oneshot.lean) checks the strict scalar witness after estimation, the scalar sign loss, the determinant gain after Cauchy–Schwarz and the coefficient budget in `OneSibling.witness`, `signLoss`, `progress` and `carry` at trust zero. The finite-dimensional separation, concentration, matrix and bit arguments are by hand.

[Python](i20-rank-oneshot.py) enumerates the 32 retained observation cells as rationals, confirming identical laws with gradient gap about 0.11898. It tests (3) in 252 cases, with the largest observed ratio about 1.28063. Six-bit population Gram runs with floating point ridge and witness thresholds reconstructed a parity and a three-component product mixture to absolute sum errors below $`4\cdot10^{-9}`$. A small noisy parity replay uses 40,000 fresh sibling pairs per batch, ridge 0.04 and numerical stopping threshold 0.07. It returned signed absolute sum error about 0.12911. These illustrative settings are separate from the conservative proof budgets. The code does not run the final physical transfer.
