# Adaptive detection through square-root panels of a Gaussian three-spin source

VALUE · `j20-value-spin-panel-detection` · 21 December 2026 UTC · start `377836eed`. Hand proof with partial checks. Priority and independent review open.

## Result

Use the same prior as [whole-word detection](j20-value-spin-detection.md) at `b363cfcc9`. For $n$ signs let $U$ be uniform, let $`\phi_e(x)=\prod_{i\in e}x_i`$ for the $`d=\binom n3`$ distinct unordered triples and take independent standard Gaussians $`G_e`$. With fixed known $`0\lt\beta\le1/16`$ put

```math
 \kappa=\beta/n,\quad \alpha=\kappa^2,\quad
 W_G(x)=\exp(\kappa G^\top\phi(x)-d\alpha/2),\qquad
 Z=\mathbb E_U W_G,\qquad P_G=U W_G/Z.
```

The null gives fresh fair words. The alternative draws one hidden $G$ and gives fresh iid words conditional on it. Choose at most $`k=\lfloor\sqrt n\rfloor`$ sites **before** seeing each word, using arbitrary past answers and randomness. Observe their signs simultaneously. Computation and randomness are free. Charge fresh words with this hard per-word cap. Require both errors at most $`1/3`$, averaging alternative error over the disorder.

**The least count is $`\Theta_\beta(n^{5/4})`$.** One fixed panel attains it. Uniformly over adaptive rules with $`t=o(n^{5/4})`$ the transcript TV tends to zero. In comparison, whole words take order $`\sqrt n`$. Both distinguish the typical [exponential quadratic representation obstruction](j20-depend-random-three-spin.md) at `4ca5a0418` under its stated prior. Conditioning on the typical event changes any transcript law by $o(1)$ by contraction.

Before testing I knew the proposed fixed-panel rate, the induced-moment challenge and the Fourier expansion in [noisy synthesis](j20-value-spin-denoising.md) at `377836eed`. My prediction was that induced pairs do not accelerate detection. The proof must keep the induced four-site terms as well. Dropping them costs too much in a comparison conditional on the disorder. We can pad all panels to size $k$ and include the seed in the transcript.

## A uniform approximation to the experiment

For a panel $S$ and answer $x$ let $P_S$ denote the diagonal projector onto triples contained in $S$. Define a vector $u$ and symmetric matrix $A$ on the triple indices by

```math
 u_e=\kappa\mathbf1_{\{e\subseteq S\}}\phi_e(x),\qquad
 A_{ef}=\alpha\mathbf1_{\{e\ne f,\ e\setminus S=f\setminus S\ne\varnothing\}}\phi_{e\triangle f}(x).
```

Use the same product notation for any subset, evaluating only on active terms. Write

```math
 h=u^\top G,\quad j=G^\top A G/2,\quad
 v=\|u\|^2=\alpha\binom k3,\quad
 w=\mathrm{tr}(A^2)/2,\qquad
 \delta=\frac{\alpha}{2}(\|P_SG\|^2-\mathrm{tr}P_S).
```

We use the following density on $S$ relative to fair signs,

```math
 f_G(S,x)=1+h+(h^2-v)/2+j-\delta. \qquad (1)
```

Its mean over answers is one. Here $`A P_S=0`$ and $A$ has zero diagonal. Holding the outside part fixed gives blocks of size $k$ or $`\binom{k}2`$ when the outside size is two or one respectively. Thus uniformly

```math
 v\asymp n^{-1/2},\quad
 \|A\|_{\rm op}=O(n^{-1}),\quad
 \|A\|_F^2=O(n^{-1}), \qquad (2)
```

