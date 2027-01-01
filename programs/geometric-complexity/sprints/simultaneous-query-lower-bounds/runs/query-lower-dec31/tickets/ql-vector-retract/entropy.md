# Paying for the active nonlinear coordinates

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · upper bound with a dimension hypothesis.** In the balanced sign model let $`\mathcal H\subseteq V`$, $`\dim V\le u^3`$ and $`r=\dim V-u^2`$. For every finite $`F\subset V`$ there is a common random linear retraction with

```math
                  B(V,F)=O(1+\sqrt{r\log(2u)}).                 \qquad (1)
```

In particular the square-root estimate holds if $`r=O(u/\log(2u))`$. This includes arbitrarily dependent families in such a space. The full storage allowance permits $`r=u^3-u^2`$ and leaves a gap. The proof uses the weighted subspace lemma for the general family. For $`|F|\le u^3`$ the following direct argument needs no volume results.

## Conditional reconstruction

Let $`m=|F|`$ and choose $k$ functions $`t_i`$ from $F$ whose classes form a basis of the image of $F$'s span modulo $`\mathcal H`$. Thus $`k\le r`$. Write every member uniquely as

```math
                     f=h_f+\sum_i c_{fi}t_i,\qquad h_f\in\mathcal H.
```

Work on their span together with $`\mathcal H`$. Every retraction there extends to $V$ by a fixed linear complement. At a uniform sign word $x$ record the following data.

1. The active set $`T=\{i:t_i(x)\ne0\}`$.
2. A maximal independent list of coefficient rows $`c_{f,T}`$ among the functions with $`f(x)=0`$. Record their indices $J$ in fixed order, breaking ties deterministically.

Let $Z$ denote this pair. On each cell of fixed $Z$, build one retraction $`P_0`$. Set $`P_0 t_i=0`$ off $T$. On $T$ choose images $`L_i\in\mathcal H`$ satisfying

```math
            \sum_{i\in T} c_{fi}L_i=-h_f\qquad(f\in J).
```

The coefficient rows have full row rank so this is possible even for dense vector outputs. Define $`P_0`$ by fixing the linear functions and making these substitutions.

For each $f$ there are two cases **on the entire cell**.

* If $`c_{f,T}`$ is in the span of the recorded rows, $`(P_0 f)(x)=f(x)`$ for every word there. Indeed substituting the actual values of the active functions solves the recorded equations evaluated at that word, and solutions agree on the row span.
* Otherwise $`f(x)\ne0`$ everywhere on the cell, since any zero would contradict maximality at that word.

The first case alone does not give a hit bound. A linear function can be nonzero at very few words of a conditional cell.

## An entropy bound on missing directions

Refine each cell as follows. Whenever a scalar homogeneous linear form is nonzero on a positive fraction **less than** $`1/16`$ of the current part, split the part according to vanishing of that form. Fix any such choice for each split. Both parts are nonempty, so the process terminates. Use the final partition as a distribution, with probability proportional to the number of words in each part. Write $C$ for a random final part and

```math
                  A_C=\mathop{\mathrm{span}}\nolimits C,\qquad
                  D_C=u-\dim A_C .
```

A linear vector function nonzero on $`A_C`$ is nonzero on at least fraction $`1/16`$ of $C$, by using a scalar coordinate. By the two cases, for each fixed $f$,

```math
                   \Pr_C[(P_0 f)|_{A_C}\ne0]\le16p(f).           \qquad (2)
```

All entropies are in bits. Let $N$ be the expected number of splits on a random path after the initial cell. Then

```math
 \tfrac{15}{16}N\le \mathbb E D_C\le H(C)
       \le H(Z)+\tfrac12 N,\qquad \mathbb E D_C\le3H(Z).           \qquad (3)
```

At every split the larger part loses at least one dimension because the form was nonzero somewhere in the parent span. Both children lie in that span. This gives the first inequality by taking expectations. A subspace of dimension $d$ contains at most $`2^d`$ sign words by projection onto suitable coordinates. Hence $`-\log_2\Pr[C]\ge D_C`$ pointwise. Finally a split costs at most half a bit since the binary entropy at $`1/16`$ is below $`1/2`$. Summing the entropy chain rule over the tree gives the third inequality.

