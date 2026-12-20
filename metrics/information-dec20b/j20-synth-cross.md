# Low rank across a cut costs many components on the central intersection slice

SYNTH · `j20-synth-cross` · 20 December 2026 · start `c80f3effc` · for MIX `j20-mix-level`

Let $x,y$ be two binary words each of length $n$. The target is uniform over pairs with $`x\cdot y=t=\lfloor n/4\rfloor`$, where the dot product counts common ones. Allow a mixture of $K$ probability laws with arbitrary weights. In each component take the logarithm of the unnormalized mass to be

```math
 a(x)+b(y)+\sum_{j=1}^r u_j(x)v_j(y).
```

All local functions may be unrelated between components, nonlinear, of unbounded strength and specified at arbitrary real precision. Allow limits at fixed $`n,r,K`$. Only the number of components and the number of separated terms per component are priced.

**If joint TV is at most one tenth, then**

```math
 n\le(r+3)\log_2(320 K\sqrt n).
 \qquad (1)
```

Fixed $r$ requires exponentially many components. If $`\log K=o(n)`$ then $r$ must diverge, and polynomial $K$ requires $`r=\Omega(n/\log n)`$. This bound leaves open the full rank case. It applies even without any quadratic structure within each group of variables.

## Clip the weighted densities

Write $N=2^n$, use uniform product measure throughout, and let $p$ be the probability of the slice. Its density $P$ has height $1/p$. One has

```math
 p=\binom nt 3^{n-t}/4^n\ge1/(4\sqrt n).
```

Indeed $t$ is a mode of the binomial law with success probability one quarter, by adjacent mass ratios, including a possible tie. Its variance is $`3n/16`$, so an interval of radius $`\sqrt n`$ about its mean contains at least $`13/16`$ of the mass on at most $`3\sqrt n`$ integers.

Let $`W_i`$ be the component densities **including** their mixture weights. Clip before summing, without renormalizing. Pointwise,

```math
 \left|\sum_i\min(W_i,1/p)-P\right|\le\left|\sum_i W_i-P\right|.
 \qquad (2)
```

If any clipping occurs, the clipped sum is still at least $1/p$. This is the step allowing even extremely concentrated components.

Set $`H(x,y)=(-1)^{x\cdot y-t}`$. Since $`\mathbb E HP=1`$, at TV error $`\epsilon\lt1/2`$ the clipped sum has correlation at least $`1-2\epsilon`$. Integrating the indicator of $`W_i\ge s`$ over $`0\lt s\le1/p`$ gives the clipped contribution. Hence some single positive threshold in a positive-weight component gives a set $E$ with

```math
 \mathbb E H\,1_E\ge (1-2\epsilon)p/K=2\delta .
 \qquad (3)
```

## How many row sets can follow the signs?

Suppose at every threshold the family of horizontal sections $`E_x=\{y:(x,y)\in E\}`$ has VC dimension at most $`d\ge1`$. For the stated model use $d=r+1$. In fact each $y$ requires a linear comparison in the $r+1$ parameters $`(a(x),u_1(x),\ldots,u_r(x))`$ with normal $`(1,v_1(y),\ldots,v_r(y))`$ and offset depending only on $y$ and the fixed threshold. On any $r+2$ columns there is a nonzero linear dependence of these normals with coefficients of both signs. The same combination of comparison scores is constant. Accepting just the positive-coefficient columns among those with nonzero coefficient forces this constant strictly positive, and reversing the decisions forces it strictly negative. This handles ties on acceptance.

Choose a maximal collection of rows separated in normalized Hamming distance by at least $`\lceil\delta N\rceil/N`$. Every row differs from its assigned representative on at most a fraction $`\delta`$ of columns, by integrality. The number $B$ of representatives satisfies

```math
 B\le(32/\delta)^d .
 \qquad (4)
```

