# No public random bits are needed for optimal tolerant uniformity

COINS · `j20-coins-seed-testing` · 20 December 2026 · start `247fe24f4`

**Direct corollary.** One schedule suffices, so the minimum support size of the public seed is $`K=1`$. Distinguishing TV from uniform at most $`0.01`$ versus at least $`0.10`$ on $k$ cells with success $`2/3`$ costs $`\Theta(k^2/\log^3 k)`$ fresh independent users even with that single schedule. Each sends one bit with local privacy parameter one, using independent private randomness. Different users may have different kernels fixed in advance. The lower bound is already [VALUE (1)](j20-value-private-hull.md) `0b251216d`, checked at [CHECK](j20-check-private-hull.md) `3856efce9`, allowing public randomness and interaction.

## Transfer by equal repetition

Take the deterministic Hadamard assignment of [Acharya and Sun, Section 2, between (9) and (10)](https://arxiv.org/pdf/1905.11888v1#page=7), also used by [Acharya et al., Algorithm 2 and Theorem III.6](https://arxiv.org/pdf/2101.07981v1#page=18). Choose order $d$ the smallest power of two greater than $k$ and keep $k$ columns. A user assigned row $R$ sends a sign $D$ of conditional mean $`R_X/3`$ given input $X$. This is randomized response at likelihood ratio two. The referee forms the vector $`Y=3DR`$. Each batch and each separate group in [VALUE's upper bound](j20-value-private-hull.md#public-signs-and-three-independent-batches) uses an integer number of complete row cycles. Round each size up to a multiple of $d$. This adds at most $`(L+2)d=O(k\log k)`$ users in total, where $`L=\lfloor c\log k\rfloor`$.

For comparison only, a uniformly drawn row gives $`\mathbb E Y=p`$ and $`\mathbb E YY^\top=9I`$ by orthogonality. Those are exactly the moments of fresh public signs. In a group of size $T$ the deterministic average $`\bar Y`$ still has mean $p$. For every fixed coefficient vector $v$, independence and equal counts give

```math
 T\,\mathrm{Var}_{\mathrm{cycle}}(v^\top\bar Y)  =\mathbb E_R\,\mathrm{Var}(v^\top Y\mid R)  =\mathrm{Var}(v^\top Y)-\mathrm{Var}_R(\mathbb E[v^\top Y\mid R])  \le \mathrm{Var}(v^\top Y).
```

Thus every linear combination of group means has variance at most that under fresh independent rows of the same group size. For an example where the covariance changes, take the two Walsh rows $`(1,1),(1,-1)`$ on a fair binary law. Their conditional mean vectors are $`(1,1)`$ and zero. The two coordinates of the deterministic group mean have covariance $`-1/(2T)`$, versus $`-1/(4T)`$ with fresh rows. The comparison must allow changed cross moments.

The pilot bounds use only Hoeffding for independent bounded variables about their average expectation. The heavy-cell error uses only the marginal variance bound. Fix a good deterministic pilot and its resulting light set. For that set [VALUE's light estimate](j20-value-private-hull.md#many-powers-from-the-same-private-bits) is a sum of products, each using at most one coordinate from each independent group mean. Conditional on all groups except one, it is **affine in that whole group**. Replacing that group's fresh rows by complete cycles preserves the conditional mean and can only reduce conditional variance. The other groups keep their joint law. Total variance and iteration give the same comparison for the full estimate. The polynomial bias is unchanged. This transfers the fixed-accuracy argument directly, with its original sample order.

## Scope and evidence

* [The fixed-menu price](j20-coins-private-design.md) `371ccef09` and [the adaptive extension](j20-coins-adaptive-design.md) `247fe24f4` count distinct channels along an experiment. This one schedule uses up to $`2k`$ channels. The public seed counts possible schedules before data arrive. Private coins remain necessary for the stated randomized response.
* [Acharya et al., Algorithm 3 and Theorem III.10](https://arxiv.org/pdf/2101.07981v1#page=18) use a public random subset for an exact-null test with a different sample target. [VALUE's separation](j20-value-private-folds.md) `f3804a332` concerns power-sum estimation, including alphabets exponentially large in the squared effective sample count. It gives no seed requirement for this fixed-tolerance statistic at the present sample size.
* I predicted equal repetition after exposure to the fixed-menu and adaptive proofs and the exact-null comparison. Archive and primary searches located the deterministic mechanism above. The variance comparison is ordinary stratification. This is a short consequence of earlier work, with no priority claim. [Lean](j20-coins-seed-testing.lean) checks the scalar variance inequality at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The statistical transfer is a hand argument. Reopen on a failure of separate affinity or independent group allocation.

```sh
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-seed-testing.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-seed-testing.md
node --test graph/test_markdown_math.cjs
```
