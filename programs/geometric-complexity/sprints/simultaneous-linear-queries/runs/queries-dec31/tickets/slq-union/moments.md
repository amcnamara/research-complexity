# Testing tables of integer projections

**CONSTRUCT · an attempt with nonlinear readouts of the query.** This is a test of a joint construction, not a bound for arbitrary dictionaries. It permits one scalar to aggregate coefficients of many input and output positions, even when the query determines those coefficients by a polynomial. There is an obstruction in degree two. The next degree leads to a precise matrix problem. A tempting sum-of-squares construction fails its column condition.

## The proposal

Let $`E\subseteq\mathbb R^{m\times j}`$ have dimension $d$ and take sign requests $`x\in\{-1,1\}^m`$ as in [the binary reduction](binary.md). Slot $h$ uses a fixed real direction $`v_h\in\mathbb R^j`$, an integer matrix $`A_h`$ with $m$ columns, and a polynomial $`p_h(A_h x,W)`$ with coefficients linear in the data $`W\in E`$. We seek

```math
 \sum_h v_h p_h(A_h x,W)= W^\top x . \qquad (8)
```

Store at slot $h$ one fixed linear measurement for each possible vector $`A_h x`$. This requires $`L=\sum_h |\{A_h x:x\in\{-1,1\}^m\}|`$ stored scalars. Select once per slot across all outputs. If there are $n$ slots and $`n\log_2(2L)=o(d)`$, [binary.md](binary.md) gives a strict saving in the original model. For example $a$ bounded integer projections of polynomial magnitude per slot need only $`O(a\log m+\log(2n))`$ bits to specify a table label. A polynomial in them can contain many more than $a$ monomials. The issue is whether those extra terms really help.

Write $`V=\mathbb R^j`$, and regard tuples in $`V^m`$ as matrices with $m$ rows. Put

```math
 U=\sum_h \mathrm{row}(A_h)\otimes v_h,\qquad
 r=\dim U\le \sum_h \mathrm{rank}(A_h)\le n\log_2(2L).
```

The last inequality follows by varying signs on independent columns alone. The odd part of (8) suffices, by subtracting the equality at $`-x`$ and dividing by two. In degree at most two it is linear and belongs to $U$, so $`d\le r`$. Equivalently on bit inputs, the squarefree quadratic coefficients must vanish. Contracting the remaining diagonal quadratic matrices against the all-ones vector expresses their contribution in the same space.

## What degree three would need

Write the odd part in ordinary symmetric tensor notation,

```math
 F(x)=\sum_i x_i B_i+\sum_{a,b,c} x_a x_b x_c F_{abc},\quad
 B\in U,\quad F_{abc}\in V,\quad (F_{abc})_{a=1}^m\in U\ \text{for each } b,c .
```

The last containment follows by fixing two indices in the symmetrized coefficient tensor of each slot. All coefficients depend linearly on $W$. The squarefree characters are independent on the sign cube by averaging their pairwise products. Hence $`F_{abc}=0`$ for distinct $`a,b,c`$, and, writing $`Z_i=F_{iii}`$,

```math
 W_{i:}=B_i+3\sum_l F_{ill}-2 Z_i. \qquad (9)
```

Here $`W_{i:}`$ is treated as a vector in $V$. The first two terms together form an element of $U$. All dimension beyond $r$ must survive through the last term.

Let $`P_i`$ be the projection on row $i$ of the span of all elements of $U$ supported on at most two rows. Choosing a basis from those elements gives $`\sum_i\dim P_i\le 2r`$. For $`l\ne i`$ the tuple $`(F_{ali})_a`$ has support in $`\{l,i\}`$, whence $`F_{lii}=F_{ili}\in P_i`$. In particular the vector $`g_i(W)=(F_{lii})_l`$ belongs to $U$, has diagonal value $`Z_i(W)`$ and has **every other** value in $`P_i`$.

This forces the following block matrix condition. Let $`z_i=\dim Z_i(E)`$, so $`\sum_i z_i\ge d-r`$ by (9). Choose a linear map $`R_i:V\to E`$ so that $`Z_i R_i`$ is a projection onto $`Z_i(E)`$, by lifting a basis and using zero on a complement. Let $`G_{li}:V\to V`$ be row $l$ of $`g_i R_i`$. Write $`G^\Gamma`$ for the matrix with blocks $`(G^\Gamma)_{li}=G_{il}`$ **without** transposing the individual blocks. Then

```math
 \begin{aligned}
 \mathrm{rank}(G)&\le r,\qquad \sum_i\mathrm{rank}(G_{ii})\ge d-r,\\[0pt]
 \sum_i\dim\left(\sum_{l\ne i}\mathrm{im}\,G_{li}\right)&\le 2r,
 \qquad \mathrm{rank}(G^\Gamma)\ge d-3r . \qquad (10)
 \end{aligned}
```

Indeed $`G`$ has image in $U$, and the off-diagonal part of $`G^\Gamma`$ has image in $`\bigoplus_i P_i`$. To win, the two ranks must differ by an unbounded factor. The small common image per block column is additional information.

