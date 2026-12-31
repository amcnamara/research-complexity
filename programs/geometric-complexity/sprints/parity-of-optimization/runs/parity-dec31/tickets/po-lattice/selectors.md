# Disjoint winning sets still allow one maximum of exponential rank

The [first test](volume.md) reuses a common apex and a small pool of words. Here both restrictions can be removed. The price guarantee changes. It includes an open neighborhood of each prescription, with a uniform radius, and **fails elsewhere in the same normal cone**.

## A family of genuine ties

Let $`k\ge2`$ be a power of two and $`m\ge3`$ odd. Use $`n=k+1+m`$ bits, with selectors $`0,\ldots,k`$ and $m$ further bits called tags. In coordinate subscripts $i,j$ stand for selectors, $a,c$ for tags. Write $`v_i(b)`$ for the correlation vertex of selector $i$ alone and tag word $b$. Independently choose $`b_i\in\{0,1\}^m`$ at every selector. At the integer price

```math
 w_i=1-|b_i|,\qquad w_{ij}=-2,\qquad
 w_{ia}=2b_{ia}-1,\qquad w_a=w_{ac}=0
```

a word of selector set $S$ and tag word $z$ has loss from one equal to

```math
 (|S|-1)^2+\sum_{i\in S}\mathrm{dist}_H(z,b_i).
```

The full face is the $k$-simplex with vertices $`v_i(b_i)`$, by the selector coordinates. Every outsider loses at least one. This gives $`2^{m(k+1)}`$ different prescribed tuples.

## One polytope that passes the local tests

The following factors deliberately allow **inconsistent** copies of the same bit. Use $`[0,v]`$ for a segment and $e$ with a subscript for a coordinate point. For each selector take

```math
 \begin{aligned}
 A_i={}&\{e_i\}+\sum_a [0,e_{ia}+e_a]\\[0pt]
 &+\sum_{a\lt c}\mathrm{conv}\{r e_{ia}+s e_{ic}+rs e_{ac}:r,s\in\{0,1\}\},\\[0pt]
 B_i={}&(m-1)\sum_a [0,e_{ia}],\\[0pt]
 T_i={}&A_i+\sum_{j\ne i} B_j,\qquad
 T=\mathrm{conv}\bigcup_{i=0}^k T_i .
 \end{aligned}
```

All atoms have nonnegative integral coordinates. Each segment or tetrahedron of $`A_i`$ costs a bounded number of binary additions and maxima. Repetition in $`B_i`$ costs at most $`O(m)`$ further additions after forming the segment sum. Even if each list of other summands is added separately, the total physical count is $`O((k+1)m^2+(k+1)^2)`$. Share each $`B_j`$. The same final binary maximum compares $`T_0`$ with the hull of the other $k$ bodies on all tests.

At the specified price each small factor exposes a point. Every tag choice associated to $i$ is its bit in $`b_i`$, by the strict signs of $`w_{ia}`$. In $`A_i`$ each cross coordinate occurs in one segment and $`m-1`$ tetrahedra. The tag singles and tag products each occur just once. Therefore $`T_i`$ exposes precisely

```math
 v_i(b_i)+t,\qquad
 t=(m-1)\sum_{j,a} b_{ja}e_{ja}.
```

The translation $t$ is common and even. Each small factor has a unit gap to other distinct vertices. Since these factors and the target have binary vertices before scaling, any price perturbation of sup norm less than $`1/(3D)`$ with $`D=n(n+1)/2`$ preserves all strict exclusions. Thus throughout this open set the entire winning face agrees up to the **same** $t$, including ties on every subface. In particular this covers relatively open patches in the true normal cones and all integral projections. It also gives equality of support modulo two at integral prices there and on positive dilations of the neighborhood. The latter statement uses homogeneity and integrality of the translation.

At each central price every reached small factor has a point face. The two inputs to the final comparison expose a point and a $`(k-1)`$-simplex. In the hull tree below the second input every reached face has dimension at most $`k-1`$. Thus the same physical maximum is the **only** reached gate introducing nonzero $k$-volume.

## Two identity matrices

Index columns by $`c=(c_1,\ldots,c_k)\in[m]^k`$. Keep the $k$ cross coordinates $`(i,c_i)`$ for $`1\le i\le k`$. Taking differences from selector zero removes $t$. The matrix is diagonal, with determinant $`\prod_{i=1}^k b_{i,c_i}`$.

1. Set $`b_0=0`$ and let each $`b_i`$ for $`i\ge1`$ have a single one in independently chosen position $`a_i`$. The answer is $`[a=c]`$. The identity has order $`m^k`$.
2. Take $`m=2k+1`$. Give each $`i\ge1`$ its own pair of tag positions. A row chooses one position per pair and puts the same word of these $k$ chosen ones in **all** slots, including slot zero. A column chooses one position per corresponding pair. Again the answer is equality, giving order $`2^k`$. Two different rows have disjoint vertex sets, since every word carries its row's tag pattern.

Thus even after excluding shared winning words, the price-by-coordinate rank at one comparison is $`2^{\Omega(n)}`$ for this sequence. This tests the proposed local charge and does not add gate counts across prices.

## A failure within the same true cone

In every slot choose the tag word with just tag one present. Keep that prescription but move to the following price. Give selector singles weight $2$, selector pairs $-10$, and cross coordinates with tag one weight $2$ and all other cross coordinates weight $-1$. Give tag two weight $2$ and the tag pair $`\{1,2\}`$ weight $-2$. All omitted prices are zero.

With no selector the true value is at most $2$. For $`r\ge2`$ selectors the score is at most $`4r+2-10\binom r2\lt4`$. With one selector any other tag beyond the first two hurts. The four scores at tag patterns $`00,10,01,11`$ are $`2,4,3,3`$. Thus precisely the same simplex wins.

In each $`A_i`$ the segment for tag two now selects its nonzero endpoint. Every tetrahedron still selects the original bits, since the second cross price is negative and the coupling is nonpositive. The exposed point is changed by $`e_2+e_{i2}`$ where $`e_2`$ here denotes the tag single. Each $`B_j`$ is unchanged in its choice. All branches tie and the value becomes $`5+2(m-1)(k+1)`$, odd. Project onto the $k$ cross coordinates $`(i,2)`$ for nonzero selectors. The true projection is a point and the test projection is a translated unit simplex. This witnesses the missing condition **with the target face held fixed**.

## Checks and comparison

Run `python3 -B programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice/selectors.py` from the root. [The replay](selectors.py) checks the integer loss identity on every competing word for all $512$ prescriptions at $`(k,m)=(2,3)`$, factor multiplicities, the two determinant tables at $`k=2,4`$ (orders $`9,81`$ and $`4,16`$) and the fault arithmetic for up to eight selectors. The radius and general gate count are paper arguments.

At `c691460ccd4b460f8770211cf61912e67aab2ca0` compare [the mixed-face experiment](../../../../../mixed-faces/SPRINT.md), [the local signed agreement](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge/proof.md) and [the failure at other strict prices](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-mask-test/result.md). They already use one-hot selectors, independent bit prescriptions, local neighborhoods or the distinction between tests and other prices. The present control fixes all tags per slot and retains every product. It uses a positive lattice hull, one common even translation, and determinant tables attached to one final physical gate. No external circuit compiler, exact matching theorem or estimate on multiplication is used. Author evidence only, priority open.