## One retraction

On $`A_C`$ keep the linear functions prescribed by $`P_0`$. Choose $`D_C`$ coordinate vectors forming a basis modulo $`A_C`$, using only the part $C$. Independently draw one **unconditional** uniform sign word $y$. For each selected axis $j$, prescribe on that basis vector the value

```math
                       \frac{f(y)-f(y^{(j)})}{2y_j}.
```

Here $`y^{(j)}`$ flips just coordinate $j$. These prescriptions give a unique linear function on the direct sum. The construction is linear in $f$ and fixes every member of $`\mathcal H`$. Every sampled word is uniform conditional on $C$, so the probability of any nonzero value in the second prescription is at most $`(1+\mathbb E D_C)p(f)`$. Combining with (2) and (3) gives

```math
                         B(V,F)\le17+3H(Z).                     \qquad (4)
```

The distribution is common to the family. Conditioning $y$ to be inside $C$ would lose the last probability estimate.

## Closing the bound

Write $`B=B(V,F)`$, using the [finite test](../ql-vector/layers.md). The optimum is attained by compactness of the convex hull of the finitely many hit patterns. We can assume $`B\ge2`$ and replace $F$ by an inclusion-minimal subset with the same optimum. Every remaining member has $`p(f)\le1/B`$. Otherwise a distribution for the proper subset omitting $f$ also serves $f$ with factor $`1/p(f)\lt B`$, contradicting minimality. Recompute the basis from this smaller list.

Therefore $`\mathbb E|T|\le k/B`$ and the entropy of the active set is at most $`(k/B)\log_2(eB)`$ by the sum of the binary marginal entropies. Given $T$, the list $J$ can be encoded by $`|T|`$ indices in a set of size $`m+1`$, padding with blanks. Thus (4) implies

```math
              B^2\le 17B+3k\log_2(eB(m+1)).                    \qquad (5)
```

Always $`B\le u`$. Use a uniform word and its flips in the first $`u-1`$ positions. They span the real input space, so interpolation from these evaluations fixes all linear functions and costs at most $`u p(f)`$ in probability. This proves (1) whenever $m$ is polynomial in $u$ with fixed exponent.

For arbitrary finite families use [the weighted subspace lemma](prefixes.md) on the original functions with any weighting. The retained list has at most $`A u^3`$ members, for an absolute constant $A$, and the same ambient space works. Apply (5) there. As in that note the original minimum deletion is at most twice the new one, and the new weighted activity is at most three halves the original. Separation for all weightings proves (1) without increasing $r$. Even [the elementary sampling argument](sampling.md) suffices since it also gives polynomial size.

## Checks

The bound applies separately after any invertible change of measurement basis. The parameter $r$ of a fixed span stays unchanged, while active tags, zero equations and their entropy can change. The sign block and checked grid schemes in [the first note](retention.md) already admit small retractions by their row dependencies. The present result demands a bound on the whole nonlinear dimension to obtain the requested scale. It does not count each nonzero output separately.

[TRANSFER's shape test](../ql-transfer/shape.md) uses entropy of the read set and counts signs in preimages of low-dimensional subspaces. Here the initial information is a subset of a nonlinear basis and the positions of zero equations. The subsequent refinement controls exact agreement on the span of a part. This is a hand derivation using standard entropy inequalities, in addition to the sources in [the family-size comparison](prefixes.md). A separate semantic search on sign conditioning, codimension and activity found no direct match and does not settle priority.

[Entropy.lean](Entropy.lean) checks agreement on the row span, the numerical consequence of the entropy and dimension inequalities and the last quadratic rearrangement. Its reports contain only `propext`, `Classical.choice` and `Quot.sound`. [entropy.py](entropy.py) checks exact ranks on seven signs and two nonlinear functions. It includes repeated equations and a rare exception to vanishing on a conditional part. At scales one, seven and $`10^{30}`$ the test has respectively six, four and four initial parts, each requiring a further split on 33 words. It checks the hit and codimension inequalities by integer comparisons. It tests the scalar case and uses only the relevant residual forms to split.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/entropy.py"
node graph/github_math.cjs "$D/entropy.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Entropy.lean")
```
