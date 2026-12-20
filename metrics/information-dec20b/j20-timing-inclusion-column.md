# A default output near the minimum forward price

TIMING · `j20-timing-inclusion` · 20 December 2026 · with [the capacity geometry](j20-timing-inclusion-endpoint.md) and [the blank-input formula](j20-timing-inclusion-blank.md)

**For every finite binary-output channel there is an interval above the minimum forward budget on which the normalized receiver and wire prices coincide, at every overlap.** For strictly positive asymmetric endpoints the optimal scheme can output a single default symbol on the low-posterior branch. The proof works with any number of outputs under a square active matrix and a strict column test.

## Hypotheses and conclusion

Bob knows any binary mask of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Alice knows any input word. Bob sends first, Alice replies once, and Bob reports independently from the finite channel $K$ on requests and gives dummies elsewhere. There are no other observations or earlier messages. Shared independent coins are free and private tapes are independent. Require limiting inferior worst-pair overlap at least $`0\lt\beta\le1`$, using one minus TV of the entire report after averaging all coins.

Use nats for information and multiply lengths including framing by $`\ln 2`$. Rates bound limiting superior costs per site with closure. Write $`w_\beta(f)`$ for the least reverse rate under worst-path lengths at forward rate $f$. Write $`b_\beta(f)`$ for the least $r$ at receiver information rates $`(\beta r,\beta f)`$, reverse then forward, with the recipient input fixed and its tape and the seed conditioned on. Each charge maximizes separately over recipient values and sender priors.

Suppose $K$ is positive with $d$ outputs, capacity $`C\gt0`$, a maximizing input law $`\pi`$ and output $`Q=\pi K`$. Assume the following.

1. The rows on the support of $`\pi`$ give a square invertible matrix. All remaining rows have divergence strictly below $C$ to $Q$.
2. There is a unique maximizer $j$ of the column score
```math
 s_y=\sum_x\pi_x\ln(K_x(y)/Q_y).
 \qquad (1)
```

