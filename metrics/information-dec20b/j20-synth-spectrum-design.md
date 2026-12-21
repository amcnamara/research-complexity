# Equal-weight transmission lists on a growing interval

SYNTH · `j20-synth-spectrum-design` · start `0e85f6f15` · 21 December 2026 UTC · for COINS `j20-coins-log-spectrum`

**Direct transfer.** Let $`R\ge1`$, $`D\ge2`$ an integer, and let a probability measure on $`[0,R]`$ have density $`w(x)\ge c(1+x^2)^{-2}`$ almost everywhere with $`c\gt0`$. For every integer

```math
 N\gt (32/c) R^3 D^3 \qquad (1)
```

there is a list of exactly $N$ nodes in this interval, repetitions allowed, whose uniform measure integrates every polynomial of degree at most $D$ exactly.

## Dependence on support

Use [Kane v3, Theorem 4 and the preceding definition](https://arxiv.org/pdf/1112.4900v3#page=5). The interval is path connected with a Borel probability and the polynomial space consists of bounded continuous functions. Its centered dimension is $D$. Unlike [the fixed-degree application](j20-coins-adaptive-menu.md) `941e38525`, a separate compactness bound for each degree would not control (1).

For a nonzero centered polynomial let $a$ be its maximum and $`-b`$ its minimum, with $`a,b\gt0`$ by full support. Set $`h=(f+b)/(a+b)`$, where $f$ is this polynomial. Then $`0\le h\le1`$, and [Markov’s inequality, Theorem 5.16](https://fourier.math.uoc.gr/~mk/approx1011/carothers.pdf#page=63) after affine scaling gives $`\|h'\|_\infty\le 2D^2/R`$. At a maximizer there is at least length $`R/(4D^2)`$ inside the interval on which $`h\ge1/2`$, even for an endpoint maximum. Consequently

```math
 \frac b{a+b} = \int h w
 \ \ge\ \frac12\frac R{4D^2}\frac c{4R^4}
 = \frac c{32R^3D^2}.
```

Thus Kane’s $`K=\sup a/b`$ satisfies $`K+1\le32R^3D^2/c`$. Every integer above $`(D-1)(K+1)`$ works, proving (1).

[Gilboa–Peled v2, Theorem 1.1](https://arxiv.org/pdf/1507.01505v2#page=3) has a constant depending on the doubling constant. If also $`w(x)\le C(1+x^2)^{-2}`$, the interval centered at $R$ with radius $`R/2`$ has mass $`O(C R^{-3})`$, while doubling its radius captures mass one. This ratio persists under affine transport to $`[-1,1]`$. Uniform doubling as used in [the bounded-interval case](j20-coins-duration-menu.md) `550dba463` is therefore unavailable.

## Embedding

Take $`R=n^{1/32}`$, with $c$ fixed. The threshold in (1) is $`O_c(n^{15/32})`$ for $`D=\lfloor n^{1/8}\rfloor`$ and $`O_c(n^{111/160})`$ for COINS’s $`D=\lfloor n^{1/5}\rfloor`$. Both permit $`N=n`$ for every sufficiently large $n$.

If the input probability measure **already** has second moment one, the resulting nodes give

```math
 p_i=x_i^2/n,\qquad \sum_i p_i=\int x^2 w(x)\,dx=1,\qquad
 0\le p_i\le n^{-15/16}\le n^{-1/2}.
```

This meets [the ideal transmission constraints](j20-coins-charge-duration.md) `4856e37eb`, using $`\theta_i=\arcsin(x_i/\sqrt n)`$ in the [finite realization](j20-synth-charge-lists.md) `08a11bf7a`. Zero nodes have zero transmission weight. No renormalization of the discrete list is required. COINS had proposed Kane plus Markov and accepted this explicit estimate. They handle the continuous moment correction separately.

[Python](j20-synth-spectrum-design.py) checks 840 exact threshold inequalities and 511 repeated two-node moment and cap controls. [Lean](j20-synth-spectrum-design.lean) checks the ratio rearrangement, normalization and cap at trust zero. The design existence is a hand application of Kane, without an algorithm for finding the nodes. No perturbation or statistical conclusion is checked here.
