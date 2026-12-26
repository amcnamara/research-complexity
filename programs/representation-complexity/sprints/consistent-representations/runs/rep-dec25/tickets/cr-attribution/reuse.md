# Reuse · the weighted match bound is a short deduction

For DEPEND. At [the selected snapshot](https://github.com/amcnamara/research-complexity/tree/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds), [cr-thresholds](../cr-thresholds/review.md) confirms [cr-dyadic](../cr-dyadic/hierarchy.md) at `aaabbdc977f00eb62b9914c37165222975d143b7`. The nearest rearrangement already handles arbitrary nonnegative functions. Credit the mixed extremum and treat both estimates in [matched.md](../cr-dyadic/matched.md) as short consequences. I found no corresponding whole-law mixture theorem in those sources.

## The mixed rearrangement, including unequal weights

[Huczynska, Rakhmonov and Yip v1, Theorem 1.5, (1.2)](https://arxiv.org/pdf/2609.07855v1#page=3) maximizes the number of ordered zero-sum tuples for separately prescribed set sizes in $`\mathbb F_2^m`$. Repetitions of a set are allowed. Use three sets $`U,U,D`$. There is no need to infer a mixed optimum from a one-set result.

More directly, [Theorem 4.9, (4.4), pp. 13–14](https://arxiv.org/pdf/2609.07855v1#page=13) rearranges all nonnegative functions in decreasing value along binary order. Here is a specialization giving the fractional inequality without introducing level sets of the matched weights.

Let $`p=2^s`$, $`h=p/2`$ and use one fixed ignored set $D$ containing zero, with $`\ell=p-|D|\gt0`$. For at most $p$ matches, extend the nonnegative data by zero off their indices. Given $`w_i\le\min(L,a_i b_i)`$ with $`L\gt0`$, put $`v_i=w_i/L`$. For both orders of a surviving pair,

```math
 a_i b_j+a_j b_i\ \ge\ 2\sqrt{w_iw_j}\ \ge\ 2L v_i v_j .
```

Thus $`C=\sum_{i+j\notin D}a_i b_j\ge L\sum_{i+j\notin D}v_i v_j`$. Apply (4.4) to $`v,v,\mathbf 1_D`$ for the excluded sum and subtract from the invariant total $`(\sum_i v_i)^2`$. The sorted function $u$ is supported in the first $p$ points, a subgroup $H$. The sorted indicator removes exactly $`|D|`$ differences there. Every remaining difference $z$ contributes at least

```math
 \sum_{i\in H}u_i u_{i+z}
 \ \ge\ \sum_{i\in H}(u_i+u_{i+z}-1)
 \ =\ 2\sum_i v_i-p .
```

Consequently $`\sum_i w_i\le hL+C/(2\ell)`$ as claimed. Zero cap is immediate. Taking indicators gives the unweighted bound as well. The conclusion uses multiplicities, unequal contributions and a single ignored set.

**Sharp test.** Take seven of eight subgroup points with unit weights and ignore zero and six nonzero differences. The remaining difference has six ordered representations. Equality reads $`7=4+6/2`$. Counting distinct differences instead would give a false upper bound of $`4+1/2`$. If the ignored set could change with the row, five unit indices $I$ could each use $`D_i=i+I`$, eliminating all charges despite $`5\gt4`$. [matches.py](matches.py) checks these cases, fractional matches across a subgroup boundary and the cell arithmetic below using exact rationals.

## What is left after this credit

[Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) display the doubled energy. On fixing $`\tau_i=\sigma_i d_i`$ for signs $`d_i`$, edge coefficients acquire $`1+d_i d_j`$ and fields $`1+d_i`$. Cancellation across the two parts is algebraic even for mixed-sign coefficients. Their probabilistic representation for ferromagnetic interactions is unnecessary here. [Montúfar, Kybernetika 2013, Lemma 4](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [v4](https://arxiv.org/pdf/1008.0204v4#page=6) give covering implications for exact family inclusion. For the six half tilts **every word has positive mass**, just as in a single uniform component. The all-positive cell nevertheless beats $`1/8+1/100`$ by $`4401/102400`$. Support inclusion alone gives no such obstruction.

The remaining steps are to trim cells with a common comparison level while controlling how many atom fractions were removed, use the same ignored set in the product, close the doubled recurrence and price a **single global list** after whole-word TV loss. The reviewed conclusion uses disjoint blocks, uniformity inside occupied cells, arbitrary visible quadratic interactions per component including cross terms and limits, and no extra sites. With fixed $`m\gt s\ge1`$, a cell above $`2^{-s}+\epsilon`$ by a fixed positive margin forces $`\Omega(n^{(m-s+1)/2})`$ labels at TV $`\epsilon`$. The six-tilt upper bound also needs the paired-cell construction. The rearrangement supplies neither this recurrence nor that upper construction. Equality at the threshold has no positive margin.

**Coverage.** The current HRY PDF matched v1. The later [ternary paper, p. 3](https://arxiv.org/pdf/2611.37848#page=3) explicitly credits the mixed binary endpoint. [Evidence Horizons v0.7, Part V, relation to previous work](https://zenodo.org/records/25245868) discusses the quadruple and affine-flat comparison. These were the two OpenAlex leads on 26 December 2026. I found no correction changing (4.4). The [Chayes journal record](https://doi.org/10.1023/B:JOSS.0000026726.43558.80) was matched by identifier. The equation locator is for the preprint. The exact scope of other approximate mixture lower bounds remains a priority gap.
