# A nearly full span of negative edges must evade a prescribed list

**EXTRACT · Full-dimensional extension of the [existence argument](existence.md).** One subspace is allowed to have only polylogarithmic codimension. Many further subspaces can cover arbitrary remaining edges provided each has larger codimension. The addition itself may be full-dimensional with arbitrarily large width in every direction. The price, translation and lift used for the table are common to all rows.

## 1. Statement and consequences

As before $`N=n+1`$, $`D=\binom N2`$, $`m=k(k+1)/2`$ and $`R=C_n+Q`$ has a real lift of $b$ inequalities. Take any integer $`1\le r\le D`$ meeting [condition (9)](existence.md#1-finite-statement), namely

```math
 \sqrt r\ge 2^{13}m^2\left\lceil\log_2\big(512(2r+1)/\sqrt r\big)\right\rceil .
```

Let $`V_1,\ldots,V_L`$ be any fixed list of linear subspaces of the output space. Write $`t_0=2r+1`$. Suppose there are integers $`l_j\ge t_0`$ with

```math
 \mathrm{codim}\,V_j\ge 129N l_j,\qquad
 \sum_{j=1}^L 4t_0^2\exp(-l_j/(16t_0))\lt 2^{-2r}.                \qquad (11)
```

Let $E$ be the span of all edge directions of $Q$ **outside the union** of the listed spaces. If $`\mathrm{codim}\,E\ge r`$, one can extract the table of [Section 1](existence.md#1-finite-statement) with at most $b$ inequalities. In particular $`b+1\ge2^{k/16}`$. An empty list is allowed, in which case the result is just the exact alternative.

For example one can add a box or a sum of many segments to an arbitrary body of codimension $r$ satisfying (9), provided the segment lines satisfy (11) as a list. Indeed a sum edge comes from faces summing to dimension one, so every nonpoint contribution to that edge is parallel to it. A box can have arbitrary side lengths. There is no splitting premise in the theorem.

**Finite test on a lift of the addition.** A body with $a$ inequalities in its lift has a fixed linear map from changes of the $a$ slacks to output changes. On the equation direction space, zero slack change implies zero output change by boundedness of the projected polytope. Factor the linear output through the slack map there and extend linearly to $`\mathbb R^a`$. This uses no particular section of the lift.

For $`1\le s\le\min(a,D)`$ use all $`\binom as`$ spans of the images of $s$ coordinate axes as the listed spaces, with $`l=\lfloor(D-s)/(129N)\rfloor`$. If (11) holds and $`b+1\lt 2^{k/16}`$, then more than $`D-r`$ independent negative edge directions each require changes on **more than** $s$ inequalities between any preimages of their two endpoints. Distinct edges may use the same inequalities. This conclusion follows by contraposition and makes no additive charge across edges.

For polynomial $`a,b`$, take $`k=\lfloor16\log_2(b+1)\rfloor+1`$ and choose $`r=O(k^8\log^2(2k))`$ sufficiently large for (9). For large $n$ and any fixed polynomial upper bounds, one can take $`s=\lfloor c n/(r\log_2 n)\rfloor`$ for some constant $`c\gt0`$. Indeed $`l=\Omega(n)`$ and $`\ln\binom as\le s\ln a`$, while $`r+\ln t_0=o(n/r)`$. We have $`a\ge D-r+1`$ by applying the empty list case and the rank of the same slack map. More generally after excluding **any** list of $`\exp(c'n/r)`$ spaces of codimension at least $`\epsilon D`$ for fixed $`\epsilon\gt0`$ and sufficiently small $`c'\gt0`$, the remaining edge directions still span more than $`D-r`$ dimensions.

## 2. Preserve the missing prices while avoiding the list

Use signed edge coordinates, transporting all direction spaces by the linear part. It suffices to treat a nonempty list. Choose $r$ independent price rows annihilating $E$, forming a matrix $Z$. Choose $r$ independent columns of $Z$. Designate their distinct endpoints as representatives, one per block. Designate one more representative outside the endpoints as the last block's anchor, using label zero there if it is outside the endpoints. There are enough labels by (11). Thus the number of blocks $t$ is at most $`t_0`$.

Assign each undesignated label independently to one block and one sign. Give it probability $`p=1/(16t)`$ of joining each successive early block conditional on being still unassigned. The last block receives every remaining label. At assignment give a fair independent sign. The designated representatives stay in their own blocks with sign plus. For each pair of different blocks the cross vector has the product of the endpoint signs on edges joining them, zero elsewhere. Let $P$ have these vectors as columns.

We need $`\mathrm{rank}(ZP)=r`$ **and** the image of $P$ disjoint from each listed space except for zero. For the first event take the determinant of the columns corresponding to the chosen edges between representatives. When all undesignated labels go to the anchor block, that determinant is the original nonzero minor for every choice of signs.

Here is a probability bound independent of the number of labels. Condition on their signs. In each undesignated position the probability of the anchor is at least $`15/16`$. Draw an alternative block with twice the original probability for each non-anchor block, putting remaining probability on the anchor. Toss a fair bit to choose between the anchor and this alternative. All draws are independent. Conditional on all alternatives, the determinant is a polynomial of degree at most $`2r`$ in the fair bits, since each edge uses at most two labels. It is nonzero on the all-anchor input. On the Boolean cube multilinear reduction preserves values and does not increase degree. A nonzero multilinear polynomial of degree at most $d$ is nonzero with probability at least $`2^{-d}`$. Fix the bits outside a highest-degree monomial arbitrarily. Its coefficient survives, so at least one setting of the remaining bits works by uniqueness of multilinear representation. Thus the rank event has probability at least $`2^{-2r}`$.

[Section 3](#3-avoidance-with-designated-representatives) bounds the failure probability of avoidance by the left sum in (11), so a single assignment works. No independence between the rank and avoidance events is needed.

Expose the target face enforcing every assigned sign relative to its representative. Each equality is obtained by maximizing the signed edge to that representative with the appropriate sign. The face is an affine copy of the correlation hull on $`t-1`$ bits, with linear part $P$ in signed coordinates. Take the exposing price generically as in [the exact reduction](existence.md#2-reducing-exact-codimension-to-a-small-ground-set). Every direction in the negative face lies in the image of $P$. Each edge of that face is an original edge, and it avoids all listed spaces. Edge directions span the directions of a polytope, for instance by improving edge walks to one generic optimum. Thus **all** negative differences in the face lie in $E$. Projection to the representative edges gives an addition annihilated by $ZP$ of rank $r$. The projected sum is exactly the smaller correlation hull plus that addition and the projection on the sum face is injective. Apply (8) there with zero diameter and $`N'=t\le2r+1`$. The table and all added rows are paid from the one positive lift, as in [Sections 3–5](existence.md#3-choose-the-outside-fixing-and-encode-all-products). The face and projection in this argument are allowed even though a nonrepresentative label may now repeat a selected bit or its complement.

## 3. Avoidance with designated representatives

The proof adapts [the signed partition argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`. The extra $`N l_j`$ in (11) absorbs the fixed representatives. Their interactions enter the random rank tests as fixed offsets.

Work modulo a single listed space, write $`l=l_j`$, and denote the images of edge axes by $`z_{vw}=z_{wv}`$, with $`z_{vv}=0`$. Let $`a_i`$ be the signed indicator of block $i$ and set

```math
 B(a,b)=\sum_{v,w}a_v b_w z_{vw},\qquad
 H_i=\mathrm{span}\{B(a_j,e_v):j\le i,\ v\text{ any label}\}.
```

It suffices for each $`i\lt t`$ that $`B(a_i,a_j)`$, $`i\lt j\le t`$, are independent modulo $`H_{i-1}`$. Take the largest first index in a putative relation. All smaller first indices vanish in that quotient.

**Available edges.** Removing axes incident to representatives costs at most $`Nt\le Nl`$ dimensions. From $`128Nl`$ independent remaining edge images take $`64Nl`$ crossing some bipartition into sets $A,B_0$ of undesignated labels, by averaging. Except with probability at most $`e^{-l}`$, at least $`32Nl`$ of these edges have both ends still available at the last block. Indeed assign each label weight equal to its selected degree divided by $N$, at most one. Total weight is $`128l`$. Let $X$ be the weight assigned early. Independence, probability at most $`1/16`$ per label and $`2^x\le1+x`$ for $`0\le x\le1`$ give $`\mathbb E 2^X\le e^{8l}`$. Loss of more than half the edges requires $`X\ge32l`$, yielding the bound.

**Rank at an early step.** Having exposed the earlier blocks, expose the choices at step $i$ on $`B_0`$ only. Check if at least $`32Nl`$ crossing edges remain between unused labels on the two sides. If fewer remain, the preceding loss event accounts for this. Modulo $`H_{i-1}`$ these images have rank at least $`31Nl`$. For each available $`v\in A`$ consider the map on the still available $`B_0`$ columns $`e_w\mapsto z_{vw}`$ in the quotient. Select $`16l`$ such maps in order, each of rank at least $`8l`$ modulo the images of its predecessors. Each earlier map absorbs at most $N$ dimensions, and at most $N$ maps span the remaining rank, so this is possible.

Condition on the other choices on $A$ at step $i$. The map $`e_w\mapsto B(a_i,e_w)`$ on the available $`B_0`$ columns is now a fixed offset plus the random linear combination of the chosen maps. At most one coefficient tuple gives rank below $`4l`$. The difference of two distinct tuples retains rank at least $`8l`$ modulo all maps before the last differing coefficient. Two maps of rank below $`4l`$ cannot have such a difference. The largest coefficient atom is $`1-p`$, so the failure probability is at most $`(1-p)^{16l}\le e^{-l/t}`$.

**Later steps.** Mark $`4l`$ independent columns on success. Conditional on that history, fewer than $`2l`$ survive to the last block with probability at most $`e^{-l}`$ by the same moment estimate with unit weights, since $`e^{l/4}2^{-2l}\le e^{-l}`$. For each later $j$, given the history just before step $j$, check whether at least $`2l`$ marks remain. If they do, at least $l$ are independent after further quotienting by $`B(a_i,a_h)`$ for $`i\lt h\lt j`$. Condition on the other choices at step $j$. Vanishing of $`B(a_i,a_j)`$ in this quotient specifies at most one coefficient tuple on the $l$ columns. This has probability at most $`(1-p)^l\le e^{-l/(16t)}`$, also at the final step with fair signs. If too few marks remain, their loss has already been charged. Each conditional estimate used only past information.

Summing one edge loss, at most $`t-1`$ early rank failures, $`t-1`$ mark losses and $`\binom t2`$ later tests costs at most $`4t^2 e^{-l/(16t)}`$ per space. A union bound proves the claimed simultaneous estimate.

## 4. What the edge test can miss

In the ordinary $D$ output coordinates take

```math
 Q=\{(z,t):0\le t\le1,\ 0\le z_i\le1+t\quad(1\le i\le D-1)\}.
```

This costs $`2D`$ inequalities. Choosing one lower or upper equality per $`z_i`$ exhibits an edge with direction $`(x,1)`$ for every $`x\in\{0,1\}^{D-1}`$. A space of codimension $h$ contains at most a fraction $`2^{-h}`$ of these directions. Its section at last coordinate one is empty or affine of dimension $`D-h-1`$, and that many coordinate readings suffice to distinguish points. Consequently a list covering all these edges, including one space of codimension $r$, would need $`2^{-r}+\sum_j2^{-\mathrm{codim}\,V_j}\ge1`$, incompatible with (11). Thus even a very cheap negative lift can evade this **global** cover test.

For $`n\ge k+2`$ take the last coordinate to be a pair outside the selected labels. Maximizing it gives a box face of $Q$ and fixes both of its endpoints to one on the target. The box control then gives an exact table on the other labels. This example tests the necessity of the cover hypothesis only. It neither defeats general extraction nor supplies a cheap positive lift.
