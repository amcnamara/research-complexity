# Short reductions for the boundary cases

These give a second way to cover the three initial exclusions in [the comparison](comparison.md#reduction-to-a-negative-sequence). One can use the same large-length argument for $K\ge2$, $D=N-K\ge4$ and $L\ge3$ with the changes below. Only $K=1$ and $D\le3$ then need separate reasoning. The proof here, like the main proof, has no finite enumeration as a premise.

## Two or three dimensions

For $K=1$, on a fixed pattern, replacing private copies by one shared row can only help. Conditional on the other rows every outstanding test asks for a one. This proves the comparison.

For $2\le K\le3$ and $D\ge4$ make these changes.

1. In (1) of [the pair facts](rank.md#pair-facts) replace the upper constant four by six, since $3(4/3)^2\lt6$. Use this constant also in the resulting estimates for $V_b$, pair tilting and (2) of [the comparison](comparison.md). The first two factors of the square column product still give $s_K\ge9/32$. All the estimates in [the log argument](log.md) are unchanged. In particular $F(a-1)\gt0$ and $F(a)/F(a-1)\le3$ for $a\ge2$.
2. In the [single-step estimates](thin.md#single-step-bounds), for $m\ge8$ use

```math
\frac{\log(32/9)}{K} 2^{K-m}\frac{N}{N-m}
\le\frac{\log(32/9)}{2}\,2^{-5}\frac{N}{N-8}\lt1/3
```

This estimate holds for large $N$ since $2^m(N-m)$ is nondecreasing through $N-1$. This recovers the displayed log bound used there.

3. For $m\le7$ keep the positive-path indicator in (2) of [the thinning proof](thin.md). If the incoming size $u$ is at most ten, the chance any position survives is at most $70/N$, and the maximum factor is at most $32/9$. This gives both the full contraction by $`e^{-ud/(6N)}`$ and the bound by one after retaining only four fifths of the exponent, for all sufficiently large $N$. For $u\gt10$ use $d/N=1-m/N\ge9/10$ eventually. Then $\log(32/9)\le ud/(3N)$, so the previous estimates again apply. The separate factor $(32/9)m/N$ holds throughout by the mean retained size.

Thus the log and thinning arguments apply also in these two dimensions. In the sparse cases a constant factor six in place of four has no effect on the little-oh bounds.

## Three, four or five remaining receivers

In [the case split](comparison.md), (3) requires just one other nonfull receiver. All steps through the last case use only $L\ge3$. In that last case, with all omissions bounded, use (2) of [the log proof](log.md#counts-near-the-full-set) and $C(1,j)\ge\delta$ to obtain

```math
\frac{U}{(L-1)\delta}\ge\frac{1}{1+\delta}-o(1)\ge15/16-o(1).
```

But $`(L/2)(4/7)^{L-2}`$ decreases already from $L=3$, where it equals $6/7$. This closes the remaining cases for $D\ge4$ without factoring off a pivot among four or more receivers.

## At most three extra transmissions

For completeness, here is the [parent count argument](../sb-erasure-mean/responses.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece` specialized to $D\le3$. Take feasible counts, deleting full receivers as before.

Share just the positions at a receiver of minimum count, making all other received occurrences private. First compare this intermediate experiment to the redraw at fixed masks. Condition on the truly common rows and take the quotient by their span, of dimension $k$. If the minimum now has fewer than $k$ rows both probabilities vanish. Otherwise let its remaining count be $a$, and the count of a leaf be $b\ge a$. On the $t$ positions the leaf shares with the center let $r$ be their rank. Put

```math
f=s(a-t,k-r),\qquad g=s(b-t,k-r).
```

These are the conditional center and leaf success probabilities. Both $g$ and $f/g$ increase weakly in $r$ by the column product, taking $0/0=0$. Therefore $`\mathbb E f\ge\mathbb E g\,\mathbb E(f/g)`$ by scalar covariance. Under center success the normalized leaf score $`Z=g/\mathbb E g`$ is positive and its reciprocal has mean at most one. Given the center values the leaves complete independently. Thus their normalized product has mean at least one under center success by $\prod Z_i-1\ge\sum_i(1-1/Z_i)$, an immediate consequence of the log tangent inequality. This proves that the intermediate experiment is at least as successful as the redraw.

Now condition only on the center's mask and successful values. The other masks remain independent uniform subsets at fixed counts. Expose the remaining rows one at a time. For count $m$ let $H_m(y)$ be the conditional probability of spanning after revealing the next row $y$, averaging the mask and all future rows inside the score. At each exposure it suffices that the expected product of these scores with repetitions be at least the product of their means. Iteration from the initial product to the final product compares the intermediate success to actual success. The fixed prefix always spans.

Call a fixed row a coloop if deleting it lowers the rank of the prefix. In a basis containing the coloops, each other fixed row has zeros on their coordinates. All scores are nondecreasing in each coloop bit of $y$ at fixed other bits. Including the coloop makes the bit immaterial, while omitting it makes a one helpful for rank before uniform completion. The score at count $N-1$ depends only on coloop bits. Indeed only omission of a coloop can lose a dimension of the prefix. Therefore the power of this score factors off as a lower bound on the joint expectation by scalar covariance successively on independent bits, conditioning on all other bits. Its conditional mean is constant in those other bits. Jensen gives at least the corresponding power of the mean.

The remaining counts take at most two values since $N-K\le3$. For each fixed subset and future values, a score as a function of $y$ is constant or the indicator of avoiding a hyperplane. Two such indicators have nonnegative covariance, since distinct nonzero binary normals give independent bits. Average over the independent choices in the two scores. For positive-mean scores normalized to mean one, write them $x,y$ with multiplicities $s\ge t\ge1$. The pointwise inequality

```math
sxy\le x^s y^t+(s-t)y+t-1
```

follows by arithmetic-geometric mean on $s$ terms. The covariance comparison now gives the product bound. A single value uses Jensen and zero means are trivial. This finishes the direct reduction for $D\le3$.
