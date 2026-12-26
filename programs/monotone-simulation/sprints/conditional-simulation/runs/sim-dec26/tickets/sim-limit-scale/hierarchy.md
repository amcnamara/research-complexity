# What a further level of guard depth can buy

This comparison is about **pointwise advantage for native HC** in the [variable-cap model](reached.md#cost-convention). It does not impose depth on the unrestricted positive continuation. Use $`\ell=\log_2 N`$, $`0\le q\le C\ell`$, and for fixed $`A\ge1`$ set

```math
M_h=(A\ell)^{h-1},\quad b_h=\lfloor\log_2 M_h\rfloor,\quad
G_h=2^{\min(q,b_h)}-1+M_h\sqrt{(q-b_h)_+}.
```

## Clipped comparisons at the same degree

At positive caps,

```math
G_h\asymp
\begin{cases}
2^q,&q\le b_h,\\[0pt]
M_h\sqrt{1+q-b_h},&q\gt b_h.
\end{cases}
```

For the optimum signed advantage using weight tests and clips of width at most $D$, [the upper bound (9)](boundary.md#the-two-conclusions) and [the matching law (12)](grid.md) give order $`D G_h/N`$. This uses a positive supply for every $D$-weight band at size $`N^B`$, with $`A\gt\max(1,B)`$, $D$ at most any fixed power of $`\ell`$. For $`D=1`$ ordinary HC size $`N^B`$ supplies this conclusion. The upper bound only needs a law at degree $A$. Constants in the two-sided order can depend on the fixed depth and cap multiplier, and the onset also depends on the supply and degree slack.

The ratio of these optima at consecutive depths is of order

```math
\frac{G_{h+1}}{G_h}\asymp
\begin{cases}
1,&1\le q\le b_h,\\[0pt]
2^{q-b_h}/\sqrt{1+q-b_h},& b_h\lt q\le b_{h+1},\\[0pt]
A\ell\sqrt{(1+q-b_{h+1})/(1+q-b_h)},&q\gt b_{h+1}.
\end{cases}\qquad (16)
```

This follows by division using $`2^{b_h}\le M_h\lt2^{b_h+1}`$. The ratio is bounded for bounded excess over $`b_h`$, diverges when $`q-b_h\to\infty`$, and is of order $`\ell`$ at $`q=\lfloor\ell\rfloor`$. At $`q=0`$ the two clipped optima are both zero. The upper and lower proofs also work at $`h=2`$, where only the bottom simplification precedes the suffix mask and there are no intermediate fan-ins between bottom and root. Thus (16) includes the comparison of depths two and three.

## All positive continuations

For the rest of the note take $`q\ge1`$ eventually and allow any **one** polynomial degree in each existence assertion. Use $`G_h^0`$ for the expression above at $`A=1`$. This is a normalization only. For each other fixed $A$, $`b_h`$ shifts by $`O_{A,h}(1)`$ and $`G_h=\Theta_{A,h}(G_h^0)`$ uniformly by the two cases, including a cap between the two crossover points.

Let $`\mathcal W(\alpha)`$ mean that at every large native order there are exact positive answers on all intervals of some common width $`d_N=\Omega(\ell^\alpha)`$ at a fixed polynomial degree. The answers can vary with the interval. For every fixed $`\alpha\ge0`$,

```math
\mathcal W(\alpha)\quad\Longleftrightarrow\quad
\text{there are depth-}h\text{ laws with }
N\gamma_N=\Omega(G_h^0\ell^\alpha).
\qquad (17)
```

No ordinary-size assumption is needed in (17). From left to right, trim the width to $`\min(d_N,\lceil\ell^\alpha\rceil)`$ and apply (12). Each shorter interval can be extended inside the cube before clipping. For positive $`\alpha`$ the reverse follows from [the transfer (8)](boundary.md#the-two-conclusions) with $`V=(2v)^{1/\beta}`$ for each desired target order $v$. Indeed the hypothesis gives $`\gamma_N\ge1/N`$ eventually and the two logarithms are within fixed factors. Crucially **the same source-order cap occurs in the premise and the denominator**. No regularity of $`q(N)`$ is required.

At $`\alpha=0`$ a small absolute constant in the advantage could give $`\gamma_N\lt1/N`$ when $q$ is bounded. In this case assume $`\gamma_N\ge c_*/N`$ for some fixed $`c_*\gt0`$, as the premise guarantees. Every additive error in the proof of (8) is $`o(1/N)`$ and the sampling cost remains polynomial. Thus (8) applies with this lower cutoff too, giving at least width one. This explains the endpoint without rounding an advantage up to $`1/N`$.

The same proof gives the equivalence between $`N\gamma_N/G_h^0\to\infty`$ and $`d_N\to\infty`$ at every start, trimming to $`\min(d_N,\lfloor\ell\rfloor)`$ in the construction. Infinitely many zero caps forbid a positive inverse-polynomial guarantee at all orders by [the separate zero-cap test](boundary.md#exactly-zero-nots). A conclusion from (8) on a subsequence alone need not cover every target order.

## A finite ceiling without the sparse premise

A classical clique bound suffices here. Use the particular case of [Alon and Boppana, Theorem 3.9, 1987, p. 12](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=12). For every large $m$ there is a threshold $`2\le k_m\le m`$ at which the monotone Boolean circuit size for clique on $m$ vertices is at least $`\exp(\Omega((m/\log m)^{1/3}))`$. We use only this consequence, with binary gates. This is an established external input. It is not needed for (16) or (17).

Suppose every start has an answer of width $`d\le N+1`$ at size $`N^B`$ with $B$ fixed. Put $`m=\min(\lfloor\sqrt d\rfloor,\lfloor V/4\rfloor)`$. For large $m$, put an unrestricted graph on $m$ vertices next to a forced clique of size $`\lceil V/2\rceil-k_m`$, joining the two completely and isolating everyone else. The target bit is exactly the smaller clique test. All completions have weights within a range of $`\binom m2+1\le d`$ consecutive integers. Extend it to any containing $d$-weight interval in the original cube. This uses the **every-start** supply, with no centrality requirement for the band. One such positive circuit with constants substituted gives the smaller test.

Since $`m=\Theta(\sqrt d)`$ when $d$ grows, the lower bound implies $`m/\log m=O_B(\ell^3)`$ and hence $`m=O_B(\ell^3\log\ell)`$ by monotonicity of $`m/\log m`$ for large $m$. Thus

```math
d=O_B(\ell^6(\log\ell)^2). \qquad (18)
```

This loose finite ceiling is sufficient. The [sparse matching premise in the native layer argument](../sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8` gives $`d=O_B(\ell)`$ by taking a central subinterval. Correspondingly (8) at $`v=\lfloor V^\beta/2\rfloor`$ gives $`N\gamma_N=O(1+F\ell)`$ under that premise. Without it (18) gives $`N\gamma_N=O(1+F\ell^6(\log\ell)^2)`$. In both applications take the largest width allowed in (8). The ceiling rules out reaching the whole smaller cube, and $`N\gamma_N\lt1`$ needs no argument.

## A strict hierarchy of guaranteed rates

Assume now **ordinary polynomial HC size** at all sufficiently large orders. Define

```math
\mu=\sup\{\alpha\ge0:\mathcal W(\alpha)\}.
```

Known-weight complementation gives $`\mathcal W(0)`$, while (18) gives $`0\le\mu\le6`$. Under the separate sparse premise $`\mu\le1`$. The value, endpoint attainment and even the possibility of growth slower than every positive power when $`\mu=0`$ are left open.

If a positive cap schedule gives $`G_h^0=\ell^{g_h+o(1)}`$ for a constant $`g_h`$, the supremum over exponents $e$ for which some such law guarantees $`N\gamma_N=\Omega(\ell^e)`$ is exactly

```math
g_h+\mu . \qquad (19)
```

Indeed each available width exponent gives rates up to arbitrarily small losses by (17). For $`e\gt g_h+\mu`$, choose $`\alpha`$ strictly between $`\mu`$ and $`e-g_h`$. A law at $e$ would force $`\mathcal W(\alpha)`$, impossible. This compares existence at a single fixed polynomial degree for each claimed rate, without assuming a common degree over a sequence approaching the supremum.

For example, at $`q=\lfloor c\log_2\ell\rfloor`$ with fixed $`c\gt0`$, $`g_h=\min(c,h-1)`$. At $`q=\lfloor\ell\rfloor`$ we have $`g_h=h-1/2`$. Thus at this last cap **each further level raises the supremum of the exponent by exactly one**, including when the shallower law has arbitrary positive continuations. When the ratio in (16) grows only subpolynomially in $`\ell`$, (19) alone gives no separation of the actual unrestricted rates.

There is a discrete separation at the logarithmic cap that avoids any assumption about attaining $`\mu`$. Let $i$ be the largest nonnegative integer with $`\mathcal W(i)`$. The same $`i\in\{0,\ldots,6\}`$ works for all depths. For each fixed $`h\ge2`$, a law at depth $`h+1`$ with clips of width $`O(\ell^i)`$ guarantees

```math
N\gamma_N=\Omega(\ell^{h+1/2+i}).
```

A law at depth $h$ achieving this rate with **any** fixed polynomial degree and arbitrary positive continuation would imply $`\mathcal W(i+1)`$ by (17). This contradicts the choice of $i$. The separation asserts a rate on all sufficiently large orders. It does not exclude a shallower strategy doing better on particular lengths. Under the sparse premise $i$ is zero or one, with the second case requiring a logarithmic band supply. The proof does not determine which integer is attained. Ordinary size alone has not furnished that wider supply.

## Finite controls

[hierarchy.py](hierarchy.py) checks 212,850 interval placements, 8,608 exact small-graph witness counts with the forced vertices, and 9,548, 2,387 and 12,397 squared-rate comparisons in the three ranges of (16). The last check uses powers of two for the logarithm and degree so the crossover is integral, omitting the cross term of a squared sum within a factor two. The all-orders implications and supremum argument are hand proofs.
