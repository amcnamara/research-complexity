# Choosing a base for the original group test

This argument keeps $`m=\Theta(n^{29/40})`$ as in [the question about extensions](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#bases-samples-and-quantifiers). It applies even to scores with erroneous answers. We will produce a negative direction for one of the three forms, counting **all** occurrences of its sign pair. Counting just occurrences on correct rejecting inputs can only make that form smaller.

After the [common zero restriction](grid.md#consequence-for-two-printed-boards) take $`N=\lfloor n/2\rfloor`$, $`L=N^{3/5}`$, and assume $`d\le 10 L`$, $`1\le |f|,|g|\le e^L`$. These inequalities suffice. They hold in particular when the original cap has $`\ln H=o(n^{3/5})`$. Constants below concern sufficiently large $N$. We use [the notation for powers and global moments](restriction.md#comparing-exteriors-on-an-interval-of-slopes). In this proof $G$ will always have a subscript specifying the input law.

## Two widths for the same slope

Use the following parameters, given in units of $`1/400`$ in the exponents to make the slack explicit.

```math
 \begin{aligned}
 c&=e^{-10^{12}},\quad K=cN^{160/400},\quad
 h=\lceil N^{42/400}\rceil,\quad s=\lfloor c N^{117/400}/10^4\rfloor,\\[0pt]
 \rho&=N^{232/400},\quad B=\lceil N^{16/400}\rceil,\quad
 w=N^{-85/400},\quad b_0=8/B .
 \end{aligned}                                                          \qquad (1)
```

Thus $`m\asymp N^{290/400}`$. We have $`\rho=o(s^2)`$ and $`KL w^2=O(N^{230/400})=o(\rho)`$.

Use the [coprime intervals and directions](grid.md#parameters-and-slopes) of denominator bound $h$. Their union has length at least $`1/32`$. Choose $t$ in that union so that for both $`a=w,b_0`$, writing $`\phi(v_0)=F(K,Kv_0)`$,

```math
 0\le\phi(v_0)-\phi(t)-(v_0-t)\phi'(t)\le C KL a^2
 \quad\text{when } |v_0-t|\le a .                                       \qquad (2)
```

Indeed over $`1\le t\le2`$ the integral of $`\phi'(t+a)-\phi'(t-a)`$ is at most $`2aKL`$, since the derivative lies in $`[0,KL]`$ also on the enlarged interval. The subset on which that difference exceeds $`256a KL`$ has length at most $`1/128`$ per width. Apply the tangent bound at a remaining $t$ with $`C=256`$. The two test intervals need not lie in a single coprime interval.

With $`z=(K,Kt)`$ take the [same rounded grid] (grid.md#rounding-in-the-two-chosen-directions) $`x_{ij}`$, $`0\le i,j\le3s`$ in its two chosen directions. For each inner vertex with $`s\le i,j\le2s`$ and $`e=x\bmod2\ne(0,0)`$, put

```math
 a_*=(B,\lfloor tB\rfloor),\qquad
 k_e=2a_*+e,\qquad 2y=x-k_e .                                           \qquad (3)
```

All $y$ are nonnegative integer vectors. Their tests will use the same exact factor $`U_{a_*}`$. The slope of $`k_e`$ is within $`b_0`$ of $t$, since $`|(k_e)_2-t(k_e)_1|\le 5`$. The grid vectors $x$ and all $`2y`$ satisfy

```math
 (1-\epsilon)K\le x_1\le K,\qquad
 |x_2/x_1-t|\le w,\qquad \epsilon=O(N^{-1/400}).                         \qquad (4)
```

Here (4) denotes the same bounds with $x$ replaced by $`2y`$ when appropriate. The radius loss is at most $`2(3s+2)h+2B+1`$ and the transverse error at most $`40s/h+5`$ by the determinant-one rounding. Division by $`K/2`$ suffices. In particular $`p=K/y_1`$ is in $`[2,2+1/\ln N]`$ eventually, and $`\deg U_y\le20cN`$.

## Sparse conditional law

Sample a marked set $Z$ by $`\nu_z`$ from the uniform $N$-bit reference. Delete each present mark independently with probability $`\delta=\rho/N`$. The surviving set $X$ is the base, the other $`q=N-|X|`$ positions the pool. Under the **reference** experiment starting uniformly, given $X$ the set $`Y=Z\setminus X`$ has product law $\pi$ of parameter $`\gamma=\delta/(1+\delta)`$ on this pool. Under the actual experiment the conditional law has density $`W_z/\mathbb E_\pi W_z`$ relative to $\pi$, evaluated at $`X\cup Y`$. Write

```math
 G_\pi(x)=\ln\mathbb E_\pi W_x,\qquad
 A(x)=x_1G_\pi(z)/K+(x_2-tx_1)\phi'(t)/K .
```

We give estimates for **one** realized $X$. The likelihood arguments use the full experiment including the random deletions.

First, with probability tending to one $`q\ge N/4`$. Indeed the initial change of density is bounded by $`e^{3KL}=e^{3cN}`$, since both scores have magnitude at least one. The chance of more than $`3N/4`$ original marks under the reference is at most $`e^{-N/8}`$ by the fair-bit tail. Also $`|Z\setminus X|\le4\rho`$ with probability tending to one even conditionally on $Z$ by the binomial tail with mean at most $\rho$.

Write $`\ell_x(S)=\ln W_x(S)`$ and $`D(v_0)=(v_0-t)\phi'(t)`$. All the following bounds hold together with probability tending to one.

1. At the two narrow endpoints $`v_0=t\pm w`$ with $`u_0=(K,Kv_0)`$ we have

```math
 G_\pi(u_0)-G_\pi(z)\le D(v_0)+o(\rho),\qquad
 \ell_{u_0}(Z)-\ell_z(Z)\le D(v_0)+o(\rho).
```

For the first inequality use the marginal likelihood ratio of $X$ between the $`\nu_{u_0}`$ and $`\nu_z`$ experiments. As in [the exterior comparison](restriction.md#comparing-exteriors-on-an-interval-of-slopes), its log is the local log moment difference minus the global one. For the second use the full input likelihood ratio. Both have mean one under the actual experiment. Markov at $`e^{\sqrt{\rho}}`$ and (2) give the bounds. Interpolate the first by convexity. The second is linear in slope and holds also as a **lower** bound with an $`o(\rho)`$ error by reflection.

2. The observed input satisfies

```math
 -\sqrt{\rho}\le\ell_z(Z)-G_\pi(z)\le O(\rho\ln N).
```

The lower inequality fails with probability at most $`e^{-\sqrt{\rho}}`$ by the inverse conditional likelihood ratio. For the upper bound one atom in the expectation suffices, since the reference probability of the observed $Y$ is $`\gamma^{|Y|}(1-\gamma)^{q-|Y|}\ge e^{-O(\rho\ln N)}`$ when $`|Y|\le4\rho`$.

3. At the broad endpoints $`v_0=t\pm b_0`$ with $`u_0=(K,Kv_0)`$ we have simultaneously for every set $T$ of at most $`2m`$ positions

```math
 \ell_{u_0}(Z\triangle T)-\ell_z(Z)
 \le D(v_0)+O(KL/B^2 + m\ln N).
```

For each fixed $T$, averaging $`W_{u_0}(Z\triangle T)/W_z(Z)`$ under $`\nu_z`$ gives $`\exp(F(u_0)-F(z))`$, since flipping any fixed set preserves uniform measure. Take a union bound with log price $`O(m\ln N)`$ over all such sets and apply (2). Use linearity between the endpoints.

By conditioning, with probability tending to one over the base, the set of observed $Z$ obeying these estimates and $`|Y|\le4\rho`$ has conditional probability at least $`1/2`$ under the actual law. Keep such bases for now.

## Two consequences of choosing this base

For every $x$ as in (4), and also at radius $K$ on this narrow interval,

```math
 G_\pi(x)=A(x)+o(\rho).                                                  \qquad (5)
```

The upper bound follows from the first estimate and convexity down to the origin. For the lower bound, on the observed inputs just retained,

```math
 \ell_x(Z)-\ell_z(Z)
 \ge A(x)-G_\pi(z)-O(\epsilon\rho\ln N)-o(\rho)
 = A(x)-G_\pi(z)-o(\rho).
```

Indeed first move at radius $K$ by linearity and the endpoint estimates. Scaling the result down uses the second estimate, with loss at most $`O(\epsilon\rho\ln N)`$. Integrate the exponential of this inequality under the conditional law tilted by $z$. Its integral on just these observations, multiplied by $`e^{G_\pi(z)}`$, supplies the lower bound for $`\mathbb E_\pi W_x`$. In particular **the same lower bound holds restricted to $`|Y|\le4\rho`$**.

For the small exact factor in (3), every $`Y'\subseteq [N]\setminus X`$ with $`|Y'|\le m`$ satisfies

```math
 \ell_{k_e}(X\cup Y')\le A(k_e)+o(\rho).                                  \qquad (6)
```

Take any one retained observation. The new input differs in at most $`m+4\rho\le2m`$ positions. Use the broad estimate at the slope of $`k_e`$, replace $`\ell_z(Z)`$ by $`G_\pi(z)+O(\rho\ln N)`$ and scale by $`(k_e)_1/K=O(B/K)`$. The total loss is

```math
 O(L/B+(B/K)m\ln N)=o(\rho).
```

Indeed the powers in units of $`1/400`$ are $224$ and $146$, below $232$. Applying only the maximum bound on either score would cost order $L$, which exceeds $\rho$.

## Low degree on the sparse law

Set $`D=\lfloor 10^{-6}\rho\rfloor`$. With probability tending to one over the same bases, for **all** vectors $y$ of (3) the orthogonal projection $`V_y`$ of $`U_y`$ in $`L_2(\pi)`$ onto degree at most $D$ satisfies

```math
 \mathbb E_\pi|U_y-V_y|^2\le e^{-10\rho+A(2y)}.                          \qquad (7)
```

To see this put $`p=K/y_1`$, $`j=D+1`$. For $`J\subseteq[N]`$ of size $j$ in the unmarked pool let $`P_J`$ project onto biased product modes containing $J$. This applies $`I-\mathbb E_i`$ in each of those coordinates. In the $`0,1`$ convention, let $`\partial_J`$ denote successive differences of values at one and zero. Thus

```math
 P_J U_y=\prod_{i\in J}(Y_i-\gamma)\,\partial_J U_y .
```

Under reference sampling, including thinning, the mean of $`\mathbf1_{\{J\cap X=\varnothing\}}\mathbb E_\pi|P_J U_y|^p`$ is at most $`(16\gamma)^j\|D_J U_y\|_p^p`$, where the last norm and Walsh derivative use the original uniform law. Indeed the centered bit contributes at most $`2\gamma`$ per coordinate, the absolute difference is twice the absolute Walsh derivative for one bit and $`p\le3`$. The probability all $j$ bits are in the pool is at most one. The remaining reference bits, after averaging their base assignments and conditional extensions, are uniform independently of this event.

As in [the derivative count](restriction.md#relative-error-for-one-power), the high-degree squared norm is bounded by the sum of projected squared norms. Use convexity for power $`p/2`$, then the iterated derivative bound there with $`d\le20cN`$. Writing $`M=\binom Nj`$ gives

```math
 \mathbb E_X^{\rm ref}\|U_y-V_y\|_{2,\pi}^p
 \le M^{p/2}(16\gamma)^j(400 e c)^j\mathbb E|U_y|^p
 \le e^{-100\rho}\mathbb E|U_y|^p .
```

For the last step $`M\le(eN/j)^j`$, $`\gamma\le\rho/N`$, $`(p-2)\ln N=o(1)`$ and $`c=e^{-10^{12}}`$. Thus the event

```math
 \|U_y-V_y\|_{2,\pi}^p\gt e^{-30\rho}\mathbb E_\pi W_{py}
```

has probability at most $`e^{-70\rho}`$ under the base distribution from $`\nu_{py}`$, by multiplying its indicator by the marginal density. The second moment of $`d\nu_z/d\nu_{py}`$ under $`\nu_{py}`$ is $`e^{o(\rho)}`$ by (2) and reflection, since $`py`$ is at radius $K$ in the narrow interval. The deletion channel is the same. Cauchy–Schwarz and a union bound over at most $`(s+1)^2`$ powers prove (7) using (5) at $`py`$ and $`2A(py)/p=A(2y)`$.

Keep one base with all these properties. The polynomials $`V_y`$ are analytic weights on its pool, with real coefficients allowed. No new information is given to either board.