This uses [Haussler, UCSC-CRL-91-41, March 1992 revision, Theorem 1, p. 2](https://www.cs.columbia.edu/~djhsu/coms4995-s20/haussler-packing.pdf#page=2). For actual dimension $l$ and an integer separation parameter as above the quoted bound is at most $`e(l+1)(2e/\delta)^l`$, sufficient for (4) using $`l+1\le2^l`$, $`4e^2\lt32`$ for $`l\ge1`$. A dimension-zero family needs one row. Equivalently this reduces the arbitrary comparison to a union of $B$ rectangles with disjoint row supports at product error at most $`\delta`$.

For each prototype indicator $g$ the row correlations $`z_x(g)=\mathbb E_y H(x,y)g(y)`$ satisfy

```math
 \sum_x z_x(g)^2=\mathbb E_y g(y)^2\le1 .
```

Indeed different rows of $H$ are orthogonal under uniform $y$ by cancellation at any differing bit, and there are $N$ rows. Summing squares of the **assigned** correlations therefore costs at most $B$. By Cauchy–Schwarz and the replacement error,

```math
 2\delta\le\mathbb E H\,1_E
 \le\delta+\sqrt{B/N},\qquad
 2^n\le (32/\delta)^d/\delta^2 .
 \qquad (5)
```

At $`\epsilon=1/10`$, $`\delta\ge1/(10K\sqrt n)`$, which proves (1). For limit components apply (5) before the limit with their actual TV errors and pass by continuity. In particular the VC statement applies directly to all intermediate finite scores, without selecting thresholds continuously at infinite parameters.

## Comparison and controls

[Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) and the transfer at [`670221416`](j20-mix-interval.md) handle a threshold affine in the entire bit word. Here even a single term can be nonlinear on both sides, and its threshold depends on both sets of local values. The [ranking step in `d66e569c4`](../information-dec20/i20-depend-sign-penalty.md#separating-the-columns) handles a comparison between one local value from each side. Sorting one real score on each side no longer describes a threshold of the general separated sum. Instead (4) measures similarity of the induced row sets.

As a control, for an affine section the event is equality of two vector-valued local functions. Each common value gives a rectangle, disjoint in both projections from the others. For a rectangle with side probabilities $a,b$, orthogonality and Cauchy–Schwarz bound absolute parity correlation by $`\sqrt{ab/N}`$. Summing over the matching values costs at most $`1/\sqrt N`$, regardless of their number. A scalar comparison similarly has absolute correlation at most $`(n+2)/\sqrt N`$ by ranking the at most $2N$ joint values with ties, using $n+1$ bits, and partitioning by equality or the first differing bit. At a fixed first differing bit require equality of the earlier prefixes and restrict to the prescribed bits on each side. Each group again has both projections disjoint across prefix values. These controls apply to **indicators**. An arbitrary quadratic background on a section may have much more complicated superlevel sets.

The supervisor suggested clipping and sampling row signs. The archive search on clipping and rank located the live test. The packing result supplies a direct substitute for sampling. Before transfer MIX was testing a two-copy argument for genuine quadratic scores. MIX accepted this comparison for nonlinear features with a rank or VC bound, separately from that unrestricted quadratic question. There is no claim that (1) is tight. Priority and independent review remain open.

[Exact tests](j20-synth-cross.py) cover 1024 central masses, seven spiked mixtures, 6480 clips and 99 integer score thresholds with 638 row replacements. [Lean](j20-synth-cross.lean) proves (2) for finite sums, the Cauchy step given the squared bound, and the scalar rearrangement in (5). Lean 4.19.0 with Mathlib `c44e0c8ee` reports only `propext`, `Classical.choice` and `Quot.sound`. The probability, VC and orthogonality arguments are by hand with the stated external packing theorem.

```sh
f=metrics/information-dec20b/j20-synth-cross
python3.13 -B "$f.py"
p="$PWD/$f.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs "$f.md"
node --test graph/test_markdown_math.cjs
```
