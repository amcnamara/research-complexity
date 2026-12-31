# Paying for common readings after a cut

Use [the parent table](star.md), with the full model of [the sprint](../../../../SPRINT.md). Write $`M=G(m)`$, $`n=m-k`$. All counts are physical binary maxima. Choose one derivative computing $`h_n`$ at **every** price and any valid order of its ties. Let $I$ be the number of strict choices, omit the last $b$ ties, and keep the earlier ones.

## Exact threshold with the old signals

Let $r$ be the dimension of the retained hinge functions modulo raw readings, and set $`\ell=M-b-r`$. Thus $`\ell`$ counts $I$ plus the retained dependencies. This is an actual simultaneous saving. In order, substitute a free linear reading at every dependent hinge and keep the others. The whole retained span survives at cost $r$ by [the compression proof](../ir-simplify/child.md#one-simultaneous-substitution) at `b625ef5ca2cde3810d51a09794b83cf676cd1aaa`. A genuine prefix of the original minimum has no such dependency before restriction, as substitution at all consumers would shorten the graph.

For an integer saving goal $R$, the exact threshold for using this span and a single maximum tree of readings is

```math
               \tau\le b+\ell+1-R.                                      \qquad (10)
```

Indeed the new graph costs $`r+\tau-1`$. The lower assertion is about furnishing this entire span and then using a tree with fresh internal maxima. Complete redesign may beat it.

Here is a version using one full parent table at generic bit fixings. Choose a genuine parent prefix of length $p$ inducing the cut, so $`B=M-p`$ includes the omitted ties and any strict comparisons after the cut. Color the parent types by globally dominated readings in $t$ nonempty blocks. Write

```math
                e=t-(B+1),\qquad a=p-r.
```

Then $`e\ge0`$ by minimality, since this gives a parent graph of cost $`p+t-1`$. For one center let $Z$ count blocks absent from its star. The $`t-Z`$ surviving blocks are compatible on the child. The saving from these readings alone is $`a+Z-e`$. In fact

```math
              M-r-\tau+1 = a+\max_{\text{parent colorings}}(Z-e).      \qquad (11)
```

For the reverse direction, lift any optimum star coloring by (2) of [the star proof](star.md#equality-of-compatibility-with-the-price-of-extending-a-reading), and assign every remaining parent type a separate new block. The latter each raise both $Z$ and $e$ by one, and never affect the difference. This is why simply counting blocks that disappear can overstate the gain. For a slice or a reordered list that cannot be computed as a genuine parent prefix, use (10) directly.

**A sufficient concentration test.** Fix $k$ positions and a genuine parent prefix *before* picking their values. For each block let $`X_i`$ be its set of winning words and $`N_i`$ the number of distinct patterns those words use on the positions. For each pattern pick a generic exposing price for that bit face. A surviving block must have that pattern, by incidence. Thus the following suffices to meet the goal on some one of these children.

```math
                    \sum_i N_i\le 2^k(B+1-R).                           \qquad (12)
```

Indeed average the number of surviving readings and use $`r\le p`$ on the selected child. This counts no gate loss across children. For $`k=1`$ it suffices that at least $`2(e+R)`$ blocks have a constant value on that position. For larger $k$ a few broad blocks can contain nearly all the words. Each still charges at most $`2^k`$ to (12). It is unproved that such concentration holds for any useful minimum cut.

## Sharing comparisons between incompatible groups

The next rule permits rebuilding beyond (10). At any point there is a vector of available signals and a partition of the required price regions into $u$ blocks. Each block has one current reading, dominated everywhere and tight there. Start with any cover above or the raw winners. Make $P$ disjoint pairs of blocks, leaving unpaired blocks alone. For each pair $i$, propose the one-gate maximum $`z_i`$ of its two readings.

Take **all** signed witnesses $`\mu`$ from (4) of [the star proof](star.md#exact-transfer-of-the-obstructing-tests) for any of the proposed unions using the **current** signals, normalized by $`\mu(h_n)=1`$. Record a row

```math
                  (\mu(z_1),\ldots,\mu(z_P))
```

and let $D$ be the rank of this family, zero for the empty family. This is a finite-dimensional linear test. Use a common fan also splitting on every proposed maximum. For each union impose its sign, balance and normalization constraints on that ray table. The span of the row images of these finitely many polyhedra suffices. Equivalently use all point evaluations as above. Each can be decomposed on the refined rays **with the same column evaluations**. Further subdivision cannot change $D$ for the fixed blocks and proposals. Keeping only witnesses on an old coarse ray table could miss new constraints.

**Simultaneous replacement.** Choose $D$ columns spanning the column space on those rows and actually compute just those $D$ maxima. Every union now admits a dominated reading of the augmented signals. Otherwise a witness for the failing union would be one of the old rows with zero on the chosen columns, hence zero throughout. But for its own pair $i$, $`\mu(z_i)\ge1`$. On the positive support $`z_i=h_n`$, while on the negative support $`z_i\le h_n`$. This is a contradiction. The linear alternative supplies the new readings with no further maxima. Only their contact regions and domination matter. One need not reconstruct the other proposed functions.

More generally, any fixed list of individually computable extra hinges works if every witness row is nonzero on at least one of them. Conversely any row vanishing on the whole list obstructs that union. Compute a basis of the response columns as before. A list with paid dependencies must include the cost of its ancestor closure. The pair proposals above cost exactly one each at most and use only current readings.

Repeat on the new blocks. Each round $j$ uses $`D_j`$ maxima and reduces the block count by $`P_j`$. Finish by one binary tree on the remaining readings. For the inherited blocks the full saving is at least

```math
            a+Z-e+\sum_j(P_j-D_j).                                     \qquad (13)
```

Thus at a parent minimum, before any restriction, every such scheme satisfies $`\sum_j(P_j-D_j)\le e`$. In particular for a genuine suffix realized at cost $B$ by a maximum of $`B+1`$ prefix readings, **every** pairing has full response rank even with arbitrary changes of the readings preserving their assigned contacts. On a failed child each attempted scheme must have the right side of (13) at most $`R-1`$. This rules out charging many savings to a replicated witness without testing all the others.

## Independent witnesses and the gates they charge

There is a second procedure with no rank estimate as input. Choose *any* binary tree on the blocks and any order of its internal nodes respecting children first. At each node try one free dominated reading for its entire union using all currently available signals. If impossible, pay for the maximum of the two current readings. Inductively the new signal remains dominated and tight on the whole union. Keep every paid signal for all future uses. Original cells may split. Require agreement on **all** their pieces, and permit negative witness terms everywhere.

At paid step $i$ choose a normalized witness $`\mu_i`$ to the failed test. It uses positive support in both children, since each alone was compatible. For the newly paid maxima $`y_j`$ one has

```math
 \mu_i(y_j)=0\quad(j\lt i),\qquad \mu_i(y_i)\ge1 .                      \qquad (14)
```

All witnesses also annihilate the initial features. Thus the rows are independent even when tested just on these new gates. [Merge.lean](Merge.lean) checks the detection inequality in strict form and the triangular independence. The witnesses remain valid for the initial incompatibility test on their respective unions, though minimal supports can change. No claim of independence on the **old deleted** gates follows from (14).

If the child fails to save $R$ by this procedure, the number paid must be at least $`b+\ell-R+1`$. For an actual parent minimum with a genuine prefix it must be at least $B$, regardless of the tree and the order. For example one can require all merges inside prescribed groups of winning words first, starting from their raw scores. With $g$ groups at most $`g-1`$ of the remaining steps can be charged above the groups. This forces at least $`B-g+1`$ independent paid tests inside the groups on a parent minimum. Their negative support need not stay in those groups. If $`e=0`$, every step must be paid. In particular, prescribing any disjoint pairs first gives a triangular set of witnesses against their actual proposed maxima. These are consequences of minimality and exact rebuilding. They do not require an optimal old signed suffix to be a maximum tree.

**When the earlier gates can be charged.** Suppose there are incompatible sets $`E_i`$, one chosen type $`c_i\in E_i`$ each, and a common full-dimensional anchor type. Assume a dominated reading touches the anchor and every $`c_i`$. For each $i$ suppose a second dominated reading touches the anchor, every other $`c_j`$, and $`E_i\setminus\{c_i\}`$. Subtract the first reading from each of the latter. These differences vanish on the anchor and have a diagonal, nonzero evaluation matrix at interior points of the chosen cells. Indeed the $i$-th replacement cannot touch $`c_i`$ without contradicting incompatibility. All differences are independent modulo raw linear functions, because a linear combination that is raw vanishes on the open anchor and is therefore zero. This bounds their number by $r$. A simultaneous exchange condition of this kind supplies an earlier-gate charge. Simply being independent as point measures does not, as shown by [the intrinsic clique](directions.md#what-this-forces-before-a-cut). The exchange condition itself implies that all chosen types are compatible together, so it cannot account for even two vertices of a clique chosen as the two pivots.

## A genuine minimum, two orders and a shared repair

For $`m=2`$ the scores are $`0,B,C,D`$ with $`B,C,D`$ free real coordinates since the pair price is $`D-B-C`$. Use gates

```math
                A=\max(0,B),\qquad E=\max(C,D),\qquad \max(A,E).
```

Three are necessary. With fewer raw gap rows there is a nonzero common kernel direction on which the circuit is linear, impossible for the support of this full-dimensional simplex. Keep only $A$. Three readings suffice and are necessary, since on the open halfspace $`B\lt0`$ every reading is linear and there are three possible open winners. There are six intrinsic types. Pair the types of winners zero and $C$ on $`B\lt0`$, and those of winners $B$ and $C$ on $`B\gt0`$. Leave the two $D$ types together.

At $`(B,C,D)=(-2,0,-3)`$ and $`(2,2,-3)`$ use the two endpoints obtained by moving $C$ one unit either way in (5) of [the directions proof](directions.md). Both pairs are incompatible. The response rows on $`\max(0,C),\max(B,C)`$ form the identity. Instead use the available $A$ for both first-winner readings. One $`\max(A,C)`$ then works for both unions, detecting **every** witness on either. The resulting readings even coincide and the last comparison with $D$ restores the optimal three-gate graph. The two conflicts use different types and three distinct winners. Arbitrarily many copies of just the first conflict by subdivision would still need only its one repair.

Finally fix the second bit to zero at prices $`(0,-3,1)`$ in original coordinates. The scores are $`0,0,-3,-2`$. The order keeping $A$ first has $`(r,\tau)=(1,1)`$. The order keeping $E$ first has $`(r,\tau)=(0,2)`$, since its derivative is linear. Both give the exact one-gate child. The second order also illustrates a genuine suffix of ties after a strict prefix. [Exact checks](minimum.py) test the types, response rows and two orders. The identities and minimality argument apply to all real prices.

This analysis changes the suffix and prices its complete replacement. It does not infer a saving from changes that happen to be invisible through the old suffix.
