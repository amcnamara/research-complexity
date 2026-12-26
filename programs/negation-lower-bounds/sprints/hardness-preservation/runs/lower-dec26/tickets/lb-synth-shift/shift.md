# An exact fixed-count test for the quarter exponent

**SYNTH · transfer.** For [SHARE's necessary condition (9)](https://github.com/amcnamara/research-complexity/blob/9eb15c69b3b45aeac6ba4f83ecd024737ab551af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/geometry.md#a-consequence-across-a-whole-interval-of-biases), it suffices and is necessary to beat a particular fixed-count tail cost at one strictly positive displacement. This equivalence concerns the **strict exponent test** alone.

## The correct center

Use [the fixed K3 family](https://github.com/amcnamara/research-complexity/blob/743ffdc3573bceec9cc76133aa753cbc8a08cd14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output) and [SHARE's parameters](https://github.com/amcnamara/research-complexity/blob/9eb15c69b3b45aeac6ba4f83ecd024737ab551af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/directions.md#1-the-target-scale). All logs are natural. Write $w$ for the number of graph vertices, $`Q=\binom w2`$, $`k=\lceil w/2\rceil`$, $j$ for the tree parameter and $b$ for the minimum zero count defeating a seed. In this note $`L=jb\ln w`$ is polylogarithmic and $`L/\ln w\to\infty`$. All arguments use just these two growth properties.

Present edges of the random graph are **missing** edges of the clique instance. At exactly $s$ uniform missing edges let $`W_s`$ be its independence number, $`m_s=\mathbb E W_s`$ and $`p_s=\Pr[W_s\le k-1]`$. The first count $`s_0`$ with $`m_{s_0}\le k`$ has $`k-1\lt m_{s_0}\le k`$ by coupling one more random edge. Use $`w/4\le s_0\le 8w`$ as in [the earlier graph calculation](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md). Set

```math
x=\sqrt{s_0L},\qquad \mu=s_0-u x,\qquad q=\mu/Q,\qquad
S\sim {\rm Bin}(Q,q),\qquad g(u)=-\ln\mathbb E p_S ,
\qquad 0\lt u\le1.
```

For two asymptotically equal classes SHARE's condition on any sequence of deterministic pin matches is $`\liminf g(u)/(u^2L)\ge 1/4`$ at **each fixed** $u$. We seek the negation on a subsequence. A pointwise gap at a given $u$ excludes matching through that subsequence. A gap along just some lengths need not exclude matches restricted to other lengths.

## Fixed-count criterion

Write $`h_s=-\ln(p_s)/L`$ with value infinity for zero mass. Define

```math
B(v)=\frac{v^2}{2}-\frac{(2v-1)_+^2}{4},
\qquad y_+=\max(y,0).
```

On any prescribed sequence of lengths the following are equivalent, using liminfs on that sequence.

1. Some fixed $`0\lt u\le1`$ has $`\liminf g(u)/L\lt u^2/4`$.
2. Some fixed $`0\lt v\le1`$ has $`\liminf h_{\lceil s_0-vx\rceil}\lt B(v)`$.

In the reverse direction take $`u=\min(2v,1)`$. Both strict inequalities are unchanged if one requires a fixed positive gap along a further subsequence.

**Proof.** At any count $s$ with $`|s-s_0|\le 3x`$, put $`v_s=(s_0-s)/x`$. Stirling and Taylor expansion give uniformly

```math
-\frac{\ln\Pr[S=s]}{L}=\frac{(u-v_s)^2}{2}+o(1).
\qquad (1)
```

Indeed the leading cost before division is $`(s-\mu)^2/(2\mu(1-q))`$, the additive error $`O(\ln Q+x^3/s_0^2)=o(L)`$, and $`\mu(1-q)/s_0\to1`$. This is the two-sided version of [the binomial cost (17)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md). The $Q+1$ possible summands cost only $`o(L)`$ in logarithm. The omitted tails beyond $3x$ have total probability at most $`\exp(-(2-o(1))L)`$ by monotonicity of binomial masses beyond their mode and (1) at the boundary. In particular one summand at $`\lceil s_0-vx\rceil`$ suffices in direction 2 to 1 by the identity

```math
\frac{u^2}{4}-\left(\frac{(u-v)^2}{2}+h\right)
=\frac{v^2}{2}-\frac{(u-2v)^2}{4}-h
\le B(v)-h .
\qquad (2)
```

Equality holds for $`u=\min(2v,1)`$ when $v$ is positive.

For direction 1 to 2 take a subsequence with a strict gap and a summand of largest mass. It must lie within the indicated window. It can be chosen with $`s\ge\lfloor\mu\rfloor`$ by monotonicity of $`p_s`$ and the binomial mode. Its $`v_s`$ must stay positive and bounded away from zero, since otherwise the count cost alone is at least $`u^2/2-o(1)`$ on a further subsequence. Pass to $`v_s\to v_*\in(0,u]`$. By (2) we have $`h_s\le B(v_*)-\eta`$ for some fixed $`\eta\gt0`$ eventually there. Choose a fixed $`0\lt v\lt v_*`$ close enough to preserve half the gap. Then $`\lceil s_0-vx\rceil\ge s`$ eventually, and monotonicity gives the desired fixed count. This argument does not assume continuity of a limiting rate function.

In particular if the fixed-count log costs have the form $`h_{\lceil s_0-vx\rceil}\to v^2/(2r)`$ at each fixed positive $v$ for a constant $`r\gt0`$, the quarter test succeeds exactly for $`r\gt1`$. For a Gaussian moderate-deviation estimate with mean gap $`(a+o(1))vx`$ above $k$ and fixed-count variance scale $`Vw`$, this requires

```math
r=\lim\frac{Vw}{a^2s_0}\gt1.
```

This formula presupposes a tail estimate on the indicated scale and positive limiting parameters. The variance of a statistic that also includes random edge count requires separate accounting.

## Weight alone and two controls with the same center and variance

Replace the graph by the weight-only rule that rejects just for $`S\ge s_0+1`$. Equation (1) at $`s_0+1`$ and unimodality give $`g(u)/L\to u^2/2`$. Moving that integer by one makes no difference. This is an easy increasing rejection event in the missing bits. It takes no account of the arrangement of the edges.

The next controls show why even a central limit theorem with exact limiting variance and very small absolute error can be insufficient. Use a reference count $`s_*=\lfloor 3w/2\rfloor`$ in place of $`s_0`$, and a symmetric integer noise $Z$ independent of $S$, supported on $`|Z|\le\lfloor w/4\rfloor`$. Define a score at each count by clipping $`k+s_*-s+Z`$ into $`[0,w]`$. This is a monotone coupling with unit step bound for each noise draw. The first mean crossing is exactly $`s_*`$ and rejection means $`Z\le s-s_*-1`$. This is only a test of scalar probability information, with no K3 pin claim.

For $`r=1/2`$ or $`r=2`$ set $`D=(L\ln w)^{1/4}`$. Give $Z=z$ mass proportional to

```math
\exp\left(-\frac12\min(z^2/s_*,D^2)
          -\frac{(z^2/s_*-D^2)_+}{2r}\right).
```

The laws agree up to normalization for $`|z|\le D\sqrt{s_*}`$. The total unnormalized mass outside this interval is at most $`w e^{-D^2/2}`$, smaller than any inverse power of $w$. The normalizers are at least one. Thus the two laws agree to superpolynomial accuracy in total variation and in every fixed polynomial moment. Both standardized noises converge to a standard normal by the Gaussian Riemann sums, and both have variance $`(1+o(1))s_*`$. For the clipped scores at counts within $`3\sqrt{s_*L}`$ of the center there is no clipping for large $w$.

But $`D^2=o(L)`$. At fixed positive displacement $v$ the largest point in the required lower tail gives log cost $`v^2 L/(2r)+o(L)`$, and counting the points changes this by at most $`O(\ln w)`$. Thus the two controls give opposite decisions. More precisely their limits are

```math
\frac{g(u)}{u^2L}\longrightarrow\frac1{2(1+r)},\qquad
\frac{\mathbb E[S\mid\text{rejection}]-\mu}{\sqrt{2\mu g(u)}}
\longrightarrow\frac1{\sqrt{1+r}}.
```

Indeed on bounded $v$ the same point estimate is uniform with cost $`v_+^2/(2r)+o(1)`$ in units of $L$. Add (1). The unique minimizer is $`v=ru/(1+r)`$, with a fixed positive cost gap off any fixed neighborhood. The number of summands is polynomial, so conditioned on rejection the displacement converges there in mean as well. These limits are compatible with the qualitative strict bounds away from zero and one half on the log rate and away from one on the shift ratio. The weight-only control gives the endpoint one half, outside those strict bounds.

## Checks

[Shift.lean](Shift.lean) proves the algebraic fixed-displacement optimization in (2), including the cap, and two cost inequalities for the forest calculation. Its six declarations passed at trust zero on Lean 4.19.0 and [pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) with at most `propext`, `Classical.choice` and `Quot.sound`. The probability estimates and limiting argument are by hand.

[shift.py](shift.py) checks 6,480 rational pairs and evaluates the scalar controls by floating-point sums. For $`w=2^{20}`$, $`L=(\ln w)^3`$ and $`u=1`$ the weight, narrow and wide costs divided by $L$ were respectively 0.515999, 0.306456 and 0.188259. The program checks a bound on omitted binomial tails separately. The finite numbers illustrate the distinction and are not estimates for the random graph.

```sh
python3 -B shift.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Shift.lean")
```
