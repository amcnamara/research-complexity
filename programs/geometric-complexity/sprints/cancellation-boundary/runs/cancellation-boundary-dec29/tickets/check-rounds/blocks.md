# Packing the first answer space

This checks the geometric and combinatorial part of [the two-batch review](review.md). I use the [pinned packing lemma](https://github.com/amcnamara/research-complexity/blob/963e48fe4da1343454330ae6d804aa947f4d8c4f/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md#L3-L19). The important feature is the **maximum** of many independently priced blocks on one face. A second observation tailored to one block could consume all variations of that block.

Write $`D_v=v(v+1)/2`$ and $`M(t)=256t\lceil\log_2(8t)\rceil`$. Fix $`t\ge1`$, $`r=2^a`$ with $`a\ge1`$, and

```math
J=\lceil D_N/D_t\rceil,\qquad u=6ar+J,\qquad N-u\ge r,\qquad
A=N(u+1)+\lceil(1+64M(t))N^2/r\rceil.
```

For a space $K$ of prices on $`C_N`$ of dimension $`c\gt A`$, the goal is a single exposed face $F$ and a linear substitution $I$ into $K$ satisfying

```math
h_F(I(v))=\max_{1\le i\le j}h_{C_t}(v_i),
\qquad j=\lceil(c-A)/D_t\rceil\le J.
```

Here the $`v_i`$ are independent price vectors. The exposing score can be taken from a finite list with gap at least one. A bound on the norm of $I$ must work for all admissible $K$ with the same dimensions.

## Internal and cross sums

First consider only $b$ labels. Let $`z_{vw}=z_{wv}`$ be vectors on distinct pairs, with $`z_{vv}=0`$. Set $`B(f,g)=\sum_{v,w}f_vg_wz_{vw}`$. If the pair vectors span dimension $`d_0\ge16bM(t)`$, there are $t$ disjoint indicator vectors $`a_i`$ such that the $`B(a_i,a_j)`$ for $`i\le j`$ are independent. The diagonal is twice the internal edge sum. A construction giving just cross sums could lose the needed singleton coefficients.

Here is my check of the [selection argument](https://github.com/amcnamara/research-complexity/blob/963e48fe4da1343454330ae6d804aa947f4d8c4f/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md#L21-L60). Put $`M=M(t)`$ and $`p=1/(32t)`$. After $k$ groups let $U$ be the unused labels. Let $`H_i`$ be spanned by $`B(a_h,e_v)`$ for $`h\le i`$ and **all** labels $v$. Only the test columns below are restricted to unused labels.

* The rank $d$ of the edges inside $U$ modulo $`H_k`$ must stay at least $`d_0/2`$.
* For $`i\le k`$ the columns $`B(a_i,e_v)`$ on $U$ modulo $`H_{i-1}`$ must have rank $`r_i\ge M`$.
* For each $i$, the existing list $`B(a_i,a_h)`$ with $`i\le h\le k`$ must be independent modulo $`H_{i-1}`$.

Assume $`k\lt t`$. The unused stars span the unused edges. Some anchor $v$ has star rank $`R\ge d/b\ge8M`$ in the edge quotient. The whole anchor star on all labels has rank at most $b$. Since $`d\gt b`$, there is an unused edge $`wz`$ outside that star plus $`H_k`$. It avoids the anchor.

On the remaining unused labels draw independent bits $`\xi`$ of mean $p$. Consider all eight candidates $`f=\xi+\alpha e_v+\beta e_w+\gamma e_z`$ for binary toggles. For lower bounds on surviving ranks discard all three special labels as well as the support of $`\xi`$. The old bases in the estimates are chosen before drawing the bits.

1. At most $`3b`$ edges of a basis of size $d$ touch a special label. Each remaining basis edge meets the random support with probability at most $`2p`$. The probability of losing more than $`8pd`$ additional edges is at most $`1/4`$.
2. In each column basis of size $q$ for an old group or the anchor, lose at most three special labels. The random losses $X$ then satisfy $`\mathbb E 2^X\le(1+p)^q`$. Thus $`\Pr(X\gt8pq)\le e^{-4pq}`$ since $`8\ln 2-1\gt4`$. There are at most $t$ such bases.
3. For each old $i$, further quotient by its current list in the third condition. This costs at most $t$ dimensions. After omitting the specials, there remain at least $`r_i-t-3\ge M/2`$ independent columns. For a fixed toggle triple, condition on all random bits outside such a column set. The event that $`B(a_i,f)`$ vanishes in this quotient specifies at most one tuple of the remaining bits. Its probability is at most $`(1-p)^{M/2}\le e^{-pM/2}`$. This test uses the original columns before deleting the random support. There are at most $`8t`$ tests.

The union bound is $`1/4+t e^{-4pM}+8t e^{-pM/2}\lt1`$. Indeed with $`L=\lceil\log_2(8t)\rceil`$ we have $`pM=8L`$ and $`e^{4L}\ge16t`$. No independence between the tests is needed.

Now freeze a successful draw. Modulo the anchor star and $`H_k`$, the diagonal $`B(f,f)`$ is independent of $`\alpha`$ and its mixed difference in the other toggles is $`2z_{wz}\ne0`$. Choose $`\beta,\gamma`$ giving a nonzero diagonal there. This also forces a nonempty group. On the surviving columns, modulo $`H_k`$, the two candidate maps as $`\alpha`$ varies differ by the anchor map. Rank subadditivity gives one choice with new column rank at least $`((1-8p)R-3)/2\ge2M`$. All earlier tests cover that choice.

Enlarging $`H_k`$ costs at most $b$ further edge dimensions. Hence the updates obey

```math
d'\ge(1-8p)d-4b,\qquad r_i'\ge(1-8p)r_i-3 .
```

Iterating for at most $t$ steps leaves at least $`3d_0/4-4bt\ge d_0/2`$ and $`3(2M)/4-3t\ge M`$ respectively. The old quotients never change. In any dependence choose the **largest first index** having a nonzero coefficient. All smaller first indices disappear in its quotient. This contradicts the third condition and proves independence.

## One collection of readouts on reusable labels

Reserve $u$ control labels. Intersect $K$ with prices supported on data pairs only, at cost at most $`D_N-\binom{N-u}{2}\le N(u+1)`$ dimensions. Partition the data into $r$ nonempty nearly equal buckets. Each has size at most $`2N/r`$.

At each step work on the common kernel of every earlier block reading inside this intersection. Just before the last step its dimension is at least $`c-N(u+1)-(j-1)D_t\gt(1+64M(t))N^2/r`$ by the ceiling defining $j$. Earlier steps only have more room.

Choose a dual basis from coordinate edge evaluations. At most $`N^2/r`$ basis edges lie inside buckets by summing the bucket sizes times half the maximum size. One independent uniform representative per bucket retains any cross edge with probability at least $`(r/(2N))^2`$. The expected number of retained basis edges exceeds $`16rM(t)`$. Fix such representatives. Apply the preceding result to the coordinate evaluations on those labels in the current kernel.

For each group identify all its data bits, and pin every other data bit to zero. Group bits can vary independently. The coefficients of the resulting singles are the internal edge sums and the pair coefficients are the cross sums. Hence all $`D_t`$ readings are onto on the previous kernel. To realize prescribed old and new readings, realize the old ones first, then correct the discrepancy in the new ones inside that kernel. This proves joint surjectivity and justifies the dimension debit used above. The next step may reuse a label in a different group.

## One quadratic exposure

To check that the union is a face, make every data constraint part of one penalty. Use $j$ flags, exactly one per block, with exactly one set. Under that condition a block-dependent scalar is linear in the flags. Only unary penalties on other variables may be switched by multiplying by such a scalar.

* In each bucket use a proxy $y$. Pin it to zero if no data bit is active. If $d$ indicates whether a particular data bit $x$ in the bucket is active, use $`x-2xy+dy+2(1-d)x`$. For $`d=1`$ this is squared disagreement. For $`d=0`$ it is $`x(3-2y)`$, forcing just $`x=0`$. At most one data bit is active in a bucket.
* For a conditional equality of $x$ with $y$ use a fresh relay $z$ and charge $`d(x+y)+5z-3dz-2z(x+y)`$. If enabled, this is the sum of the two squared disagreements with $z$. Otherwise the cost is at least $z$ and vanishes whenever $`z=0`$.
* Route the proxies into consecutive groups on fixed wires. Pair inputs and pair outputs. A permutation induces a degree-two bipartite multigraph on the pairs. Alternating colors on each even cycle, including parallel edges, define two permutations of half the size. Route them recursively between the first and last layers of switches. Two wires need one layer. This gives $`2a-1`$ layers, each with $`r/2`$ switches. Enable the two desired links among the four at each switch. Impose conditional equality between consecutive outputs within each group.
* The wires including proxies use $`2ar`$ bits, switch relays use $`2r(2a-1)`$ and the last relays use at most $`r-1`$. With flags this fits $u$. Pin spare controls to zero.

Multiply $`(1-\sum_i f_i)^2`$ by one plus the sum of absolute coefficients of the other expanded penalties. On invalid flags this dominates every negative contribution. On valid flags all summands are nonnegative. All and only the intended data assignments extend with zero penalty. Negate the score and omit its constant to expose the face with integral gap at least one. The variable prices are confined to data pairs, so the controls contribute no block-dependent affine offset. This proves the desired maximum identity.

## Uniform inverse check

The following argument also applies to the second batch. For fixed dimensions, suppose a finite list of maps $H$ to a common output space is such that every eligible subspace $V$ has an onto restriction for some $H$. In the two applications all subspaces of the given dimension in a fixed ambient space qualify. Write a basis of $V$ as columns of $X$. Normalize a largest absolute square row minor to the identity by changing the basis. By row replacement and Cramer's rule every entry now has absolute value at most one. The larger family of all matrices in this box with some such identity minor is compact and has full column rank throughout.

The largest absolute output-order minor of $`HX`$ over the finite list and all column choices is positive on this compact family. Its minimum is therefore positive. For maximizing columns $P$ use the inverse $`X_P(HX_P)^{-1}`$, bounded uniformly by cofactors. At the first batch take a subspace of dimension exactly $`c-N(u+1)`$ inside the data-pair intersection. All possible joint readings form a finite list and the same construction above works for every such subspace. At the second batch use the entire space of all block scores as ambient space and the full coefficient maps in [the review](review.md#second-batch). This avoids choosing an inverse of a poorly conditioned projection just because it has nonzero rank.
