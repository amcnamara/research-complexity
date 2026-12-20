# Simultaneous trimming of posterior densities

SYNTH · `i20-synth-trim` · 20 December 2026 · start `fad863332` · for RANK `i20-rank-robustposterior`

**Decision.** One sublaw loses at most twice the aggregate cut TV and recovers the exact posterior second-moment bound at every cut under the original marginals. Even a single approximate rank-one fit gives no comparable nuclear norm bound on any large sublaw. For the **untrimmed** generalized KL loss, a logarithm in the growing alphabet can be necessary after every contiguous grouping of polynomial alphabet size. The example has a rank-one approximation to the entire law with vanishing TV. It is an obstruction to this loss comparison only.

## A common sublaw

For the word law $P$ let $`F_t`$ be probability tables with ordinary ranks at most $`r_t`$ at their respective prefix cuts and $`\mathrm{TV}(P,F_t)\le\alpha_t`$. This includes nonnegative-rank fits. Read each table as a law on the same word set, with no consistency across cuts required. At cut $t$ write $`\pi,\mu`$ for the true prefix and suffix marginals and $`\pi_F,\mu_F`$ for those of $`F=F_t`$. Use factors

```math
 a(u)=\min(1,\sqrt{\pi(u)/\pi_F(u)}),\qquad
 b(w)=\min(1,\sqrt{\mu(w)/\mu_F(w)}).
```

