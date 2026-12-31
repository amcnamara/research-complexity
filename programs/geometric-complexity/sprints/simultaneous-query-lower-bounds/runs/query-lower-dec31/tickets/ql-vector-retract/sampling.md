# An elementary comparison by two samples

This gives a fallback for [the linear-size lemma](prefixes.md), still independent of the original number of functions. Without either convex volume result one can achieve the same constant relative guarantee on $`O(d\log(2d))`$ positions for a weighted list of rank $d$. Padding then increases $u$ by a factor $`O(\log^{1/3}(2u))`$, losing $`O(\log^{1/6}(2u))`$ in the square-root test. The argument uses only counts of subspace membership.

## Normalize all prefixes of blocks

Discard zero weights and zero vectors. Among nonempty subsets take one maximizing total weight divided by rank. Call this first block's ratio $`\delta_1`$. It contains all positions in its span by positivity. Repeat for the remaining positions after quotienting by that span, and continue, each time quotienting by the accumulated span. All remaining vectors stay nonzero. The block ratios $`\delta_j`$ do not increase, since otherwise joining the next block to the previous one would improve the previous ratio by the rank formula. There are at most $d$ blocks.

For $i$ in block $j$ put $`b_i=w_i/\delta_j`$. A block has total normalized mass equal to its rank increment and every subset of the block has mass at most its rank in the quotient. Thus in any prefix of whole blocks, every subset has mass at most its rank. Indeed the sum of the subset ranks taken modulo **all** preceding blocks is at most the rank gained when adding the subsets modulo only the preceding selected vectors. The prefix itself has total mass equal to its rank $r$, and the full list mass is $d$.

Draw $M$ independent positions with probabilities $`b_i/d`$, where $`M=\lceil 2^{16} d\log(2d)\rceil`$ for $`d\ge1`$. Give each occurrence normalized weight $`d/M`$. We will preserve within relative error $`1/2`$ the normalized mass outside every subspace in every prefix. Multiplying each occurrence by its own block ratio then gives the same guarantee for the original weights by summing the prefix inequalities with coefficients $`\delta_j-\delta_{j+1}`$, setting the last following ratio to zero.

## Counting the patterns in two samples

Fix one prefix. Pool two independent samples, giving $`2M`$ positions. The patterns are all sets of pooled positions in the prefix outside some linear subspace. Independently mark each pooled position with probability $`\theta=1/256`$. Let $R$ be the remaining codimension of the span of the marked prefix vectors inside the prefix span. For a current codimension $s$, the next position decreases it by one with conditional probability at least $`\theta s/d`$, since a subspace of dimension $`r-s`$ contains normalized mass at most $`r-s`$. Thus

```math
             \mathbb E\binom{R}{k}
              \le \binom{r}{k}(1-\theta k/d)^{2M}
              \le \binom{r}{k}\exp(-2M\theta k/d)
              \qquad (1\le k\le r).
```

Use $`s(\binom{s}{k}-\binom{s-1}{k})=k\binom{s}{k}`$ at each positive deficiency and iterate. At zero the positive moments stay zero.

A pattern missed by the marks comes from a subspace containing the marked prefix span. In the quotient by this span, the zero positions of the pattern among prefix positions are determined by at most $R$ of them forming a basis for their span. Hence at most $`(2M+1)^R`$ patterns are missed, padding the ordered choices by a blank. The empty pattern is always missed. Conditional on the pool, a pattern $S$ is missed with probability $`(1-\theta)^{|S|}`$. Consequently

```math
 \mathbb E\sum_{S\ne\varnothing}(1-\theta)^{|S|}
 \le \mathbb E\big[(1+2M)^R-1\big]
 \le \exp\big(2Md \exp(-2M\theta/d)\big)-1 .
```

## Comparing counts to their true means

Independently swap or keep each pair of corresponding sample positions with equal probabilities. This preserves the joint law. Conditional on the pool in its original order, the difference between the two counts on any pattern $S$ after swapping is a sum of at most $`|S|`$ independent uniform signs. Its probability of exceeding $`|S|/8`$ in magnitude is at most $`2\exp(-|S|/128)\le2(1-\theta)^{|S|}`$ for a nonempty pattern, by the exponential moment $`\cosh t\le\exp(t^2/2)`$. The empty pattern cannot violate this comparison. Union over all patterns in the pool and then over prefixes bounds the probability of any failure by

```math
       2d\big(\exp(2Md \exp(-2M\theta/d))-1\big)\lt 1/4.
```

For the numerical inequality, $`\exp(-2M\theta/d)\le(2d)^{-512}`$ and $`M\le2^{17}d^2`$.

If the first sample violates the desired relative error, fix one offending subspace and prefix using that sample alone. Only finitely many patterns on the original list need be considered. A nonempty outside set has normalized prefix mass at least one, since its complement has rank at most $`r-1`$. The second count is binomial of mean $`\mu\ge M/d`$. It lies within $`\mu/8`$ of the mean with conditional probability at least $`1-64/\mu\gt1/2`$ by its variance. In that event the two counts differ by more than one eighth of their sum, since the first differs from the mean by more than one half. This contradicts the probability bound if failure of the first sample had probability at least one half. A good sample therefore exists.

[Thinning.lean](Thinning.lean) verifies the binomial identity and the one-step conditional inequality for rational probabilities, with only `propext`, `Classical.choice` and `Quot.sound`. The distribution argument and arbitrary real weights are hand proofs. [prefixes.py](prefixes.py) checks 84 binomial moments on the equality case of a uniform independent basis. The literature comparison and the application to kernels of retractions and evaluations are in [the stronger comparison](prefixes.md).

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Thinning.lean")
```
