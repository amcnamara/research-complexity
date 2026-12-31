# Which output residuals can be tested together?

**DIMENSION · checks on the loss quantifiers.** [Rank on decoded combinations](layers.md) · [Projection test](loss.md)

## Independent choices

The supervisor suggested this consequence of [Rado's theorem on independent representatives](https://doi.org/10.1093/qmath/os-13.1.83). Fix a nonzero query $a$ and a basis of outputs. Let $`R_i`$ be nonempty finite sets of possible residual **matrices** for output $i$, with spans $`V_i`$. Suppose every product choice occurs on one admissible old decoder and every such decoder has residual rank at most $`\ell`$. Then there is a common subspace of dimension $`d\le\ell`$ containing all $`V_i`$ except for at most $`\ell-d`$ output positions. In particular differences between alternative coefficient vectors at every retained output map into that space under the correction.

Indeed the maximum rank over product choices equals

```math
 \min_{I\subseteq [u]}\left(u-|I|+\dim\sum_{i\in I} V_i\right).
```

The upper bound follows by counting dimensions inside and outside $I$. For the reverse let the minimum be $m$. Add the same $`u-m`$ auxiliary independent vectors in a fresh summand to each choice set. Every subfamily now spans at least its cardinality. Rado gives independent representatives, of which at least $m$ are old. Fill any remaining positions arbitrarily. The minimizing $I$ gives the claimed subspace, and the subspace condition conversely implies the rank bound. This application needs simultaneous choices for the inequality from decoder rank to the product maximum. Rado alone gives no such admissibility.

[The layered construction](layers.md) instead lets **any** $u$ differences occur as a basis, which can vary with the choice. This makes the short independent witness of [Layer.lean](Layer.lean) sufficient, with no exceptional outputs.

## Three ways the inference can fail

* **Coupled alternatives.** Set $`P_i=ae_i^\top`$. Take $`g_1,g_2`$ independent modulo $`E_a`$ and store two groups, each with $`g_j`$ and the $u$ readings $`g_j+P_i`$. At budget $`u+1`$ the only covering lists for this query are the full groups. A mixed set projects to dimension two modulo $`E_a`$, leaving at most $`u-1`$ dimensions inside it. Each full group is minimal. Keep $`g_j`$ fixed and add a fixed $`r_j`$ to all its other readings, with $`r_1,r_2`$ independent matrices. Each tested decoder has rank one of residuals. Each $`V_i`$ has dimension two. The transversal value is two for $`u\ge2`$, and its maximizing mixed choices cannot be tested at that budget.
* **Existence on a dependent list.** Store two copies of each $`P_i`$ and change only each second copy by $`P_i`$. On the entire list a decoder using first copies has zero residual. Another using second copies has residual rank $u$. This example concerns an existential requirement on that list. It would fail an all-minimal-list rank-zero requirement. A single inclusion-minimal old list has unique coefficients since dependence would allow deletion.
* **New coefficients even on an independent list.** Replace $`P_i`$ by $`2P_i`$. The same minimal list retains all outputs, yet its unique old decoder has residual rank $u$. Pure preservation of coverage needs a different test.

## How much of one common space can always be removed?

There is a useful operation for **arbitrary** dictionaries with loss charged only after composition. It also limits what the independent choices can force. For a subspace $H$ of matrices of dimension $p$ and $`1\le r\le u`$, there is a single linear change $`C:\mathbb R^{u\times u}\to H`$ and a space $B$ of dimension at most $`\lfloor p/r\rfloor`$ such that

```math
 \dim C(E_a)\le r\quad\text{for every }a,\qquad
 (I+C)(H)\subseteq B\otimes\mathbb R^u . \qquad (6)
```

Use $`C_i=C(Z_i)`$. Even for a dependent list the residual of **every** old solution computing $`az^\top`$ is exactly $`C(az^\top)`$. This holds independently of the list and of how the solution was chosen.

For the proof set $`H_0=H`$ and successively choose $`y_i`$ maximizing $`d_i=\dim H_{i-1}y_i`$, then set $`H_i=\{X\in H_{i-1}:Xy_i=0\}`$. The $`d_i`$ are nonincreasing dimension drops. At step $i$ every $`X\in H_i`$ has all its columns in $`H_{i-1}y_i`$. To see this use the bounded rank pencil argument in the spirit of [Flanders](https://doi.org/10.1112/jlms/s1-37.1.10). The evaluation maps on $`H_{i-1}`$ at $`y_i+t z`$ have rank at most $`d_i`$ for every real $t$. In bases making evaluation at $`y_i`$ an identity block and zeros, border that block by any further row and column. The coefficient of $t$ in the vanishing minor is the corresponding entry of evaluation at $z$ from the kernel to the cokernel. Thus it vanishes for all $z$. This proves the claim, also when either complementary block is empty.

Apply the step claim at $`i=r`$. Set $`L:X\mapsto(Xy_1,\ldots,Xy_r)`$, $`K=H_r`$ and $`B=H_{r-1}y_r`$. Then $`r\dim B=r d_r\le\sum_{i=1}^r d_i=p-\dim K\le p`$. One cannot replace $r$ in the denominator by $`r+1`$ for the kernel of these observations in general. For the three-dimensional space of alternating matrices of side three and one nonzero observation direction, its kernel is a line of matrices with a common two-dimensional image for all nonzero elements.

Extend a linear section of $`L|_H`$ on $`L(H)`$ by zero on a complement to a map $J$ into $H$. Set $`C=-JL`$. On $H$ the remaining matrices belong to $K$. On any $`E_a`$ the map $L$ depends only on $r$ scalars $`z^\top y_i`$. This proves (6).

When the observations on $H$ are injective we can take $`B=0`$. This holds for $p$ generic masks using only $`r=\lceil p/u\rceil`$ ordinary columns, by a nonzero minor. In particular a generic bank of $`32(u+1)`$ masks can itself be erased at loss 33 for large $u$. A generic constant-sized bank needs just one column. The correction acts also on the old readings hidden behind those masks. It can put the same complicated matrices back into the corrected dictionary through those readings. The operation alone gives no bound for (1) on arbitrary lists. The spread of the remaining corrected readings is the missing step.