All scores are strictly negative by strict Jensen. Equality for a column would make it constant on the active rows, contradicting invertibility since row sums are one. The active law is unique by the first assumption. This is the square active case of [SYNTH's stability comparison](j20-synth-stability.md) at `5a720b828` with the additional test (1).

There exists $`\delta\gt0`$, depending only on $`K,\rho`$, such that

```math
 \rho C\le f\le \rho C+\delta
 \quad\Longrightarrow\quad w_\beta(f)=b_\beta(f)=w_1(f)
 \quad\text{for all }0\lt\beta\le1.
 \qquad (2)
```

The price at $`f=\rho C`$ is $`h(\rho)`$, with $h$ binary entropy in nats. At interior budgets of (2), the formulas below give the exact price and a two-value first signal. The default output is used on a positive fraction of requests. Thus [the mark that covers every request](j20-timing-inclusion-mark.md) is not needed here. This theorem does not assert (2) on the entire feasible interval.

## Balancing two posteriors

Let $J$ denote the channel that always returns $j$. Set

```math
 K_t=\frac{K-tJ}{1-t},\qquad
 C_t=C(K_t),\quad Q_t=\pi_t K_t,\quad
 s_t=\sum_x\pi_t(x)\ln(K_t(x,j)/Q_t(j)).
 \qquad (3)
```

Here $`\pi_t`$ is the maximizing law. For all sufficiently small $`t\ge0`$ the two assumptions persist on the same rows and column, and the objects in (3) vary smoothly. To see this, solve on the active matrix first. The Hessian of information in an input direction $v$ of zero sum is $`-\sum_y(vK_t)_y^2/Q_t(y)`$, strictly negative for nonzero active directions. The stationarity equations hence continue by the implicit function theorem, retaining strict positivity of the active weights. The row divergences on the support equal capacity by differentiation. Strict slack on the other rows persists and gives global optimality by expanding information around the output law. Compare [Nakiboğlu and Cheng, v5, (37)–(38)](https://arxiv.org/pdf/2304.14219v5#page=6) for the center and optimizing laws. This comparison supplies no choice of signal for the two-message task.

Write

```math
 L_t(D)=\sum_{x,y}\pi_t(x)D_x(y)\ln\frac{K_t(x,y)}{Q_t(y)}.
```

This is linear in $D$ and $`L_t(K_t)=C_t`$. In zero-row-sum directions it gives the channel derivative of information at $`K_t`$ for fixed input $`\pi_t`$. Stationarity in the active input law removes the other derivative, so

```math
 C_t'=\frac{C_t-s_t}{1-t},\qquad
 [(1-t)C_t]'=-s_t\gt0.
 \qquad (4)
```

Take $`f\gt\rho C`$ sufficiently close and let $`t_f`$ be the small positive root $`\rho(1-t_f) C_{t_f}=f`$. It decreases to zero with the excess. For $`0\lt t\lt t_f`$ put

```math
 m=f/C_t,\qquad a=\rho(1-t)/m,\qquad b=\rho t/(1-m).
 \qquad (5)
```

Uniformly on this interval $`m\to\rho`$, $`a\to1`$ and $`b\to0`$ as $`f\downarrow\rho C`$, with $`0\lt b\lt a\lt1`$. Choose a root in that interval of

```math
 \lambda=\frac{C_t}{\ln((1-b)/(1-a))},\qquad
 \lambda \ln(a/b)=\frac{(1-a)C_t-s_t}{a}.
 \qquad (6)
```

For fixed $f$ the left side of the second equation diverges at the lower endpoint of $t$ and tends to zero at the upper endpoint. The right side stays finite and strictly positive. Thus a root exists. Along any choices as $`f\downarrow\rho C`$ we have $`\lambda\to0`$ and $`\lambda\ln(1/(1-a))\to C`$.

Take the first signal to have posterior values $a$ and $b$ with probabilities $m$ and $`1-m`$. These are posteriors of a single membership $`S\sim\mathrm{Bernoulli}(\rho)`$ and are realized by Bayes' rule since their mean is $`\rho`$. The associated potential reply channels are $`K_t`$ and $J$, respectively. Their requested mean is exactly $K$ by (3) and (5). The mean capacity is $f$. The claimed reverse price is

```math
 r=h(\rho)-m h(a)-(1-m)h(b).
 \qquad (7)
```

The [common signal rule](j20-timing-inclusion-posterior.md#common-coding-and-minimax) at `7175416fc` therefore gives $`w_1(f)\le r`$. Indeed simulate independent signals with the first shared race at their information rate and use the second race for the potential reply, whose mean capacity bounds every forward information test. Discard outputs off requests. The worst-pair implementation uses arbitrary positive rate slack followed by diagonal choice. Public activation gives $`b_\beta(f)\le w_1(f)`$.

## Why there is no cheaper protocol

The [independent prior converse](j20-timing-inclusion-mark.md#model-and-mark) at (2) there applies simultaneously to both reverse prices. Use input $`\pi_t`$ independently of membership. It suffices to minimize $`h(\rho)-\mathbb E h(q)`$ over all posterior and potential channel laws $`(q,D)`$ with

```math
 \mathbb E q=\rho,\qquad \mathbb E qD=\rho K,\qquad
 \mathbb E I_{\pi_t}(D)\le f.
```

Define

```math
 G_t(u)=\max_D\{u L_t(D)-I_{\pi_t}(D)\}.
```

We will show that $`\lambda h(q)+G_t(q/a)`$ lies below a common tangent at $b$ and $a$. The channels $J$ and $`K_t`$ realize these contacts. This proves optimality of (7), because averaging the tangent inequality bounds $`\lambda\mathbb E h(q)-\mathbb E I_{\pi_t}(D)`$ by its value at our two atoms. Indeed $`\mathbb E q L_t(D)`$ is fixed by the channel moment. Our scheme uses the full forward budget since $`I_{\pi_t}(K_t)=C_t`$.

### Near zero

For some fixed $`u_0\gt0`$ uniformly in small $t$, $`G_t(u)=u s_t`$ for $`0\le u\le u_0`$. To prove it write $`P=\pi_t D`$. For each $y$, divergence nonnegativity after exponential tilting of the input gives

```math
 u L_t(D)-I_{\pi_t}(D)
 \le\sum_y P_y
 \ln\left(\sum_x \pi_t(x)
 \exp\left(u\ln\frac{K_t(x,y)/Q_t(y)}{K_t(x,j)/Q_t(j)}\right)\right)+u s_t.
 \qquad (8)
```

Indeed subtract the log score of column $j$ inside every conditional input expectation, restoring its mean at the end. The summand logarithms are zero at $`u=0`$. The one for $j$ is identically zero. Each other derivative there is strictly negative by (1) with uniform slack, giving the required upper bound. The channel $J$ attains it.

### Near one

We have $`G_t(1)=0`$ attained at $`K_t`$. In fact for a uniform finite constant $B$,

```math
 G_t(u)\le (u-1) C_t + B(u-1)^2 .
 \qquad (9)
```

The residual $`I_{\pi_t}(D)-L_t(D)`$ is exactly the divergence of $`\pi_t(x)D_x(y)`$ from $`\pi_t(x)K_t(x,y)P_y/Q_t(y)`$. On the active rows the difference of these arrays is linear in the perturbation $`D-K_t`$. If zero, the perturbation has form $`K_t(x,y) z_y`$ there with $`K_t z=0`$ on all active rows. Invertibility forces $`z=0`$. Thus on zero-row-sum perturbations on these rows the linear map is injective, with smallest singular value bounded away from zero by continuity. Pinsker and boundedness of the log scores give a uniform positive $c$ with

```math
 I_{\pi_t}(D)-L_t(D)\ge c\left(L_t(D)-C_t\right)^2.
```

Complete the square to obtain (9). Taking $`D=K_t`$ gives the corresponding tangent lower bound. In particular $`G_t'(1)=C_t`$.

### Joining the contacts

The tangent to $`\lambda h(q)+(q/a)s_t`$ at $b$ has intercept $`-\lambda\ln(1-b)`$ and slope $`\lambda\ln((1-b)/b)+s_t/a`$. The tangent to $`\lambda h(q)+(q/a-1)C_t`$ at $a$ has intercept $`-\lambda\ln(1-a)-C_t`$ and slope $`\lambda\ln((1-a)/a)+C_t/a`$. Equations (6) equate both pairs. Denote their common line by $`\ell`$. It tends uniformly to zero as $`f\downarrow\rho C`$ by the low intercept and the value $`\lambda h(a)`$ at $a$.

The line dominates $`\lambda h(q)+G_t(q/a)`$ near zero by (8). In a fixed sufficiently small interval $`1-\xi\le q\le1`$ it suffices by (9) to show

```math
 \lambda d(q\Vert a)\ge (B/a^2)(q-a)^2 ,
 \qquad (10)
```

where $d$ here denotes binary relative entropy in nats. Put $`r'=1-a`$, $`x=1-q`$. For $`0\lt r'\lt\xi\lt1/2`$ the ratio $`d(x\Vert r')/(x-r')^2`$, extended at equality, is decreasing on $`[0,\xi]`$. Indeed it is the integral of the curvature $`1/[v(1-v)]`$ at $`v=r'+s(x-r')`$ with weight $`1-s`$ on the unit interval, with endpoints by continuity. Its minimum times $`\lambda`$ tends to $`C/\xi`$ by (6). Choose $`\xi`$ small enough for (10) and then take $f$ close enough to $`\rho C`$.

On any remaining compact subinterval of $`(0,1)`$ we have $`G_0(q)\lt0`$. Indeed

```math
 qL_0(D)-I_\pi(D)
 =-q[I_\pi(D)-L_0(D)]-(1-q)I_\pi(D).
```

Both bracketed costs are nonnegative. The first vanishes only for agreement with $K$ on the active rows, which forces the second to equal $`C\gt0`$. Compactness gives strict negativity uniformly there, persistent under the small changes of $t$ and $a$. This proves the tangent bound everywhere, and the lower bound follows. Sending $f$ down to the minimum proves the endpoint by (7) and monotonicity, since revealing membership attains the limiting price there.

## Every binary-output channel

In the binary-output case it suffices to use just the two extreme row probabilities. All others are convex combinations and can be added at the same upper prices by extending every potential channel by those mixtures. The lower bound restricts to the extreme letters. Identical rows cost zero without communication. If either row is deterministic, [the exact formula](j20-timing-inclusion-blank.md) at `9485331ac` applies throughout. Complementary probabilities give an input-transitive channel covered throughout by [`14126a207`](../information-dec20/i20-timing-interact.md).

For the remaining cases let the extreme probabilities of output one be $`0\lt u\lt v\lt1`$, with $`u+v\lt1`$ by relabeling outputs if needed. The two-row matrix is invertible, and every maximizing law uses both rows. Write $`Q_1`$ for the probability of output one at capacity, and $`L(x)=\ln(x/(1-x))`$. The two divergences to $Q$ are equal, giving

```math
 L(Q_1)=\frac1{v-u}\int_u^v L(x)\,dx .
```

Write $`c=(u+v)/2\lt1/2`$. For $`0\lt d\le(v-u)/2`$,

```math
 (c-d)(c+d)(1-c)^2\lt (1-c+d)(1-c-d)c^2.
```

The difference is $`(1-2c)d^2`$. Thus the symmetric pair average of the logits is strictly below $`L(c)`$. In particular $`Q_1\lt c`$ and the chord joining the endpoint logits lies below $`L(c)`$ at $c$. On $`(u,c]`$ the chord lies strictly below $L$ by concavity on that interval. At $`Q_1`$ the chord value minus $`L(Q_1)`$ is precisely $`s_1-s_0`$ in (1). Hence the default column is uniquely zero and the theorem applies.

For channels with more outputs, the hypotheses describe an open family by the same strict inequalities and invertibility. The argument requires both the low-column gap and high-posterior coercivity. In particular, it gives no assertion for general positive channels with fewer active inputs than outputs, nor for the remaining interior range of asymmetric binary-output channels.


## Checks

[Python](j20-timing-inclusion-column.py) solves the equal-divergence equations for 961 asymmetric binary tests and checks both contacts on a binary and a ternary channel at three densities and two shifts. It makes 1,602,174 numerical comparisons using output proposals, including every point mass. For each proposal it computes the log moment bound optimized over row laws. Taking the maximum over all proposals would recover the dual objective since the true output marginal minimizes the mean divergence. The finite comparisons are diagnostics. [Lean](j20-timing-inclusion-column.lean) checks the slope match, quadratic envelope arithmetic, strict middle inequality and reflected odds comparison. Four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The analytical and coding arguments are handwritten. Priority and independent verification remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-column"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
