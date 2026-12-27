# Matrix weights at every site still give a polynomial rank ratio

**Candidate for the positive product.** Put $`N=n(n+1)/2`$ and $`w_i=a_i b_i`$ on the [same triangle](scan.md). At site $i$ take four arbitrary finite matrices $`W_i(a_i,b_i)`$ over $K$, of a common shape for that site. All dimensions are free. Let $Q$ be an arbitrary matrix function of the whole product word. Test the exact identity by the block matrix

```math
T(a,b)=Q(w)\otimes\bigotimes_i W_i(a_i,b_i).
```

Keep all auxiliary indices when restricting to a legal rectangle. If $H$ is the largest such rank, then for an absolute constant $C$,

```math
\mathrm{rank}_K T\le C(N+1)^2 H. \qquad (1)
```

This includes singular and rectangular weights, over finite fields as well. The [scalar normalization](weighted.md) need not be possible here. The global function $Q$ may impose arbitrary correlations among the products. Only the extra dependence on private bits is required to factor as displayed. The result concerns a family of rank witnesses, leaving the cost of an arbitrary exact identity open.

## Why the two matrices at a site come in balanced numbers

For each site form two matrices indexed also by its private bits,

```math
E=\begin{pmatrix}W(0,0)&W(0,1)\\ W(1,0)&0\end{pmatrix},\qquad F=\begin{pmatrix}0&0\\0&W(1,1)\end{pmatrix}.
```

Thus after index permutations the entire test is the sum over product words of $`Q(w)`$ tensored with $`E_i`$ or $`F_i`$ according to bit $`w_i`$. An **erasure** at $i$ keeps just the words with $`w_i=0`$. A selection of one keeps just $`w_i=1`$.

