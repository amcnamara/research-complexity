# Rank of changes hidden on a full binary face

**REPLACE · hand proof · structural lower bound.** The [hour-four report](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135` applies the [digit lemma](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f` to two slack lists, preserving the full binary cube. It forces any nonzero projected change to use many physical positions outside each prescribed space. The [two-bank argument](coded.md) at `04c96cd3eb5f848fba300d21059a4644eca9c773` makes that cost proportional to matrix rank on a smaller word family. Here both properties hold together. The new step is a second derivative test controlling a change of rank $r$ even when the prescribed space has dimension much larger than $`rt`$ for $t$ digit groups.

## 1. One face and both marginal columns

Let $`C_n`$ be the correlation polytope, representing a word $x$ by the symmetric matrix $`xx^\top`$, with singles on the diagonal. Use the [sprint](../../../../SPRINT.md) real lifts of $Q$ and $`R=C_n+Q`$, fixed with $`a+b\le n^3`$ inequalities, $n$ sufficiently large. Put
```math
    l=\log_2(n+1),\quad k=\lfloor n/2\rfloor,\quad
    t=\lfloor n/(160l)\rfloor,\quad L=(n+1)^{64}.
```
Allow any collection of at most $`2^{n/128}`$ fixed subspaces of the **joint physical slack space** $`\mathbb R^{a+b}`$, each of dimension at most $`t^2/32`$. Include the zero space as an extra option. The collection precedes the choice of face.

**Claim.** There is one common exposure and principal projection retaining $`C_k`$, with the following property. Take arbitrary real linear combinations $w$ of differences of joint slack columns on the exposed faces. Write $X$ for the corresponding combination of projected **positive minus negative** output differences. For every prescribed space $U$ and every $`u\in U`$,
```math
        s=|\mathrm{supp}(w-u)|\quad\Longrightarrow\quad
        \mathrm{rank}(X)\le \frac{4096\,s\,l}{n}.                   \qquad (1)
```
Thus the physical cost of hiding a change of rank $r$ outside each such space is at least $`nr/(4096l)`$. The claim holds for each lift alone by keeping the other fixed. It permits arbitrary representatives and independent nonwinning translations at the two ends. Translation terms cancel when the negative columns are subtracted. All later prices, choices of controls, histories and erasures may depend on the selected face.

In particular the [prefix report](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` applies on this same pair with three banks of size $`\lfloor k/3\rfloor`$. The root mask tests use the actual projected pair. All restrictions and projections cost only equations and affine outputs. The test can be applied afresh after ordinary padding of combined cost at most $`a+2b`$ or arbitrary changes of presentations. The polynomial budget holds eventually on any hypothetical subcubic sequence.

## 2. The finite grid event

Use the digits of $t$ integers $y$ occupying $`b_*=\lceil\log_2(k(L-1)+1)\rceil`$ bits each. This fits because $`b_*\le 66 l`$. Choose a uniform independent grid matrix $`A\in\{0,\ldots,L-1\}^{t\times k}`$ and impose $`y=Ax`$ for the $k$ retained bits $x$, pinning unused bits to zero. Negative squared errors maximized on the binary display expose this target face. Every retained word has a completion. As in the digit lemma, take a generic exposing price to put both summand directions inside the direction space of the target face. The finitely many vertex ties outside it can be avoided.

Let $P$ be the fixed linear map from joint slack changes to the positive output change minus the negative one, **compressed** to the first $k$ bits and the $t$ weighted digit readings. Compression sends the symmetric matrix $Z$ to $`B Z B^\top`$, where $B$ takes the indicated bit and digit readings. This map precedes the choice of $A$. Existence with unbounded fibers follows from the line argument in [the two-bank proof](coded.md). For any $w$ in the claim, $`S=Pw`$ satisfies
```math
         S V=0,\qquad V=V(A)=\begin{bmatrix}A^\top\\-I_t\end{bmatrix}.
                                                                    \qquad (2)
```
Indeed every compressed target atom is the outer product of $`(x,Ax)`$ with itself. The leading $k$ by $k$ block of $S$ is $X$. For a fixed subspace $W$ of symmetric matrices of order $`k+t`$ call $A$ bad at rank $r$ if some $`S\in W`$ satisfies (2) with $`\mathrm{rank}(X)\ge r`$. For $`1\le r\le k`$ we prove
```math
   \dim W\le t^2/16\quad\Longrightarrow\quad
           \Pr[A\ \mathrm{bad\ at\ rank}\ r]\le 2^{-nr/32}.          \qquad (3)
```
No independence of the selected witness $S$ and $A$ is required.

## 3. A polynomial rank test on the bad grid points

Write $`d=\dim W`$. Group the bad points by the rank $h$ of the linear map
$`W\to\mathbb R^{(k+t)\times t}`$ sending $S$ to $`S V(A)`$. In each nonempty group there is a **single polynomial** $`S(A)\in W`$ of degree at most $h$ witnessing badness at every grid point of the group.

To see this, choose $`h+1`$ members of $W$ and $h$ linear forms on the image ambient space. Apply the forms to the images, obtaining an $h$ by $`h+1`$ matrix. Use its alternating maximal minors as coefficients of the chosen members. At a given bad point we could take the first $h$ images independent, the forms separating them, and the last member a witness in the kernel. Thus nonvanishing of the first determinant and of some minor of order $r$ in the leading block of the combination is possible there. Fix one such minor at each point. The required nonzero polynomials in the choices have nonzero product over the **finite** group. One real choice works for all its points. At any of these points the forms are injective on the image, so the combination lies in the kernel. For $`h=0`$ take a generic constant member, with the empty determinant equal to one.

Define $`F(A)=S(A)V(A)`$. Subdivide the group by the rank $j$ of the differential $`DF(A)`$, with matrix spaces identified with coordinate spaces. Use the polynomial list $G$ consisting of $F$ and all minors of size $`j+1`$ of $`DF`$. Every point of the subgroup satisfies $`G=0`$. The degrees of this list are at most $`(n+1)^4`$, since $`h,j\le n^2`$.

**At each point of this subgroup,**
```math
                         \mathrm{rank}\,DG\ge rt/4.                  \qquad (4)
```
Work at that point with $`T=\ker DG`$ and $`H\in T`$. We have $`DF[H]=0`$. The derivatives of the indicated minors also vanish along $H$. For a matrix of rank $j$ this means its derivative takes the kernel into the image. Indeed put the matrix into identity-block form by constant bases and differentiate each bordered minor. Its derivative is the corresponding complementary entry. The new minors are linear combinations of the original ones by multilinearity. Apply this to $`DF`$ and its kernel vector $H$ to obtain
```math
                     D^2F[H,H]\in\mathrm{im}\,DF.                   \qquad (5)
```
This step uses polynomial equations only. No curve of solutions through the point is needed.

Write $`\dot V=[H^\top;0]`$ in stacked notation and $`\dot S,\ddot S`$ for the derivatives of $S$ in direction $H$. Since $`S V=0`$ and $`\dot S V=-S\dot V`$, symmetry gives
```math
 \begin{aligned}
 V^\top\mathrm{im}\,DF &\subseteq V^\top W V,\\[0pt]
 V^\top D^2F[H,H] &=V^\top\ddot S V+2V^\top\dot S\dot V\\[0pt]
     &=V^\top\ddot S V-2H X H^\top .
 \end{aligned}
```
Here $`V^\top W V`$ denotes the compressed subspace. Combining with (5) yields $`H X H^\top\in V^\top W V`$ for every $`H\in T`$.

The trace-orthogonal complement of $`V^\top W V`$ inside symmetric matrices of order $t$ has codimension at most $`t^2/16`$. It contains a symmetric matrix $`B_0`$ of rank at least $`t/2`$. Otherwise diagonalize a member of maximum rank $m$ there. By the same bordered-minor argument every member is zero on its complementary block, imposing $`(t-m)(t-m+1)/2\gt t^2/16`$ independent conditions, a contradiction. Thus $T$ is totally isotropic for
```math
                     H\longmapsto\mathrm{tr}(B_0 H X H^\top).
```
Indeed this form vanishes throughout $T$, so polarization gives the bilinear assertion. Its rank is $`\mathrm{rank}(B_0)\mathrm{rank}(X)\ge rt/2`$ by diagonalizing both symmetric factors. A form vanishing on a subspace of codimension $c$ has rank at most $`2c`$, by writing its matrix with a zero square block. This proves (4).

## 4. Counting without a smoothness assumption

Put $`q=\lceil rt/4\rceil`$, $`D_*= (n+1)^4`$. Within one subgroup take $q$ generic linear combinations of the polynomials $G$. Their differentials are independent at all grid points of this subgroup by (4) and the same finite nonvanishing argument. At each such point some $q$ input coordinates witness this by a nonzero Jacobian determinant. Sum over their choices and fix the remaining coordinates arbitrarily on the grid.

For $q$ polynomials $p$ of degrees at most $`D_*`$ in the remaining $q$ variables, the number of common zeros with nonsingular Jacobian is at most $`\binom{qD_*}{q}`$. Here is the elementary argument needed on the finite set. For any such zero $a$ telescope one coordinate at a time to write
```math
     p(z)-p(a)=M_a(z)(z-a),\qquad M_a(a)=Dp(a)
```
using polynomial divided differences of degrees at most $`D_*-1`$. At any other common zero $z$ the nonzero vector $`z-a`$ lies in the kernel. Hence $`\det M_a`$ separates $a$ from all other zeros and has degree at most $`q(D_*-1)`$. These polynomials are independent, proving the count by the number of monomials.

There are at most $`(n+1)^4`$ pairs of ranks $`(h,j)`$. Therefore
```math
 \Pr[A\ \mathrm{bad\ at\ rank}\ r]
  \le (n+1)^4\binom{kt}{q}\binom{qD_*}{q}L^{-q}
  \le (n+1)^{4-56q}.
```
We used $`kt,q\le n^2`$. Since $`t\ge n/(320l)`$ eventually, this implies (3).

## 5. All erasures, including large sets

For each $r$ put $`s_r=\lfloor nr/(4096l)\rfloor`$. To prove (1), for every prescribed $U$ and every set $I$ of at most $`s_r`$ physical positions, use
```math
                 W=P(U+\mathbb R^I),\qquad d\le t^2/32+s_r.
```
If $`d\le t^2/16`$, use (3). Otherwise $`d\le2s_r`$, and a simpler count suffices. The lower left block of $S$ equals $`A X`$ by (2) and symmetry. Fix an invertible minor of order $r$ in $X$ and condition on columns of $A$ outside the chosen row indices of that minor. As in [the two-bank proof, equation (3)](coded.md), $`tr`$ independent grid entries must be rational functions of $d$ parameters with degrees at most $r$. For each forced numerator $`p_i`$, common denominator $b$ and desired value $`v_i`$, take the product of $`p_i-wb`$ over the other $`L-1`$ grid values $w$. Multiplying over entries separates the chosen tuple from all others at denominator-nonzero witnesses. The interpolation degree is at most $`(L-1)tr^2`$. Thus including all choices of minor the probability is bounded by
```math
 (n+1)^{2r}L^{-tr}\binom{d+(L-1)tr^2}{d}
    \le(n+1)^{2r-64tr+68d}\le 2^{-nr/32}
```
for sufficiently large $n$, using $`d\le2s_r`$ and $`t\ge n/(320l)`$. This elementary grid count alone would lose the large prescribed spaces at small ranks.

Finally the probability of any failure is at most
```math
             \sum_{r=1}^{k}(2^{n/128}+1)(n^3+1)^{s_r}2^{-nr/32}=o(1).
```
On a successful choice any rank $r$ change requires $`s\gt s_r`$ outside each $U$, proving (1).

## 6. Consequence and the first missing inference

After the exposure, even the choice of which prescribed space to ignore and which physical positions to erase can depend on all the prices and all the representatives. For a fixed such choice, let $`\mathcal E`$ be the space of projected changes invisible modulo that space and the erasures, using the span of all joint face differences. By (1) its maximum matrix rank is at most $`4096sl/n`$. As in the [two-bank proof](coded.md), take the kernel of a maximum-rank member. Every invisible matrix restricts to zero as a bilinear form on that kernel, by differentiating the bordered minors. Thus all principal bilinear readings on one subspace of codimension at most $`4096sl/n`$ survive simultaneously. A single linear map through the quotient slack space reads them. It is fixed across all prices and all translations. This includes all products of surviving payload vectors with surviving control-minus-mask vectors on the selector parent, by intersection with the respective coordinate and graph subspaces. For $`s=o(n^2/\log n)`$ each of the two intersected dimensions is at least $`\lfloor k/3\rfloor-o(n)`$.

This measures a signed change on both lists after cancellation, even when many earlier translations are used. The observation map need not use nonnegative coefficients and need not be carried by the newly tight positions. No bound on the total number of distinct such positions over the tree follows here. In particular a high-rank output difference can use exactly the same slacks as another one. The [unrestricted decision](../../../../../../OBLIGATIONS.md) remains open.