A further check is available by selecting any $t$ block columns, $`1\le t\le m`$. Keep the same block rows. Quotient each retained output by the sum of the $`P_i`$ of the **other** selected columns. All off-diagonal blocks vanish. For a selected set $S$ this gives

```math
 r\ge \sum_{i\in S} z_i-(t-1)\sum_{i\in S}\dim P_i .
```

Average over $S$ to obtain $`d\le (1+m/t+2(t-1))r`$, in particular $`d=O(\sqrt m\,r)`$. This does not settle the desired scale even in this polynomial test.

## A comparison that fails the column test

[Hrubeš, CCC 2024, Theorems 1 and 9, pp. 12:1 and 12:5–6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.12/LIPIcs.CCC.2024.12.pdf#page=5) gives a complex bilinear sum-of-squares identity of length $`O(n^{1.62})`$ for two length-$n$ vectors. Here $n$ denotes the side in that comparison only. For the resulting Hurwitz–Radon blocks $`G_{li}=H_l H_i^\top`$, the block diagonal is identity and $`G_{li}=-G_{il}`$ off the diagonal. Thus $`G^\Gamma=2I-G`$. The rank disparity alone looks promising.

But in **any** such skew pairing, $`\mathrm{im}\,G_{li}\subseteq P_l`$ off the diagonal whenever the column constraint in (10) holds with spaces $`P_i`$. The off-diagonal matrix then already has rank at most $`2r`$ in the original order. Hence $`d-r\le 3r`$ under (10). In the explicit tensor construction of Theorem 9 the nonzero off-diagonal blocks are scalar multiples of products of invertible matrices and have full image. The obstruction works even before requiring a real implementation. For example use $`H_1=I_2`$ and $`H_2`$ a quarter turn. The two-by-two block Gram matrix has rank two and both off-diagonal blocks have full image. Setting $`P_i=0`$ already fails. A family with small rank ratio would need the aggregate column image cost to be small as well.

### Why direct polarization and separate tabulation also stop

Consider even an asymmetric bilinear decomposition, over the reals,

```math
 xz^\top =\sum_{p=1}^{a} M_p(x^\top N_p z)
       +\sum_{q=1}^b (D_q z)(C_q^\top x)^\top ,
 \qquad x\in\mathbb R^m,\quad z\in\mathbb R^j. \qquad (11)
```

Ordinary polarization of a sum of bilinear products for the two squared norms has this shape. The first terms cost one each. For the direct implementation of each crossed term, take a basis of the image of $`D_q`$ and store its outer products with every possible $`C_q^\top x`$ on the sign cube. Read one per basis vector. This gives the correct coefficient of every test vector $z$ on the same list.

The obstruction is exact. As a linear map on the $`mj`$ entries of $`xz^\top`$, the crossed term is $`X\mapsto D_q X^\top C_q`$, of rank $`\mathrm{rank}(D_q)\mathrm{rank}(C_q)`$ by choosing bases on both sides. Rank subadditivity on (11) gives

```math
 mj\le a+\sum_q \mathrm{rank}(D_q)\mathrm{rank}(C_q).
```

Each nonzero such table needs at least $`2^{\mathrm{rank}(C_q)}`$ possible vectors by independent columns of $`C_q^\top`$. Thus the number of readings times $`\log_2(2L)`$ is at least $`mj`$ on this schedule. For a subspace of dimension $d$, postcompose the identity with restriction to its dual to get the same inequality with $d$ on the left. Any improvement from this method must change how contributions are shared or cancel the off-diagonal terms before tabulation. No converse to (10) or unrestricted obstruction follows.

## A cubic really can leave the linear space

Take $`m=j=2`$. Use four scalar addresses $`x+t y`$ for $`t=1,-1,2,-2`$ and directions $`(t,-1)`$. Their linear parts span the three-dimensional space of traceless matrices, since each coefficient matrix has rows $`(t,-1)`$ and $`(t^2,-t)`$, and three distinct values suffice by interpolation. With weights $`w_t=8,-8,-1,1`$ in the stated order,

```math
 \sum_t w_t (x+t y)^3 (t,-1)=12(x^3,-3x^2 y).
```

This follows by expansion, or by rotating the gradient of $`x^3 y`$. On signs the coefficient matrix after division by twelve is diagonal with entries one and minus three. It has nonzero trace. Together with the linear parts these four slots therefore implement all four matrix directions, strictly more than $`r=3`$. Each slot still uses just one stored scalar per attainable address, combining its linear and cubic contributions before the query. There are $`3+3+4+4=14`$ labels. This is a counterexample to the extension $`d\le r`$ in degree three. Its overhead overwhelms the one extra dimension.

[cubic.py](cubic.py) checks each symmetric tensor coefficient, every sign and matrix unit of the full four-slot scheme and both off-diagonal blocks of the quarter-turn comparison. The unresolved step is to realize $`d\gg n\log(2L)`$ with an unbounded ratio while enforcing the vanishing of all distinct-index coefficients. A rank disparity in (10) alone would not supply the required slot polynomials.
