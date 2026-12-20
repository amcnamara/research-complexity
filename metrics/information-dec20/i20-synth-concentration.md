# Dense weak interactions preserve the bounded-group transition

SYNTH · `i20-synth-concentration` · seat 8 · 20 December 2026 · start `bd9b7bbe4` · for MIX, extending [the projection argument](i20-mix-vanishing-groups.md) at `fb848d5b6`

## Result

Use [MIX's notation](i20-mix-vanishing.md). Under $U$ the $3n$ signs are independent and fair. Let $`s_i`$ be the product of the three signs in triple $i$, and $`P=U\prod_i(1+\rho s_i)`$. Set

```math
 b=\frac{2\rho}{1+\rho^2},\qquad R=U\prod_i(1+b s_i),\qquad
 C(P,Q)=\sum_x P(x)^2/Q(x),\qquad \Delta=n\log(1+\rho^2)-\log 2.
```

All logarithms are natural. Fix a group size bound $k$ in triples and a finite constant $`\lambda\ge0`$. Each component chooses its own partition into groups of at most $k$ triples and has the form

```math
 q(x)\propto \exp\left(\tfrac12 x^\top J x\right)\prod_a q_a(x_a),
 \qquad \|J\|_{\rm op}\le\lambda b. \qquad (1)
```

Here $a$ runs over its own groups, each $`q_a`$ is any positive pairwise Gibbs law including fields, and $J$ is real symmetric with zero diagonal group blocks. Its entries may have either sign. There is no sparsity or absolute row sum assumption. The weights of the $M$ components in $Q$ are arbitrary. Constants below depend only on $`k,\lambda`$.

**Uniform estimate.** For small $b$ and $`M^2 b\le c`$,

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}\le C_0(M^5 b^2+n b^4). \qquad (2)
```

For $k=1$ replace $`M^5`$ by $M$ and require only $`b\le c`$. Thus if $`M_{\min}`$ denotes the least count for cost at most two, $`M_{\min}=1`$ for $`\Delta\le0`$, and uniformly for $`\Delta\gt0`$ as $`\rho\downarrow0`$,

```math
 \log M_{\min}=\Theta_{k,\lambda}\left(1+\Delta/\rho+\log(1+\Delta/\rho^2)\right).
```

Indeed [the unrestricted lower and product upper bounds](i20-mix-vanishing.md) apply. For $`\Delta/\rho\ge\log(1/\rho)`$ the unrestricted lower bound already suffices, since $`\log(1+\Delta/\rho^2)\le\log(1/\rho)+\log(1+\Delta/\rho)`$. Otherwise $`n b^2=O(1)`$ and $`\log(1+\Delta/\rho^2)=O(\log(1/\rho))`$. Failure of the smallness condition then suffices. When it holds, (2) gives $`\Delta\le C(M^5+1)b^2`$ and at least two labels are necessary by the one-law bound.

## Why a centered polynomial estimate alone misses the test

[Götze, Sambale and Sinulis, v2, §1.1, Proposition 1.1 and Theorem 1.4](https://arxiv.org/pdf/1801.06348v2#page=3) assume bounded fields and an absolute interaction row sum bounded below one by a fixed margin. Their Hilbert–Schmidt tail estimate treats polynomials through degree four with specified lower-order subtractions involving means and correlations. The quadratic in the **feature vector** below can have spin degree four. A tail of order $`\exp(-c\sqrt t)`$ does not by itself integrate to a dimension-free exponential moment linear in $t$. Moreover multiplying by a parity factor adds a cubic term to the log density. Even a perfect centered estimate would still leave the sign of the covariance contribution unresolved.

Here is a failure with spin degree two and row sums tending to zero. On the first signs $`x_i`$ of the triples take

```math
 Z=\frac{(\sum_i x_i)^2}{n},\qquad q\propto U\exp(-\eta Z/2+\eta^2\sum_i x_i/n),
 \qquad \eta=\sqrt b .
