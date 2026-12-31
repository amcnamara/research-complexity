# How much correction must a short list actually use?

**DIMENSION · author obstruction with a bound per list.** [Model](../../../../SPRINT.md) · [Lean](Loss.lean) · [Earlier projection test](https://github.com/amcnamara/research-complexity/blob/ae33a3c55b8471cc55a827c6a75e5ffc4a78a2fe/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/compression.md)

For all large $u$ take

```math
 h=\lfloor u/3\rfloor,\quad \lfloor\sqrt u\rfloor\le k\le\lfloor u/8\rfloor,\quad
 p=32(u+1),\quad r=\lfloor (p-1)/k\rfloor .
```

A query $a$ is served by a list $S$ of real matrices if their span contains $`E_a=\{az^\top:z\in\mathbb R^u\}`$. The list is common to all $z$. Write $`A_s(D)`$ for the real queries served with at most $s$ readings in dictionary $D$.

**Result.** Any dictionary $D$ with $`u^3-p`$ or fewer labels admits a positive dense replacement $Z$ with $p$ extra labels such that $`A_s(D)\subseteq A_{s+p}(Z)`$ for all $s$. For every common correction and fixed invertible row and output coordinates, a nonzero homogeneous form of degree $`10r=O(u/k)`$ vanishes on **all queries for which even one** list of length at most $`kh`$ passes the corrected projection test below and uses at most $u$ dimensions of changes on that list. The dimension of the common correction space is arbitrary. The bound on a list means the span of the changes to its labels, even if the decoder uses only a smaller part.

In the full model, any grid-covering dictionary at the exact cap with cost $`s\le u^2`$ gives such a replacement at cost $`4s+p`$ and unchanged cap. Consequently, if $`4s+p\le kh`$, at least a $`1-10r/u^4`$ fraction of the grid in the replacement would have **no** passing list under this charge. The choice of list may be optimized separately at each query. The proof is a reduction on arbitrary schemes. It does not assert that a covering scheme exists at either lower target.

## The test with a decoder loss

In the chosen coordinates write $`V=\mathbb R^u`$. Take one space $`H\le\mathbb R^{u\times u}`$ and replace each reading by $`Z'_i=Z_i+C_i`$ with $`C_i\in H`$. These are proof devices. The decoder is paid for the original $Z$. Use the exterior map $`\pi(xy^\top)=x\wedge y`$, identified with $`X-X^\top`$ in matrix coordinates. Choose $`B_i\le V`$ once with $`\pi Z'_i\in B_i\wedge V`$.

Given $S$, take $`T\subseteq S`$ maximizing $`|T|-k\dim\sum_{i\in T} B_i`$, put $`U=\sum_{i\in T}B_i`$, $`N=V/U`$, $`n=\dim N`$ and $`m=\lceil 3n/4\rceil`$. Then $`k\dim U\le |T|\le kh`$. Write $D_0$ for the linear map with columns the projected exterior images of the corrected readings on $`S\setminus T`$. Test a surjection $`Q:N\to\mathbb R^m`$ and put $`P=\bigwedge^2 Q`$.

For a true query on $S$, assume that after correction a subspace of $`E_a`$ of codimension at most $`\ell`$ is still covered by that list. In particular this holds with $`\ell=\dim\mathop{\mathrm{span}}\nolimits\{C_i:i\in S\}`$ by imposing zero total change on the old linear decoder. One can also charge only the rank of the composed change on its output parameters. A sufficient test for $`a\in U`$ is

```math
 \dim\ker(PD_0)+\ell\lt n-m . \qquad (1)
```

Indeed, if $`a\notin U`$, the image of $`E_a`$ in $`\bigwedge^2 N`$ is $`\bar a\wedge N`$ of dimension $`n-1`$. Its compression has dimension at most $`m-1`$. All removed readings map to zero. The surviving span contains a subspace of the image of dimension at least $`n-1-\ell`$, so must lose at least $`n-m-\ell`$ dimensions under $P$. This requires at least that many independent coefficient vectors in the displayed kernel. The argument allows arbitrary cancellation. [Loss.lean](Loss.lean) proves the rank inequality `withLoss` using a decoder with an error map. Take the target to be the inclusion of $`\bar a\wedge N`$, lift the retained part through $D_0$ and extend the lift by zero on a complement.

## Masking with the same scalar budget

For the full-cap assertion first reserve $p$ slots by deleting a uniform set of $p$ labels after padding. On one fixed list per grid query the survival probability is at least $`(1-2/u)^p\ge e^{-132}`$ for large $u$. Fix a deletion attaining at least this fraction of the grid. For any vector $x$ of digits from $`0,\ldots,u^2-1`$, two surviving queries have difference a nonzero scalar multiple of $x$, with the zero digit handled trivially. Otherwise the $u$ translates of the surviving set by $`ix`$, $`0\le i\lt u`$, would be disjoint inside a box of side $`u^4+u^3`$, which has fewer than $`e(u^4)^u`$ points. This is the zero-correction case of the [packing argument](https://github.com/amcnamara/research-complexity/blob/048643d44f75d821aeab8025d7d38e65a9946549/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/density.md). Use two radix-$`u^2`$ digits to recover every query from four surviving lists.

Now start from the reduced dictionary, or any $D$ with room for $p$ labels. Append $p$ zeros. Choose $p$ real matrices $`M_j`$ whose entries are jointly algebraically independent over the field generated by the old dictionary over the rationals. This field is countable. One may choose the entries successively inside arbitrarily large positive intervals. With distinct positive integers $`t_i`$ put

```math
 Z_i=D_i+\sum_{j=1}^p t_i^{j-1} M_j .
```

All entries can be made positive. Every determinant is nonzero by varying $`M_1`$. The last $p$ labels recover the mask readings by Vandermonde inversion. They are paid once per query, so all the asserted upper costs hold. If $`s+p+u\le u^2`$, also $`A_s(Z)\subseteq A_s(D)`$ by the [earlier transversality proof](https://github.com/amcnamara/research-complexity/blob/3f06d40dc124651e9f89e850baff5b553f3ba8bf/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/masks.md). The span of the $p$ masks meets each old list span plus any one output column trivially, witnessed by nonzero minors. This inclusion concerns the true lists before any changes.

## The simultaneous parameter count

An alternating matrix of rank at most $`2h`$ requires at most

```math
 2h(u-2h)+\binom{2h}2=\binom u2-\binom{u-2h}2
```

real parameters, with discrete choices fixed. Record a pivot basis for a $`(u-2h)`$-space in its kernel and the form on the quotient in the associated complementary basis. Reconstruction uses field operations.

Consider any $p$ labels on which the changes have span of dimension at most $u$. Suppose every changed matrix has skew rank at most $`2h`$ after applying $`X\mapsto AXB^\top`$ with $`A,B`$ invertible. These transformations and all changes may depend on the masks. Record $`R=A^{-1}B`$ and, in the original coordinates, a basis for the changes on these labels and their coefficients. This uses at most $`u^2+u^3+pu`$ parameters. A congruence removes $A$, leaving skew parts of the form

```math
 (Z_i+C_i)R^\top-R(Z_i+C_i)^\top .
```

With the recorded numbers fixed, their strict upper triangles are a surjective affine function of the mask entries. The $p$ Vandermonde rows are independent, multiplication by $`R^\top`$ is invertible and the skew map is onto. Complete the functions to an invertible affine coordinate system over the enlarged field. The low ranks would save

```math
 p\binom{u-2h}2\gt u^2+u^3+pu
```

parameters for large $u$, since the leading constant on the left is at least $`32/18`$. This contradicts the transcendence degree of the $`pu^2`$ mask entries. The argument is uniform even when the labels and changes depend on every entry. In particular every list with changes of span at most $u$ has fewer than $p$ such low-skew labels.

## The common polynomial and the remaining quantifier

For $`i\in T`$ the exterior column lies in $`U\wedge V`$ with $`\dim U\le h`$, so its alternating matrix has rank at most $`2h`$. In a basis beginning with $U$, only the first $h$ rows or columns can be nonzero. Thus $`|T|\le p-1`$ and $`\dim U\le r`$. Each such $U$ is a sum of at most $r$ of the fixed $`B_i`$ by adjoining one space only when dimension grows. There are at most $`(r+1)u^{3r}`$ choices.

For degree $`d=10r`$, restriction to an $r$-space costs at most $`\binom{d+r-1}{d}`$ coefficients. Relative to this cost the dimension of all forms is

```math
 \frac{\binom{d+u-1}{d}}{\binom{d+r-1}{d}}
 \ge \left(\frac{u}{11r}\right)^{10r}
 \gt (r+1)u^{3r}
```

eventually since $`1\le r=O(\sqrt u)`$. A nonzero form therefore vanishes simultaneously on the indicated sums. Undo the fixed row change before applying the grid estimate. A nonzero polynomial of total degree $d$ vanishes on at most $`d/u^4`$ of the grid, by univariate root counting and induction on coordinates. Also, any form vanishing on all remaining queries could be multiplied by this one to annihilate the full locus, with only the indicated additive degree cost.

This leaves open a correction with large span **on a single list** but small effect after composition with its decoder. In particular, subtracting all the masks of this very example can cost more than $u$ dimensions on a list while preserving every desired output exactly. This explains the need to test exact transversality separately.

The parameter argument extends [RECURSE's generic construction at (24)–(26)](https://github.com/amcnamara/research-complexity/blob/e1fb35a2f938be4d9b967ca642ea94b7b5973d34/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/grouping.md) and the earlier DIMENSION mask count. Compare the dimension argument of [Valiant as presented in Kumar et al., Theorems 3 and 5](https://arxiv.org/pdf/0910.5301#page=6), where changing $t$ scalar entries of a square matrix of side $u$ to achieve rank $b$ costs $t$ parameters against codimension $`(u-b)^2`$. Here the changes are dense and their span is priced on each list. The target ranks are alternating ranks after shared changes of basis. No external rigidity theorem is used. Priority remains open.
