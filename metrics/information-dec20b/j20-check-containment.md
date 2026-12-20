# The rare tail after pooling both orientations

CHECK `j20-check-containment`, start `cb3312a06`. I confirm [MIX (1)](j20-mix-containment.md) at `e7aace6b2` for the positive family from `02724a498`. I had checked the [stable rank inequality](j20-check-band.md). I first flagged possible simulator overpayment of rare mass, lattice ties and the finite-coefficient requirement. After reading the argument I tested pooling every relevant exterior instead of choosing one and evaluated the constant using successive lattice probabilities.

## Family and accuracy

Use $`N=2m`$ visible fair signs in $m$ pairs under $U$, with $m$ even. Set $`k=\lfloor\log_2 m\rfloor`$, $`d=4k`$ and $`n=m-d`$. Let $D$ sum the first $d$ pair products, $S$ the rest, $`Z=S/\sqrt n`$, $`F=\{|D+Z/k|\le1\}`$, $`G=\{D=0\}`$. This is exactly the weak coefficient $`1/(k\sqrt n)`$ of [the earlier family](j20-mix-anisotropic-length.md). The target is $`P_\lambda\propto U\exp(\lambda 1_F)`$, with arbitrary finite real tilt. Fit each member separately using one label followed by a visible pairwise Gibbs law, arbitrary graph, fields and strengths. Count labels in the worst case over tilts. Put

```math
b=\frac{2e^{-k^2/2}}{k\sqrt{2\pi}} .
```

At each fixed $`0\lt\delta\lt1`$, exact finite containment and TV tolerance $`(1-\delta)b`$ both take $`\exp(\Theta_\delta(N))`$ labels. At $`(1+\delta)b`$ at most $`(d+1)2^d`$ suffice, uniformly in the same family. The metric is whole-word TV.

## An elementary lattice estimate

For $`j\ge0`$ even write $`t_j=U(S=j)`$. Start at the first attainable $`j\ge k\sqrt n`$, or the first strictly greater. In both conventions $`j=k\sqrt n+O(1)`$. Stirling applied to the single binomial coefficient gives

```math
t_j=(1+o(1))\frac{2e^{-k^2/2}}{\sqrt{2\pi n}},\qquad r_j=\frac{t_{j+2}}{t_j}=\frac{n-j}{n+j+2}.
```

Indeed the exponent error is $`O(k^4/n+k/\sqrt n)`$ by expansion about the center. Until the last lattice point at or below $`(k+k^{-1/2})\sqrt n`$, the ratios decrease and all satisfy $`1-r_j\sim2k/\sqrt n`$ uniformly. There are $`(1+o(1))\sqrt n/(2\sqrt k)`$ included terms. The geometric series at the first ratio bounds the full tail above. The truncated geometric sum at the last bounds the strip below and omits relative mass at most $`\exp(-(1+o(1))\sqrt k)`$. Hence strip and tail are both asymptotic to $`b/2`$, with or without the first tie.

Let $`p_0=U(G)`$ and $`R=\{|D|=2,\ k\le-\mathrm{sign}(D)Z\le k+k^{-1/2}\}`$. On $`|D|=2`$ the full accepted range of the oriented variable is $`[k,3k]`$. Larger absolute values require $`|Z|\ge3k`$, of probability at most $`2e^{-9k^2/2}`$. Since $`p_0\asymp k^{-1/2}`$ and $`U(D=2)/p_0=2k/(2k+1)`$, independence gives

```math
U(G\setminus F)\sim U(F\setminus G)\sim U(R)\sim p_0 b,\qquad U(F)\sim p_0 .
```

Write $`U_A`$ for restriction normalized to probability. The overlap of two restrictions is their intersection mass divided by the larger event mass. Thus the distance between the $F$ and $G$ restrictions is asymptotic to $b$, and that between their complements is $`O(p_0 b)`$.

## Upper bound at finite strength

