# One table lookup per Strassen product

**Author result for the [simultaneous query question](../../../../SPRINT.md).** Equation (1) is false. Put $`\delta=3-\log_2 7\gt0`$. For all sufficiently large integers $u$ the construction below gives

```math
  T(u)=O\left(u^2\frac{\log\log u}{(\log u)^\delta}\right)=o(u^2)
  \qquad\text{with at most }u^3\text{ stored real scalars}.                 \qquad (2)
```

Each scalar is a fixed linear functional of the real matrix $W$. One list, chosen from $a$ alone, recovers all outputs exactly. The idea is to ask for **more** outputs. Split a single query into its binary digit columns and compute the entire matrix of answers to those columns together. A fast matrix product shares the work between columns. Its right inputs at the bottom of the recursion still have a small enough alphabet for tabulation.

## Dictionary and decoding

Use base two logarithms. Choose the smallest power $`d=2^m\ge 4\log_2 u`$. Thus $`d\lt 8\log_2 u`$. Write the query in the form

```math
       a=Bp,\qquad B\in\{0,1\}^{u\times d},\qquad p_j=2^j\quad(0\le j\lt d).
```

This includes the largest entry $`u^4-1`$ since $`2^d\ge u^4`$. Set $`g=\lfloor d/(16(m+2))\rfloor`$. For now take $`g\ge1`$. A finite-size fallback is given below.

Partition the output rows of $`W^\top`$ into groups of $d$ and the contracted coordinates into groups of $dg$, padding by zeros. For each pair of groups take its rectangle $X$ of $`W^\top`$ of size $`d\times dg`$ and the corresponding rows $Y$ of $B$ of size $`dg\times d`$. We will recover $XY$ in full. Sum over the contracted groups, trim padded rows and multiply by $p$ to get $`W^\top a`$.

View $X$ as a $`d\times d`$ array of row vectors of length $g$, and $Y$ as a $`d\times d`$ array of column vectors of length $g$, grouping consecutive contracted coordinates in the same order on both sides. For example, with zero-based indices the entry of $XY$ at $`(i,j)`$ is

```math
   \sum_{k=0}^{d-1}\sum_{h=0}^{g-1} X_{i,kg+h}Y_{kg+h,j}.
```

Use $m$ levels of [Strassen's seven products](https://doi.org/10.1007/BF02165411). For precision, at a node split the arrays into quadrants in row order $`A,B',C,D`$ on the left and $`E,F,G,H`$ on the right. Recurse on these operand pairs, with juxtaposition denoting the child product,

```math
\begin{aligned}
 M_1&=(A+D)(E+H), & M_2&=(C+D)E,\\[0pt]
 M_3&=A(F-H),     & M_4&=D(G-E),\\[0pt]
 M_5&=(A+B')H,    & M_6&=(C-A)(E+F),\\[0pt]
 M_7&=(B'-D)(G+H).
\end{aligned}
```

Return the four quadrants

```math
 \begin{pmatrix}
 M_1+M_4-M_5+M_7 & M_3+M_5\\[0pt]
 M_2+M_4 & M_1-M_2+M_3+M_6
 \end{pmatrix}.
```

Expanding gives $`AE+B'G,AF+B'H,CE+DG,CF+DH`$ in row order. Only bilinearity is used. The bottom product of two single vector entries is their ordinary scalar dot product. Equivalently, one can run the same recursion for each $h$ separately and sum before the linear recombination.

For each group pair and each of its $`7^m`$ leaves $s$, let $`x_s(W)`$ and $`y_s(a)`$ be the two operands of length $g$ obtained by those additions and subtractions. The left operand is a fixed real linear map of $W$. The right operand has integer entries of absolute value at most $d$, since the initial bits have magnitude at most one and each level at most doubles this bound.

* **Store** one scalar for each group pair, leaf and $`v\in\{-d,\ldots,d\}^g`$, namely $`x_s(W)\cdot v`$. Explicitly the corresponding dictionary matrix has entry $`(j,l)`$ equal to $`x_s(e_j e_l^\top)\cdot v`$. This specifies all matrices before any query.
* **Select** the index with $`v=y_s(a)`$ for every group pair and leaf. No value of $W$ or any reading is used to form an address.
* **Decode** each $`M_i`$ from its children by the displayed linear recombination, then sum, trim and apply $p$ as above. This uses just the selected scalars, even across all output rows and all digit columns. For any $z$, taking the scalar product with $z$ gives $`\langle az^\top,W\rangle`$ for every $W$, hence the required span inclusion.

## Full budget

Count even repeated and zero readings as separate slots. The number read and the number stored are respectively at most

```math
   P=\left\lceil\frac ud\right\rceil
      \left\lceil\frac{u}{dg}\right\rceil 7^m,\qquad
   L=P(2d+1)^g.                                                     \qquad (3)
```

For any size with $`g=0`$ use the coordinate dictionary instead. When $`g\ge1`$ use it if $`P\gt u^2`$. Otherwise the table fits because

```math
  \log_2((2d+1)^g)\le (m+2)g\le d/16\lt (\log_2 u)/2,
  \qquad L\le u^{5/2}\le u^3.
```

Eventually $`dg\le u`$ and $`g\ge d/(32(m+2))`$, since $`d=\Theta(\log u)`$ and $`m=\log_2 d`$. Therefore

```math
   \frac{P}{u^2}\le \frac{4\cdot7^m}{d^2 g}
   \le 128(m+2)(7/8)^m
   =128(m+2)d^{-\delta}\longrightarrow0.                            \qquad (4)
```

This proves the fallback is eventually inactive and proves (2). No running time bound for address computation or decoding is needed. Neither operation involves further probes.

## Scope and attribution

The multiplication identity is classical [Strassen, 1969, pp. 354–355](https://doi.org/10.1007/BF02165411). The use of tables under fast multiplication also has precedent. [Albrecht, Bard and Hart, Sections 3–4](https://arxiv.org/pdf/0811.1714) combine Four Russians tables with Strassen–Winograd over the field of two elements. Here the table stores real linear readings for every bounded **signed integer** right operand. The batching comes from the digits of one query and the storage and support estimates apply to that one query. Priority for this use is open.

The historical RECURSE [sign table](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2` groups sign patterns. Repeating a binary table independently for every digit would lose the logarithmic saving. The ratio in (4) exploits seven children instead of eight at each level.

This refutes the matching quadratic lower bound only. It is compatible with both $`\Omega(u^2/\log u)`$ and $`\Omega(u^{3/2})`$. It gives **no upper bound** on either cancellation cost and does not adjudicate the [proposed transfers](../../../../TRANSFER.md).