using $`O(n^2 k^2+n k^4)`$ ordered pairs. Both $v,w$ are deterministic. Except on a prior event of probability $`e^{-\Omega(n)}`$, all panels and all answers satisfy $`|j|,|\delta|\le1/16`$. Indeed for a centered Gaussian square form with matrix $B$, diagonalization and the normal square mgf bound the log mgf by $`C s^2\|B\|_F^2`$ when $`|s|\|B\|_{\rm op}\le1/4`$. Use a small constant times $n$ for $s$ and union over $`e^{O(k\log n)}`$ choices. Call this simultaneous event $`\mathcal E`$. Use (1) on $`\mathcal E`$ and density one for all panels off it. This defines the surrogate experiment with density at least $`1/4`$ for large $n$ by completing the square.

### Approximation after revealing an arbitrary panel

With probability tending to one,

```math
 \sup_{|S|=k}\mathbb E_{x\sim U_S}
 \left(\frac{\mathbb E_U[W_G\mid X_S=x]}{Z}-f_G(S,x)\right)^2=o(n^{-5/4}). \qquad (3)
```

Here and throughout, a probabilistic little-oh bound on a good set can be taken with a deterministic vanishing multiplier by a diagonal choice.

Expand $`W_G`$ into Gaussian Hermite degrees as in [the moment calculation (3)](j20-value-spin-denoising.md). Its degree $r$ has covariance kernel $`K(xy)^r/r!`$, where $xy$ is the coordinatewise product and

```math
 K(z)=\alpha\sum_e\phi_e(z)
 =\frac{\alpha}{6}\left(q^3-(3n-2)q\right),\qquad q=\sum_i z_i.
```

Projection onto a panel keeps the Walsh coefficients indexed by subsets of $S$. Extract the exact constant $Z$. The nonconstant part through degree two is $`f_G-1`$. Indeed two different triples contribute when their symmetric difference is on the panel. For both inside this gives the centered square of $h$, and for a shared nonempty outside part it gives $j$.

The expected squared fair norm of the panel projection at degree $r$ equals $`\mathbb E K(z)^r/r!`$ for $z$ fixed to one on $S$ and fair elsewhere, by taking two independent completions. In this law $`q/\sqrt n`$ is a shift by at most one of a subgaussian sign sum. Consequently for any integer $`R\ge1`$ the expected sum over degrees at least $R$ is bounded by

```math
 \mathbb E |K|^R e^{|K|}/R!\ \le\ (C\sqrt{R/n})^R .\qquad (4)
```

Use $`|K|\le 2\beta^2 q^2/(3n)`$ and $`|K|\le C(1+|q/\sqrt n|^3)/\sqrt n`$, then Cauchy–Schwarz, the sign tail and $`R!\ge(R/e)^R`$. Orthogonality over disorder justifies summing the degree norms in expectation. With $`R=\lceil100\sqrt n\rceil`$, Markov and the union bound over panels show that the squared norm of the whole tail is at most $`n^{-3}`$ simultaneously with high probability.

For the lower degrees use the following elementary Gaussian moment bound. A homogeneous Hermite polynomial of degree $r$ has $`L^p`$ norm at most $`(Cp)^{r/2}`$ times its root second moment for even $p$. Represent it by a symmetric coefficient array on Wick products, with squared norm equal to $`r!`$ times the squared Frobenius norm of the array. Expanding the product of $p$ Gaussian exponential generating functions gives pairings across factors only, at most $`(pr)^{pr/2}`$ choices. Each contraction costs at most the product of Frobenius norms by repeatedly merging adjacent arrays along all shared edges with Cauchy–Schwarz. The factorial bound gives the assertion.

Apply this with $`p=2\lceil\log n\rceil`$ to each Walsh coefficient at each degree $`1\le r\lt R`$. Only subsets of size at most $`3r`$ occur. Markov with a sufficiently large constant gives, simultaneously with probability tending to one, a bound on each squared coefficient by $`(C\log n)^r`$ times its expectation. Indeed the failure for one can be made at most $`n^{-8r}`$. Summing inside any panel and using (4), the norms for $`3\le r\lt R`$ sum to $`\widetilde O(n^{-3/4})`$, where the tilde permits fixed powers of $`\log n`$. For instance successive bounds $`(C\log n\sqrt{r/n})^{r/2}`$ have ratios tending uniformly to zero. The first two degrees give $`\|f_G-1\|_2=\widetilde O(n^{-1/4})`$. Finally $`Z-1=\widetilde O(n^{-1/2})`$ with high probability by [the partition variance (2)](j20-value-spin-denoising.md). Dividing the nonconstant part by $Z$ costs only $`\widetilde O(n^{-3/4})`$ in norm. This proves (3).

