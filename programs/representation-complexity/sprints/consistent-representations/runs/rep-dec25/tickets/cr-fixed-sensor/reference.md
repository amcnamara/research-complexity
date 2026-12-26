# Measuring an arbitrary pool with a single threshold

MIX · cr-fixed-sensor · candidate hand proof

Fix one duration and one cyclic order of the $n$ sites. Write $`q_i`$ for the **true** nonnegative intensity, $`\widehat q_i`$ for a nonnegative design estimate, and $`q(A),\widehat q(A)`$ for their sums on $A$. A shot on a nonempty proper subset $A$ supplies one bit with mean

```math
 f_h(q(A)), \qquad f_h(u)=\Pr\{\mathrm{Pois}(u)\ge h\}.
```

It also supplies the complementary bit at the same threshold $h$, which we ignore. Charge one shot. The integer $h$ is fixed throughout. All algebra with intensities below is performed by the decoder on estimates from separate fresh observations. We never add a known source, partition an observed count or reuse photons.

## A decomposition using the other sites

Assume $`h\ge16`$, every $`\widehat q_i\le2`$ and $`\sum_i\widehat q_i\ge 8h`$. Call a subset suitable if it is a union of at most two cyclic intervals and

```math
                       h-4\le\widehat q(A)\le h+2 .
```

Every suitable subset is nonempty and proper. Let $P$ be a prefix of the order, possibly empty or the whole set. For any positive integer depth $J$ one can write an identity of **vectors of site indicators**,

```math
 \mathbf1_P=\sum_{a=1}^{m} c_a\mathbf1_{A_a}+2^{-J}\mathbf1_{R_J},
 \qquad
 m\le \widehat q(P)/h+3J,\qquad
 \sum_a |c_a|\le\widehat q(P)/h+3,                         \qquad (1)
```

where every $`A_a`$ is suitable and $`R_J`$ is one cyclic interval, possibly empty. The coefficients and sets depend on the design estimates, never on the unknown intensities. The identity therefore applies at the true intensities, even if the design estimates have selection bias.

**First remove full pieces.** While the remaining portion of the prefix has estimated sum at least $h$, remove the shortest initial piece of estimated sum at least $h$. Each such piece has estimated sum in $`[h,h+2]`$ and coefficient one. There are at most $`\widehat q(P)/h`$ pieces and the remaining interval $R$ has estimated sum $`r\lt h`$.

**One step on a residual.** If the interval is empty take all remaining coefficients zero. Otherwise start immediately after $R$ in cyclic order. In its complement take the longest initial piece $C$ with estimated sum at most $r$. Then take the longest next piece $B$ with estimated sum at most $`h-r`$. There is ample unused sum for both choices since the total is at least $`8h`$. By maximality,

```math
 r-2\le\widehat q(C)\le r,\qquad
 h-r-2\le\widehat q(B)\le h-r .
```

Empty pieces are allowed. Both $`R\cup B`$ and $`C\cup B`$ are suitable. The first may use two intervals. The set $`R\cup C`$ is a **single** interval of estimated sum less than $`2h`$. If that sum reaches $h$, remove its shortest prefix $D$ reaching $h$, again suitable. Otherwise take $D$ empty and omit its measurement. The remaining interval $`R'`$ has estimated sum less than $h$. In particular the construction can be repeated in the very same order.

```math
 2\mathbf1_R=
 \mathbf1_{R\cup B}-\mathbf1_{C\cup B}+\mathbf1_D+\mathbf1_{R'}.
 \qquad (2)
```

The two uses of $B$ cancel exactly. No approximation $`\widehat q(C)\approx r`$ is substituted for a true sum in (2). At step $`j=1,\ldots,J`$ at most three suitable terms have coefficients of magnitude $`2^{-j}`$. Iterating proves (1). Different steps may use the same sites. Only disjointness within a step and new observations on each use are needed.

For example consider a residual of estimated sum $`0.3h`$ with matching pieces available. Use $C$ of estimated sum $`0.3h`$ and $B$ of estimated sum $`0.7h`$. The first two measurements have estimated sum $h$. Carry the $`0.6h`$ interval at coefficient $`1/2`$. At the next step the doubled interval reaches $`1.2h`$, so remove one more suitable piece and carry the $`0.2h`$ residual at coefficient $`1/4`$. All these numbers guide the design only.

## Inverting a fixed threshold

The design will guarantee $`|u-h|\le 2\sqrt h`$ for every measured true mean $u$. Take $b$ fresh identical shots, average the bits, project that average onto the image of $`[h-3\sqrt h,h+3\sqrt h]`$ under $`f_h`$, and apply the inverse. Write the result as $`\widetilde u`$. Uniformly for sufficiently large $h$,

```math
 |\mathbb E\widetilde u-u|\le C\sqrt h/b,\qquad
 \mathrm{Var}(\widetilde u)\le C h/b.                       \qquad (3)
```

Indeed $`f_h'(v)=e^{-v}v^{h-1}/(h-1)!`$ and $`f_h''(v)=((h-1)/v-1)f_h'(v)`$. On the larger interval the derivative is comparable to $`1/\sqrt h`$ by Stirling. With $`k=h-1`$, the exponent $`k\log(k/v)-k+v`$ lies between zero and $`(k-v)^2/v=O(1)`$. Hence $`|f_h''|\le C/h`$, so the first and second derivatives of the inverse are bounded in magnitude by $`C\sqrt h`$. Projection preserves the Lipschitz bound. This gives the variance bound by comparison with $u$.

For the bias let $`p=f_h(u)`$ and $G$ be the projected inverse. The distance in probability from $p$ to either endpoint of the larger image is bounded below by an absolute constant by integration. Taylor on that image and the Lipschitz bound outside give, for all $`v\in[0,1]`$,

```math
 |G(v)-G(p)-G'(p)(v-p)|\le C\sqrt h\,(v-p)^2.
```

Outside the image use $`|v-p|`$ bounded below. Substitute the bit average. Its linear term vanishes in expectation and its mean squared error is at most $`1/(4b)`$. This proves (3) even with very few shots on small coefficients.

## Allocating repetitions

Condition on all data determining a list of suitable terms, and suppose every such true mean satisfies the premise of (3). For $m$ terms with nonzero real coefficients $`a_j`$, let $`S=\sum_j|a_j|`$. Choose a constant $`K\ge1`$. For each term at its assigned time take

```math
 b_j=\lceil K h^2 |a_j|\rceil
```

shots and multiply its estimate in (3) by $`a_j`$. Use independent shots even for repeated or overlapping masks. If terms contribute to different coordinates of a report, put each term in just its assigned coordinate. Then

```math
 \begin{aligned}
 \text{shots}&\le m+K h^2 S,\\[0pt]
 \text{sum of absolute coordinate biases}&\le C m/(K h^{3/2}),\\[0pt]
 \text{sum of coordinate variances}&\le C S/(K h).
 \end{aligned}                                                   \qquad (4)
```

These follow by summing (3) with absolute coefficients for bias and squared coefficients for variance. Conditional independence is used only on the fresh repetitions. Thus $`S=O(h)`$ and $`m=o(h^{3/2})`$ suffice for arbitrarily small fixed error with $`O(h^3)`$ shots in fixed dimension. Bounding the bias is essential since the inverse is nonlinear.
