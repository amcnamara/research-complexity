# From the one-copy count to the grouped square

Let $`N=dm`$ for a fixed positive number $d$ of equal blocks of length $m$. Write $`M=(m+1)^d`$ for the number of cells of the count grid. Each Boolean labeling $F$ of the grid gives a separate cut with accepting-by-rejecting Hamming table $L$. Ignore the two constant labelings in taking maxima. Let $J$ be all ones, $`X_e=L-eJ`$ and $r$ exact nonnegative rank over the reals. Define

```math
 C_p(F)=\inf_{0\lt e\le1}r(X_e^{\otimes p})^{1/p}
 \qquad (p=1,2).
```

For $p=2$ each product uses arbitrary functions of the entire row pair and the entire column pair separately. The shift is the same in both copies. Probability statements below count labelings and impose no probability law or error tolerance on the entries to be factored.

## The obstruction on individual cuts

For all sufficiently large $m$, all but a fraction $`2^{-\Omega_d(M)}`$ of the labelings satisfy

```math
 C_1(F)=\Omega_d(N+M^{1/3}),\qquad
 C_2(F)=\Omega_d(N+M^{1/6}). \qquad (5)
```

This includes the cut-dependent choice of arbitrarily small positive shifts. No fixed list across different predicates is assumed.

**A low-dimensional set of representatives.** Use $`h=\lceil\log_2(m+1)\rceil`$ binary coordinates for a block. Repeat the first $`h-1`$ coordinates in runs of lengths $`1,2,\ldots,2^{h-2}`$ (successive powers of two, empty for $h=1$). Repeat the last coordinate $`m-2^{h-1}+1`$ times. This last length is between one and $`2^{h-1}`$. The possible counts are the union of $`[0,2^{h-1}-1]`$ and $`[m-2^{h-1}+1,m]`$ on the integers, covering every count. Choose one representative per count. Across the blocks this gives a fixed collection of $M$ distinct words specified in $`s=dh`$ coordinates. Distance to any fixed word is affine on these coordinates, including the final run in each block.

**Sign count.** We spell out the adaptation of the [earlier finite sign argument](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/limits.md#exact-counting-for-individual-predicates). Suppose a labeling has width at most $w$ at some $`e\gt0`$. Restrict its factors to the representatives and pad to $w$ labels. Write $`v_y`$ for each rejecting column factor. Among the $M$ representatives $x$, precisely the accepting ones pass

```math
 \exists u\in\mathbb R^w_{\ge0}\quad u\cdot v_y=H(x,y)-e
 \quad\text{for every rejecting representative }y .
```

An accepting word uses its own row factors. A rejecting word fails at $`y=x`$. The equations are homogeneous linear forms in the constant coordinate, the $s$ bits and $u$. Take a basis of these forms and pad with zero rows to a square real matrix of order $`D=1+s+w`$. Quantifying over all its $`D^2`$ entries already covers all shifts and choices of basis or factors.

With the bits fixed, the signs of all minors of the augmented system for $u$ determine feasibility. Indeed a nonnegative solution of least support has independent supporting columns. Otherwise orient a dependence to have a positive coefficient, then subtract the largest nonnegative multiple keeping the solution nonnegative, decreasing its support. Consistency on each independent support is a rank test and Cramer's rule gives the signs on it. The zero right side allows empty support.

The number of polynomials for all representatives is at most $`M2^{D+w+1}`$, of degree at most $`w+1`$. Use the [Warren–Alon sign bound with zeros, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7), padding by repetitions if needed. For $`w=\lfloor M^{1/3}/8\rfloor`$ and sufficiently large $m$ we have $`D\le2w`$, $`\log_2 M\le w`$ and $`\log_2(24(w+1))\le w`$. The base-two logarithm of the number of possible labelings of width at most $w$ is bounded by

```math
 D^2\big(\log_2(24(w+1))+\log_2 M+D+w+1\big)
 \le24w^3\le 3M/64.
```

This is a statement about real factors with no bit limit. Thus almost every labeling needs $`\Omega(M^{1/3})`$ products at **every** positive shift. For such a labeling no shifted table is zero. Fixing one positive entry of the second copy in any grouped factorization recovers a positive multiple of the first table, so the square root of the count is at least $`\Omega(M^{1/6})`$. This uses only restriction and holds after all sharing.

**The linear term.** Except for a fraction $`2^{1-(m-1)^d}`$, both sides contain an interior count cell. Each such cell contains all permutations within each block. Swapping a one and a zero spans the coordinate-sum-zero space there, giving affine dimension at least $`N-d`$ on either side. In signs, $`2X_e`$ is the product of the two augmented sign matrices, with diagonal form $`(N-2e,-1,\ldots,-1)`$ between them and the second transposed. For $`N\ge3`$ this form is invertible. The ordinary rank is at least $`2(N-d+1)-(N+1)=N-2d+1`$. It multiplies on the square. This proves (5).

## Sharing the expensive factor through the count differences

Here is a first square upper bound. It improves the direct use of the [dyadic comparison](../tp-shift/finite.md#a-large-gap-already-at-two-copies), which pays an extra factor of order $N$ on the one-copy cost before the square root. Put $`K=\lceil(m+1)^{1/3}\rceil^d`$, $`\eta=4^{-K}`$, $`\delta=\eta/(3m)`$ and use $T$ from [the three-address proof](packing.md#balanced-grouping-of-block-counts). Define

```math
 S=T/m,\quad A=L-S,\quad U=S-\delta J,\quad
 R=L-\delta J=A+U,\quad W=S-(\delta/N)L .
```

All five matrices are nonnegative. By (3) and (4) of that proof,

```math
 r(A)\le4N,\quad r(U)\le d(m+1)+10K,\quad
 r(R)\le4N+r(U),\quad r(W)\le r(U)+2N .
```

Indeed $`W=U+(\delta/N)(NJ-L)`$ and $`NJ-L`$ counts agreements in two orientations per bit. Also $`r(L)\le2N`$. Crucially $`r(S)\le 2d(h+1)`$. To factor a squared count difference, fold both counts about the integer midpoint rounded down, replacing each by its absolute distance to the midpoint. The loss is two nonnegative products by the square identity in [the sign calculation](packing.md#charge-the-selected-sign). A range of length $t$ becomes one of length at most $`\lceil t/2\rceil`$. After at most $h$ folds the remaining two possible values cost two products.

At the **single** positive shift $`e=\delta^2/(2N)`$ expand

```math
\begin{aligned}
 X_e^{\otimes2}
 &=\tfrac12 (A\otimes L+L\otimes A+S\otimes R+R\otimes S)\\[0pt]
 &\quad+\tfrac{\delta}{2}(W\otimes J+J\otimes W)+e^2 J^{\otimes2}. \qquad (6)
\end{aligned}
```

The first line is $`L^{\otimes2}-\tfrac\delta2(S\otimes J+J\otimes S)`$. The second restores the excess, leaving exactly the desired shift. Each tensor product is paid by all ordered pairs of labels, with no extra tests or free randomness. Thus for every $F$,

```math
 r(X_e^{\otimes2})\le16N^2+4d(h+1)r(R)+2r(W)+1
 =O_d\big(N^2+M^{1/3}\log(m+1)\big). \qquad (7)
```

In particular no power gain over linear per copy is possible for $`d\le6`$, whereas (5) gives a power gain at seven blocks. The remaining issue in this estimate is the logarithm at six. Counting gives existence, without a named explicit hard predicate.