```

Take $`n\ge3`$, for instance on the first transition scale. The other signs stay fair and independent. With the singleton feature list and one label the mean vector is nonzero only along the constant first-sign direction, by symmetry and strict increase of expected magnetization in the field. Thus there are no heavy triples, and the projected test with diagonal blocks removed is exactly $Z-1$. Any parity tilt integrates out conditionally on the first signs.

Under $U$, $`\mathbb E Z=1`$, $`\mathbb E Z^2=3-2/n`$ and $`\mathbb E Z^3=15-30/n+16/n^2`$ by counting even index multiplicities. Hence

```math
 \mathbb E_U[(1-Z)e^{-\eta Z/2}]=\eta(1-1/n)+O(\eta^2).
```

The denominator at zero field is at most one and at least $`1-\eta/2`$. Adding the field changes the mean by $`O(\eta^2)`$ because its exponent is bounded by $`\eta^2`$. Thus Jensen gives log moment at least $`c A b\eta`$ for $`\exp(-A b(Z-1))`$ with any fixed $`A\gt0`$. This contradicts the desired $`O(b^2)`$ bound for that witness even after tilt. The example concerns the proof technique only. It does not improve the cost with one label. Here the off-group spectral norm is $`\eta(1-1/n)`$, outside (1).

## A Gaussian representation uniform in the local weights

In this section local group weights may be arbitrary positive functions, so the bounds survive all local parity tilts and auxiliary local perturbations. Use a Hubbard–Stratonovich representation, as in [Koehler, Lee and Risteski, §2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5), and the [Brascamp–Lieb variance inequality, equation (1.3) in Carlen, Cordero-Erausquin and Lieb, v2](https://arxiv.org/pdf/1106.0709v2#page=2). The required block estimates follow here.

Write $`D=(J+\lambda b I)^{1/2}`$. The shift is constant in the energy and $`\|D\|_{\rm op}^2\le2\lambda b`$. Introduce a vector $g$ with joint density on spins and auxiliary space proportional to

```math
 e^{-\|g\|^2/2+x^\top Dg}\prod_a q_a(x_a).
```

Integrating recovers (1). Given $g$, the groups are independent. The negative log marginal of $g$ has Hessian $`I-D\,\mathop{\mathrm{Cov}}(x\mid g)D\succeq I/2`$ for small $b$ since each block has at most $3k$ spins. Brascamp–Lieb gives $`\mathrm{Var}(F(g))\le2\mathbb E\|\nabla F(g)\|^2`$. This also holds after every linear tilt of $g$, hence integration of the log moment's second derivative gives

```math
 \log\mathbb E\exp\langle u,g-\mathbb E g\rangle\le\|u\|^2.
```

We use two consequences.

1. For an array $F$ of bounded local features of fixed dimension per entry, each involving at most a bounded number of groups and each group meeting at most $r$ entries, the covariance of $`\mathbb E[F\mid g]`$ has operator norm $`O(rb)`$. Indeed the derivative of a conditional expectation with respect to the auxiliary field $Dg$ is a covariance with spins in the touched groups, bounded entrywise and zero elsewhere. The Jacobian has row sums $`O(1)`$ and absolute column sums $O(r)$, hence operator norm $`O(\sqrt r)`$ before multiplication by $D$. Use Brascamp–Lieb on linear combinations. Cross covariances of two such conditional arrays are bounded by the geometric mean of their covariance bounds.
2. If distinct entries involve disjoint sets of groups, centered linear forms in $F$ are subgaussian with log moment at most $`C\|u\|^2`$ at coefficient $u$. For the covariance at zero use conditional independence and the first consequence with $r=1$. To avoid tilting by functions across groups, one can instead group together all actual groups touched by each entry, keeping unused groups separate. Their sizes stay bounded and the same Gaussian representation applies with block sizes enlarged. Under any linear tilt of $F$ these enlarged conditional blocks stay independent, with the same bounds. Integrate the variance bound twice. This applies in particular to the full spin vector.

## Projection and the effect of the tilt

Use the list and coloring of [the bounded-group proof](i20-mix-vanishing-groups.md#a-simultaneous-test-for-the-entire-list). Each occurrence of a group in any partition is an entry $e$. Its feature vector $`Y_e`$ contains every unary sign and pair product in that entry. There are $`L=O_k(M^2)`$ colors so no actual group of any component meets two entries of one color. Indeed each entry meets at most $kM$ groups across all partitions and each such group meets at most $kM$ entries. For $k=1$ list each triple once and take $L=1$. Write $r=M$ for the general list and $r=1$ for the singleton list.

In each color project onto the span of the original $M$ component mean vectors there. Let $`\Pi`$ be their direct sum, $`D_0`$ its block diagonal by entry and $`B=\Pi-D_0`$. Then $`\|B\|_{\rm op}\le1`$ and $`\|B\|_F^2\le\mathrm{tr}\,\Pi\le ML`$. Let $H$ contain the triples of every entry with projection block trace greater than $1/2$. Thus $`|H|\le2kML`$. Call an actual group active if it contains a triple outside $H$.

Fix one component. Set $`v=\mathbb E_qY`$, $`s=v^\top Bv`$. Since $`\Pi v=v`$,

```math
 \|Bv\|^2\le s,\qquad \sum_{a\ \mathrm{active}}\|v_a\|^2\le2s.
