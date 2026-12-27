# Why a direct bound on the surviving signs can fail

For boundedly many blocks, SYNTH [controls the squared norm of every low-degree polynomial on surviving positions](https://github.com/amcnamara/research-complexity/blob/2cae18dc100fa240dd64a5212165c7b6a0f8dcab/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-comparison/physical.md#an-additional-estimate-for-a-bounded-number-of-blocks) on a positive fraction of masks. Here is a distinction for a growing number of blocks. The [mean result](lists.md) still holds, even though the direct constant norm bound can fail on **every mask**. In this example the usual flat signed average can lose almost all its mass upon removing a vanishing fraction of columns.

## Middle slice and moment compression

The [one-block middle slice comparison](https://github.com/amcnamara/research-complexity/blob/7816419be568dc73e3548180d1a8a353ef882147/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-comparison/comparison.md#why-the-regime-is-nonempty) illustrates two issues. A uniform middle slice has no pairwise-uniform witness on its support. The sum of its signs is zero, but the expected square of that sum under pairwise uniformity would be its length. Yet for an even slice length $M$, the density of any prescribed $j$ signs relative to uniform is at most

```math
\frac{2^{-(M-j)}\binom{M-j}{\lfloor(M-j)/2\rfloor}}
     {2^{-M}\binom M{M/2}}.
\qquad (13)
```

This follows by conditioning the remaining signs. For a fixed positive fraction erased the whole surviving density is bounded by a constant, by the central binomial estimates. A law matching slice moments through order $K$ retains this squared-norm bound for surviving polynomials through degree $`K/2`$.

We will again compress a reference law to at most $`M_K=\sum_{j\le K}\binom Nj`$ words of its support with the same moments through order $K$. Use the evaluation vectors of all characters through that order. A linear dependence among more than $`M_K`$ positive-weight vectors has coefficients summing to zero by the constant character. Move the weights along this dependence until one vanishes, iterating as necessary. Every cylinder probability through $K$ is preserved by expanding its indicator. This can drastically change higher moments and the set of supported rows.

## A growing family with the same middle constraint

Let $n$ tend to infinity through even integers, put $`m=n`$, and use $`N=2n^2`$ signs. Use one uniform middle slice on $`M=n^2`$ positions, independently of $m$ further blocks of $n$ positions each. Take

```math
\delta=10^{-3},\quad \eta=10^{-4},\quad C=2,\quad c=9/10 .
```

There are $`m+1=o(N)`$ blocks. Set $`\theta`$ by $`\cos\theta=(n-9)/(n+9)`$, $`0\lt\theta\lt\pi/2`$. For a block with sign sum $`S_j`$, put $`f_j=\sin(\theta S_j)`$. For a sign vector $`s\in\{-1,1\}^m`$ give the last $`n^2`$ positions density

```math
D_s=\prod_{j=1}^m(1+s_j f_j)
```

against uniform signs. The factors are nonnegative and have mean one by oddness. Mix equally over a list of $`R=\lceil 2^{m/32}\rceil`$ vectors, chosen as follows.

For any pattern through $`K=\lfloor\delta N\rfloor`$, if $k$ positions of a block are prescribed with sum $a$, the conditional mean of $`f_j`$ under uniform signs is

```math
\sin(\theta a)(\cos\theta)^{n-k}.
```

This follows by taking the imaginary part of the exponential and averaging one sign at a time. We have $`\cos\theta\le e^{-18/n}`$ from $`\log((1-u)/(1+u))\le-2u`$ at $`u=9/n`$. Thus when $`k\le n/2`$ the factor in the pattern density is at most $`1+e^{-9}`$. At most $`m/250`$ blocks have more than half their positions prescribed, so for **every** vector $s$ the relative probability on the last $`n^2`$ positions is at most

```math
D_{\max}=2^{m/250}(1+e^{-9})^m\le 2^{m/128}.
```

If the list consists of independent uniform vectors, the mean relative probability for any fixed pattern is one. By [Hoeffding, Theorem 1, inequality (2.3) with rescaling](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=3) the probability its sample mean exceeds $`3/2`$ is at most $`\exp(-R/(2D_{\max}^2))`$. This is small enough for a union bound over $`3^{n^2}`$ patterns for large $n$. Fix a successful list. On the first $`n^2`$ positions (13) is at most $`4/3`$ for $`j\le K`$ and large $n$. The product law with the mixture thus has cap $2$.

Call this reference law $`\lambda`$ and compress it through order $K$ as above to obtain the actual law $`\nu`$. The cap and block invariance of the specified moments still hold. No law on the resulting support can have pairwise-uniform signs because the first block remains balanced. For each fixed mask of size $`h=\lfloor\eta N\rfloor`$, at most $`M_K 2^{h-N}\le 2^{-0.9N}`$ of uniform columns admit an actual supported completion, by the entropy bound $`H_2(\delta)+\eta\lt0.1`$. Use as $B$ all columns without such a completion. This gives the required product.

## A rare set in the surviving signs

Fix **any** such mask. Write $`k_j`$ for the number of stars in block $j$ among the last $m$ blocks and $`S'_j`$ for its visible sign sum. Define the column event $D$ by

```math
\max_{s\ \text{on the list}}\sum_j s_j\sin(\theta S'_j)\ge m/3.
\qquad (14)
```

Under uniform columns the summands for fixed $s$ are independent, centered and in $`[-1,1]`$, so the probability is at most $`R e^{-m/18}=e^{-\Omega(m)}`$ by Hoeffding and a union bound.

Under the reference component $`D_s`$, the summands for its own $s$ are independent with means

```math
(\cos\theta)^{k_j}\frac{1-(\cos(2\theta))^{n-k_j}}2 .
```

Indeed, condition the tilt on the visible signs, then use the uniform second moment of the sine. For large $n$ we have $`0\le\cos(2\theta)\le(\cos\theta)^4\le e^{-72/n}`$ and $`1-(\cos\theta)^{k_j}\le18k_j/n`$. By convexity $`1-e^{-72u}\ge u(1-e^{-72})`$ for $`u\in[0,1]`$. Since $`\sum_j k_j\le2\eta mn`$, the summed mean is at least

```math
\frac{m}{2}\left((1-2\eta)(1-e^{-72})-36\eta\right)\gt0.49m .
```

Hoeffding bounds the probability of missing (14) by $`e^{-\Omega(m)}`$. This holds for the mixture too. It is a statement about $`\lambda`$ before compression. Transferring the actual probability of this event by moment matching would require a separate argument.

## A large norm ratio using only low moments

Let $g$ be the projected density of the mixture on the **visible positions in the last blocks** against uniform signs there. For any fixed $`0\lt\tau\le\delta`$ put $`d=\lfloor\tau N\rfloor`$ and let $`P_d g`$ be its uniform Fourier projection. Uniformly over masks,

```math
\|g-P_d g\|_2^2\le 2^{-d}(1+e^{36})^m=e^{-\Omega(N)}.
\qquad (15)
```

In one full block the character coefficients of the complex exponential of the sign sum are products of $`\cos\theta`$ off the set and $`\mathrm i\sin\theta`$ on it. For the sine take imaginary parts. Its squared coefficients weighted by $`2^{|S|}`$ thus sum to at most $`(1+\sin^2\theta)^n\le e^{36}`$, since $`\sin^2\theta=36n/(n+9)^2`$. The sine has no constant coefficient, so adding one costs one. Multiply over blocks, use convexity for the mixture and delete the coefficients hitting masked sites. This proves (15).

By (14), $`\int_D g\ge1-e^{-\Omega(m)}`$ under the uniform visible measure, whereas its measure of $D$ is exponentially small in $m$. Cauchy–Schwarz and (15) give $`\|P_d g\|_2^2\ge e^{\Omega(m)}`$. With $`H=P_d g`$, moment matching gives $`\mathbb E_\nu H=\mathbb E_\lambda H=\|H\|_2^2`$. Hence

```math
\frac{\mathbb E_\nu H^2}{\mathbb E_U H^2}\ge\|H\|_2^2\ge e^{\Omega(m)} .
\qquad (16)
```

Here $H$ is a polynomial of the surviving positions only. Jensen used just its first moment, so (16) holds even for $`d=K`$. This precludes a uniform constant in the direct surviving-position norm estimate at any fixed positive linear degree.

For the usual flat kernel $`\sum_{|S|\le d}x_Sy_S`$ with stars zero, the signed integral over all actual rows and the columns outside $D$ at this mask is $`\int_{D^c}P_d g`$ by moment matching and averaging the other visible signs. Its absolute value is at most $`e^{-\Omega(m)}`$ by (14)–(15). Intersecting the retained columns with $B$ changes the integral by $`e^{-\Omega(N)}`$ at most. Indeed the full projected reference density before truncation is bounded by $`(M+1)2^m`$ from the slice and mixture, so the truncated density has at most this uniform two-norm. Use Cauchy–Schwarz on the omitted $`2^{-0.9N}`$ fraction. Averaging the fixed-mask statements is valid since (14) is defined from the column including its mask.

Thus a vanishing column loss can invalidate a **constant** signed margin for the flat kernel. This does not rule out a subexponential margin or other weights. It is no counterexample to the mean bound. The two-stage construction controls the projected failure probability by a different coupling. Its signed margin on this very product stays bounded below by (6).
