# The full forwarding bound for affine replies on every sharing graph

**VALUE · j20-value-overlap · companion to [`33881f040`](j20-value-overlap.md) · 20 December 2026.** In the same fixed-bias hidden-count experiment, restrict each reply to a parity of chosen bits, possibly complemented. The choice can depend arbitrarily on previous answers and independent randomness. Then the optimal number of reply bits for worst-parameter identification error at most $`1/4`$ is

```math
\Theta_d(nH),\qquad H=\log_2 J=\Theta_d(n\log n), \qquad (1)
```

provided enough independent records are available. The lower bound even allows a central observer to form each affine reply on the **entire finite pool**. Thus arbitrarily many overlaps and repeated uses of the same input cause no loss in this model. The upper bound sends individual bits of $`O_d(H)`$ distinct records as in `33881f040`. The same conclusions hold for TV $`1/16`$ fitting. The lower bound also extends to certain nonlinear replies below.

**Why test this restriction.** On a clique an observer can report the bitwise sum modulo two of all incident records. If the other records at the vertex are given, its one $`dn`$-bit report determines any remaining incident word. For example, choose one such speaker at the center of a star. Conditioning in turn on all words except a single incident word gives total conditional transcript entropy $`n\cdot dn`$ under the uniform reference. The same replies are counted $n$ times. This obstructs an argument simply adding the costs of changing individual records. The ticket checkpoint predicted that removing high-dimensional local parts of the span of reply functions would avoid this loss. The supervisor supplied a projection argument that removes even the dependence on the total number of records.