The squared Hellinger distance per step is at most four times the squared norm in (3) by the floor. Affinities of adaptive records are at least the product of per-step lower bounds, by conditioning successively on identical histories for the two laws. Thus for $`t=O(n^{5/4})`$ the full transcript changes by $o(1)$ in TV, uniformly in the policy, after averaging over $G$. This grants the surrogate only over the stated time range.

## Upper bound

Repeat a fixed panel. Given $G$ in the good set, let $`\mu`$ be the conditional mean vector of the $`D=\binom k3`$ internal triple products under the actual marginal. By (3) and the odd part in (1),

```math
 \|\mu-\kappa G_{\rm internal}\|=o(n^{-5/8}),\qquad
 \|\mu\|^2/v\to1
```

in probability by the Gaussian square law. The conditional second moment matrix has bounded operator norm with high probability. Indeed the marginal density has bounded fair second moment by (3), and the fair fourth moment of any unit linear combination of triple products is bounded. To see the latter, expand the fourth power with absolute coefficients. The fair moment of each monomial is at most the moment for independent standard Gaussian inputs, and the preceding degree-three bound applies to distinct triples.

Sum all pairwise inner products of these feature rows. Under fair sampling the mean is zero and variance $`\binom t2D`$ by orthogonality. Under the alternative given typical disorder the mean is $`\binom t2\|\mu\|^2`$ and variance $`O(t^2D+t^3 v)`$ by centering the rows and using the matrix bound on the centered and linear terms separately. With threshold $`\binom t2 v/2`$, Chebyshev gives both errors below $`1/3`$ for $`t`$ a sufficiently large fixed multiple of $`\sqrt D/v\asymp n^{5/4}`$.

## Lower bound with adaptive choices

Take $`t=o(n^{5/4})`$. Fix the policy seed and work on a fair transcript. Use subscripts $a$ for the panel and answer at step $a$. Put

```math
 m=\sum_{a=1}^t u_a,\qquad M=\sum_{a=1}^t A_a .
```

Both sums are martingales over the fair answers. The choice of panel is predictable. We use $`O_p(n^b)`$ below to mean an $`L^p`$ bound for every **fixed** even $`p\ge2`$, with constants allowed to depend on $p$. This convention will also be used for Gaussian draws conditionally on the fair record.

### Fair transcript estimates

For a sum of Hilbert-space martingale differences the $`L^p`$ norm is bounded by $`C_p`$ times the square root of the sum of squared $`L^p`$ norms of the differences. Indeed expand the $p$-th power of the Euclidean norm at each step. The linear term has zero expectation, and the terms of orders $`2\le j\le p`$ are bounded by $`C_p`$ times the previous norm to power $`p-j`$ times the increment norm to power $j$. Sum, use Hölder with the largest prefix $`L^p`$ norm and divide by its power $`p-2`$ if that maximum exceeds the proposed square root. This proves the claim. For a fixed-degree polynomial of fair signs, $`L^p`$ is bounded by $`C_p`$ times $`L^2`$ for the degrees here by the same absolute-coefficient Gaussian comparison as above, separating homogeneous degrees.

Thus for all prefixes (writing $`m_{\lt a},M_{\lt a}`$ for sums before $a$),

```math
 \|m\|=O_p(n^{3/8}),\qquad \|M\|_F=O_p(n^{1/8}).
```

On an event $`\mathcal T`$ of fair probability $`1-o(n^{-B})`$ for every fixed $B$ we have

```math
 \|M\|_{\rm op}\le n^{-.3},\qquad
 \|m\|^2+\|M\|_F^2\le n^{.9} . \qquad (5)
```