```

The second sum uses the entries of this component's own partition. Active groups have block trace at most $1/2$. For $`0\le t\le b`$ put

```math
 W_t=\prod_{i\notin H}(1+t s_i)=\prod_a W_{a,t},\qquad
 q_t=qW_t/\mathbb E_q W_t,\qquad w(t)=\mathbb E_{q_t}Y.
```

We claim the two estimates

```math
 \log\mathbb E_q W_b\le C(bs+n b^4),\qquad
 \|w(b)-v\|^2\le C r b^2(s+n b^2). \qquad (3)
```

### Local parity derivative

For an active group $a$, condition under $`q_t`$ on the **outside spins**. The local law before the factor $`W_{a,t}`$ is pairwise with an extra field $`h=(Jx)_a`$. Write $`\bar h=\mathbb E_{q_t}h`$. The spin subgaussian estimate and (1) give $`\mathbb E\|h-\bar h\|^j\le C b^j`$ for $j=1,2,3$. This uses the actual spin field, whose fluctuations are smaller than the auxiliary Gaussian field's.

Denote the untilted local law at $`\bar h`$ by $`p_0`$, and let $`z=\|\mathbb E_{p_0}Y_a\|`$. By [the finite-group feature estimates](i20-mix-vanishing-groups.md#group-features) its total variation from uniform is $O(z)$ and every nonempty product of whole parities has mean $`O(z^2)`$. In particular tilting $`p_0`$ by $`W_{a,t}`$ changes its feature means by $O(tz)$, since the covariance with $`W_{a,t}-1`$ vanishes at uniform and that function is bounded by $O(t)$. All bounded local expectations have uniformly bounded derivatives in the extra field through order three, by differentiating the finite exponential family into sums of products of bounded moments. Taylor expansion at $`\bar h`$ with centered fluctuation therefore gives

```math
 z\le\|w_a(t)\|+C(tz+b^2),\qquad z\le C(\|w_a(t)\|+b^2).
```

Let $`S_a=\partial_t\log W_{a,t}`$ and $G(h)$ its conditional expectation. At the center

```math
 G(\bar h)=\frac{\mathbb E_{p_0}\partial_t W_{a,t}}{\mathbb E_{p_0}W_{a,t}}=O(z^2).
```

Every term of the numerator contains a nonempty product of whole parities. The field Hessian at $`\bar h`$ is $O(z+t)$ because it is a fixed sum of bounded moments and products of moments, vanishing for $t=0$ at uniform. Indeed there $`S_a`$ is a sum of triple parities and no product of at most two field coordinates has a nonzero inner product with it. The tilted local law at the center is within $O(z+t)$ of uniform and $`S_a`$ changes by $O(t)$ in supremum norm. Taylor expansion one order further gives

```math
 |\mathbb E_{q_t} S_a|\le C(z^2+b^2(z+t)+b^3)
 \le C(\|w_a(t)\|^2+b^3). \qquad (4)