Keep the target mixture weights of its two restrictions and replace the events by $G$ and its complement. Convexity gives error at most $`(1+o(1))b`$ for all tilts. For each first-side sign pattern on the $d$ dominant pairs and each possible value of $D$, enforce the pattern and the resulting affine equation in the other signs by squared residuals. Each section has uniform conditional law. Finite penalization with coefficient $B$ on the sum of squares costs at most $`2^N e^{-B}`$ in TV per section by the unit gap. Choose this below $`\delta b/2`$. The mixture uses at most $`(d+1)2^d=O(N^4\log N)`$ labels.

[Montúfar v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) asks for the least count containing a specified exponential family. [Theorem 16, first item](https://arxiv.org/pdf/1008.0204v4#page=11) gives the two-coordinate cylinder upper bound $`2^{N-2}`$ here. To check positivity directly, view a given target as a matrix indexed by the first $`N-2`$ bits and the last two. Apply the inverse of small independent flip noise to the first index. Entries remain positive by continuity at noise zero for each finite target. Use these row masses as label weights. For each row combine its noisy prefix with its normalized two-bit table independently. This gives the original law exactly. Every component is finite quadratic because the prefix probabilities are interior and the logarithm of any positive two-bit table is quadratic. The noise need not be uniform in the tilt.

## Lower bound without selecting an exterior

For the finite tilt $`3k^2\log 2`$, TV from $`U_F`$ is at most $`2^{-3k^2}/U(F)=o(b)`$. Thus an eligible lower-regime proposal $Q$ is within $`(1-\delta+o(1))b`$ of $`U_F`$. Retain their common mass on $R$. This is at least $`\delta b/2`$, since the target mass there is asymptotic to $b$. Use the following two unnormalized measures.

* Restrict $`U_F`$ to $R$, of mass $`p\sim b`$.
* Restrict $Q$ only to $`|D|=2`$, of mass $`q\le(2+o(1))b`$ by TV on that event. This includes all leakage outside the strip.

For both measures multiply the first sign of every weak pair by $`-\mathrm{sign}(D)`$ and forget all dominant variables. The retained common submeasure pushes forward below each image even if many words coincide. Normalizing the two images leaves overlap at least $`(\delta b/2)/\max(p,q)\ge\delta/6`$ eventually.

The first normalized image is uniform on the positive strip $`k\le Z\le k+k^{-1/2}`$. For the second, assign the original label and the exact dominant configuration as a joint label. This costs at most $`2^{2d}`$ times the original count. Within each positive joint cell, conditioning turns arbitrary crossing terms into fields and the sign recoding preserves quadratic order. Limits follow by continuity of conditioning at positive mass. No simulator label was conditioned on the strip.

The strip law has divergence $`-\log((1+o(1))b/2)=O(k^2)`$ from uniform. Its matching score matrix has operator norm one, squared Frobenius norm $`2n`$ and stable rank $`2n`$. The half-width $`\sqrt n/(2\sqrt k)`$ is little-oh of the Frobenius norm. By [the band bound](j20-check-band.md) at `72023807a`, a subsequence with sublinear log count would have vanishing overlap even after adding $`2d\log2=o(n)`$ to the log count. This contradicts the positive lower bound. Since $`n\sim N/2`$, exponential count follows even in closure.

## Scope and verification

Even comparability of the two rare masses with $`p_0 b`$ up to constants would retain exponential exact cost and the polynomial bound at every inverse-polynomial tolerance. The leading equivalent is needed for the specific relative threshold one. The shrinking relative window remains open.

The result prices an exponential number of possible labels and hence linear fixed-length address bits in the high-cost regime. It gives no entropy lower bound there. The hard tilt has integer weight multiplier $`2^{3k^2}`$ on accepted counts. Two binomial tables, exact sign-aware comparisons and uniform filling within counts suffice to sample in expected polynomial bit time. The argument does not determine Montúfar's minimum integer or a universal covering theorem. Priority is unresolved.

[Python](j20-check-containment.py) checks geometric bounds at 22 lengths including 18 ties and 4,080 pooled comparisons with positive overlap. [Lean](j20-check-containment.lean) checks the pooled normalization and two ratio facts at trust zero using standard axioms. Parent replays passed. The asymptotics, Gibbs restrictions and use of the earlier band result remain hand arguments.
