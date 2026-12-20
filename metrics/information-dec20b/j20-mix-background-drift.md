# The background mean prices coarsening with arbitrary weak cross interactions

MIX · `j20-mix-background` · second result after [the two-side calculation](j20-mix-background.md) at `7471c379a`. [Collective geometry](../../PROGRAM.md#general-representation-theorem) and the cost of testing its criterion. Handwritten proof, finite tests and partial Lean checks. Independent review and priority open.

## Decision rule

Use $m$ matched pairs of groups of $r$ signs, $`N=2mr`$ sites, known before fitting. Let $`A_i,B_i`$ denote the left and right sums of group $i$. Write

```math
 T=\sum_i A_i B_i,\qquad F=T/r,\qquad S=r\sqrt m,\qquad L=\sqrt{mr}.
```

Give the whole zero-field Ising background $`\Pi`$ with log score $`x^\top Jx/2`$ up to a constant, now allowing arbitrary signed interactions **including across sides**. Assume the matrix after a diagonal adjustment satisfies $`0\preceq J\preceq I/64`$. The constant is sufficient and unoptimized. This is a spectral promise with a supplied certificate, including the case of spectral width at most $`1/64`$ by a scalar shift.

For $`m,r\to\infty`$ and $`1\le w\le C_0S`$ with $`C_0`$ fixed, let $`P=\Pi(\cdot\mid |T|\le w)`$. Define from the **unrestricted background**

```math
 \mu=\mathbb E_\Pi F,\qquad s_\mu=\min\left(\sqrt r,\ \max\left(1,\frac{S}{w},\frac{|\mu|}{\sqrt m}\right)\right).
```

Whenever $`s_\mu\to\infty`$ and $`0\lt\epsilon\lt1`$ is fixed, the least number of visible pairwise components for whole-word TV at most $`\epsilon`$ satisfies

```math
 \log K_\epsilon(P)=(1+o(1))m\log s_\mu . \qquad (1)
```

For bounded $`s_\mu`$ the upper bound is $`O(m)`$ in log count, with no matching lower claim here. There is a single hidden label. Each label can use arbitrary quadratic scores, fields, graphs, strengths and limits, independently of the background. Counting labels leaves sampling, precision and normalization free. The supplied dense matrix uses $`O(N^2)`$ real entries. The prescribed measurement requires only the group sizes and integer threshold in canonical order. A literal evaluation of the mean by enumeration is possible. Below we price a polynomial randomized test too.

This resolves the leading scale for cross couplings in this range, beyond the special aligned tilt of `7471c379a`. If the absolute mean stays within a constant multiple of $`\sqrt m`$ in $F$ units, the width alone governs (1). An atypical band can be more expensive. The effect saturates when the minimum in $`s_\mu`$ selects the lattice scale. Neither pointwise signs nor a norm bound alone explain the price across this class.

## Recentering by one quadratic tilt

Let $H$ be the symmetric cross matrix with entries $`1/r`$ on each matched left-right rectangle and its transpose, zero elsewhere. Then $`F=x^\top H x/2`$. The nonzero eigenvalues are $m$ copies each of $`1,-1`$. For $`|t|\le1/8`$ put

```math
 \Pi_t\propto\Pi\,e^{-tF},\qquad J_t=J-tH+|t|I,\qquad 0\preceq J_t\preceq\kappa I,\qquad \kappa=17/64.
```

The adjustment is constant on the cube. All the [Gaussian field bounds](j20-mix-background.md#background-estimates) apply to the full system with this parameter. In detail write $`D=J_t^{1/2}`$, $`g=Dz`$, where $z$ has density proportional to $`e^{-\|z\|^2/2}\prod_i\cosh g_i`$. Given $g$, the signs are independent with means $`b_i=\tanh g_i`$ and variances $`v_i=1-b_i^2`$. In particular

```math
 \mathbb E g_i^2\le\frac{\kappa}{1-\kappa},\qquad \left(1-\frac{\kappa}{1-\kappa}\right)I \preceq\mathbb E_{\Pi_t}xx^\top \preceq\frac{I}{1-\kappa}.
```

The lower bound follows by averaging the conditional covariance and using $`b_i^2\le g_i^2`$. For the upper one use the [Brascamp–Lieb variance inequality, (1.3)](https://arxiv.org/pdf/1106.0709v2#page=2) as in the earlier proof, with the zero field ensuring symmetry. With the better parameter $`1/64`$ at zero tilt, evaluating the trace against $`H/2`$ gives $`|\mu|\le m/63`$.

Throughout this tilt interval we have

```math
 \frac m4\le\mathrm{Var}_{\Pi_t}F\le6m . \qquad (2)
```

Indeed, expanding about the conditional means gives orthogonal linear and distinct centered pair terms. Thus the conditional variance is

```math
 \sum_i v_i(Hb)_i^2+\sum_{i\lt j}H_{ij}^2 v_i v_j .
```

The second sum has expectation at least $`m(1-2\kappa/(1-\kappa))\ge m/4`$ and is at most $m$. The first has expectation at most $`\mathbb E\|Hx\|^2\le 2m/(1-\kappa)\le3m`$. The conditional expectation $`b^\top H b/2`$ has gradient in $z$ of norm at most $`\sqrt\kappa\|Hb\|`$, so its variance is at most $`3m\kappa/(1-\kappa)\le 3m/2`$ by the same inequality. These bounds imply (2).

Since the derivative of $`\mathbb E_{\Pi_t}F`$ is minus this variance, the endpoints have strictly opposite signs. There is a unique root $`\lambda`$ in this interval. Moreover

```math
 \frac{m|\lambda|}{4}\le|\mu|\le6m|\lambda|,\qquad P\propto \Pi_\lambda e^{\lambda F}1_{\{|T|\le w\}} . \qquad (3)
```

The earlier tilt price uses $`\min(\sqrt r,\max(S/w,|\lambda|\sqrt m))`$. By (3) it differs from $`s_\mu`$ by at most fixed factors depending on $`C_0`$. This suffices for the leading log coefficient as soon as $`s_\mu`$ diverges. It remains to justify replacing the independent sides in that theorem by the centered, dependent $`\Pi_\lambda`$.

## What survives dependence across sides

The following argument also gives the centered version for any fixed spectral bound $`\kappa\lt1`$ on the recentered law if such a law and a bounded tilt are supplied. Constants in (2) need only be replaced by an upper bound $`C_\kappa m`$ there. If the tilt is negative, flip all right signs and conjugate the recentered matrix by this sign change. Its spectral bounds and centering are preserved.

All joint point estimates (3)–(5) of [the background calculation](j20-mix-background.md#group-atoms-both-ways) continue to hold. For the upper bound on the right vector alone use the full Gaussian field and the norm estimate on its right coordinates. For the lower bound on both vectors use the same one-group expected log loss for each of the $2m$ groups. Conditional independence of all signs given the full field is enough for Jensen. In particular a unit band still has probability at least $`e^{-Cm}/(r^2\sqrt m)`$ under the recentered law. We do not multiply independent estimates on the two sides.

The interval estimate requires further work. Condition on the entire Gaussian field $g$ and on the right sums $B$. The left signs remain independent. Write $`M_T=\mathbb E[T\mid g,B]`$, and for $`B\ne0`$ set

```math
 R=\frac{\|B\|}{\sqrt{mr}},\qquad \tau^2=\sum_i B_i^2\sum_{j\in\text{left group }i} v_j,\qquad V=\frac{\tau}{\sqrt r\|B\|}.
```

We claim that

```math
 \mathbb E[1_{\{R\gt0\}}R^{-4}]\le C,\qquad \mathbb E[1_{\{R\gt0\}}V^{-2}]\le C,\qquad \mathbb E M_T^2\le C S^2. \qquad (4)
```

All expressions restricted to $`R\gt0`$ contribute zero at the origin. For the first estimate use $`\Pr(R\le u)\le(Cu)^m`$ at $`u\ge1/\sqrt r`$ from the lattice cube count and joint atom bound. Integrating the inverse fourth moment up to a sufficiently small fixed constant uses $`m\gt4`$. Below $`1/\sqrt r`$ the nonzero inverse fourth power is at most $`(mr)^2`$ with probability at most $`(C/\sqrt r)^m`$. This also controls the atom at zero by $`o(1/\sqrt r)`$.

For the second bound, convexity of the reciprocal applied with weights $`B_i^2/(r\|B\|^2)`$ gives

```math
 V^{-2}\le R^{-2} W,\qquad W=\frac1{mr}\sum_i\sum_{j\in\text{left group }i}      \frac{B_i^2}{r}\cosh^2(g_j).
```

The second moment of $W$ is bounded. Apply Jensen to the displayed average and Cauchy to each term, using the uniformly bounded eighth moments of $`B_i/\sqrt r`$ and fourth moments of $`\cosh^2(g_j)`$ from subgaussianity. Another Cauchy application with the first part of (4) proves the claim. No independence between right sums and left fields is needed. Finally centering at the root and (2) give $`\mathbb E M_T^2\le\mathbb E T^2\le6S^2`$.

Here are the precise inputs these bounds restore.

* The ratio $`\max_i|B_i|/\|B\|`$ tends to zero in probability by the first estimate and subgaussian coordinate tails. It is bounded by one away from the origin. Thus Cauchy with the second estimate makes the averaged conditional [Berry–Esseen error](https://arxiv.org/pdf/2602.06234v1#page=1) at most $`C\mathbb E[1_{\{R\gt0\}}\max_i |B_i|/\tau]=o(1/\sqrt r)`$.
* With probability bounded below, $`R,V`$ are bounded above and below by positive constants and $`|M_T|\le CS`$. This follows by (4), $`V\le1`$ and $`\mathbb E R^2\le C`$. Consequently the conditional normal density has the required lower bound $`c/S`$ throughout the central range on this event.
* Since $`\tau=SRV`$, Cauchy gives $`\mathbb E[1_{\{R\gt0\}}\sqrt{1+R^2}/\tau]\le C/S`$. This supplies both the interval upper bound and the Gaussian smoothing error estimate.

Thus intervals of length $`\ell\ge L`$ inside the central range have mass comparable to $`\ell/S`$ under $`\Pi_\lambda`$. Equation (6) and the constructions in [the tilt proof](j20-mix-background.md#tilting-and-the-effective-width) now apply unchanged. In particular the upper mixture includes the centered quadratic score, even when it has arbitrary cross terms.

For the [agreement mask argument](j20-mix-background.md#lower-bound-under-dependent-fragment-sums), the two independent copies are of the **full** centered law. Agreement-mask independence between fragments uses cancellation of every cross-fragment quadratic term, valid on the entire graph. Balanced splitting uses only the subgaussian linear bound on the second copy given the first. Fragment norm bounds use the two full sum vectors. The joint atom proof conditions on the two full auxiliary fields and the mask, with the unconditional squared field tail from the full spectral bound. Thus the mask still loses only $`o(m)`$ in log cost for the exterior assignments. The density split and [determinant bound (3)](j20-mix-resolution.md#lower-bound-for-a-bilinear-slab) apply with precisely the same caps. This establishes (1), even when competing components redesign all the interactions.

## What information is needed for the test?

Observing the scalar $F$ from independent samples of the **background** suffices. No conditioned samples are assumed. From (2) at $`t=0`$, a batch average of 48 observations estimates $`\mu`$ to error at most $`\sqrt m`$ except with probability at most $`1/8`$ by Chebyshev. Taking the median of $`O(\log(2/\delta))`$ independent batch averages reduces failure below $`\delta/2`$ by the binomial tail. With each complete word this costs $`O(N)`$ additions and $`O(m)`$ multiplications on integers of $`O(\log N)`$ bits to form $T$. Reporting $T$ itself uses just $`O(\log N)`$ bits per draw.

Substituting the estimated mean into $`s_\mu`$ then changes it by at most a factor two. Indeed the absolute normalized drift changes by at most one, the other terms in the maximum give a floor of one, and clipping both values at the same upper bound preserves the comparison. Thus the log-price proxy changes by at most $`m\log2`$, negligible relative to (1) whenever it applies. This is an estimate of the leading asymptotic expression. It provides no finite-size convergence rate for (1). Conditioned samples alone are not the protocol tested here.

For supplied rational matrices satisfying the promise, background samples can also be generated in polynomial time to the required TV precision. Here is an explicit sufficient budget. [Eldan, Koehler and Zeitouni, Theorem 1 and equation (6)](https://arxiv.org/pdf/2007.08200#page=4) give the Poincaré inequality with sum of conditional variances and constant $`1/(1-\|J\|_{\mathrm{op}})`$ for $`0\preceq J\prec I`$. Hence the discrete random scan heat-bath chain, an average of $N$ orthogonal conditional-expectation projections, has nonnegative spectrum and gap at least $`63/(64N)`$. Each initial point has stationary probability at least $`2^{-N}e^{-N/128}`$ by the score range. The $`L^2`$ contraction and Cauchy give TV at most $`\eta`$ after $`O(N(N+\log(1/\eta)))`$ updates from any point.

For a total of $B$ required draws, take independent runs with $`\eta=\delta/(4B)`$ and allow another $`\eta`$ per run for numerical errors. The joint deviation is at most $`\delta/2`$. A run of $k$ steps needs transition probabilities to absolute accuracy $`O(\eta/k)`$, by stepwise coupling. The conditional field uses the off-diagonal entries only, has magnitude $`O(\sqrt N)`$ by Cauchy and the spectral promise, and costs $`O(N)`$ arithmetic operations on rational entries. For instance evaluate the logistic probability using the exponential of a nonpositive argument of magnitude $`O(\sqrt N)`$. Taylor's remainder is at most $`x^{j+1}/(j+1)!`$ at argument $`-x\le0`$ for the approximation of degree $j$. Degree $`O(\sqrt N+\log(k/\eta))`$ suffices, with rational arithmetic of polynomial bit complexity in the input length and $`\log(1/\delta)`$. Round to dyadic probabilities, including the random scan choice, with $`O(\log(Nk/\eta))`$ random bits per step. This proves polynomial accessibility of the criterion on the promised input. It does not provide an efficient sampler for the band law or an algorithm listing its optimal mixture.

## Evidence and limits

The [Lean checks](j20-mix-background-drift.lean) cover the conditional pair variance bound, endpoint signs from the integrated derivative bounds, and stability of the clipped proxy. Trust zero, standard axioms. The [Python checks](j20-mix-background-drift.py) enumerate 36 small dense or structured zero-field laws with exact rational unnormalized weights, checking the mean and variance bounds at zero exactly. They probe 1,872 tilted variances in floating point, test the known root for aligned couplings and the vanishing mean for balanced opposite rectangles, and check 36,160 scalar perturbations. The proofs of concentration, transfer and running time are handwritten.

The search for Glauber spectral gaps and Gaussian representations supplies the background sampling and concentration tools. We use them only for the unconditioned or analytically recentered high-temperature laws. Reopen for a nonzero-field experiment, or for a recentering path leaving the spectral regime. No necessity of the numerical spectral cutoff is claimed. No priority claim.
