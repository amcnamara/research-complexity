# A price paid in edge directions and rank of individual calls

RED · Consequence of requiring **all** normals · [Lean count](Attachments.lean) · [Replay](attachments.py)

The [small lift](layers.md) rules out charging ordinary inequalities for simultaneous alignment alone. Two other costs can be forced without requiring any actual mixed records in the addition. First, there have to be many different edge directions. Second, if one prices a supplied support by independent support calls on affine inputs, a single call must see many independent combinations of row prices. Arbitrary reuse by a shallow signed consumer is allowed. Both arguments use the singles, which the [sparse product control](controls.md#the-entire-dense-contrast-test-at-every-exposing-price) can miss.

## Observe only attachments to nonport rows

Use the [row test](../../reports/2026-12-30-015116-rows.md) with $`k\ge k_0`$, $`n\ge3`$. There are $N=3m/2$ rows outside all designated triples, so $`N\ge 4n^2`$. Pick a uniform ordered list of $n(n+1)$ distinct such rows for the external slots. Use any fixed legal fallbacks and switches. Even allow the choice of paths and physical ports to depend on the list. The test includes every ordered assignment of the rows to the logical incidences.

For each nonport row $r$ let $`(\pi z)_r`$ be the sum of pair coordinates between $r$ and all port rows. For free bit $i$ let $`B_i`$ be the $n$ external slots attached to that bit's path, viewed as actual row names. The sets $`B_i`$ are uniform ordered disjoint $n$-subsets. We may ignore the remaining root slots. Whatever the port assignment, the attachment at each of these rows is used exactly when $`x_i=0`$. Other nonport rows have no such pair. In particular for the corresponding target copy $F$,

```math
\pi L(F)=W=\mathrm{span}\{\mathbf1_{B_i}:1\le i\le n\}.
```

The signs disappear on taking spans. Reading one row from each of two sets gives the two negative singleton directions on the respective singleton differences.

**Generic choice.** Fix any finite collection of polytopes in the same dictionary before choosing the price. Within the normals exposing exactly $F$ in $P$, choose $u$ so that every edge of every exposed face of these polytopes lies parallel to $L(F)$. Indeed the normals are relatively open in $`L(F)^\perp`$ by the strict inequalities against the other finitely many target vertices. Exclude the finitely many proper hyperplanes perpendicular to edges outside $L(F)$. Thus $`\pi`$ sends the variation of each of the exposed faces into $W$. This step can fail on the printed price list.

## Counting edge lines

Suppose a supplied polytope $X$ satisfies $`L(F)\subseteq L(F_X(u))`$ on every test and every exact exposing price. Then the number $L$ of distinct unoriented edge lines, counting parallel edges only once, satisfies

```math
L\ \ge\ \binom Nn.
```

In fact, consider a fixed direction with nonzero $`\pi`$-image. To be used at the generic price, its projected support must equal the union of exactly $t$ of the disjoint $`B_i`$ for some $`1\le t\le n`$, with $t$ determined by the support size. If no such size is possible it never contributes. For a given $t$ the probability of this necessary event is at most $`\binom nt/\binom N{nt}`$. Charge $t$ for this event. Then

```math
\frac{t\binom nt}{\binom N{nt}}\le\frac n{\binom Nn}.
```

Indeed when increasing $t$ by one, the numerator grows by a factor $`(n-t)/t\le n`$, and the denominator by at least $`((N-n^2+1)/n^2)^n\ge3^n`$. On each layout the exposed edges must span $W$ after projection by connectivity of the face graph. Thus the sum of charges is at least $n$. Take expectations.

**Extra factor from the polygons.** For the [addition constructed from record triples](rows.md#an-indecomposable-addition), even plus any fixed polytope, the stronger estimate is

```math
L\ \ge\ (M/2)\binom Nn,\qquad M=2^p .
```

For each pair of free bits read one attachment row per bit after $`\pi`$. The exposed image has as summand the polygon on their two singleton differences, mapped to negative unit vectors in some order. It gives at least $M$ distinct edge lines from its consecutive samples. Adding another polytope preserves them, since the exposed faces at the edge normals still contain the parallel segments and are at most one-dimensional. Each image edge is parallel to a nonzero projected edge of the exposed source face. Pull back the maximizing price for the edge and use connectivity of the preimage face graph. A line charged $t$ can move at most $t(n-1)$ of the pairs. Therefore the sum of charges per layout is at least $`M\binom n2/(n-1)`$. The same expectation argument proves the estimate.

Here $M$ can grow exponentially even for a polynomial lift. There is also a crude upper comparison for the **line count alone**. Each change from the zero free word to a singleton affects $O(n)$ entries, since only one path, its internal links and the incident gadgets change. Each nonroot product column has at most four entries. List all signed unit-entry vectors with support at most a sufficiently large constant times $n$. There are $`m^{O(n)}`$ of them. The sum of their segments covers all directions of every copy at every exact normal regardless of layout. Installing polygons on every independent pair gives at most $`(M+1)m^{O(n)}`$ edge lines and the [residual conclusion](planes.md). Every edge of a sum has a parallel edge in some summand, by taking exposed faces. This list control decomposes. The small indecomposable construction instead uses a lift whose varied exposed records generate many different lines.

## A rank budget for independent support calls

Let $`U_j`$ be fixed subspaces of the row observation space $`\mathbb R^N`$, with dimensions $`d_j`$. Define

```math
N_0=N-n(n-1),\qquad \rho(d)=\min\left(1,\frac{\binom{d+2n-1}n}{\binom{N_0}n}\right).
```

Then

```math
\mathbb E\dim(W\cap U_j)\le n\,\rho(d_j).
```

Reveal $`B_1,\ldots,B_n`$ in order. At step $i$ the indicator is uniform among the weight-$n$ indicators on the remaining $N-n(i-1)$ coordinates. Count it if it lies in $`U_j`$ plus the span of the earlier indicators. This latter space has dimension at most $`d_j+i-1`$. Its vectors are determined by their values on a choice of at most that many pivot coordinates. Among binary indicators of weight $n$ there are at most

```math
\sum_{h=0}^{n}\binom{d_j+i-1}h\le\binom{d_j+2n-1}n
```

possible pivot patterns. Pad a chosen subset to size $n$ using an initial segment of $n$ fresh positions. Thus each conditional probability is bounded by $`\rho(d_j)`$. The independent indicators span $n$ dimensions, and exactly the counted steps fail to increase the dimension modulo $`U_j`$. Hence the count equals the intersection dimension. [Lean](Attachments.lean) proves this last identity for an independent list in any finite dimensional vector space over a field.

Here are two applications. Prices, maps, polytopes and consumer graphs may use arbitrary real data. All are fixed before the row tests. Write $T$ for the number of terms or calls.

1. **Independent Minkowski terms.** Suppose $`X=\sum_j X_j`$ has the full alignment property of the first line count. Use $`U_j=\pi L(X_j)`$. At the generic price the projected variations of the exposed terms are each inside $`U_j\cap W`$, and together they span $W$. Therefore $`\sum_j\rho(d_j)\ge1`$.

2. **Arbitrary signed consumers.** Allow $T$ support calls $`h_{K_j}(A_j w+c_j)`$ on affine inputs from the original price $w$. Each $`K_j`$ is an arbitrary polytope with free internal computation. Allow raw scores and these values to feed a signed affine and maximum network with biases, arbitrary reuse and a final list maximum. Use $`U_j=\pi A_j^\top L(K_j)`$. Charge each physical call once. Put $`B'_i`$ equal to the total physical slot-pair count at maximum height $i$ in the consumer and $J$ equal to the final list length. Let $X$ be the [main addition](layers.md), even plus any fixed polytope. If the graph gives $`h_X`$ to any fixed uniform absolute error on all real scores and

```math
J\prod_i(1+B'_i)-1\lt M/2,\qquad\text{then}\qquad\sum_j\rho(d_j)\ge 1-1/n .
```

To prove the second assertion, scale scores to infinity and divide by scale. This removes biases, including $`c_j`$, and gives exact support on all scores by continuity and homogeneity. Each call now evaluates the support of $`X_j=A_j^\top K_j`$. Use the generic price simultaneously for all these polytopes. If the sum of their exposed variations after $`\pi`$ has dimension at most $n-2$, some map $`H:\mathbb R^N\to\mathbb R^2`$ kills this sum and maps $W$ onto the plane, by extension of a basis. Differentiate at $u$ in directions $`\pi^\top H^\top z`$. Each support derivative is now linear in $z$, since the entire optimal face maps to a point. Propagate affine derivatives and all tied winners through the consumer. This gives a consumer within the same budget for the exact support of $`H\pi F_X(u)`$. It is impossible by [the plane lemma](planes.md) because $`H\pi`$ has rank two on $L(F)$. Equivalently take the entire image as the single shallow term and a point as residual. So at least $n-1$ dimensions occur at each layout. Taking expectations proves the inequality.

Since $`\rho(d)\le((d+2n-1)/N_0)^n`$ by taking the product of binomial ratios when the numerator parameter is smaller, either application gives

```math
\max_j d_j\ \ge\ N_0\left(\frac{n-1}{nT}\right)^{1/n}-2n+1.
```

Thus for $`n=\Omega(\log(2m))`$ and polynomially many calls at least one needs $`\Omega(m)`$ independent observed directions. This lower bound holds even if planar calls have arbitrarily many polygon edges. A rank of $`d_j`$ requires at least that many independent price inputs to the call. No constraint is placed on reuse across different tests. The proof averages the ranks for one fixed graph.

## What this costs in the proposed comparison

The [FACE register](../vary-selector/oracles.md) at `5fa90d8781604d1cb9def8634c617d121f171b10` removes low-dimensional calls by a weighted restriction. This calculation instead uses the forced disjoint attachments of free bits. It gives a linear rank price at a **single** affine call for a shallow consumer representing the supplied support. One high-dimensional call can pass that rank test. No conclusion follows for a call fed by prior nonlinear choices, an arbitrary joint lift, a consumer exceeding the budget or the scalar difference after common removal. The [matching control](controls.md#matching-on-exactly-the-same-scores) still allows deletion. For example the positive supports there contain the addition as a factor. Removing that factor from both outputs eliminates the premise on their exposed supports.

Run `python3 -B attachments.py` here. The tests check the observation on 544 mixed records, the exact support-set frequencies on 16,800 ordered block families in a small auxiliary universe, 817 weighted inequalities at valid mixed sizes and 149,810 conditional indicators on sample subspaces. The pivot bound is nonvacuous at 92 of the tested stages. Genericity, geometry, direction counting, probabilities and network differentiation remain author proofs.