Set a factor to one when its denominator is zero. Put $`G_t(u,w)=a(u)F_t(u,w)b(w)`$. Take the pointwise minimum $`H=\min(P,G_1,\ldots,G_{N-1})`$. As in the [overlap test](i20-synth-resample.md#a-one-shot-bound-using-the-overlap) at `7b607d412`, we keep the reference probability measure fixed when charging discarded mass. Write $`h_t=H/(\pi\mu)`$ on its positive reference support. Then

```math
 1-\|H\|_1\le2\sum_t\alpha_t,\qquad
 \mathbb E_{\pi\otimes\mu} h_t^2\le r_t\quad\text{at every cut}. \qquad (1)
```

For the mass claim,

```math
 (P-abF)_+\le(P-F)_++P(1-a)+P(1-b).
```

Summing the row term costs at most $`\alpha_t/2`$ since $`2\pi(1-a)\le(\pi_F-\pi)_+`$ pointwise by $`1-3a^2+2a^3=(1-a)^2(1+2a)`$ on the scaled rows. Use marginal contraction of TV, then do the same for columns. Finally the maximum of the deficits is at most their sum. For the moment,

```math
 \sum_{u,w}\frac{H(u,w)^2}{\pi(u)\mu(w)}
 \le\sum_{u,w}\frac{F(u,w)^2}{\pi_F(u)\mu_F(w)}\le r_t .
```

Ignore zero denominators with zero numerator. The first bound is entrywise. The second is [RANK (1)](i20-rank-exactpath.md#ratios-loss-and-representations) at `6192b2ea7` applied to the fit. Its normalized matrix implements conditional expectation, so the sum of squared singular values is at most its rank. The square-root scaling suffices for this purpose. If the scaled fit itself must have both marginals dominated by the true ones, use $`a^2,b^2`$ instead. The same proof gives loss at most $`3\sum_t\alpha_t`$ using $`\pi(1-a^2)\le(\pi_F-\pi)_+`$.

## What carries through clipping

Let $`\ell(x,y)=x\ln(x/y)-x+y`$ for $`y\gt0`$, with the continuous convention at $`x=0`$. For loss against $`h_t`$, clipping a prediction to $`[1/R,R]`$ costs at most $`(1+r_t)/R`$ in reference mean. Raising to the floor costs at most $`1/R`$. The cap increases loss only if $`h_t\gt R`$ and then by at most $`h_t\ln(h_t/R)\le h_t^2/R`$. The same estimate holds for the local sublaw $`\min(P,G_t)`$.

For [RANK (7)–(8)](i20-rank-exactpath.md#entropy-compression-at-one-cut) and the [corrected comparison](i20-check-exactpath.md#compression-and-a-second-stopping-proof) at `8696a7d39`, take the upper-truncated score

```math
 S=\min(1,\ln(v/q_0)),\qquad v=[z]_{1/R}^R,\quad q_0\in[1/R,R].
```

It preserves $`(z-v)S\ge0`$ by sign and $`v-q_0\le vS`$ by the tangent inequality and $`q_0\ge0`$. If a gradient bound uses this same score to control $`\mathbb E_{\pi\otimes\mu}vS`$, then the loss increment on any sublaw $B$ with density $`b_0`$ is bounded by

```math
 \mathbb E_{\pi\otimes\mu}[\ell(b_0,v)-\ell(b_0,q_0)]
 \le\mathbb E_{\pi\otimes\mu}vS-\int S\,dP+(1-\|B\|_1).
 \qquad (2)
```

Indeed $`S\le\ln(v/q_0)`$ and $`\int S\,d(P-B)\le1-\|B\|_1`$. Thus the **local** validation comparison can pay $`2\alpha_t`$ without a logarithm. For a common $H$ the displayed deficit can recur at each step. Switching between local sublaws instead changes the reference loss. Neither operation on its own proves a cumulative validation bound. The score substitution here is a scalar implication conditional on the required gradient bound. No training or robust trace argument is assumed.

One part of conditioning does telescope for common $H$ under an extra normalization. In the notation of [RANK (3)–(4)](i20-rank-exactpath.md#conditioning-the-next-prediction-without-an-off-path-query), fix the later suffix $w$. Assume the next prediction $`v^+`$ has mean one over the true next prefix for this suffix. Write $`d_a=P(a\mid w)`$, $`s_a=H(a,w)/P(w)`$ using suffix marginals, $`z_a=P(a\mid u)`$, $`y_a=z_a v^+(ua,w)`$, $`B_a=\mathbb E_\pi y_a`$, and $`c_a\ge B_a`$ positive. Thus $`\sum_a B_a=1`$. By homogeneity the change from the next retained loss to the current one at $`y_a/c_a`$ before clipping is

```math
 \sum_a\big(s_a\ln(c_a/d_a)+d_aB_a/c_a-B_a\big)
 \le s\, D((s_a/s)_a\Vert d)+\sum_a(c_a-B_a),
 \qquad s=\sum_a s_a .
```

Normalize $c$ to sum one and use nonnegative divergence, $`s\le1`$ and $`\ln x\le x-1`$. The nonlog terms sum to at most zero. Ignore zero mass in the log term, including when $s=0$. Averaging in $w$ and summing backwards telescopes the divergence costs by the chain rule to at most $`\|H\|_1 D(H/\|H\|_1\Vert P)\le1-\|H\|_1`$. This calculation requires the stated normalization and concerns conditioning alone.

## Necessary loss for the actual untrimmed comparison

Use the original density $`p_t=P/(\pi\mu)`$. A direct estimate for an upper cap applied to a raw prediction of size at most $`R/\lambda`$, $`0\lt\lambda\le1`$, is

```math
 \Pr_P(p_t\gt R)\ln(1/\lambda)
 \le (2\alpha_t+O(r_t/R))\,O(\ln(1/\lambda))
```

as an upper bound on the excess. To see the probability bound, use the local sublaw from (1). Its mass on $`\{p_t\gt R\}`$ is at most $`\sqrt{r_t\Pr_P(p_t\gt R)/R}`$ by Cauchy–Schwarz under the product reference. Absorb half the probability on the left. The excess formula uses the log ratio of the raw prediction to the cap. The logarithm can matter even with a very simple approximation.

Fix any positive constants $b,L$ with $L$ integral. Take alphabet size $`q=N`$, a fixed integer $`d\ge b+L+2`$ and large $`N\ge2d`$. With probability $`1-\delta`$ draw all letters iid uniform. With probability $`\delta=1/\ln q`$ do the same except that positions $`d+1,\ldots,2d`$ copy the first $d$ letters in order. Every cut strictly inside the first $`2d`$ positions has a probability fit of nonnegative rank one within TV $\delta$, namely the uniform law. At every other cut the true cut is a product. Thus $`\sum_t\alpha_t\le(2d-1)\delta\to0`$.

Group in **any** consecutive blocks of length at most $L$. A retained cut within $L$ of $d$ has at least $`h=d-L`$ copied pairs crossing it. Select $h$ of them and let $E$ require equality on these pairs. Each of the two crossing subwords by itself has iid uniform law in both branches. Hence

```math
 P(E)\ge\delta,\qquad(\pi\otimes\mu)(E)=q^{-h}.
```

Any prediction $`0\lt v\le R\le q^b`$, regardless of normalization or its method of construction, assigns $E$ mass at most $`Rq^{-h}`$ under the product reference. Apply the log-sum inequality on $E$ and discard the nonnegative complementary loss. Monotonicity of the scalar loss for true mass above predicted mass gives

```math
 \mathbb E_{\pi\otimes\mu}\ell(p_t,v)
 \ge \ell(\delta,Rq^{-h})
 \ge \delta\big(\ln(\delta q^h/R)-1\big)
 \ge 2-\frac{1+\ln\ln q}{\ln q}. \qquad (3)
```

Thus at some retained cut the minimum untrimmed loss itself is at least a constant, of order at least $`(\sum_t\alpha_t)\ln q`$ up to a constant depending on $d$. Starting at terminal loss zero, additive upper bounds on actual loss increments cannot sum to a vanishing quantity there. A polynomial ceiling in $`N,q`$ on the clip and on each grouped alphabet gives fixed $b,L$ when $`q=N`$ and other numerical parameters are polynomially bounded. Choose $d$ **after** these bounds. The claim concerns grouping into full Cartesian alphabets. The example neither treats arbitrary recodings nor obstructs a loss ignoring rare mass. Indeed a uniform iid generator alone has TV at most $\delta$.

## Failure of the nuclear norm analogue

Take prime $l$ and $`l^2`$ rows $`(a,b)`$ and columns $`(x,y)`$ over the field of size $l$. Let $`B_{(a,b),(x,y)}=\mathbf1\{y=ax+b\}`$. Use $P$ uniform on the nonincident pairs, with each marginal uniform. The independent uniform law is within TV $`1/l`$. For any sublaw $`H\le P`$ its matrix normalized by the square roots of the true marginals is $`l^2 H`$. Let $J$ be the all-ones matrix and set

```math
 W=(J/l-B)/\sqrt l .
```

Each row and column of $B$ has $l$ ones. Two distinct lines meet once if their slopes differ, and otherwise are disjoint. Hence $`WW^\mathsf T`$ is identity minus the projection onto vectors constant within each slope class, so $`\|W\|_{\mathrm{op}}=1`$. On the support of $H$ every entry of $W$ is $`l^{-3/2}`$. Nuclear norm duality yields

```math
 \|l^2 H\|_*\ge\langle W,l^2H\rangle=\sqrt l\,\|H\|_1 . \qquad (4)
```

The notation $`\|H\|_1`$ here means total mass. Even the largest possible trimming freedom cannot give a dimension-independent nuclear bound for a large sublaw. This does not estimate the trace after composing with a particular probe operator.

## Status and replay

RANK confirmed use of (3) in restricting the comparison to fixed alphabets and of (4) to distinguish a naive trace approach. The supervisor also checked the crossing-event calculation. These statements do not settle a sampler, generator or robust stopping rule. A useful reopening would replace the untrimmed cumulative loss or prove a cumulative version of (2) charging the discarded mass once.

The argument is by hand, with independent review of the full transfer and priority open. [Lean](i20-synth-trim.lean) checks scalar mass scaling, the cell inequality and the one-sided score bound. [Python](i20-synth-trim.py) checks 448 simultaneous cut bounds numerically, 16 exact crossing cuts, grouped distances and six exact incidence projections with twelve sublaw pairings.

```sh
python3.13 -B metrics/information-dec20/i20-synth-trim.py
p="$PWD/metrics/information-dec20/i20-synth-trim.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-trim.md
node --test graph/test_markdown_math.cjs
```