For the first assertion use [Tropp, Theorem 7.1](https://arxiv.org/pdf/1004.4389v7#page=27) on both signs of the adapted, conditionally centered self-adjoint increments, whose squares are at most $`C n^{-2} I_d`$ by (2). The bound is $`2d\exp(-\Omega(n^{1.4}/t))`$. The second assertion follows by the arbitrary fixed moments just proved.

For every $a$, with constants uniform in the policy,

```math
 \begin{aligned}
 u_a^\top m&=v+O_p(n^{-5/8}),&
 \mathrm{tr}(A_a M)&=O_p(n^{-7/8}),\\[0pt]
 \|A_a m\|&=O_p(n^{-7/8}),&
 m^\top A_a m&=O_p(n^{-1}).
 \end{aligned}\qquad (6)
```

Here is a derivation keeping future panels adaptive. Conditional on the past a fresh $u$ has second moment matrix $`\alpha P_S`$. A fresh $A$ obeys, for fixed matrices $B$ and vectors $z$,

```math
 \begin{aligned}
 \|\mathrm{tr}(A B)\|_{L^p}&\le C_p n^{-1}\|B\|_F,\\[0pt]
 \big\|\,\|A z\|\,\big\|_{L^p}&\le C_p n^{-3/2}\|z\|,\\[0pt]
 \|z^\top A z\|_{L^p}&\le C_p n^{-2}\|z\|^2 .
 \end{aligned}\qquad (7)
```

It suffices to show these for $`p=2`$ by the fixed-degree bound and Minkowski on sums of squares. For the trace, group pairs by their symmetric difference. Each nonempty difference occurs $`O(n^2)`$ times, giving the claim by Cauchy–Schwarz and the factor $`\alpha`$. For the second inequality $`\mathbb E A^2`$ is diagonal by orthogonality, with entries at most $`O(k^2\alpha^2)`$. For the last bound, split a difference of size $`2j`$ into the two disjoint $j$-sets $I,J$ of unequal sites, where $`j=1,2`$. For each split the coefficient before $`\alpha`$ is bounded in absolute value by

```math
 \sum_{|B|=3-j}|z_{I\cup B}||z_{J\cup B}|,
```

using zero for invalid triples. There are at most six splits per difference. The sum of squares over all $I,J$ is bounded by the squared sum of squared entries of the array $`(|z_{I\cup B}|)_{I,B}`$, hence by $`9\|z\|^4`$. This gives (7).

* For $`u_a^\top m`$ the past has scale $`O_p(n^{-1}n^{3/8})`$ and each future increment has scale $`O_p(n^{-1}\sqrt v)`$ by the conditional second moment and fixed degree. Sum the future increments with the martingale bound.
* For $`\mathrm{tr}(A_a M)`$ apply (7) against the past and, for each future step, against $`A_a`$. The present term is $`2w`$.
* For $`A_a m`$ apply (7) on the past. Each future vector increment has conditional root second moment at most $`\kappa\|A_a\|_F`$, also controlling higher norms up to constants. The present vector is zero.
* For the last line use (7) on the past. The present update is zero by $`A_a u_a=0`$. At each future step $`b\gt a`$ the change is
  $`2u_b^\top A_a m_{\lt b}+u_b^\top A_a u_b`$.
  Both terms are conditionally centered, the second by the diagonal second moment of $`u_b`$ and the zero diagonal of $`A_a`$. The first has scale $`O_p(n^{-1} n^{-1}n^{3/8})`$ and the second is bounded by $`v\|A_a\|_{\rm op}`$. For the latter one needs a little more than this deterministic estimate. Orthogonality after grouping by differences gives conditional root second moment at most $`C\alpha n\|A_a\|_F=O(n^{-3/2})`$ and, restricting to triples **inside** the new panel, the multiplicity is only $`O(k^2)`$. Thus one can use $`C\alpha k\|A_a\|_F=O(n^{-2})`$ in every fixed moment up to constants. Multiplying both scales by $`\sqrt t`$ suffices.

We will use three exact identities under fair sampling,

```math
 \mathbb E\|m\|^2=tv,\qquad
 \mathbb E\mathrm{tr}(M^2)=2tw,\qquad
 \mathbb E m^\top M m=0. \qquad (8)
```

The first two are orthogonality of martingale increments. For the third, expand one simultaneous update. Terms linear in either increment alone average to zero, the old matrix has zero diagonal for the new vector square, and every mixed term vanishes since $`A_a u_a=0`$. This identity avoids paying a large worst-case cost for the mean shift in a quadratic score.

### A pathwise change of Gaussian measure

On $`\mathcal T`$, use the comparison Gaussian

```math
 G\mid\text{fair transcript}\ \sim\ \mathcal N(m,\Sigma),\qquad \Sigma=I_d+M.
```

This is a variational measure for estimating a likelihood, with no restriction that it be a posterior. In what follows expectations of conditional calculations include the fair transcript restricted to $`\mathcal T`$ without renormalizing. Omitting the bad paths in polynomially bounded fair quantities changes expectations by superpolynomially little. The exceptional Gaussian event $`\mathcal E^c`$ still has probability $`e^{-\Omega(n)}`$ uniformly here. Indeed the second moment of the change of density is

```math
 \det(I_d-M^2)^{-1/2}\exp(m^\top(I_d-M)^{-1}m)
 \le \exp(O(n^{.9}))
```

by completing the square in an eigenbasis. Apply Cauchy–Schwarz. The integrated relative entropy of the comparison measure to the original prior is

```math
 \mathbb E\mathbf1_{\mathcal T}
 \left(\frac12\|m\|^2+\frac14\mathrm{tr}(M^2)
       +O(\|M\|_{\rm op}\|M\|_F^2)\right)
 =t(v+w)/2+o(1). \qquad (9)
```

This uses Taylor expansion of the log determinant and (5), (8).

Fix a step and suppress its subscript on $`h,j,u,A`$. Use $`E_*`$ for conditional expectation under the comparison Gaussian and set

```math
 r=E_*h=u^\top m,\quad s^2=\mathrm{Var}_*(h)=u^\top\Sigma u,\quad
 b=E_*j=(m^\top A m+\mathrm{tr}(AM))/2.
```

Thus $`r=O_p(n^{-1/2})`$, $`s^2=v+O(n^{-.8})`$ and $`b=O_p(n^{-7/8})`$ on the restricted paths. Throughout this step the fixed-moment bounds including the Gaussian are

```math
 h=O_p(n^{-1/4}),\qquad j=O_p(n^{-1/2}),\qquad
 \delta=O_p(n^{-5/4}). \qquad (10)
```

For $j$ the centered Gaussian linear term has scale $`O(\|Am\|)`$ and the centered square term $`O(\|A\|_F)`$. For $`\delta`$ the mean is $`\alpha\|P_Sm\|^2/2`$ as $M$ has zero diagonal. The centered scales are bounded by constants times $`\alpha\|m\|`$ and $`\alpha \sqrt{\binom k3}`$. Use (6) and the Gaussian moment bound.

### Cancellation through fourth order

On $`\mathcal E`$ expand the log of (1), assigning weight one to $h$ and two to $v,j$. Up to error of integrated absolute mean $`O(n^{-5/4})`$ per step, the result is

```math
 \begin{aligned}
 h-v/2+j
 &-h^3/6+vh/2-hj\\[0pt]
 &+h^4/8-vh^2/4-v^2/8+(h^2+v)j/2-j^2/2 .
 \end{aligned}\qquad (11)
```

Indeed deleting $`\delta`$ costs $`O(|\delta|)`$ by the floor and the remaining density also has a fixed floor. Apply the fourth-order Taylor formula at one with remainder bounded by a constant times the fifth absolute power of the deviation. Use (10) for it and all monomials of higher weight. Off $`\mathcal E`$ the actual surrogate log is zero, and polynomial terms there cost exponentially little.

Compute the Gaussian expectations in (11). All errors in the next calculation are in integrated absolute mean over fair paths on $`\mathcal T`$.

* The expected cubic combination $`-h^3/6+vh/2`$ is $`-r^3/6+r(v-s^2)/2`$, of order $`O(n^{-1.3})`$. The pure fourth-order combination is $`O(n^{-1.3})`$ or smaller since the constant variance contribution is $`3v^2/8-v^2/4-v^2/8=0`$.
* $`E_* hj=rb+u^\top\Sigma A m`$. The second term is $`u^\top M A m`$, of order $`O(n^{-1/4-.3-7/8})`$ by (5)–(6). Also
  $`E_* h^2 j=(r^2+s^2)b+2r u^\top\Sigma A m + u^\top\Sigma A\Sigma u`$.
  The last term is at most $`O(v/n)`$ in absolute value. Both mixed contributions in (11) thus cost $`O(n^{-5/4})`$ or less.
* Finally
  $`E_* j^2=b^2+m^\top A\Sigma A m+\mathrm{tr}(A\Sigma A\Sigma)/2=w+O_{L^1}(n^{-1.3})`$.
  Indeed the trace error costs $`O(\|M\|_{\rm op}\|A\|_F^2)`$ and the other terms use (6).

Accordingly the integrated comparison expectation per step is the fair expectation of $`r+b-(v+w)/2`$ up to $`O(n^{-5/4})`$. In the sum over all steps the $r$ terms give $`\|m\|^2`$ and the $b$ terms give $`(m^\top M m+\mathrm{tr}(M^2))/2`$. By (8) the total integrated log score is $`t(v+w)/2+o(1)`$.

For a fixed transcript the surrogate alternative likelihood relative to fair is the original Gaussian integral of the product of the surrogate densities along that path. The same adaptive rule is used on both sides. Jensen under the comparison measure lower bounds its log by the expected sum of log scores minus the Gaussian relative entropy. Off $`\mathcal T`$ use the floor $`4^{-t}`$ on the likelihood. Integrating over fair paths and applying (9) gives

```math
 0\le D(\text{fair transcript}\Vert\text{surrogate transcript})\le o(1).
```

Pinsker and (3) prove the lower bound for the original observations, uniformly in the seed. If the optimal count divided by $`n^{5/4}`$ had a subsequence tending to zero the same argument would apply on it, proving the claimed positive lower order.

## Resource comparison

[Detection of Correlations with Adaptive Sensing, Theorem 1](https://arxiv.org/pdf/1311.5366#page=10) charges total inspected Gaussian coordinates and studies a worst-case structured correlated set. Its reverse-divergence perspective applies here. The alternative here is a prior mixture of the full transcript for a shared hidden tensor, the observations are signs, and each fresh word permits one hard-capped choice of a joint subset. Averaging the conditional divergences for each tensor directly would pay the first-order $`tv`$ cost. The pathwise Gaussian comparison cancels that cost and the induced $`tw`$ cost. A noiseless contained-edge oracle for a disjoint matching, as compared in [the panel control](j20-check-matching-panels.md) at `d2311638e`, does not represent the observation on a general marginal here.

This is a prior-specific detection result. It gives no adaptive-within-word bound, optimal constant, general Gibbs identity test, estimation threshold or priority claim. The approximation and the variational comparison are hand proofs requiring independent verification.

[Python](j20-value-spin-panel-detection.py) compares the conditional polynomials to explicit fair completions on 2,112 panel answers, checks (8) on 4,096 adaptive histories and verifies 729 logarithm coefficient examples. [Lean](j20-value-spin-panel-detection.lean) checks the density floor, array contraction, cubic and fourth-order scalar identities, and final comparison budget at trust zero with standard axioms. These five lemmas do not verify the probabilistic estimates.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-panel-detection.py
file="$PWD/metrics/information-dec20b/j20-value-spin-panel-detection.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
