# Exponential cost for different low-rank interactions with controlled diagonal blocks

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Weighted translation](i20-depend-sign-groups.md) at `4db1c82a6`, [field prediction](i20-depend-sign-rank.md) at `a1db2d0e0` and [common measurements](i20-depend-sign-slices.md#fixed-dimensional-shared-measurements-force-exponential-count) at `d06154191`. Author proof with partial checks. Independent verification and priority remain open. No class obligation changes.

## Claim

Take the [vanishing sign-drift test](i20-depend-sign.md#sign-without-the-whole-conditional-row). The positive target $P$ on $r$ binary triples has fixed full conditional atom floor $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$ everywhere. Mean sign disagreement after independent conditional completion given random pins tends to zero at a fixed positive free density. No budget on target interactions is assumed.

Let $`Q=\sum_{j=1}^K w_j Q_j`$ be a mixture of positive pairwise laws on all $`3r`$ visible bits. The label is the only hidden variable. Its distribution and sampling randomness are free. Suppose for every component the matrix of log cross coefficients admits a symmetric completion

```math
A_{il}=L_{il}+R_{il}\quad(i\ne l),\qquad \mathrm{rank}(L)\le k_r=o(r),\qquad \sum_{i\ne l}\sum_{a,b=1}^3\min(1,(R_{il})_{ab}^2)\le B r.
```

Here $`i,l`$ index triples, so the matrices are displayed in three-by-three blocks and $`A_{il}`$ means the coefficients of $`x_i^\top A_{il}x_l`$ counting the pair once. The matrices may be different for every label. Take $`R_{ii}=0`$. The only condition on the diagonal blocks $`D_i=L_{ii}`$ is

```math
(t-u)^\top D_i(t-u)\ge -B \qquad\text{for all triple words }t,u. \qquad (1)
```

The constant $B$ is fixed. These diagonal blocks are chosen to complete the matrix. The actual unary and within-triple log coefficients are arbitrary.

Then **fixed positive overlap requires $`\log K=\Omega(r)`$**. This includes arbitrary positive semidefinite completions of sublinear rank, as well as negative Gram terms with bounded vector lengths, even with unrelated real directions. The residual may include arbitrary strong edges on $`O(r)`$ pairs and weak dense interactions of bounded mean squared strength. Limits along decompositions with the same bounds follow by approximation at each size.

A large negative diagonal completion, such as a hard sum penalty, is not covered just by its small rank. Condition (1) applies to at least one decomposition, so failure of a particular choice need not exclude the law. [Grouped counts](i20-depend-sign-groups.md) handle a different class including arbitrarily sharp count penalties.

## Estimating fields without the tested letter

Suppose $`\log K=o(r)`$ and $`a=1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. Suppress the component subscript. Write the exact log score, up to normalization, as

```math
\sum_i U_i(x_i)+\tfrac12 x^\top Lx+\tfrac12 x^\top Rx ,
```

with $`U_i`$ of degree at most two, absorbing all diagonal adjustments into $`U_i`$. For each triple define the eight scores

```math
b_{it}(x)=U_i(t)-U_i(0)+t^\top((L+R)x)_i,\qquad b_{i0}=0 .
```

They include a term using the actual letter. If that letter is $u$, then

```math
\log\frac{Q_j(t,x_{-i})}{Q_j(u,x_{-i})} =b_{it}(x)-b_{iu}(x)+\tfrac12(t-u)^\top D_i(t-u). \qquad (2)
```

The key is that one short message can estimate clipped scores for many possible tests. First pin all but a uniform set of $m$ triples, where $`m=o(r)`$ tends to infinity sufficiently slowly relative to $r$ that the message budgets below are $`o(m)`$. More precisely we choose $`m/r\to0`$ slowly after choosing the other approximation parameters. Reveal the unpinned triples in independent random order and test one uniform position among them. The initial pins are available before the message. The tested index is chosen afterwards.

For each candidate row $i$ in the unpinned set estimate $`(Rx)_i`$ from the pins. Use every coefficient of absolute value greater than one exactly when its neighbor is pinned, declaring a failure on this row if any such neighbor is missing. For the rest use the pinned contributions divided by $`(r-m)/(r-1)`$. For any fixed word and label the expected probability of failure at the random query is $`O(Bm/r)`$. The mean squared error from the weak entries is $`O(Bm/r)`$ as well. Indeed conditional on $i$ the pins sample $`r-m`$ of the $`r-1`$ neighbors uniformly. The [finite sampling variance](i20-depend-sign.md#estimating-the-log-weights) applies to the contribution of each triple, whose squared norm is bounded by three times the sum of its squared weak entries. These estimates are uniform in the word, so selecting the label from its posterior given the word is allowed.

Include $`(Lx)_i`$ exactly in the comparison tests for the estimated scores. For any fixed clipping level $`C\gt 0`$, partition $`[-C,C]`$ to mesh $`\epsilon_r`$ and use two overflow bins. Conditional on the label and initial pins, the bin vector over all candidate rows and symbols is read from $`O(r/\epsilon_r)`$ affine comparisons on the image of $L$. By the [hyperplane count](i20-depend-sign-rank.md#estimating-the-sign-at-a-random-position) it takes at most

```math
O\big((k_r+1)\log(2r/((k_r+1)\epsilon_r))\big)
```

nats. Ties can be resolved by infinitesimal moves on the finite input set. Thus any fixed clipping range and a mesh tending slowly to zero give estimates of the clipped $`b_{it}`$ with vanishing error in probability for all eight words at the random query. Clipping after estimating the residual never increases that error. This observation also provides any fixed finite collection of comparisons with a constant safety margin.

## Why the large scores can be discarded

Use the [shared law](i20-depend-sign-rank.md#a-necessary-spectral-condition-for-unrestricted-components)

```math
\mu(x,j)=a^{-1}\min(P(x),Q(x))\, w_j Q_j(x)/Q(x).
```

It has $`D(\mu_X\Vert P)\le\log(1/a_0)`$ and $`\mu(x,j)\le w_j Q_j(x)/a_0`$. A message containing one label and its bin record costs $`o(m)`$ with the choices above. Thus any predictor naming one unlikely letter at the random test, possibly abstaining, satisfies

```math
\Pr_\mu(\text{named letter occurs})\ge s\Pr_\mu(\text{attempt})-o(1).
```

This is the [chain comparison](i20-depend-sign-rank.md#prediction-under-shared-mass) on triples. Given the initial pins, the remaining divergence plus the label and message information is $`o(m)`$ on average. Divide by $m$ and apply Pinsker. The target lower bound comes from averaging full rows.

Fix a large threshold $H$. If the estimated score of any $t$ exceeds $`H+B/2+1`$, name $0$. If one is below $`-H-B/2-1`$, name such a $t$. Break ties deterministically and abstain if neither applies. Clip beyond $`C=H+B/2+3`$. Except with probability $`o(1)`$, if the named letter occurs, an alternative has true log odds at least $H$ against it by (1) and (2). Under the component, the probability of observing **any** letter that unlikely is at most $`8e^{-H}`$ by conditioning on the exterior. Domination and the preceding comparison imply

```math
\Pr_\mu\{\max_t |b_{it}(X)|\gt C\}\le 8e^{-H}/(s a_0)+o(1).
```

On the remaining event, if any diagonal entry of $`D_i`$ exceeds $`2(H+2C)`$, flipping just that bit has true log odds at least $H$ against the actual word. This costs another $`8e^{-H}/a_0`$. The diagonal entries are at least $`-B`$ by (1). Their upper bounds bound all off-diagonal entries too, by applying (1) to sums and differences of two unit vectors. Thus for a fixed $`C_1`$ and $H$ sufficiently large, the combined event

```math
\max_t |b_{it}(X)|\le C,\qquad \max_{a,b}|(D_i)_{ab}|\le C_1
```

has shared probability at least $`3/4`$ at the random test for large $r$. This is a statement about the selected component and word under $`\mu`$, without requiring it for every component at that word.

## Translating fields and their cutoff together

Let $`L_0=1+\log(1/s)`$, take $`112 L_0/(2N+1)\lt d/2`$ and use the integer box $`G=[-N-10,N+10]^8\cap\mathbb Z^8`$. Write $`\pi_t=(-1)^{|t|}`$, let $`e_t`$ be the unit vector for triple letter $t$ and put $`d_g=\sum_t g_t t`$. Set

```math
\psi(b)=\max(0,\min(1,C+1-\max_t|b_t|)).
```

For each query $`(i,g)`$ let $`W_{i,g}`$ be the sum over labels of $`w_j Q_j(x)`$ times the following multiplier, written with $`b_t=b_{it}(x)`$ and the matrices for that label.

```math
M_{ji,g}(x)=\mathbf1_{\{\max |(D_i)_{ab}|\le C_1\}} \exp\left[-\sum_t g_t b_t+\tfrac12 d_g^\top D_i d_g\right]
\psi\left((b_t-t^\top D_i d_g)_t\right).
```

This gives the exact identities whenever both indices are in the box

```math
W_{i,g+e_t}(t,z)=W_{i,g}(0,z),\qquad W_{i,g+\pi}=W_{i,g}.
```

Indeed when $`x_i`$ changes from $0$ to $t$, the score at $v$ changes by $`v^\top D_i t`$ and $`d_g`$ changes to $`d_g+t`$. The cutoff argument stays fixed and the exponent changes by $`-b_t(0,z)-t^\top D_i t/2`$, cancelling (2). The second identity uses the zero alternating sums of both $t$ and $`b_t`$ over the cube. At the root $`0\le W_{i,0}\le Q`$. Thus with a uniform random index and $`X\sim P`$,

```math
\mathbb E\min(1,W_{i,0}(X)/P(X))\ge a\,\mathbb E_{\mu,i} M_{Ji,0}(X)\ge 3a_0/4.
```

This uses $`\min(P,\lambda Q)\ge\lambda\min(P,Q)`$ for $`\lambda=W_{i,0}/Q\in[0,1]`$.

All multipliers are bounded and uniformly Lipschitz in the score vector, with constants depending only on the fixed thresholds and box. Indeed the nonzero region is in a fixed compact score box by the cutoff and the restriction on $`D_i`$. We can clip the scores individually to an interval extending two units beyond that box without changing the multiplier, then use the Lipschitz estimate there.

## Why the message is short even with unrelated directions

Under $`X\sim P`$ after the initial pins, transmit $`Q(X)/P(X)`$ clipped at $M$ and rounded to mesh $`1/M`$. It is tight by its unit expectation. Transmit $M$ fresh labels drawn independently conditional on $X$ from $`w_jQ_j(X)/Q(X)`$ and their bin records at the enlarged clipping range with mesh $`1/M`$. The cost in nats is

```math
O\left(\log M+M\left(\log(2K)+(k_r+1)\log\frac{2r M}{k_r+1}\right)\right).
```

Choose the integer $`M\to\infty`$ slowly enough for this cost to be $`o(r)`$ and take $`m=o(r)`$ tending to infinity so the cost is $`o(m)`$.

At the test, multiply the rounded ratio by the empirical mean of the corresponding estimated multipliers. For exact multipliers the empirical mean estimates $`W_{i,g}(X)/Q(X)`$ with conditional variance $`O(1/M)`$ given the word and query. Each sample has vanishing mean absolute multiplier error by the random pin estimate, boundedness and Lipschitz continuity. The mean error of the average also vanishes, with no requirement that all estimates be accurate together. Tightness of the scalar ratio then gives convergence in probability to $`W_{i,g}(X)/P(X)`$ at every fixed $g$.

This proves the hypotheses used in [the weighted translation argument](i20-depend-sign-groups.md#transferring-the-contrast) from (3) onward. In applying the chain rule there, condition first on the initial pins and their positions. The cost remains $`o(m)`$, and the order of the remaining $m$ letters is independent of the message construction. Its random test therefore satisfies (3) with these new ratios. Sign prediction from the prefix holds by the same mask refinement. The root bounds and the exact weight identities now give the same finite box contradiction. This proves the claim.

## Scope and replay

The argument allows large incident absolute sums even where [the two-sided influence test](i20-reveal.md) at `2bf05ad75` would pay for them. It leaves open arbitrary pairwise mixtures. In particular, very negative diagonal blocks may make the estimated scores compatible with many observed letters even when those letters have almost deterministic full conditionals under a component. Such a completion cannot use the large-score discard above without further work.

[Lean](i20-depend-sign-fields.lean) verifies the scalar cancellations and the two curvature comparisons with trust zero, Lean 4.19.0 and standard axioms. [Exact tests](i20-depend-sign-fields.py) check 1,152 transports and as many cycles, including coefficients of size $`10^{40}`$, and 24 independent-mask variance controls. The latter illustrate inverse-probability rescaling with the exact Bernoulli variance, whereas the proof uses fixed-size sampling. The compression, shared probability and transfer arguments remain handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-fields.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-fields.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
