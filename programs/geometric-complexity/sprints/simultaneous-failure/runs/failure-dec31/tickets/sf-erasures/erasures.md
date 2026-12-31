# How much mask loss can a forbidden intersection certify?

**REPLACE · structural lower bounds · hand argument.** The [cubic question](../../../../SPRINT.md) is open. On the full selector root, even the **entire closed price cone** for each next control and mask, with every translated column and every negative loss, can fail to certify cubic cost by nonnegative weights testing one product at a time. This persists on the same hypothetical cheap sequence under the usual common summand test. For the calibrated single-coordinate prices there is also a simultaneous obstruction across the whole tree. The distinction between the two scopes matters.

## 1. Exactly which implication fails

Use the [prefix report, sections 1, 3–4](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. Let $`C=C_n`$ be the hull of binary singles and distinct pair products in $`D=n(n+1)/2`$ coordinates. Fix the two bodies $Q$ and $`R=C+Q`$ with lift costs $a,b$. Count physical inequalities in each lift, with arbitrary real data, equations free, affine outputs and possibly unbounded fibers. A price is minimized. Its loss at a point is its value minus the minimum on the indicated body.

Consider the standard permutahedron $`\Pi`$ of the levels $`1,\ldots,D`$ on the displayed coordinates. Use its established inequality budget $`L=O(D\log D)`$ from [Goemans, Theorem 3 and the size statement on p. 1](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf) with [Ajtai, Komlós and Szemerédi](https://doi.org/10.1007/BF02579338). Test a universal lower-bound argument on
```math
          A=Q+\Pi,\qquad C+A=R+\Pi .
```
By the ordinary addition accounting the two costs total at most $`a+b+2L`$. If [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` is applied first, the base pair is $`(Q+R,2R)`$ and the total is at most $`a+2b+2L`$. Padding last costs at most $`a+2b+3L`$, and the negative body still contains a copy of $`\Pi`$ as a Minkowski summand. These budgets count the summand on both sides. They preserve any hypothetical $`o(n^3)`$ sequence. The test below is intrinsic to these bodies and applies after arbitrary replacement of both lifts. It makes no prediction of cheapness for the unaugmented problem.

Write $`a'=\mathrm{xc}(A)`$ after the chosen operation. Restrict first to one selector $`u=e_j`$, zero spare bits and unrestricted control and payload bits $`z=(x,y)`$, of lengths $t,m$. Use $p$ selectors, with $`p=t=m=\lfloor n/3\rfloor`$ in the application. This is the usual exposed root, using the squared selector error and the sum of spare bits. Restrict both summands by the same price. More generally, fix one parent where some earlier controls are prescribed by the selector and all $s$ remaining bits vary freely. Take $`s=t+m`$ at the root. Use the same parent on all three bodies and denote the target and negative parents by $F,K$.

At this parent allow any finite collection of prices $r$ and of columns. Include the two blocks
```math
 S_{r,q}=d_r(q),\qquad T_{r,(q,c)}=d_r(q)+H_r(c),\qquad M=[S\mid T],
```
where $`q\in K`$, $`c\in F`$ and $`d,H`$ are the negative and target losses. The positive column is the actual sum $`q+c`$. Each occurrence has one fixed preimage across all prices. Repeated outputs, unrelated representatives and arbitrary choices of winners are allowed. The prices for our first result comprise **all** prices with zero target loss at every word of some child $`z_h=\sigma_j`$ for a free control $h$ and a binary mask $`\sigma`$ on the labels. Other zeros are unrestricted.

Let $W$ be nonnegative weights satisfying
```math
   \langle W,P\rangle\le 1
   \quad\text{for every nonnegative rank-one product } P\le M .       \qquad (1)
```
One can also allow zero products. Every actual physical contribution passes the product and domination conditions by support duality. Thus the total weight against $M$ gives a lower certificate. A forbidden intersection based on a crossed zero is a special obstruction to a product. Condition (1) tests the full numerical inequalities, even on nonwinning columns. It is the restriction to **nonnegative** functionals in [Fawzi and Parrilo, Definition 2 and (8)](https://arxiv.org/pdf/1404.3240v1#page=6). The unrestricted functionals in [CERT](../sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232` can have both signs.

**Claim for one parent.** Write $`H^+=[0\mid H]`$ with the indicated column repetitions. Then
```math
 \langle W,H^+\rangle\le 2pt+4ps+2L,\qquad
 \langle W,M\rangle\le a'+2pt+4ps+2L.                                \qquad (2)
```
This holds for any selection of masks, prices, translations and words after the bodies are fixed. In particular the loss due to the target has only $`O(D\log D)`$ possible charge at the root, regardless of how large the initial negative cost was.

## 2. The whole child cone

On a fixed selector the price is a multilinear polynomial of degree at most two in the free bits. Since it is constant on the full matching branch, **all pair coefficients away from the center** $h$ among free bits vanish. This follows by alternating the four values obtained by varying those two bits. Write $`w_{r,hl}`$ for the actual coefficient of the pair $`\{h,l\}`$ in price $r$. On the opposite branch the slope in bit $l$ is
$`(1-2\sigma_j)w_{r,hl}`$, by the same difference with $h$ varied. In particular its sign and size have no further dependence on the selector. On a target word we have
```math
 H_r(c)={\bf1}_{z_h\ne\sigma_j}
  \left(\alpha_{r,j}+
   \sum_{l\ne h:\ w_{r,hl}\ne0}|w_{r,hl}|\,
     {\bf1}_{z_l=b_{r,j,l}}\right),                                  \qquad (3)
```
where $`\alpha_{r,j}\ge0`$ is the minimum on the opposite branch. The costly bit $`b_{r,j,l}`$ is one for a positive slope and zero for a negative one. This uses the whole free cube. The constant part charges at most $`2pt`$ by (1). Indeed for fixed $`h,j,\sigma_j`$ test the row weights $`\alpha_{r,j}`$ on rows of that center and bit, against the indicator of words with that selector and opposite bit.

Fix a decomposition of each $q$ into the old summand and a permutation component. On an exposed sum each component belongs to its respective face. Write the latter component as a convex combination of permutation vertices $v$ of that face. At every earlier exposure price all coefficients on pairs of currently free bits are zero by the four-word difference. Thus **any permutation of these slots preserves the entire sequence of earlier equalities**. Let $`g_r(v)`$ denote the price loss on the permutation face alone. Its average $`g_r(q)`$ in this decomposition satisfies $`0\le g_r(q)\le d_r(q)`$.

For each free bit $l$ look at the slots $`\{f,l\}`$ for all other free bits $f$. With a positive coefficient call the slot of least level extreme, and with a negative coefficient use the greatest. Levels at $v$ are distinct. If the slot of $h$ is not extreme for its sign, swapping it with the extreme slot improves the price by at least $`|w_{r,hl}|`$, since the second slot has coefficient zero. Moreover
```math
  \sum_{l:\ w_{r,hl}\ne0,\ \{h,l\}\ \mathrm{not\ extreme}} |w_{r,hl}|
                 \le 2g_r(v).                                       \qquad (4)
```
Indeed the first slots are distinct and incident to $h$. The second slots avoid $h$ and a single one can occur only for its two endpoints. Separate the swaps into two sets by which endpoint asked for the second slot, using a fixed order of the endpoints. Within each set all swaps are disjoint, so their joint improvement is bounded by the same loss.

For the extreme slots fix a selector $j$, bit index $l$, mask value $e$ at selector $j$, and coefficient sign. On all rows with $`\sigma_j=e`$ and this sign at $`\{h,l\}`$, use row weight $`|w_{r,hl}|`$ and use zero on the other rows. At a pure permutation $v$ let $f$ be the other endpoint of the extreme slot at $l$ for that sign. Test against the indicator of words of selector $j$ having $`z_f\ne e`$ and $`z_l`$ equal to the costly bit specified by $e$ and the sign. Set the negative-block column weight to zero.

This is an admissible product. If $`h=f`$, (3) pays for it. Otherwise swapping with $`\{f,l\}`$ gives the required loss on the permutation component. Average the column indicator over the fixed permutation decomposition of each $q$. The row weight stays fixed, so this remains one product dominated on every column. There are at most $`4ps`$ tests and they account for every extreme contribution in (3). For a fractional target column use any fixed mixture of words in its face and average the indicators in the same way.

Finally (4) charges the remaining part against twice the permutation loss. For every price, support duality on the permutation face gives nonnegative multipliers fixed across all columns. Choose fixed preimages of the permutation components. The $L$ physical terms for this loss are each dominated by $M$, with zero on the negative block if desired. Their total charge is at most $L$. Likewise use the actual negative lift once, repeating its columns on both blocks to charge $`[d\mid d]`$ at most $`a'`$. Face restrictions use free equations. Duality applies with arbitrary fibers since the minimum is attained and the supporting inequality is tight. Nonnegativity of $W$ now gives (2). No compatibility among the test products as terms of one exact decomposition was assumed.

## 3. One collection across all adaptive histories

Consider now the [supervisor's calibrated prices and moving winners](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63`. For any prefix leaving the current control $h$ and all payload bits free, the target loss on that parent is
```math
 B_{h,k,\sigma}(c)= x_hy_k+\sum_l\sigma_l(u_l-u_lx_h-u_ly_k)
                   =(x_h-\sigma_j)(y_k-\sigma_j).
```
Use **one** table on the original bodies with any finite collection of these tests across any histories in the fixed banks. Realize parent prices globally by adding sufficiently large earlier exposing prices. For a finite list of vertices a sufficiently large multiple of the parent exposure first restricts minimizers to the parent on all summands simultaneously. Induction gives the assertion for a flag. Choose the multiples so that excluded target vertices have loss at least one. The local losses agree on the parent. Arbitrary extensions meeting those two target requirements work as well. Alternatively, for tests confined to each parent only, one can omit the excluded entries from the domination requirements.

Let $W$ charge the negative block and any positive entries on their target parents, with **all** translations available, including nonwinners. Test products against the whole global matrix. Then
```math
 \langle W,H^+\rangle\le 2pt+L,\qquad
 \langle W,M\rangle\le a'+2pt+L.                                    \qquad (5)
```
Allowing also the complementary prices with $`1-y_k`$ in place of $`y_k`$ changes $`2pt`$ to $`4pt`$. These bounds apply to the entire collection together. No multiplication by the number of histories is needed.

Indeed for two rows $r,r'$ with the same $h$ and different payload indices $k,k'$, the coefficients on the two slots $`x_hy_k,x_hy_{k'}`$ are respectively $`(1,0)`$ and $`(0,1)`$. These are forced by the four-word difference on **each row's own parent**, even if the histories, masks and exposing prices differ. For two complementary rows both vectors change sign. Using the full permutation component in the global table, one of the two prices improves by at least one upon transposing the two slots at any permutation. Therefore
```math
                        g_r(q)+g_{r'}(q)\ge1                          \qquad (6)
```
for every $q$, by averaging. In particular one optimal negative choice forces unit loss at every such competing row. The conclusion does not require optimal choices.

For fixed $`h,j,\sigma_j`$ and one choice of complement convention, take the indicator of those rows. At a column with selector $j$ use as weight the maximum of $`(1-g_r(q))_+`$ over rows in the class whose own parent contains the word and whose target loss there is one. Use zero for empty sets, other selectors and negative columns. This product is globally dominated. Against a maximizing row, any row of the class with the same $k$ also has unit target loss or has excluded the word and hence has at least unit loss. For a different $k$ use (6). Averaging word by word again handles fractional columns, since every word in a decomposition of a point on a face lies on that face. Thus each unit of charged target loss is bounded by its class test plus the permutation loss. The two applications of duality in section 2 give (5).

This also tests simultaneous forbidden intersections without introducing any weights. At **all** marks of the crossing report with one $`h,j`$ and $`\sigma_j=0`$, each with its own arbitrary optimal negative translation, the class product takes value one on the entire rectangle of their rows and columns. Every crossed target zero is then paid by a negative loss at least one. The product test permits all these marks together, including all choices of $k$ and of the other mask bits. This uses the same translated columns throughout. It does not imply that an inequality in a jointly exact lift realizes this rectangle.

## 4. Boundary of the obstruction

The common-winner charge belongs to [mf-payment section 2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The crossing report pairs losses even with moving winners. [RED section 6](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` explains why the common-winner test defeats the diagnostic for small perturbations. In (2) and (5) the products are challenged by actual marginal losses at boundary prices. [TRANSFER](../sf-transfer/loss.md) at `29b2db345cf8324df8792b8e6fdc860aa4c20dd3` bounds the number of translations needed for small loss in a different permutahedral test. Here no translation list limit is imposed. [DUAL](../sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` tests pairwise exclusions between groups. The present obstruction includes numerical domination on all entries of both marginal blocks.

One cannot sum (2) over the parents for free. In a later parent an earlier control is fixed at each selector. The coefficient on a pair involving it need no longer vanish. Nor does (5) apply to arbitrary simultaneous sums of payload prices at different depths. The union over adaptive choices in (5) uses the fixed banks and the specified normalization off the parent. It does not cover arbitrary prices on a smaller target face. In particular, requiring one-hot controls and one-hot payloads keeps the sparse marks but loses the four independent variations. The supervisor's coded one-hot restriction further avoids prescribed edge directions. Neither test here rules out that change of face.

The missing inference is from the **joint** identities of actual physical terms. An individually dominated product need not extend to such identities. In particular one cannot infer loss of a physical position from (6), divide a shared negative inequality into separately charged uses, or deduce an obstruction to signed weights from (2). The [prescribed histories problem, section 5](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` also survives for general observations. The unrestricted physical lower bound is unchanged.