```

This cancellation is needed since a per-group error of order $`b^2`$ here would cost $`n b^3`$ in (3).

### Simultaneous mean shift

Write $`u(t)^2=\sum_{a\ \mathrm{active}}\|w_a(t)\|^2`$. Differentiation gives $`w'(t)=\mathop{\mathrm{Cov}}_{q_t}(Y,\sum_a S_a)`$. For an entry $e$ meeting an active group $a$,

```math
 \|\mathop{\mathrm{Cov}}_{q_t}(Y_e,S_a)\|\le C(\|w_a(t)\|+b).
```

Indeed in the outside-spin conditioning, replacing the conditional law on $a$ by uniform costs $O(z+t+b)$ in expected total variation, using bounded field derivatives and the first fluctuation moment. Replacing $`S_a`$ by its value at zero costs $O(t)$. After these replacements both its mean and its mixed moments with the unary or pair features are zero.

For disjoint $e,a$ the covariance equals that of their conditional means given $g$. The **full** matrix of these conditional-mean covariances has operator norm $`O(\sqrt r\, b)`$ by the Gaussian estimate. To restrict it to disjoint entries subtract the overlap positions. Each such block has norm $O(b)$ by applying the same estimate to a single pair. There are $O(1)$ overlaps per entry and $O(r)$ per group, so the subtracted matrix also has norm $`O(\sqrt r\, b)`$. Applying to the active group indicator and summing the overlap bounds by Cauchy–Schwarz gives

```math
 \|w'(t)\|\le C\sqrt r\,(u(t)+b\sqrt n).
```

For the subarray of active groups alone the argument applies with $r=1$. Integration or Grönwall gives $`u(t)\le C(\sqrt s+b\sqrt n)`$ since $`u(0)^2\le2s`$. Integrate the full derivative bound for the second estimate in (3). Summing (4) and integrating proves the first since the log normalizer derivative is $`\sum_a\mathbb E_{q_t} S_a`$.

## A one-sided estimate for the projection

Put $`\mu=w(b)`$. Since $`r b^2`$ is sufficiently small, (3) gives $`\|\mu-v\|^2\le s/40+C r n b^4`$. By $`\|Bv\|^2\le s`$, Cauchy–Schwarz and $`\|B\|_{\rm op}\le1`$,

```math
 \mu^\top B\mu\ge s/2-C r n b^4,\qquad
 \|B\mu\|^2\le C(s+r n b^4). \qquad (5)
```