[Girish, Tal and Wu, ECCC TR21-046, Theorem 5.5](https://eccc.weizmann.ac.il/report/2021/046/download/#page=1) bounds Fourier mass by number of individual bits. We require a probability bound relative to the uniform mass of a single leaf, with decay by the number of distinct records in a character. The argument below derives it directly.

## A bound on every affine fiber

For independent binary records let $U$ be the uniform product and $P$ a product with each record density bounded by $M$ relative to uniform. The number of records and their dimensions may be arbitrary and finite. Suppose on each record every nonconstant Walsh character has absolute mean at most $`\rho\le1`$ under that record's law. A character indexed by $u$ is $`\chi_u(x)=(-1)^{u\cdot x}`$, with arithmetic in the exponent modulo two. For a positive integer $L$, every nonempty affine event $E$ of codimension $b$ satisfies

```math
\frac{P(E)}{U(E)}\le M^{b/L}\left(1+(2^L-1)\rho\right)^b . \qquad (2)
```

All that matters about the record system here is the density cap and the individual character means. The two bounds persist under invertible affine coordinate changes on each record separately.

Let $V$ be the $b$-dimensional span of the defining equations' linear parts, with one frequency block per record. For a set $S$ of records let $`V[S]`$ be the subspace supported in $S$. Maximize

```math
\dim V[S]-L|S|.
```

The empty set gives zero, so $`|S|\le b/L`$. Let $W$ be the image of $V$ upon deleting the blocks in $S$. For every $T$ of the remaining blocks,

```math
\dim W[T]=\dim V[S\cup T]-\dim V[S]\le L|T|. \qquad (3)
```

Replacing the densities on $S$ by one costs at most $`M^{|S|}`$ pointwise. Write $`E=x_0+V^\perp`$. Orthogonality gives $`\mathbf 1_E/U(E)=\sum_{v\in V}\chi_v(x+x_0)`$. Under the changed product only terms zero on $S$ survive. They project injectively into $W$. The absolute contribution of a character on the remaining blocks is at most $`\rho^{\mathrm{wt}(v)}`$, where weight counts nonzero **blocks**. We therefore only need the enumerator estimate

```math
\sum_{v\in W}\rho^{\mathrm{wt}(v)}
\le \left(1+(2^L-1)\rho\right)^{\dim W} . \qquad (4)
```

### Compressing a subspace separately on each block

Under (3) there are linear maps on each block to at most $L$ bits whose joint map is injective on $W$. Induct lexicographically on the number of blocks and the sum of their ambient dimensions.

1. If a proper nonempty set $T$ has equality in (3), compress $`W[T]`$ on those blocks and the image of $W$ on the complementary blocks separately. The latter satisfies (3) by subtracting $`\dim W[T]=L|T|`$ as in the proof of (3). A vector sent to zero must first belong to $`W[T]`$ by the second compression, and then vanish by the first.
2. Otherwise, if a block is larger than $L$, quotient that block by a line outside its one-block supported subspace. The quotient is injective on $W$ by choice of the line. Supported dimensions for sets containing that block are unchanged. For any nonempty set missing it the supported dimension increases by at most one, since any extra vector must have its original block in that one-dimensional line. Such sets have integer slack of at least one. The empty set always has dimension zero. Apply induction to the quotient.
3. If all blocks already have dimension at most $L$, use their identity maps.

Among the resulting scalar coordinates select $`\dim W`$ that distinguish all vectors of $W$, by choosing independent rows of the injective map. Retain just the blocks containing them. This uses at most $`\dim W`$ blocks and cannot increase weight. The sum of the weights $`\rho^{\mathrm{wt}}`$ therefore increases weakly. Enlarge the image to the full product of these blocks and factor the sum. Each block costs at most $`1+(2^L-1)\rho`$, proving (4) and hence (2).

## From record geometry to the reply bound

For the experiment of [`1779787cb` (2)–(3)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement) the density cap is two. Before the low-order correction, the parity score is a product of signs over the $n$ hidden blocks, each sign equal to one except at the all-one pattern. Its constant Walsh coefficient on one block is $`1-2^{1-d}`$ and every nonconstant coefficient has magnitude $`2^{1-d}`$. Thus for fixed $`d\ge2`$ all one-word coefficients of the score have magnitude at most $`(1-2^{1-d})^n`$. The correction has exponentially small supremum norm. Consequently for the actual word law all nonconstant character means are bounded by $`\rho=2^{-a n}`$ for some $`a\gt0`$, uniformly over the hidden permutations.

Take $`L=\lfloor an/2\rfloor`$. Fix all independent tapes of a protocol with reply cap $B$. Each leaf is an affine event of codimension at most $B$ on the underlying distinct records, since along this path every reply function is fixed and the shared copies agree. By (2) every leaf has ratio at most

```math
2^{B/L}(1+2^{-an/2})^B.
```

A leaf can succeed for at most one index by separation. Summing its reference mass times this common factor and dividing by $J$ gives vanishing average success if $`B\le LH/2`$. Restore the tapes and truncate at four times the prior expectation to obtain (1) also for expected cost.

## A nonlinear extension and its boundary

For a nonnegative function $f$ on the record product define $`\widehat f(u)=\mathbb E_U f\chi_u`$. Suppose its nonzero Fourier coefficients lie in a disjoint union of $R$ affine frequency spaces, each of dimension at most $b$. Then

```math
\mathbb E_P f\le R\,M^{b/L}\left(1+(2^L-1)\rho\right)^b\,\mathbb E_U f . \qquad (5)
```

Indeed for one such space $`a_0+V`$, take independent $`X\sim U`$ and $`Y\sim P`$. The contribution to the expectation is

```math
\sum_{u\in a_0+V}\widehat f(u)\mathbb E_P\chi_u
=\mathbb E\left[f(X)\chi_{a_0}(X+Y)\,2^{\dim V}
\mathbf 1_{\{Y\in X+V^\perp\}}\right].
```

Drop the phase in absolute value, condition on $X$ and use (2). Disjointness permits summation without changing any coefficient. This proves (5).

Thus (1) persists if each fixed-tape leaf indicator admits such a cover with $`\log_2 R=o(H)`$ and $`b=O(B)`$. A nonlinear example is a selector of $k$ address bits returning the addressed one of $`2^k`$ distinct data bits. The two leaf indicators have Fourier supports in the zero frequency and $`2^k`$ disjoint translates of the address subspace by single data frequencies. Their joint span includes all data directions. The cover permits, for instance, a logarithmic-length address on top of ordinary affine answers on disjoint extra coordinates. The assumption on **whole leaves** need not follow from inexpensive descriptions of the individual replies. For arbitrary nonlinear responses on dense graphs the remaining gap of `33881f040` is unchanged.

## Checks

[Python](j20-value-overlap-affine.py) independently enumerates all 2,825 subspaces of three two-bit blocks at $`L=1`$, reproducing the supervisor's count of 790 requiring positive-excess removal. It checks the existence of the block maps and (4) at $`\rho=1/4`$. It also checks 13,005 exact event and frequency coset pairs, including 382 equality cases for the one-coset estimate. [Lean](j20-value-overlap-affine.lean) checks the dimension arithmetic, summation under an injective weight contraction and signed summation at trust zero with standard axioms. The induction, character identities and statistical proof are by hand. Independent review and priority remain open.
