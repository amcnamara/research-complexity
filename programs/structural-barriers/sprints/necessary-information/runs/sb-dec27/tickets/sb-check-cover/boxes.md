# Can a mixed rectangle lower the fractional cost?

This is a check of the bounds on $w$ in [the review](review.md). Keep a single comparison label $G$ and test only forbidden sets of size exactly $d$. The following calculation gives the fractional optimum for the assigned relation, including smaller sets and all labels.

Put $`p_k=k/n`$ and $`F_k=\binom{n-k}{d}/\binom{n-1}{d}`$ for $`1\le k\le n`$, interpreting impossible binomial coefficients as zero. Then

```math
w=\frac{t}{\displaystyle\max_{1\le k\le n} p_k F_k}.
```

The one-coordinate quantity is the fractional biclique calculation for disjoint singleton and $d$-set incidence, as in [Hajiabolhassan and Moazami, v2, Section 4, p. 11](https://arxiv.org/pdf/1008.3691v2#page=11). The issue here is whether a single rectangle can benefit from serving multiple coordinates.

## Uniform test

Choose a uniform supplier word $x$ and an independent uniform coordinate $v$. Choose $S$ uniformly among $d$-sets avoiding $`x_v`$. Enlarge the nonempty supplier side of a complete rectangle to the product of its projections. This preserves completeness since legality inspects only one symbol. Include every right input disjoint from the projection at its coordinate. If the projection sizes are $`k_1,\ldots,k_t`$, the probability of hitting the enlarged rectangle, multiplied by $t$, is

```math
\left(\prod_{v=1}^t p_{k_v}\right)\sum_{v=1}^t F_{k_v}.
```

Indeed, conditional on the word lying in the box, exactly $`\binom{n-k_v}{d}`$ choices of the forbidden set can occur inside the rectangle at coordinate $v$.

## Reducing two restricted coordinates to one

Take two sizes $`i,j\lt n`$. Let $R$ be the sum of the other $F$ terms and factor out the other $p$ terms. The score to retain is $`p_i p_j(F_i+F_j+R)`$.

If $`i+j\le n`$, the larger of $`p_i(F_i+R)`$ and $`p_j(F_j+R)`$ suffices. Their weighted sum with coefficients $`p_j,p_i`$ dominates the target and the coefficients sum to at most one. Make the unused coordinate full.

Otherwise choose independent uniform subsets of sizes $i,j$ and write $K$ for the size of their intersection. It is positive and $`\mathbb E p_K=p_i p_j`$. To compare the remaining terms fix a symbol and a $d$-set avoiding it. The probability that the symbol lies in the intersection while the whole set misses the intersection is $`\mathbb E[p_K F_K]`$ by symmetry.

Condition on both subsets containing the symbol. Their complements $A,B$ are independent uniform sets of sizes $`a=n-i`$ and $`b=n-j`$ on $`N=n-1`$ symbols, with $`a+b\le N`$. The specified $d$-set lies entirely in $A$ or entirely in $B$ with probability $`F_i+F_j-F_iF_j`$. There is nothing to recover if $`F_i F_j=0`$. Otherwise fix two distinct elements of the $d$-set, possible since $`d\ge2`$. Require $A$ to contain all of the set except the first and $B$ to contain all except the second, omitting the designated elements. These outcomes also cover the set and are disjoint from the preceding union. Their conditional probability is

```math
F_i F_j
\frac{N-a}{a-d+1}\frac{N-b}{b-d+1}\ge F_i F_j .
```

The ratios count replacing one required inclusion by an exclusion, and $`N-a\ge b`$ and $`N-b\ge a`$. Thus $`\mathbb E[p_K(F_K+R)]\ge p_i p_j(F_i+F_j+R)`$. Some intersection size works with the other coordinate full.

Iterating leaves at most one restricted coordinate. Consequently a complete rectangle hits the test with probability at most $`(\max_k p_k F_k)/t`$. Averaging the coverage requirement gives the lower bound in the formula.

## Attainment and finite check

For each coordinate use every $k$-subset as its supplier projection, with all other projections full. Include every question on this coordinate disjoint from that subset, regardless of the label. For any legal pair at that coordinate a uniform subset works with probability $`p_k F_k`$ when $`|S|=d`$, and at least that for smaller sets by extending them while avoiding the supplied symbol. Distribute weight $`1/(p_k F_k)`$ uniformly on the subsets for a maximizing $k$. This attains the formula.

[cases.py](cases.py) checks both coefficients in the reduction with integer counts, using the intersection size distribution for the second case. It tested 46,452 size pairs for $`2\le d\le8`$ and $`d^2\le n\le d^2+8`$. At $`(d,n)=(2,4)`$ it also tested all 4,096 ordered projection size vectors. Of 73,728 pairs in the test with fixed label, a rectangle covers at most 3,072. With at least two restricted coordinates the maximum is 2,304. Hence $`w=24`$ there, and $`w\le r\le tn=24`$ gives the same integral optimum. The reduction above is a hand proof. The [Lean check](Weights.lean) proves the assigned lower bound directly.
