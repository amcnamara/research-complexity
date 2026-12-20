# Bounded mean interaction forces the logarithmic factor

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Linear-budget optimum](i20-depend-smooth.md) at `6b4203b03` · [Folded upper example](i20-depend-moment.md) at `f337fc455` · [Signed score](i20-depend-mean.md) at `35b213265`. Author proof with partial formal checks. Priority and independent verification are open. Class obligations are unchanged.

## Result

Let $P$ be a positive law on $r$ disjoint visible binary triples. Write $`p_i(t)`$ for the conditional probability of word $t$ given all other triples. Use natural logs, and put $`\pi(t)=(-1)^{|t|}`$ for the parity sign. Require, at every exterior,

```math
\min_t p_i(t)\ge s\gt 0,\qquad |\Delta_i|\ge d\gt 0,\qquad \Delta_i=\sum_t\pi(t)\log p_i(t).
```

The sign may change. At the actual exterior $`z=x_{-\{i,j\}}`$ set

```math
w_{ij}(x)=\max_{a,a',b,b'}\left|\log\frac{P(a,b,z)P(a',b',z)}{P(a',b,z)P(a,b',z)}\right|, \qquad W=\sum_{i\lt j} w_{ij},\qquad \mathbb E_P W\le 1.
```

Then for **every** single visible pairwise Gibbs law $Q$, with arbitrary unary and pair factors of the visible bits, even on a complete graph with unbounded field strengths,

```math
L=\log\sum_x\frac{P(x)^2}{Q(x)}\ge \Omega_{s,d}(\sqrt{r\log r}).
```

No latent label, representation or running-time constraint enters the comparison. A zero in $Q$ gives infinite cost. The same lower bound holds for $`\log\max_x P(x)/Q(x)`$. In particular, for $`s=1/28`$ and $`d=\log(25/16)`$ the optimal order is **exactly** $`\Theta(\sqrt{r\log r})`$ for both log costs, whether restricted to the uniform proposal or optimized over all single visible pairwise laws. Indeed the [folded construction](i20-depend-moment.md) has floor $`1/12`$, absolute contrast $`4\log2`$ and $`\mathbb E_P W=O(r^{-4})`$, and achieves the upper order even for the maximum ratio against uniform. The [smoothed construction](i20-depend-smooth.md) achieves order $`\sqrt r`$ under a linear interaction budget. The two mean budgets therefore have different optima.

## A product of conditional scores

All expectations use $P$. Write $`F=\log(P/Q)`$, $`b=1/s`$ and define

```math
S_i=\mathrm{sign}(\Delta_i)\,\frac{\pi(x_i)}{p_i(x_i)}.
```

By conditioning on the exterior of $i$, the inverse probability cancels. Every term of $`\log Q`$ omits a bit in the triple, giving

```math
|S_i|\le b,\qquad \mathbb E_i S_i=0,\qquad \mathbb E_i(S_i F)=|\Delta_i|\ge d.
```

