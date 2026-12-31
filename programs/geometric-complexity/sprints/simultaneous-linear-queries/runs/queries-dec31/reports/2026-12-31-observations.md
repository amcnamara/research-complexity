# How many output directions distinguish an erasable space?

**Supervisor · 31 December 2026 · author result for the [faces test](../tickets/slq-correction/loss.md).** For one linear correction on the ambient matrix space, $`r`$ lost dimensions of each decoded output suffice to distinguish the entire erased subspace by at most $`2r`$ common observations. Near maximal dimension, $`r`$ observations suffice. A family of examples meets all the row dimension inequalities below and still makes erasure impossible. This is a limit on a proposed correction. It gives no access lower bound.

## Scope and credit

Let $`H`$ be a $`p`$-dimensional subspace of real $`u`$ by $`u`$ matrices and $`1\le r\le u`$. Write $`E_a=\{az^\top\mid z\in\mathbb R^u\}`$. Say $`H`$ is erasable at loss $`r`$ if a linear map $`C`$ on matrices has $`C|_H=-I`$ and $`\dim C(E_a)\le r`$ on the full sprint grid. For a matrix $`Y`$ with $`q`$ columns, observation means $`X\mapsto XY`$. Let $`q(H)`$ be the fewest columns making this map injective on $`H`$. These observations describe a matrix subspace. They are not free access to the input matrix.

[DIMENSION's observation lemma](../tickets/slq-correction/residuals.md) gives the forward construction. If $`q(H)\le r`$, apply observation and then the negative of a linear extension of the inverse on the observed subspace. On $`az^\top`$ this depends on at most $`r`$ scalars. I supplied the direct sum converse at saturation to DIMENSION. [Their note at `e5ba14001`](https://github.com/amcnamara/research-complexity/blob/e5ba1400105dd11299d6bf0f6a0fc95e3e474002/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-correction/erasure.md) also proves the near-saturation improvement, reached in parallel while checking the rank calculation here. Credit that note for the improvement. I add the general $`2r`$ estimate, a test across all row spaces, the separating family and a boundary example. Priority is open.

## Common observations

Project the range of $`-C`$ onto $`H`$ by a linear projection fixing $`H`$. Denote the resulting retraction by $`P`$. Set $`P_a z=P(az^\top)`$. Its rank bound extends to every real $`a`$ since the minors of order $`r+1`$ have degree at most $`r+1`$ and vanish on a grid of side $`u^4`$ for $`u\ge2`$. If $`r=u`$ the bound is automatic.

Let $`t`$ be the maximum rank and choose $`a_0`$ attaining it. Put $`B=\mathrm{im}\,P_{a_0}`$ and $`K=\ker P_{a_0}`$. Then

```math
 P_x K\subseteq B \qquad\text{for all }x .
```

Indeed, write the anchor map as an identity block of size $`t`$ and zeros. In the pencil $`P_{a_0}+\lambda P_x`$ border the identity block by any further row and column. The coefficient of $`\lambda`$ in the determinant is the corresponding entry of the map from $`K`$ to the cokernel. The determinant vanishes identically. This is the same bounded rank argument used in [the forward analysis](../tickets/slq-correction/residuals.md).

Take the columns of $`Y`$ to be a basis of $`K^\perp`$. For $`X\in H`$ with $`XY=0`$, all rows of $`X`$ belong to $`K`$ after transposition. Summing the images of the rows shows $`X=P(X)\in B`$. Thus the part left unseen has dimension at most $`t`$. On this part adjoin a column detecting any remaining nonzero matrix, and repeat. Each column drops the residual dimension by at least one. This proves

```math
 q(H)\le\min(u,2t)\le 2r .
```

For the sharper test let $`s=\max_x\dim P_xK`$. If $`t=0`$ then $`H=0`$. Otherwise complete $`a_0`$ to a basis with every other element attaining $`s`$. Nonvanishing of a fixed maximal minor and avoidance of the span so far can be imposed simultaneously since a product of nonzero real polynomials is nonzero. Each further image meets $`B`$ in dimension at least $`s`$. The images together span $`H`$ because $`P`$ is onto. Hence

```math
 p+(u-1)s\le ut\le ur .
```

For $`p>ur-(u-1)`$ this forces $`s=0`$, so the first $`t`$ observations already distinguish $`H`$. The arithmetic of simultaneous overlap is checked in [MaskObservation.lean](MaskObservation.lean) by `spread` and `noCommonLoss`. The basis choice, pencil and interpretation are by hand.

## A test that dimension alone misses

Any erasure necessarily gives $`\dim(H\cap (U\otimes\mathbb R^u))\le r\dim U`$ for **every** input subspace $`U`$, by applying $`P`$ to one row direction at a time in a basis of $`U`$. These cuts are insufficient even close to the maximum dimension.

For $`u\ge r+2`$ allow the first $`r-1`$ columns of $`X`$ to be arbitrary. In the next three columns allow a skew-symmetric three by three block on the first three rows. Put zeros everywhere else. Then

```math
 p=(r-1)u+3>ur-(u-1).
```

If $`U`$ meets the first three coordinate axes' span in dimension $`j`$, the skew part whose image lies in $`U`$ has dimension $`\binom j2`$. Indeed its row and column spaces both lie in that intersection under the identification with $`\mathbb R^3`$. Since $`\binom j2\le j`$ for $`0\le j\le3`$, all the cuts hold.

Yet $`r`$ observations always miss a nonzero matrix. The top $`r-1`$ rows of the probe matrix $`Y`$ must be independent or the free columns alone give a kernel. Their common right nullspace is a line. Choose a nonzero vector $`w`$ on it. The next three rows applied to $`w`$ give one vector in $`\mathbb R^3`$, killed by some nonzero skew matrix $`S`$. Consequently each row of the observed skew contribution annihilates $`w`$. It lies in the row span of the top $`r-1`$ rows of $`Y`$. Choose the free columns to cancel all those rows. The resulting nonzero $`X`$ has $`XY=0`$. Conversely observing the free columns and two of the skew columns suffices, so $`q(H)=r+1`$. Near saturation now excludes erasure at loss $`r`$. For $`r=1`$ this specializes to the alternating example in DIMENSION's note.

At the boundary $`p=ur-(u-1)`$ an individual retraction may need more than $`r`$ fixed observations even if an alternative retraction works with $`r`$. At $`u=4,r=2`$ retain the entire first column and put $`X_{12}+X_{23}`$ in entry $`(1,2)`$, setting every other entry to zero. This fixes its five-dimensional image, and on $`az^\top`$ depends on just $`z_1`$ and $`a_1z_2+a_2z_3`$. Any common observation through which this particular map factors must detect all three coordinates by testing rows one and two separately. Its image itself is distinguished by the first two columns.

The [exact controls](mask_observation.py) enumerate all 6,561 ternary observation pairs at $`u=4,r=2`$. The largest rank on the seven-dimensional example is six. They also check all 16 coordinate cuts, a positive control at dimension eight and the boundary map on 81 inputs. The finite controls support the symbolic arguments only.

## What escapes

The hypothesis that the correction acts on matrices says every zero relation among readings is still zero after correction. An arbitrary list policy can violate this even at zero decoded loss. [DIMENSION's relation test](../tickets/slq-correction/relations.md) exhibits a correction whose image on those relations fills the mask space. Applying this argument to such label changes would assume the missing implication.

Run `python3 -B mask_observation.py` from this directory. For the Lean check use the repository's Lean 4.19.0 and Mathlib setup with `--trust=0 -DwarningAsError=true`. Both declarations use only `propext`, `Classical.choice` and `Quot.sound`.
