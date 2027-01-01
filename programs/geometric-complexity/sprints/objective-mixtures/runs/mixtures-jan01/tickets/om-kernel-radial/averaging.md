# Averaging cannot save one residual dimension

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author proof.** This is a barrier on the **full** [fixed common-winner mixture simplex](../../../../MODEL.md) for the specific centered $L$. Use $`r\ge4`$, $`k=3r`$, $`d=\binom k2`$ and [the notation and external premise here](radial.md#domain-and-premises). All widths and dimensions are over the reals. No regularity of the residual factors is needed.

## Sharp tradeoff

For any common $`M\ge0`$, suppose a nonnegative table $H$ of width $b$ on the pure masks is used by averaging, with a nonnegative remainder,
```math
       c_l(w_\lambda)+M T_l(w_\lambda)
         = \sum_A\lambda_A H(A,l)+R(\lambda,l).
                                                                         \qquad (13)
```
Let $q$ be the dimension spanned by the rows of $R$ **modulo affine functions on the vertices of $L$**. This means the ordinary dimension after taking the quotient by restrictions of all affine functions of $l$. Then
```math
                  b\ge\frac{(3/2)^k}{(k+1)^{10}}
                      \quad\text{or}\quad q\ge d-1 .                    \qquad (14)
```
The second threshold is sharp at $H=0$. Indeed the deficits are affine across vertices on each row, and the map $`w\mapsto(c_l(w))_l`$ is linear and constant across vertices at the uniform mixture. Its quotient rank is at most $d-1$.

For the joint table $`G_x+\gamma T_l`$ on any positive dilation use $`H(A,x,l)`$, $`R(\lambda,x,l)`$ and take the quotient by **all word-independent functions of the vertex**. With the same first alternative the sharp second threshold is $`q\ge d`$. At $H=0$ the pair words and zero word give exactly $d$.

In particular neither table can be obtained cheaply by averaging pure factors and adding only supporting slacks affine in the vertex. The radial conclusion also applies if almost $d$ extra directions beyond affine slacks are allowed. One may choose the averaged factors and the remainder anew, make arbitrary signed corrections in any kernel, and even pay nothing for the remainder in (13). Only the two final summands must be nonnegative. Taking $H=0$ explains why (14) alone gives no lower bound above polynomial for a free dictionary.

## A spanning set at one contact

Fix a pair $F$ of labels. Use the actual masks $`\mathcal A_F`$ meeting $F$, so that the $01$ word on $F$ has zero loss. Let $`\mathcal L_F`$ consist of vertices winning at some mixture with positive weight on **every** such mask and no others. Then
```math
                    \mathrm{aff}(\mathcal L_F)=\mathrm{aff}(L).         \qquad (15)
```

In fact the pair vectors of these masks span the kernel of the nonzero $01$ form by [the tight hyperplane proof, section 5](../om-dual-losers/payment.md#5-why-a-separate-payment-costs-exponentially-much), applied to two labels. Briefly, vanishing sums on masks containing a given label $a$ force the outside coefficients on $i,j$ to be $`-(c_{ai}+c_{aj})/(r-2)`$ by pair spanning on the remaining $(r-1)$-subsets. Applying this for both labels in $F$ shows that their coefficients to each outside label agree by taking all pair sums of differences. The displayed relation then fixes each of those coefficients from the one on $F$. This leaves exactly one dimension.

The kernel misses $e$ since the form is positive at $o$. Thus projecting the relatively open cone of all strictly positive combinations to $`e^\perp`$ gives an open set there. This is just a description of directions of actual mixtures. Normalization and removing the common direction preserve all winners and pair comparisons.

Any two distinct edge indices $i,j$ have both strict orders on these mixtures. To include edge $i$ and exclude edge $j$, omit a label of $j$ outside $i$, include $i$ and at least one nonomitted member of $F$, then fill to size $r$. Give the other masks small positive weights. Interchange the edges for the other order. Thus their equality meets the open set in a relatively open part of that hyperplane. Choose a point there avoiding all vertex ties whose differences are not parallel to $`e_i-e_j`$. This is possible since all differences lie in $`e^\perp`$ and only finitely many proper subspaces must be avoided.

A unique winner there would persist through both strict orders, contrary to [the supplied sign property](../om-check-inherit/review.md#the-word-rays-and-their-signs) for a centered pair difference. Hence two winners differ in a nonzero multiple of $`e_i-e_j`$. These directions span $`e^\perp`$, giving (15).

## What a zero forces

Write
```math
                  D(A,l)= c_l(w_A)-H(A,l).
```
The image of $D$ in the quotient has row rank $q$, since (13) gives the same image on pure rows and the other images are their averages. At a mixture defining $`l\in\mathcal L_F`$, the whole entry in (13) is zero by [the minimum on the closed cell](../om-kernel-boundary/tests.md#a-common-minimum-on-every-closed-cell). Each pure $c_l$ on $`\mathcal A_F`$ vanishes by nonnegativity, and so does each $H(A,l)$. Thus the row space of $D$ restricted to $`\mathcal A_F`$ vanishes on $`\mathcal L_F`$. By (15) it has trivial intersection with the affine functions. Consequently
```math
                       \mathrm{rank}\ D[\mathcal A_F,*]\le q           \qquad (16)
```
for **every** pair $F$. In particular for an affine remainder $D=0$ everywhere, since every mask meets some pair. This already forces the full unshifted payment.

For each $`2\le |V|\le2r`$ choose a column $`l(V)`$ winning at the [first kind of contact center](contacts.md#the-centers-and-the-claim). The normalized form there is $`G_V/E_V`$, where $G_V$ denotes the $01$ word. All masks hitting $V$ once or twice have positive mass there, so their $H$ entries vanish. After positive column scalings and restriction we have the signed matrix
```math
 D'(A,V)=g(|A\cap V|)-H'(A,V),\qquad
                    g(j)=(j-1)(j-2)/2,                               \qquad (17)
```
where $`H'=E_V H(A,l(V))`$ has width at most $b$ and vanishes at one and two hits.

For the joint version use columns $`(V,l(V))`$ instead, without rescaling. Moreover $`H(A,0,l)=0`$ for every mask and vertex. Each vertex wins at some strictly positive mixture, by its open winning set and density, and the zero word vanishes there. Subtract the zero-word column at the same vertex in the quotient. Thus $D'$ of (17) now has ordinary rank at most $q$ **on all masks**. This step uses the joint entries, including losers. The radial case uses (16) instead.

## Exact independence with larger intersections unspecified

Assume the first bound of (14) fails. There is a disjoint pair $B,S$ of $r$-sets with the following property. For every row $A$ and column $V$ in (17) with
```math
             |A\mathbin{\triangle} B|\le4,\qquad
             |V\mathbin{\triangle} S|\le4 ,
```
we have $`D'(A,V)=g(|A\cap V|)`$ whenever $`|A\cap V|\le2`$.

Indeed each positive product of $H'$ covers at most $2^k$ disjoint pairs by the [Kaibel–Weltge count, proof of Theorem 1](https://arxiv.org/pdf/1307.3543#page=3). Its two families avoid single hits. There are at least $`3^k/(k+1)^2`$ disjoint pairs of $r$-sets since the balanced trinomial coefficient is largest and there are at most $`(k+1)^2`$ coefficients. Each disjoint positive entry spoils at most $`(k+1)^8`$ choices by changing up to four bits on each side. Hence some balanced pair is unspoiled. The entries at one and two hits already vanish everywhere. The following argument never uses a prescribed value above two hits.

Write $`O=[k]\setminus B`$. Choose an incoming pair $`P_0\subset O\setminus S`$ and two different pairs $`F,R_0\subset B`$. Use the following rows.

* The base $B$ and all single exchanges removing $`i\in B`$ and adding $`j\in O`$.
* All double exchanges removing a pair $`R\subset B`$ and adding $P_0$. Omit the removal $R=F$ for the radial table.
* All double exchanges removing $R_0$ and adding any pair $`Y\subset O`$ other than $P_0$.

These are $`d-1`$ rows for the radial table, each meeting $F$, or $d$ for the joint table. Indeed with $`m=|O|`$ the full count is $`1+rm+\binom r2+\binom m2-1=d`$. All rows have distance at most four from $B$. We prove independence. Suppose a row combination vanishes. Denote the coefficients by $`\alpha,\beta_{ij},\lambda_R,\mu_Y`$ in the listed order. Put the omitted coefficient equal to zero if applicable. Write $`D'[U]`$ for a column at set $U$.

**Outside pairs.** For a pair $`Y=\{u,v\}\subset O`$, put $`C=S\setminus Y`$. Take
```math
      D'[C\cup Y]-D'[C\cup\{u\}]-D'[C\cup\{v\}]+D'[C].
```
All columns are allowed since $`r\ge4`$. Each tested row has at most two labels in $O$, so the mixed difference is exactly the indicator of containing $Y$. Thus every $`\mu_Y=0`$ and $`\sum_R\lambda_R=0`$.

**Single exchanges.** For $`i\in B,j\in O`$ let $`C=S\setminus\{j\}`$. Now take
```math
                   D'[C\cup\{i\}]-D'[C\cup\{i,j\}].
```
On the remaining rows the hit count is at most two since $`P_0\cap S=\varnothing`$. The difference is one exactly when $i$ is absent and $j$ present. Writing $`L_i=\sum_{R\ni i}\lambda_R`$ gives
```math
     \beta_{ij}+\mathbf1_{\{j\in P_0\}}L_i=0 .
```
Column $`S\cup\{i\}`$ gives $`\sum_{j\in O\setminus S}\beta_{ij}+L_i=0`$. Summing the previous identities over these $j$ gives the same sum with $2L_i$ instead of $L_i$. Hence $L_i=0$ and all single coefficients vanish.

**Base and remaining doubles.** Column $S$ gives $`\alpha+\sum_R\lambda_R=0`$, so $`\alpha=0`$. Finally column $`S\cup R`$ on the remaining doubles is one at removal $R$ and zero at all other removals by the intersection count. Thus every coefficient vanishes. All columns used were within four changes of $S$. Applying (16) or its joint counterpart proves (14) in both versions.

## Verification and limits

[Exchange.lean](Exchange.lean) checks zero forcing, the quadratic mixed difference, the finite sum eliminating single exchanges, and the row count. With Lean 4.19.0, trust zero and warnings as errors, the only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [exchange.py](exchange.py) verifies 471,156 ordered edge witnesses over $`3\le r\le10`$. For $`4\le r\le10`$ it checks the row counts and all tests used at each stage, with 1,077,244 radial and 1,081,864 joint entry uses. It rejects any use of an entry above two hits. The geometry of (15), dimension argument and general independence proof are by hand.

I compared the [earlier signed correction test](../om-kernel/cross.md), [DESCENT](../om-descent/descent.md) and [the tied swaps report](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md) for related rank charges. The dimension in (14) concerns the **remainder after an averaged nonnegative subtable**, with all the indicated affine or word-independent terms free. It does not measure the rank of a negative body, mixed cuts, or the dimension of signed changes between a particular choice of multipliers. The [source comparison](incidence.md#checks-and-comparison) includes the rectangle input. A further local semantic and lexical comparison on disjoint pairs, exchanges and rank defects did not settle priority. Independent verification remains open.