Use the Kronecker decomposition for a pair of matrices over a field, in the form of [Futorny, Rybalkina and Sergeichuk, equations (2) and (3), page 3](https://arxiv.org/pdf/1403.2645v2#page=3). Simultaneous invertible changes of rows and columns put $`E,F`$ in direct sums with these pairs of blocks.

* There is a pair $`(I_m,B)`$ with $B$ invertible, possibly of size zero.
* The other pairs are $`(I_h,J_h)`$, $`(J_h,I_h)`$, $`(L_h,R_h)`$ and $`(L_h^\top,R_h^\top)`$ for $`h\ge1`$. Here $`J_h`$ is a nilpotent Jordan block. The two rectangular matrices are the identity with its last or first row removed.

Let $p$ count copies of $`(1,0)`$ coming from $`h=1`$. **Then $`p\ge m`$.** To see this define

```math
t=\mathrm{rank}E,\quad k=\dim E(\ker F),\quad l=\dim E^\top(\ker F^\top).
```

These integers are invariant under the changes of basis and additive across summands. Before changing basis, $k$ bounds the rank of the first block column of $E$, and $l$ bounds that of the first block row. The vanishing lower right corner gives $`t\le k+l`$ by adding the first block row and the remaining part of the first block column, padded by zeros.

In the direct sum, the contribution to $`k+l-t`$ is $`-m`$ from the invertible pair and one from each $`(1,0)`$. It is $`2-h\le0`$ for $`(I_h,J_h)`$ with $`h\ge2`$ and $`1-h\le0`$ for $`(J_h,I_h)`$. For a rectangular pair at least one of the two kernels is zero and the other can contribute at most $t$ for that pair. Thus $`0\le k+l-t\le p-m`$.

Group $m$ of the constant copies with the invertible pair. The resulting pair is

```math
(E',F')=\left(\begin{pmatrix}I_m&0\\0&I_m\end{pmatrix}, \begin{pmatrix}0&0\\0&B\end{pmatrix}\right). \qquad (2)
```

Every remaining summand permits erasure without increasing rank. In fact for each remaining pair $`(U,V)`$,

```math
\mathrm{rank}(U\otimes X)\le\mathrm{rank}(U\otimes X+V\otimes Y) \qquad (3)
```

for arbitrary matrices $`X,Y`$ of equal shape. Keep the rows and columns of the ones of $U$. Up to reversal or transposition of the block pattern the result is block triangular with copies of $X$ on the diagonal and copies of $Y$ next to that diagonal. In each diagonal copy retain the same nonsingular minor of $X$ of order its rank. This proves (3), also when $`U=0`$. It applies after any selections at other sites.

## Charging ranks after changing bases

The changes at different sites act on different tensor factors. This splits $T$ into a direct sum indexed by choices of a summand at every site. Within one choice write $D$ for the sites of form (2) and $R$ for the others. Let $M$ be this component. Write $`h_v(M)`$ for the rank after keeping the exact product pattern of label $v$. This is an erasure at the apex for the apex condition. For a generation label it selects one at its site and erases the actual children.

These are selections in the **sum over words**, regardless of the current bases. For each label they commute with the direct sum. Hence

```math
\sum_M h_v(M)\le4H. \qquad (4)
```

Indeed, perform the selection first in the original private indices. For each prescribed zero product split into Alice zero or Alice one and Bob zero. At most two zero products are prescribed. The selected matrix is therefore a sum of at most four padded legal submatrices. Now change bases. This avoids assuming that a change of basis mixing private bits preserves individual rectangles.

For a component $M$ erase sites of $R$ from bottom to top. Charge the rank of each removed piece and of the final remainder. For the piece selecting one at $`v\in R`$, let $U$ be the strict descendants of $v$ belonging to $D$. All other sites may be treated as auxiliary indices. Split the blocks in (2) at every site of $U$ into their two diagonal positions. This gives ranks $`r(S)`$ indexed by subsets $`S\subseteq U`$ using the second position exactly in $S$. Their sum is the rank of this piece.

Apply the [anchored cut estimate](toggles.md#the-uniform-cut-estimate) on $U$ with absent children ignored, as in [the mixed case](weighted.md#peeling-the-exceptional-sites). Here are the precise charges for this use.

* For the anchor, require the first position at every immediate child of $v$ in $U$. The corresponding rank sum is at most the rank after erasing these children. The first position uses only $`E'`$ and remains a submatrix of the erasure. Other children were erased already. By (3) the anchor costs at most $`h_v(M)`$.
* At a legal toggle at $`i\in U`$ the children in $U$ are in their first positions. For fixed other positions compare $`I_m\otimes X`$ and $`I_m\otimes X+B\otimes Y`$. Their absolute rank difference is at most the rank of $`B\otimes Y`$, precisely the contribution of the selection of one at $i$. Summing over these positions costs at most $`h_i(M)`$. Indeed the contributing blocks form a submatrix after selecting one at $i$ and erasing its children. Every actual child outside $U$ belongs to $R$ and was erased earlier. The other earlier erasures contract by (3).

The anchor has uniform probability at least $`1/4`$. The cut estimate and threshold summation therefore bound the piece by an absolute constant times $`h_v(M)+\sum_{i\in U}h_i(M)`$. The same proof applies to the final remainder with all of $D$ and the apex condition as anchor. If the apex was already erased the remainder costs at most the apex charge directly. Thus the rank of $M$ is at most an absolute constant times $`(1+|R|)\sum_v h_v(M)`$, summing over all labels. Sum over components and use (4) for each of the $`N+1`$ labels to obtain (1).

## Verification

[Lean](Pencil.lean) checks the rank perturbation, the corner inequality for projections and the summation giving the pairing count from the block inequalities. The canonical decomposition is the cited theorem. Its application, the triangular minors, the tensor splitting and the use of the cut inequality are written arguments.

[The replay](pencil.py) checks all 65,536 binary four-by-four weight matrices with two rows and two columns for each private bit value. It counts the invertible dimension from the gcd of maximal nonzero minors of $`E+xF`$, after removing the power of $x$. Indeed those minors generate an invariant ideal by Cauchy–Binet. In direct sums of the displayed blocks, maximal minors factor and the rectangular blocks have a unit maximal minor. The square blocks contribute powers of $x$, units, or $`\det(I_m+xB)`$ of degree $m$ and constant term one. The number of constant copies is also computed separately as the rank of the block upper triangular matrix with diagonal $`F,F`$ and upper right block $E$, less twice the rank of $F$. This is the rank of $E$ on the right and left kernels of $F$, equal to one per constant copy and zero on every other block. The replay finds 53,791, 10,449 and 1,296 weights at dimensions zero, one and two. It also checks 5,120 instances of (3). The tests supply no independent review or priority determination.
