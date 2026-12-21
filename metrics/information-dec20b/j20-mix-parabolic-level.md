# One parabolic level can require superpolynomially many labels

MIX · `j20-mix-parabolic-level` · 21 December 2026 UTC · start `aeda01f7e`. Construction and application of [DEPEND `b9ff2916a`, (4)](j20-depend-linear-support.md#resource-transfer) at depth one. Hand proof, finite checks and partial Lean. Independent review and priority open.

## Result

**Yes.** For $`m\ge2`$ and $`N=m(m+1)/2`$ visible bits, two affine functions $`X,Y`$ with polynomial bit length suffice. Condition the **uniform** word on the nonempty level $`Y=X^2`$. The least number $M$ of visible quadratic Gibbs components at whole-word TV at most $`\epsilon\lt1`$ satisfies

```math
 \frac{(1-\epsilon)^2 2^m}{\sqrt{3\cdot 2^m-2}} \ \le M\le 2^m . \qquad (1)
```

Thus $`\log M=\Theta(\sqrt N)`$ for this family at $`\epsilon=1/8`$, even though every disjoint real cut of the measured quadratic has rank at most one. Adding fewer than $`m+1`$ unused fair bits gives the same order at all intervening lengths. The padding argument below conditions on the extra coordinates under the retained law.

The design knows both forms and the target. It draws one hidden label and then a word under a quadratic score on all visible bits. Allow arbitrary weights, strengths, graphs, fields and limiting components. There are no other hidden sites. Only label count is priced. The upper bound uses point masses, or approximations using finite real fields at positive error. The constant background already settles the worst-background question. No uniform hardness over all background weights is asserted.

## Encoding a complete graph in one scalar equality

Use signs $`x_i`$ for $`1\le i\le m`$ and $`z_{ij}`$ for $`1\le i\lt j\le m`$. Each is affine in its own bit via $`1-2b`$. Set

```math
 d_i=(2m^2+1)i+i^2,\qquad w_i=2^{d_i},\qquad X=\sum_i w_i x_i,\qquad Y=\sum_i w_i^2+2\sum_{i\lt j} w_i w_j z_{ij}. \qquad (2)
```

The pair sums $`d_i+d_j`$ distinguish unordered pairs. Their quotient and remainder at divisor $`2m^2+1`$ give $`i+j`$ and $`i^2+j^2`$, which determine the product and hence the unordered pair. All coefficients, including the constants after bit conversion, have $`O(m^3)`$ bits. In the expansion

```math
 \frac{X^2-Y}{4} =\sum_{i\lt j} 2^{d_i+d_j}\frac{x_ix_j-z_{ij}}2 ,
```

the signed digits are in $`\{-1,0,1\}`$. A highest nonzero power dominates the sum of all smaller powers. Thus the event is exactly $`z_{ij}=x_ix_j`$ on every pair. Its probability under uniform is $`2^{m-N}`$. The off-diagonal coefficients between any disjoint sets are those of a single outer product, since $Y$ is affine.

View the visible coordinates as the edges of the complete graph on vertices $`0,1,\ldots,m`$. Fix the vertex sign at zero to $`+1`$, put $`x_i`$ at vertex $i$, and place the product of endpoint signs on each edge. The edges $0i$ display the vertex signs themselves. In bits, negative edges are the cut of the set of negative vertices. Hence the legal words form a binary linear space $`\mathcal C`$ with $`2^m`$ elements. This use of relative signs matters. Plain binary products $`z=ab`$ of bits would be simultaneously enforceable by summing nonnegative quadratic penalties $`ab-2az-2bz+3z`$ whose zeros are the desired triples.

## Why leakage still costs labels

Here is the depth-one argument explicitly. Logs are base two. Take any law $R$ on the legal words and any quadratic proposal $q$ of finite divergence $`D(R\Vert q)`$. Draw two independent words from $R$. Reveal the disagreement mask $S$, itself a legal cut. Given a fixed mask $s$, let $A$ denote the first word on unchanged edges and $B$ its part on changed edges.

For any nonzero cut, the changed edges form a connected complete bipartite graph on all vertices. Knowing $B$ determines the vertex signs, since the sign at vertex zero is fixed. Thus $B$ determines $A$. Conversely the unchanged edges form two cliques, with singleton shores allowed. Within each shore relative signs are determined by $A$. Only the common flip on the shore away from vertex zero is free. Therefore

```math
 H(A,B\mid S=s)\le 1+I(A;B\mid S=s)\qquad(s\ne0).
```

For the zero mask use $m$ instead of one. In the language of the [linear support recursion](j20-depend-linear-support.md#a-multiplicative-bound), the two shortened spaces for each nonzero mask have sizes two and one.

Under independent draws from $q$ the conditional law splits over $`A,B`$ because summing the two quadratic scores cancels every interaction across the mask. This holds by continuity for any limiting component on positive-probability masks. The divergence chain rule therefore gives $`\mathbb E_s I(A;B\mid S=s)\le 2D(R\Vert q)`$. The mask and first word specify both draws. Using the entropy bound against mask weights $`2^m`$ at zero and two everywhere else gives

```math
 2H(R) \le \log\big(2^m+2(2^m-1)\big)+2D(R\Vert q). \qquad (3)
```

In particular this is the first iterate of the recursion. There is no interchange between a fixed-code limit and growing dimension.

Now normalize the pointwise minimum of target and proposal mixture by its mass $`\rho\ge1-\epsilon`$. Extend to labels by the proposal posterior at each retained word. The mean divergence of the label-conditional laws to the original components is at most $`\log(1/\rho)`$ by the chain rule, since the normalized density against the mixture is at most $`1/\rho`$. The retained word entropy is at least $`m+\log\rho`$ by its pointwise cap against the uniform target. Charge at most $`\log M`$ bits for the label and apply (3) in each component. This gives

```math
 m+\log\rho\le\log M+\tfrac12\log(3\cdot2^m-2)+\log(1/\rho)
```

and proves (1). With $p$ extra uniform bits, retained entropy is at least $`m+p+\log\rho`$. After the label reveal, charge at most $p$ bits for that padding. Conditioning each original component on the same padding values preserves quadratic scores and can only decrease the remaining mean divergence by the chain rule. Thus (3) applies with identical net cost.

## Comparisons

* [Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) decomposes an affine threshold into disjoint exact affine tests. The [interval application](j20-mix-interval.md) gives a polynomial mixture even over arbitrary quadratic backgrounds. Here the boundary is parabolic in two affine coordinates.
* The [real cut rank test](j20-mix-minor.md) needs growing cut rank and small entropy deficit. Both fail. The [spectral band criterion](j20-mix-spectral-tail.md) concerns positive limiting band mass and vanishing operator norm after normalization. It does not give a cheap representation of a rare exact level. The example answers a worst-case possibility question, without resolving the graph of ordinary binary squaring.
* [Lechner, Hauke and Zoller, page 2 after (3)](https://www.science.org/doi/pdf/10.1126/sciadv.1500838?download=true#page=2) use relative spin signs with loop consistency constraints. The cut representation itself is familiar. Here (2) encodes it by one parabolic level and (3) prices approximate simulation with arbitrary visible quadratic interactions. Archive and primary searches on digit separation, relative signs and mixture bounds found no direct statement of (1) for this representation. Priority remains open.

## Verification

[Python](j20-mix-parabolic-level.py) checks 161,700 exponent pairs, exhausts 33,864 complete visible words through five vertex signs, and verifies both projection fiber counts on 2,044 masks through ten signs. All eight ordinary bit triples pass the penalty control. [Lean](j20-mix-parabolic-level.lean) checks the unordered pair recovery from sum and sum of squares, leading-digit dominance and the final overlap arithmetic with padding. At `--trust=0` these lemmas use only `propext`, `Classical.choice` and `Quot.sound`. The full encoding, graph argument and probabilistic lower bound are handwritten.
