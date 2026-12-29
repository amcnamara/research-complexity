# An exact count test on a common transcript

Fix $`n\ge1`$ and $`t\in\{0,1\}`$. The following reduction works for the signed threshold on any specified subset of the count rows, including the one-third margin. In particular it makes no assumption about values on omitted rows or symmetry of the candidate polynomial.

## Setting

Use the [same labelled square](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/result.md#what-the-reader-sees). For integers $`8\mid L`$ and $`L\ge128n`$, its side is $`H=9L`$, its midline $`x=W=H/2`$, and its diagonals go from upper left to lower right. The left edge has colour one through height three and zero above. The other exterior vertices have colour two. A full triangle has colour order $0,1,2$ cyclically counterclockwise for sign $+1$ and reversed for $-1$. Each location has separate indicators for the two signs. Use the half containing the interior. Write the **total** counts in the order

```math
 (A,B,E,F)=(R_+,L_-,L_+,R_-),\qquad D=A-F .
```

Each edge contributes its colour increment represented in $`\{-1,0,1\}`$. Each full triangle contributes three times its sign around its boundary and all others contribute zero. Interior edges cancel, and the whole exterior contributes three. Hence $`A+E=k`$ and $`B+F=k-1`$ for $`1\le k\le n`$ by the cap on positive faces. A right positive or left negative votes one. With $`s=A+B`$ and $`T=2k-1`$ we have $`2s-T=2D-1`$. Retain exactly the rows

```math
 \min(s,T-s)\le\ell_k,\qquad \ell_k=\left\lfloor\frac{2k-1}{3}\right\rfloor,
 \qquad f=[D\gt0].
```

A list of $t$ distinct full locations with signs is given first. A deterministic reader can then make at most $r$ adaptive seam vertex colour reads, including preprocessing. Based only on the parameters, the list and those replies, it chooses a polynomial in all remaining labelled indicators. Charge its multilinear degree in the worst case over lists and compatible grids. Coefficients, number of terms and reuse of replies are free. Exact values are required only on the retained inputs. There is no other access to grid labels or circuit descriptions, and no external randomness. Each field may choose its own strategy.

## Formula

Let $`U=\max(0,H-1-r)`$, $`C=\lceil2U/3\rceil`$. For $`C=0`$ the answer is zero. Otherwise take each possible supplied count vector $h$ of sum $t$, and each interval

```math
 I=[-x,y+1],\qquad 0\le x,y\le n-1,\qquad x+y+1\le C
```

with integer endpoints. Use only the retained rows with $`D\in I`$ and $`v=(A,B,E,F)-h\ge0`$ componentwise. For $`\mathbb K=\mathbb R`$ or $`\mathbb F_2`$, form a matrix $`M_j`$ on these rows with columns indexed by nonnegative quadruples of sum at most $j$. Take the binomials as integers **before** mapping to the field.

```math
 M_j(v,\alpha)=\prod_{b=1}^4\binom{v_b}{\alpha_b}.
```

The exact degree is

```math
 \boxed{\displaystyle d_{\mathbb K}=\max_{h,I}\min\{j\ge0\,:\,\mathop{\mathrm{rank}}\nolimits_{\mathbb K} M_j=\mathop{\mathrm{rank}}\nolimits_{\mathbb K}[M_j\mid f]\}.}
```

Empty and constant cases cost zero. Holding $h$ fixed gives the exact worst case over its legal addresses. One may also restrict $k$ to any specified set. This is a finite formula in the cap and read count with no quantification over trees, locations or unknown extensions. There are $`O(n^3)`$ rows. One may instead take products of binomials in $`(k-1,A-h_1,B-h_2)`$ of total order at most $j$, also $`O(n^3)`$ columns for $`j\le 2n-1`$. Indeed each original count and each new count is an integer affine combination of the others. Expanding $`(1+z)^{c+\sum_i c_i v_i}`$ by writing each factor as $`(1+((1+z)^{c_i}-1))^{v_i}`$ shows that order $a$ uses total order at most $a$, even for negative shifts. Products in one variable of orders $b,c$ are integer combinations of orders at most $`b+c`$ by counting two subsets by their union. The old full-threshold upper bound already stops by $`2n-1`$.

**Upper bound.** Upwards the seam increment is $`-3D`$ by the oriented boundary of the right half. Read consecutively from the bottom. Only the last $`U+1`$ steps are undetermined and their sum is fixed modulo three. Thus the remaining interval has width at most $`\lfloor 2(U+1)/3\rfloor=C`$. Intersect it with $`[1-n,n]`$. A nonconstant answer requires an interval crossing from zero to one. Each column on that interval lifts to the product of elementary symmetric polynomials of the indicated orders on the four groups of residual indicators. This proves sufficiency for every legal list and grid.

## Independent positions for the lower bound

Fix $h$ and $I$. Put the supplied slots first, followed by four disjoint pools of $`2n`$ slots each, one pool per count. Number slots from zero. Fix the supplied addresses **before** seam play. Against any reader use the [asymmetric reserves](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/placements.md#why-the-asymmetric-interval-survives) $`(y+1,x)`$. The proof there supplies a common transcript and for each integer $`D\in I`$ an increment lift from zero to $`-3D`$ of height at most $`W-13n`$ in absolute value, with $`O(n+\log H)`$ runs. The reserves use only the interval. They are independent of the number, positions and signs of the occupied slots. Only windings occurring in retained rows will be used. Even if a reader is specified just on valid prefixes, any nonempty retained family has a compatible completion at each prefix by the same construction.

In every pool independently choose **any** subset of size $`v_b`$ for that row. Use the [pulse and clamp construction](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/placements.md#all-indicators-including-faces-away-from-the-seam) as follows.

* Columns one and two start with a negative pulse at height two. A pulse starting at $u$ uses colours $2,0,1,2$ for positive and $2,1,0,2$ for negative on heights $u$ through $`u+3`$. Otherwise the pulse columns carry colour two.
* For each present slot $i$ of sign $e$ set $`u_i=6+3i`$. On the left put the pulse of sign $e$ on column two. On the right put the pulse of sign $`-e`$ on column $`H-1`$. The single full face has lower cell corner $`(1,u_i+1)`$ and upper-right orientation on the left, or $`(H-1,u_i+1)`$ and lower-left orientation on the right. These faces use the middle edge of the pulse and have sign $e$. Empty slots do nothing. The last pulse ends by $`9+24n\lt H`$.
* The left exterior joins the initial pulse without a full triangle. Even with arbitrary vacancies and order of signs, the left lift starts with $-3$ after that pulse, then has at most $k$ positive and $`k-1`$ negative pulses. The right has at most $k$ negative and $`k-1`$ positive pulses. Both lifts are bounded by $`3n`$ and end at $`-3D`$. Join each to the common seam by the cited clamp, requiring at most $`3n+(W-13n)+6n=W-4n`$ columns of distance. Each joined edge changes height by at most one. No joined triangle is full.

This realizes all the specified subsets with one transcript. Every indicator restricts to a constant or an individual membership bit. Writing $`p=\lceil\log_2(H+1)\rceil`$, the same run description costs $`O((n+p)p)`$ bounded fan-in gates, $`O((n+p)p\log(n+p+1))`$ bits including wiring per completed labelling, $`O(p)`$ dimension bits and $`O(tp)`$ supplied bits. The transcript itself can be recorded in $`O(rp)`$ bits. This counts descriptions of individual inputs, without a common circuit computing every completion.

## Extracting counts without averaging

Here is the integral slice argument behind necessity. Use the [Bier basis, Plaza and Xiang, Theorem 8 and the inclusion map on pp. 6–7](https://arxiv.org/pdf/1612.08124#page=4). We include a proof to specify the simultaneous projection.

On the $s$-subsets of $`\{1,\ldots,N\}`$ with $`2s\le N`$, use containment functions $`I_J(X)=[J\subseteq X]`$. Take $`J=\{j_1\lt\cdots\lt j_a\}`$ with $`a\le s`$ and $`j_i\ge2i`$, including the empty set. These form an integer basis of all integer functions on that slice.

Indeed use induction on $N$, with $`s=0`$ immediate. Split the rows by whether they contain $N$ and the columns similarly. The upper right block is zero. The lower right is the basis at $`(N-1,s-1)`$ because adjoining $N$ is always allowed. For $`N\gt2s`$ the upper left is the basis at $`(N-1,s)`$. For $`N=2s`$ the upper left contains only sets of size at most $`s-1`$. Complementing the rows among the first $`N-1`$ positions changes each column to $`\sum_{K\subseteq J}(-1)^{|K|}I_K`$ on the $`(s-1)`$-slice. Every subset still meets the index inequalities. This is triangular with diagonal units, proving the assertion.

Let $`\lambda_s`$ extract the coefficient of the empty basis element. It sends the constant one to one. For a fixed monomial $`I_S`$ of order $`a=|S|\le N/2`$, write $`c_S=\lambda_a(I_S)`$. On every slice through the middle,

```math
 \lambda_s(I_S)=c_S\binom{s}{a}.
```

For $`s\lt a`$ both sides vanish. Otherwise expand $`I_S`$ on the $a$-slice and sum the expansion over all $a$-subsets of the present $s$-set. The left becomes $`I_S`$ there. Each basis element $`I_J`$ becomes $`\binom{s-|J|}{a-|J|}I_J`$. Extracting the empty coefficient proves the identity. Larger monomials vanish on all slices in use.

Apply these four functionals in tensor product with $`N=2n`$ and slice sizes $`v_b`$. All subsets in each product of slices are realized. A correct polynomial is constant on that product, hence its value is preserved. A monomial of degree $j$ becomes a column of $`M_j`$ times a scalar independent of the row, or zero. This proves necessity even for completely position-dependent coefficients in characteristic two. It also lifts any separating linear functional on the count rows to a test supported on actual promised grids. The integral projection can have signs. It need not be invariant under all position permutations.