These identities extend to positive limits of visible pairwise laws. As in the [single-score proof](i20-depend-mean.md#charging-changes-of-sign), varying only $i$ changes $`S_j`$ by at most $`b(1+4/d)w_{ij}`$. Indeed the log conditionals for $j$ vary pointwise by at most $`w_{ij}`$ by normalization. Taking reciprocals costs the factor $b$, and a sign flip requires $`4w_{ij}\ge2d`$ by pairing the even and odd terms.

For $`0\le t\le 1/(2b)`$ and any cap $`A\ge1`$, put

```math
T_t=\prod_i(1+tS_i),\qquad U_i=\prod_{j\ne i}(1+tS_j),\qquad h_A(u)=\frac{Au}{A+u},\qquad k_A(u)=\frac{A^2u}{(A+u)^2}.
```

Although $`S_i`$ is conditionally centered, $`U_i`$ can depend on $`x_i`$. The product need not have expectation one. We control the capped product instead.

## Derivative and omitted factors

At each point the product rule gives

```math
\frac{d}{dt}h_A(T_t)=\sum_i S_i k_A(U_i)-\sum_i D_i,\qquad 0\le D_i\le 12t b^2 h_A(T_t)^2/A. \qquad (1)
```

Indeed write $`x=U_i/A`$, $`y=T_t/A=(1+tS_i)x`$. Subtracting the actual derivative term from the proposed term gives

```math
\frac{D_i}{A}=\frac{S_i x}{(1+x)^2}-\frac{S_i x}{(1+y)^2} =tS_i^2\left(\frac{x}{1+y}\right)^2\frac{2+x+y}{(1+x)^2}.
```

Use $`x/2\le y\le 2x`$. This sign works for either orientation and every exterior.

Let $`K_i`$ denote $`k_A(U_i)`$ evaluated after replacing $`x_i`$ by the fixed word $`000`$ and recomputing all scores there. In particular $`K_i`$ is exterior-measurable. The derivative of $`k_A(u)`$ with respect to $`\log u`$ has magnitude at most $A$, and $`|\log(1+ta)-\log(1+ta')|\le2t|a-a'|`$ for scores in $`[-b,b]`$. Thus, pointwise,

```math
\sum_i |k_A(U_i)-K_i|\le 4b(1+4/d)At W. \qquad (2)
```

Since $`\mathbb E(S_i K_i)=0`$, (1) and (2) imply, uniformly over the indicated times and caps,

```math
\frac{d}{dt}\mathbb E h_A(T_t)\le O_{s,d}(At),\qquad \mathbb E h_A(T_t)\le 1+O_{s,d}(At^2). \qquad (3)
```

Only the mean of the actual mixed differences is used. All differentiations are finite sums.

## Doubling time controls the cap loss

Now take $`A=r^{1/4}`$ and restrict to

```math
0\le t\le \tau=\frac{1}{8b}\sqrt{\frac{\log r}{r}}.
```

For large $r$, (3) applies at $`2t`$ with cap $`A^2`$. For each score,

```math
\frac{(1+tS_i)^2}{1+2tS_i}=1+\frac{t^2S_i^2}{1+2tS_i}\le 1+2t^2b^2, \qquad T_t^2\le e^{2rt^2b^2}T_{2t}\le r^{1/32}T_{2t}.
```

The inequality $`h_A(u)^2\le h_{A^2}(u^2)`$ and monotonicity and concavity of the latter cap give

```math
\mathbb E h_A(T_t)^2\le r^{1/32}\mathbb E h_{A^2}(T_{2t})\le 2r^{1/32}. \qquad (4)
```

Here $`A^2\tau^2=o(1)`$. In particular even rare, very large uncapped products need no separate hypothesis.

Write the derivative as $`\sum_i S_i K_i+E_t`$. Equations (1), (2) and (4) show

```math
\mathbb E |E_t|\le O_{s,d}\left(At+rt\,r^{1/32}/A\right) =O_{s,d}(t r^{25/32}),\qquad |E_t|\le 3brA. \qquad (5)
```

The pointwise bound follows directly from the derivative, since $`U_i\le2T_t`$, $`k_A(T_t)\le A`$ and $`K_i\le A`$. Integrating the expectation and using $`h_A(1)=A/(A+1)`$ gives

```math
\mathbb E h_A(T_t)=1+o(1)
```

uniformly, because $`\tau^2r^{25/32}=o(1)`$. Also $`k_A(T_t)=h_A(T_t)-h_A(T_t)^2/A`$, and replacing $`T_t`$ by $`U_i`$ changes $`k_A`$ by at most $`2bAt=o(1)`$. With (2) and (4) this yields

```math
\sum_i\mathbb E K_i=r(1+o(1)). \qquad (6)
```

## Integrate the likelihood response

Write $`R=\sqrt{r\log r}`$. The case $`L\gt R`$ is immediate, so take $`L\le R`$. From $`\mathbb E e^{-F}=1`$ and $`\mathbb E e^F=e^L`$,

```math
P(|F|\gt L+v)\le 2e^{-v}\qquad(v\ge0).
```

With $`m=L+6\log r`$ this gives $`\mathbb E[|F|\mathbf1_{|F|\gt m}]\le2(m+1)r^{-6}`$. Both estimates in (5) now matter,

```math
|\mathbb E(F E_t)|\le m\,O_{s,d}(t r^{25/32})+6brA(m+1)r^{-6}=o(r)
```

uniformly on the chosen interval. No bound on individual proposal fields is required. Thus (6) and the row identity yield

```math
\frac{d}{dt}\mathbb E[F h_A(T_t)]
=\sum_i\mathbb E[K_i|\Delta_i|]+\mathbb E(F E_t) \ge (d-o(1))r .
```

At zero the expectation is nonnegative by $`\mathbb E F\ge0`$. At the endpoint it is at most $`m(1+o(1))+2A(m+1)r^{-6}`$ by the same tail estimate and the cap mean. Integrating therefore gives

```math
L+o(R)\ge(d-o(1))r\tau=\left(\frac{d}{8b}-o(1)\right)R.
```

This proves the claimed order for the reverse moment itself. The particular constants in the tilt are conservative.

## Scope and checks

[Waudby-Smith and Ramdas, Theorem 3, v7](https://arxiv.org/pdf/2010.09686v7#page=16) use products of linear betting factors with predictable bets for a sequential conditional-mean model. Here every score uses the other blocks including future ones in any chosen order. There is no predictable product argument. Equations (1) through (5) control the expectation errors directly. The [finite menu result](i20-depend-menu.md) applies under the weaker linear budget, but this stronger logarithmic lower bound uses cancellation for a **single** proposal. It remains to determine whether fixed mixtures retain this factor.

[Lean](i20-depend-sparse.lean) checks the exact derivative loss and its upper bound in (1), and the cap transfer in (4) given the product comparison. Pinned Lean 4.19.0 at trust zero uses only standard axioms. The conditional estimates, asymptotics and integration are handwritten. [Exact checks](i20-depend-sparse.py) use three triples, bit log units and unnormalized likelihoods shifted by a constant. They cover 27,648 derivative terms and 36 likelihood comparisons including million-bit fields. Two sign-changing targets stress the local inequalities beyond the interaction budget. The checks do not certify the asymptotic conclusion.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-sparse.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sparse.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
