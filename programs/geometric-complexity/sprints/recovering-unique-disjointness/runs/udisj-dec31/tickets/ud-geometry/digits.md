# Keeping almost all the bits

[Selection by codimension](selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c` allows very large covering spaces. Here the spaces have small dimension and the aim is to lose few bits. A linear equation on the bits gives a whole family of invisible quadratic prices by multiplying it by each bit. This allows one equation to test many directions simultaneously.

## A rule in terms of dimension

Use the same bodies, choices and lift conventions as in [Section 1](selection.md#1-selection-and-use). Fix $`M\ge1`$ linear spaces of dimension at most $`d\ge1`$ covering the relevant edges of $Q$. It suffices to cover edges in negative faces that can be exposed together with any target face below. The list precedes selection. For an integer $`1\le k\le n`$ put

```math
 s=\max\{j:j(j+1)/2\le d\},\qquad
 t\ge s,\qquad L\ge2,\qquad
 b_*=\lceil\log(k(L-1)+1)\rceil .
```

Here $`t,L`$ are integers. The letter $L$ denotes the grid size. Only one row group is used. A sufficient condition for one exposure, one principal projection onto $`C_k`$ and **zero residual** is

```math
 k+t b_*\le n,\qquad M\binom{t}{s-1}(kd/L)^{t-s+1}\lt1 .        \qquad (1)
```

For instance $t=2s$ and $`L=\lceil4kd(2M)^{1/(s+1)}\rceil`$ work in the second inequality. Thus $`O(\sqrt d\log(2kd)+\log(2M))`$ spare bits suffice. A separate one-equation bound for $M$ lines uses just $`\lceil\log(kM+1)\rceil`$ spare bits. No bound on the number of edges in any one space is used. In each case the positive cost satisfies $`b\ge(3/2)^k`$ by the same ordinary result C1.

For (1), retain the first $k$ bits $x$. Use $t$ separate groups of $`b_*`$ bits, giving the integer readings $`y_i`$ with weights $`1,2,\ldots,2^{b_*-1}`$ in powers of two. For an integer array $`A\in\{0,\ldots,L-1\}^{t\times k}`$ impose

```math
 y=Ax.                                                           \qquad (2)
```

Pin any unused bits to zero. Penalize all equations by negative squares, with bit squares reduced to singles. Every $x$ has a unique completion and every other word scores strictly less. Use the generic refinement in the annihilator of this face $F$, as in selection. We show that $A$ can be chosen so every direction in $`\mathrm{span}(F-F)`$ lying in a listed space is **zero after the principal projection**. The negative face may still move on auxiliary coordinates. Its projected image is a point, since every edge projects to zero and a polytope is spanned affinely by a vertex and its edge directions. Therefore after the common exposure and projection every positive lift gives the ordinary copy. The same translated columns work for all rows before and after tightening. If applying the argument after earlier common exposures and projections, the current target must be a complete correlation polytope and the cover must apply to the current addition.

## How the equation tests products

Identify a displacement with a symmetric $n$ by $n$ matrix $Z$ having the singles on its diagonal. The generating word $z$ contributes $`zz^\top`$. For $I$ any $s$ of the $t$ groups, let $`U_I`$ read the first $k$ bits and the $s$ corresponding integer readings, in that order. This linear map is independent of $A$. The matrix $`Z'=U_I Z U_I^\top`$ of any direction of $F$ obeys

```math
 Z'\begin{pmatrix}A_I^\top\\[0pt]-\mathrm{Id}_s\end{pmatrix}=0 ,  \qquad (3)
```

since every generating word satisfies (2). This is also what follows by multiplying each linear equation by every reading. It includes constraints on mixed single and pair variation.

For one listed space $V$, write $`K_I`$ for its image under this congruence. It has dimension at most $d$. If (3) is injective as a test on $`K_I`$ for **any** one $I$, then every direction of $F$ in $V$ projects to zero on the retained coordinates, which form the top left block. The successful $I$ may depend on $V$.

**One line.** Take one equation, $L=M+1$. On a fixed line whose leading block is nonzero, choose a generator and a nonzero row of that block. Equation (3) in this row prescribes one nontrivial affine equality among the $k$ weights. Its probability under independent uniform choices is at most $`1/L`$, by conditioning on all except one weight. Ignore lines with zero leading block. The union bound proves the separate line claim, including the possibility that auxiliary motions alone survive.

## A generic evaluation of symmetric matrices

For a space $K$ of real symmetric matrices of dimension at most $d$, one can choose $s$ vectors so that the joint evaluation $`Z\mapsto(Zv_1,\ldots,Zv_s)`$ is injective on $K$.

Indeed, if $K$ is nonzero choose $v$ maximizing $`r=\dim Kv`$ with $`v^\top Z v\ne0`$ for some $`Z\in K`$. Both are simultaneous nonvanishings of nonzero polynomials, by a maximal minor and symmetry over the reals. If $`H\in K`$ has $Hv=0$, then $`Hw\in Kv`$ for every $w$. Otherwise choose matrices whose evaluations on $v$ are a basis of $Kv$. At $`v+\epsilon w`$ these evaluations together with $Hw$ remain independent for all sufficiently small $`\epsilon`$, while $`H(v+\epsilon w)=\epsilon Hw`$. This contradicts maximality. By symmetry $Hw$ also lies in $`v^\perp`$. Thus on the remaining kernel every next evaluation has rank at most $r-1$, since $Kv$ is not contained in $`v^\perp`$. Repeat until the kernel is zero. The positive ranks decrease strictly and their sum is at most $d$, so there are at most $s$ of them. Pad the list as needed.

In dimension $k+s$, an injective evaluation can have the last $s$ rows of its tuple of vectors invertible. Perturb the tuple within the open full-rank condition if necessary. A change of column basis therefore puts the tuple into exactly the form in (3). In a fixed basis of $`K_I`$, at least one maximal minor of the evaluation in (3) is a nonzero polynomial $`f_I(A_I)`$ of total degree at most $d$. For zero dimension use the constant one.

## Many chances on one grid

Failure for $V$ implies simultaneous vanishing of $`f_I`$ for **every** $s$-subset $I$. Their variables overlap. To count the common zeros use the standard footprint bound, for example [Geil, v6, Corollary 14](https://arxiv.org/pdf/2601.01004v6#page=9). Here is the argument over the reals.

Order monomials by total degree, breaking ties lexicographically. The number of common grid zeros is at most the number of monomials with every exponent below $L$ that are divisible by none of the leading monomials of the $`f_I`$. Indeed polynomial functions on those zeros include every point indicator by grid interpolation. A monomial containing a leading monomial can be reduced to smaller ones using its equation. Each variable to power $L$ can likewise be reduced by the monic equation of its grid. The remaining monomials therefore span all functions on the zeros.

For any remaining monomial, fewer than $s$ rows can have **all** their exponents at least $d$. Otherwise those rows contain a choice $I$ whose leading monomial divides it, because $`f_I`$ uses only those rows. In the uniform box of exponents $`0,\ldots,L-1`$, a row contains an exponent below $d$ with probability at most $`kd/L`$. Different rows of exponents are independent. A union bound over the required $t-s+1$ such rows bounds the remaining fraction by $`\binom{t}{s-1}(kd/L)^{t-s+1}`$. Apply (1) across the spaces. The randomness estimates existence of an integer array only.

## What this changes

The [earlier two-row test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/large-loss-width/lists.md) at `4f7a43783227ab9cd53dc1dff296f3d7331a765b` concentrates pins to freeze selected product digits in two score differences. [The associated construction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/large-loss-width/walls.md) at `94791aa724d06089b8fac72f4beef8b8a683c588` enforces signed binary readings. Here the congruence in (3) and the grid count preserve **all** pair readings of the complete projected target while eliminating every covered direction there. This yields a full unique-disjointness certificate for polynomial lists of bounded-dimensional spaces with just logarithmically many spare bits. It even permits spaces of growing dimension with the displayed cost.

## Why a dimension term is necessary

For growing $`s\le n`$, take $V$ supported just on singles and internal pairs of a prescribed set of $s$ bits. Its dimension is $`s(s+1)/2`$. Suppose a face $F$ projects by any affine map with linear part $P$ onto $`C_k`$ and $`n-k\le s/2`$. We claim that $P$ does **not** kill $`\mathrm{span}(F-F)\cap V`$ for all sufficiently large $s$.

Choose one generating word per distinct target vertex. Some fiber fixing all $n-s$ outside bits contains at least $`2^{k-(n-s)}\ge2^{s/2}`$ chosen words. Their **target** bit patterns are distinct. The affine span of their target correlation vectors has dimension greater than $s$. Indeed, if their target singles already have affine dimension greater than $s$ this follows directly. Otherwise at most $s$ target bit readings suffice to distinguish these patterns, by selecting a basis of the coordinate functionals on the direction space of the singles. By the binomial estimate of [selection, Section 2](selection.md#2-an-affine-slice-with-many-binary-words-and-dense-real-directions), at least $`\lfloor s/16\rfloor`$ of the readings are shattered. Their correlation projection has dimension $`D_{\lfloor s/16\rfloor}\gt s`$ for large $s$, using the zero, unit and two-bit words.

On this fiber, all source coordinates outside $V$ are constant or affine functions of just the $s$ source singles inside. Thus the map recording those outside coordinates has rank at most $s$ on the fiber's direction span. If $P$ killed its kernel, the projected dimension would be at most $s$, a contradiction.

This is also a lower example for forcing a projected point of $Q$ by one common exposure. For each face of $`C_n`$, take any basis of its direction span intersected with $V$. Sum a segment along every such basis vector over the finite face list to define $Q$ before seeing the projection. All its edges lie in $V$. When $F$ is exposed, every segment selected for it ties, so $`P F_Q(u)`$ cannot be a point. No small lift of this example is asserted. This leaves a logarithmic factor in the dependence on $`\sqrt d`$ and gives no obstruction to subsequent tightening.
