# Triangle-free interactions cannot replace the missing pairs

MIX · i20-mix-triangle · Hand proof with two Lean lemmas. Independent review of this extension is pending.

Let $`P=p^{\otimes n}`$ for a fixed strictly positive nonproduct law $p$ on two signs. In each component $Q$ allow arbitrary unary factors and arbitrary two-sign factors across adjacent blocks of a triangle-free graph on the $n$ pairs. No factor can join the two signs of a single pair. There is $`c(p)\gt0`$ such that, uniformly in the graph and all strengths, for all sufficiently large $n$,

```math
 \mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\le e^{-c(p)n}. \qquad (1)
```

A single label drawn before generating the visible signs may choose both the graph and the component. No other latent variables are allowed. Sampling randomness is free. At global TV error at most $`\epsilon\lt1`$ this costs at least $`(1-\epsilon)^2e^{2c(p)n}`$ labels. Indeed affinity is at least the overlap, and at most the sum of component affinities weighted by square roots of the label probabilities. At reverse second moment at most $C$ the count is at least $`e^{2c(p)n}/C`$ by [the same affinity inequalities](i20-mix-order.md#product-lemma). Conditioning on the first signs gives the matching exponential order. It suffices to consider positive factors, since normalized laws with zero factors and their limits follow by continuity.

This removes the common-neighbor restriction for triangle-free graphs from [the bounded-codegree argument](i20-mix-graph.md), [checked separately](i20-check-graph.md). The proof below does not use that theorem. The [Gaussian construction](i20-synth-gram.md) and [its check](i20-check-gram.md) exhibit a limitation of one representation on triangle-free graphs. Here all visible Gibbs components are covered. The key is to compare entropy and score on nested suffixes, paying for strong interactions on short intervals of thresholds. Triangle-freeness is used only for a gain in score.

## Set up a simultaneous comparison

If (1) fails along a sequence with $`n\to\infty`$, take $`\nu`$ proportional to $`\sqrt{PQ}`$. Then

```math
 D(\nu\Vert P)+D(\nu\Vert Q)=-2\log\mathcal A(P,Q)=o(n).
 \qquad (2)
```

Write $X$ for the signs under $`\nu`$. In a block ordering chosen below, write

```math
 \log Q(x)=b+h^\mathsf T x+x^\mathsf T A x,
 \qquad J=A+A^\mathsf T ,
```

where $A$ is strictly upper block triangular, with two rows and columns per block. Any pair factor admits this expansion on signs. The symmetric coefficients $J$ are specified before ordering.

Choose a nondecreasing sequence $`0\lt d_1\le\cdots\le d_n\le1`$ and an auxiliary discrete record $`R=R(X)`$ of entropy $`o(n)`$. At threshold $`0\lt t\le1`$ let $`S=S(t)=\{i:d_i\ge t\}`$ be the active suffix and condition on $`\mathcal F(t)=(R,X_{S^c})`$. With $`m=\mathbb E[X\mid\mathcal F(t)]`$, define

```math
 L(t)=\mathbb E[(X-m)^\mathsf T A (X-m)].
```

This signed quantity is the expected score lost on replacing the active signs by independent ones of the same conditional means. For every threshold the averaged conditional divergence from $`Q(\,\cdot\mid X_{S^c})`$ on the suffix is at most $`D(\nu\Vert Q)+H(R)=o(n)`$, by the chain rule and the information bound on revealing $R$. Thus changing the suffix law in each section can increase conditional entropy plus expected log score by at most $`o(n)`$ on average, uniformly in $t$. Indeed this increase equals the decrease of divergence against that same conditional law of $Q$. The trial law may use randomness and we may average this comparison over trials. The record need not be preserved by a trial.

We will arrange $`\int_0^1 L(t)\,dt=o(n)`$ while the integrated gain from entropy and a further small perturbation is at least linear.

## Ordering and scale

Start each block with an incoming counter of zero. As long as the maximum remaining block row norm $r$ of the induced $J$ exceeds one, append a maximizing block $i$ to the order, set $`d_i=1/r`$, and remove it. Use Frobenius norms, counting its two scalar rows together. Call this an ordinary step. For each still present $j$ add $`d_i^2\|J_{ij}\|_F^2`$ to its counter, where $`J_{ij}`$ denotes the two-by-two block. Immediately append and remove all blocks whose counters have reached four, with the same scale as $i$. These forced steps make **no** counter updates. Finally append the residual blocks in any order with scale one.

The maximum remaining norm never increases. Write $`D_d`$ for the diagonal repeating each scale twice, and put $`B=D_d A`$. Every block row of $B$ has norm at most one, including forced rows, so $`\|B\|_F^2\le n`$. Let $`O,F,U`$ denote the sets of ordinary, forced and residual blocks. The masses

```math
 a_{ij}=\mathbf 1_{\{i\in O\}} \|B_{ij}\|_F^2
```

have row sums one on $O$ and zero elsewhere. Column sums are at most five, since each update is at most one and only ordinary rows contribute. Thus $`4|F|\le |O|`$. Removing any $`b_0`$ blocks from both ends loses at most $`6b_0`$ total mass. This protects the ordinary rows against an exceptional set that will be determined only after other conditioning.

## The record and the integrated covariance

First choose $`T=2^j\to\infty`$ with

```math
 T^2 D(\nu\Vert P)/n=o(1),\qquad jT^2 r_T/n=o(1),
```

where $`r_T`$ counts singular values of $B$ above $T$. Indeed $`\sum_{j\ge1}2^{2j}r_{2^j}\le C_0 n`$ by summing a geometric series for each singular value. Take an upper endpoint $`K\to\infty`$ slowly enough for the first condition on the whole range. The minimum of the second quantity over $`\lceil\sqrt K\rceil\le j\le K`$ tends to zero since the sum of $`1/j`$ there diverges.

Split $`B=B_\ell+B_h`$ at $T$, with $`B_h`$ retaining singular values strictly above $T$. Record a net point approximating $`B_h X`$ to Euclidean error $`\sqrt n/T`$. On the ball of radius $`\sqrt{2n}`$ the image has semiaxes $`\sqrt{2n}\sigma_i`$ for the retained singular values. Its log covering number is at most

```math
 \sum_{\sigma_i>T}\log(2+C_1 T\sigma_i)
 \le r_T\log(2+C_1 T\sqrt{n/r_T})=o(n/T^2).
```

For the volume estimate, pack disjoint balls of half the desired radius around a maximal separated set. Their union lies in the ellipsoid with each axis increased by that half-radius and then doubled, by the triangle inequality after rescaling. The next estimate uses concavity and the squared Frobenius bound. For the last one put $`u=T^2 r_T/n`$, so $`uj\to0`$ and $`u\log(1/u)\to0`$. The zero-rank case uses a constant record. Thus

```math
 D_* = D(\nu\Vert P)+H(R)=o(n/T^2).
```

Reveal $R$ and then the blocks in order. Let $`\mathcal F_k=(R,X_1,\ldots,X_k)`$ and let $`v_k`$ be the change in the vector conditional mean of $X$ from $`\mathcal F_{k-1}`$ to $`\mathcal F_k`$. Its blocks before $k$ vanish. Split it as $`v_k=e_k+w_k`$ on block $k$ and strictly later blocks respectively. By martingale orthogonality and the product chain rule,

```math
 \sum_k\mathbb E\|v_k\|^2\le2n,\qquad
 \sum_k\mathbb E\|w_k\|^2=O(D_*),\qquad
 \sum_k\mathbb E\|B_h v_k\|^2\le n/T^2. \qquad (3)
```

For the middle bound, the changes in a later block $i$ before its own reveal have total mean square at most the expected squared distance of $`\mathbb E[X_i\mid\mathcal F_{i-1}]`$ from its $p$-mean. Pinsker bounds the sum by a constant times the sum of the expected conditional divergences from $p$, at most $`D_*`$. The last bound follows from the mean-square error of the recorded approximation before any blocks are revealed.

Since $`X-m`$ is the sum of the changes from the active suffix, cross terms vanish in expectation. Integration gives

```math
 \int_0^1 L(t)\,dt
 =\sum_k d_k\mathbb E[v_k^\mathsf T A v_k]
 =\sum_k\mathbb E[(C_k v_k)^\mathsf T B v_k],
 \qquad (C_k)_{ii}=\min(1,d_k/d_i). \qquad (4)
```

Here $`C_k`$ is diagonal with repeated block entries. The second equality uses the support of $`v_k`$. It is important that the earlier endpoint of a term supplies the row scale.

The high part of (4) is $`O(n/T)`$ by (3) and Cauchy–Schwarz. In the low part replace both copies of $`v_k`$ by $`e_k`$ at total cost $`O(T\sqrt{nD_*})=o(n)`$ by (3) and $`\|B_\ell\|_{\mathrm{op}}\le T`$. Now $`C_k e_k=e_k`$ and $`e_k^\mathsf T B e_k=0`$. Thus the remaining sum is the negative of the corresponding high part on $`e_k`$. This may be nonzero after truncation. Its absolute value is at most $`8\sum_{\sigma_i>T}\sigma_i\le8n/T`$ since $`\sum_k\mathbb E[e_k e_k^\mathsf T]`$ is block diagonal with operator norm at most eight. Apply the singular expansion term by term. This proves the required integrated loss estimate.

## Entropy and score gain

Let $`I_p\gt0`$ be the mutual information in a pair. Choose fixed $`\eta,\alpha\gt0`$ sufficiently small that whenever a block law is within TV distance $`\eta`$ of $p$, its two sign means may each be perturbed by up to $`\alpha`$ and remain feasible. The sum of the two resulting binary entropies exceeds the original block entropy by at least $`I_p/2`$. This follows by positivity and continuity.

Call a block good at threshold $t$ if active and its law given $`\mathcal F(t)`$ is within this distance. Simultaneously outside a random set $E$ with $`\mathbb E|E|=o(n)`$ every block is good whenever active. Indeed for block $i$ the four conditional probabilities up to $`\mathcal F_{i-1}`$ are bounded martingales. Subtract their $p$ values. Their terminal expected squared deviations summed over all blocks are $`O(D_*)`$ by Pinsker and the chain rule. The same bound up to a constant holds for the expected squared maxima by the martingale maximal inequality, or by stopping each squared deviation at its first threshold crossing to bound the crossing probability. Take $E$ to be the union of the corresponding bad blocks over prefixes. It serves only to bound the gain afterward. The trial at each threshold uses just the current conditional law.

Fix a section and take $K$ to be the restriction of the symmetric $J$ to all scalar signs in good blocks. Use independent uniform signs $z$ of the same dimension, and on these coordinates put

```math
 u=\tfrac12(z+\mathrm{sgn}(Kz)),\qquad \mathrm{sgn}(0)=0 .
```

Set $`u=0`$ elsewhere. This vector is centered and bounded by one coordinatewise. Adjacent scalar signs have disjoint open neighborhoods by triangle-freeness, so their two sign responses are independent and centered. Expanding the quadratic gives

```math
 \mathbb E_z[u^\mathsf T A u]
 =\tfrac14\sum_a\mathbb E_z |(Kz)_a|
 \ge \frac{1}{4\sqrt3}\sum_a\|K_{a,:}\|_2. \qquad (5)
```

Indeed the pure terms in $z$ and in the responses vanish, and the two mixed terms agree for the symmetric matrix. The fourth moment of a sign sum is at most three times its squared second moment by expansion. Interpolation between first and fourth moments yields the displayed bound.

For each $z$ take the trial suffix law to be independent signs with means $`m+\alpha u`$ there. Relative to the section under $`\nu`$, entropy increases by at least $`(I_p/2)`$ times the number of good blocks. Use subadditivity and the fact that on other active blocks the two marginal entropies sum to at least their joint entropy. Averaging in $z$ cancels all linear terms in the change of score. Averaged also over sections, the score change is $`-L(t)+\alpha^2\mathbb E[u^\mathsf T A u]`$.

Residual blocks are active throughout, so integrated entropy gain is at least $`(I_p/2)(|U|-o(n))`$. To count the score gain, for each ordinary $i$ outside $E$ and $`0\lt t\le d_i`$, all later blocks outside $E$ are good too. The sum of the two scalar row norms at $i$ in (5) dominates the Frobenius norm toward just these later blocks. Integrating this lower bound over that interval gives at least

```math
 d_i \left(\sum_{j>i,\ j\notin E}\|J_{ij}\|_F^2\right)^{1/2}
 =\left(\sum_{j\notin E}a_{ij}\right)^{1/2}
 \ge\sum_{j\notin E}a_{ij}.
```

Summing, then taking expectations, gives at least $`|O|-6\mathbb E|E|`$. Consequently the integrated improvement in entropy plus score is at least

```math
 \frac{I_p}2 |U|+\frac{\alpha^2}{4\sqrt3}|O|-o(n).
```

Since $`|F|\le |O|/4`$, this is linear, contradicting the uniform $`o(n)`$ comparison following (2). This proves (1).

## Stress cases and related estimates

Balanced complete bipartite graphs have unbounded common-neighbor counts. With all cross coefficients equal to one, the scalar matrix on $2m$ signs per side has two singular values $2m$. Scaling by $`1/\sqrt{2m}`$ gives unit row norms but fourth-power sum $`8m^2`$. Thus one cannot simply reuse the bounded fourth moment in the earlier proof. Equation (4) requires only a squared Frobenius bound on the oriented scaled matrix, even with vastly different original coefficients.

There are also examples combining unbounded codegree and sublinear independence number. Start with the [triangle-free small-independence graphs](i20-mix-graph.md#claim) and replace each vertex by an equally sized growing independent set, replacing each edge by a complete bipartite graph. The independence fraction is unchanged and vertices in the same nonisolated part have increasingly many common neighbors. Thus (1) applies in cases where neither the independent-set bound nor the earlier bounded-codegree theorem on the whole graph gives the conclusion.

The random responses in (5) are related to local cuts on triangle-free graphs, for example [Hirvonen, Rybicki, Schmid and Suomela, arXiv 1402.2543v1](https://arxiv.org/pdf/1402.2543v1), where the stated guarantee concerns unweighted regular graphs. Here the row calculation accommodates signed, nonuniform weights. [Jain, Koehler and Risteski, arXiv 1808.07226v2, Theorem 1.1](https://arxiv.org/pdf/1808.07226v2) bound the mean-field free energy error by order $`(n\|J\|_F)^{2/3}`$. This permits linear error already at $`\|J\|_F`$ of order $`\sqrt n`$. Equation (4) instead exploits closeness of a separate law to a reference product of blocks, and compares scores across multiple conditioned suffixes. No priority or class claim.

The argument does not classify graphs with triangles. In (5) coincident neighbors can make the response product have the wrong sign. The [bounded-clique example](i20-synth-gram.md) rules out replacing triangle-freeness by an arbitrary constant clique bound. A possible extension would need a uniform substitute for (5) on the proposed class, or a different way to charge the ordinary rows.

## Verification boundary

[TriangleMix.jump and TriangleMix.deletion](i20-mix-triangle.lean) check the algebraic weighting of one supported jump in (4) and the retained mass inequality for the ordinary rows. In the second lemma take the bad weights to be indicators. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` with prebuilt imports give only `propext`, `Classical.choice` and `Quot.sound`. The construction of the order, martingale estimates, singular-value argument, variational comparison and triangle-free gain are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-triangle.py` with NumPy 2.3.4. The [finite checks](i20-mix-triangle.py) compare (4) against direct integration and (5) against all sign responses on 24 weighted five-cycles of pairs, enumerating 1,024 configurations in each case. They exercise the order and counters on 12 dense bipartite and five-cycle blow-up instances and a hub with 16 incident weights spanning 120 decimal orders, forcing an early removal. These floating-point checks do not establish the limiting bounds.