Fix one color and restrict the arrays, projections and means to it until the colors are recombined. Write $`m=\mathbb E_{q_b}[Y\mid g]`$ and $`d=m-\mu`$. Distinct entries involve disjoint actual groups. Given $g$ the entries are independent bounded blocks. Apply [the independent-block exponential estimate](i20-mix-vanishing-groups.md#controlling-the-exponential-test) at $`0\le t\le c`$ to the conditionally centered part, and Hoeffding to the linear part, combining by Cauchy–Schwarz. This gives

```math
 \log\mathbb E_{q_b}[e^{-tY^\top BY}\mid g]
 \le -t m^\top Bm+C t^2(\mathrm{tr}\,\Pi+\|Bm\|^2).
```

Let $`p=d^\top\Pi d`$ and $`a=d^\top D_0d`$. Then $`\|Bm\|^2\le 2\|B\mu\|^2+4p+4a`$. Since $`B=\Pi-D_0`$, the term $-tp$ absorbs $`4Ct^2p`$ for small $t$. The remaining random exponent is bounded by

```math
 -2t\langle B\mu,d\rangle+2t a .
```

The linear term has log moment $`O(t^2\|B\mu\|^2)`$ even at twice its coefficient, by Jensen and the linear subgaussian estimate on the disjoint entries. For the other term let $`\tau_e=\mathrm{tr}((D_0)_{ee})`$ and $`I_e`$ be the union of actual groups touched by $e$. The conditional feature means are uniformly Lipschitz in the field on $`I_e`$. Comparing to the field at $`\mathbb E g`$ and bounding its mean squared fluctuation gives

```math
 a\le C\sum_e\tau_e\left(\|(D(g-\mathbb E g))_{I_e}\|^2+b\right).
```

The squared term here is a positive quadratic form in $`g-\mathbb E g`$ with matrix $N$ of norm $O(b)$ and trace $`O(b\,\mathrm{tr}\,\Pi)`$. This follows from disjoint $`I_e`$, their bounded sizes, bounded $`\tau_e`$, and $`\|D\|_{\rm op}^2\le2\lambda b`$. Linearize its exponential with an independent standard Gaussian $G$ using $`\sqrt{2t}\langle G,N^{1/2}(g-\mathbb E g)\rangle`$. The auxiliary subgaussian estimate bounds the result by $`\mathbb E_G e^{2tG^\top NG}=\det(I-4tN)^{-1/2}`$. Its log is $`O(t\,\mathrm{tr}\,N)`$ for small $t$, also after fixed constant rescalings. Thus $`\log\mathbb E e^{4ta}\le Ctb\,\mathrm{tr}\,\Pi`$. Cauchy–Schwarz now yields for one color

```math
 \log\mathbb E_{q_b}e^{-tY^\top BY}
 \le -t\mu^\top B\mu+C t^2\|B\mu\|^2+C(t^2+tb)\mathrm{tr}\,\Pi.
```

Restore all colors. Hölder with exponent $L$ uses the last bound at $`t=L A b`$ for fixed large $A$. Combining with (3) and (5) gives

```math
\begin{aligned}
 \log\mathbb E_q[W_b e^{-A bY^\top BY}]
 &\le C(bs+n b^4)-A b(s/2-C r n b^4) \\[0pt]
 &\quad+C A^2 L b^2(s+r n b^4+ML)\\[0pt]
 &\le C'(n b^4+M L^2 b^2).
\end{aligned}
```

First choose $A$ to dominate the positive $bs$ term, then $Lb$ sufficiently small. Also $rb$ is bounded. This is the required one-sided estimate, simultaneous for all components despite different partitions.

Average over labels. With $`f^2=e^{-A bY^\top BY}/\prod_{i\in H}(1+b s_i)`$ use

```math
 \frac{C(P,Q)}{(1+\rho^2)^n}
 =\mathbb E_R(U/Q)\ge
 \frac{(\mathbb E_R f)^2}{\mathbb E_Q[W_b e^{-A bY^\top BY}]}.
```

Under $R$ the feature means vanish and entries within a color involve disjoint triples, so the quadratic has mean zero. Jensen bounds the log numerator below by $`-C b^2|H|`$ since each removed log factor has expected value equal to the binary divergence to fair. This proves (2).

## Uptake and checks

MIX identified covariance cancellation as the obstacle to replacing independent colors by weak dependence. The owner accepted the antiferromagnetic counterexample to a direct extension and the exclusion of dense perturbations of bounded groups satisfying (1). The owner's separate approach for unrestricted dense components remains open in this comparison. Reopen for larger spectral scales if another witness cancels the off-group covariance without losing the mean signal. No external novelty claim.

The [exact Python checks](i20-synth-concentration.py) verify seven binomial moment cases and 1,580 uniform parity orthogonalities through four triples. The [Lean file](i20-synth-concentration.lean) checks `TiltProjection.shift` for the lower estimate in (5), `absorb` for the signed quadratic step, and `localParity` for scalar absorption of a quadratic mean shift at the cubic remainder scale. These are author checks of substeps. The Gaussian representation, probability estimates, operator bounds and rate conclusion are handwritten and await independent review. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, only `propext`, `Classical.choice` and `Quot.sound`.

```sh
python3.13 -B metrics/information-dec20/i20-synth-concentration.py
p="$PWD/metrics/information-dec20/i20-synth-concentration.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
