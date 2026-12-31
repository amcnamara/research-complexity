# Re-encode the signed addresses

**CONSTRUCT · author upper bound for the [simultaneous query problem](../../../../SPRINT.md).** For every sufficiently large integer $u$,

```math
 T(u)=O(u^2/\log u).
```

Store at most $`u^3`$ real linear measurements of an arbitrary real $`u\times u`$ matrix $W$. For every $`a\in\{0,\ldots,u^4-1\}^u`$ one list chosen from $a$ alone recovers every coordinate of $`W^\top a`$ exactly by linear combinations. The dictionary and selection rules are fixed given $u$. No precision, preprocessing or lookup time bound is used. This reaches the scale of the proposed second lower bound. Whether one can go strictly below it is a separate question.

The starting point is the [credited one-stage bound](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md), of order $`u^2\log\log u/\log u`$. It uses digit batching by CONSTRUCT and [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md), the [supervisor's two counts](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md) and [Keewoo Lee, v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7). Lee already gives the fixed counts, binary extraction and product pruning. Here we **apply another digit formula to the signed integer address itself** across independent row slices, using a new column factor each time. A constant loss at each level would be too much. We choose the left dimension close enough to its full support size that the product of all losses stays bounded.

## What composes

For integers $`t,t'\ge1`$, consider a formula with $R$ rows, $J$ columns and $N$ terms. For every vector $a$ of $R$ integers of magnitude less than $`2^t`$, it computes $N$ signed integers $`h_l(a)`$ of magnitude less than $`2^{t'}`$. Require fixed real matrices $`D_l`$ and vectors $`v_l`$ such that, for every row $i$, column $j$ and requested output $e$,

```math
 \sum_{l=1}^N h_l(a) D_l(i,j) v_l(e)= a_i \delta_{je}. \qquad (2)
```

Take any second formula from $`t'`$ to $`t''`$ with parameters $`R',J',N'`$. For $`RR'`$ inputs arranged as $`a_{ir}`$, compute the length $`R'`$ vector $`c_l(r)=h_l(a_{:r})`$ separately for each $l$. The new address for path $`(l,k)`$ is $`h'_k(c_l)`$. The new fixed measurement and decoder factors are products. Indeed

```math
 \begin{aligned}
 &\sum_{l,k}h'_k(c_l)D_l(i,j)D'_k(r,s)v_l(e)v'_k(f)\\[0pt]
 &\qquad =\sum_l c_l(r)D_l(i,j)v_l(e)\delta_{sf}
 =a_{ir}\delta_{je}\delta_{sf}.
 \end{aligned} \qquad (3)
```

Thus rows, columns and terms all multiply. The first equality uses (2) for the second formula with its entire vector $`c_l`$. The vectors can differ arbitrarily across $l$. No indices depend on $`(e,f)`$. Re-expanding the signed sums into digits is allowed to be nonlinear in the original bits. All such operations concern the given query alone.

## A stage with small excess over the number of entries

For $`t\ge 2^{16}`$ use

```math
 \begin{aligned}
 t'&=\lfloor t/2\rfloor,\quad d=\lceil\log_2(2t)\rceil,\quad
 m=\lfloor t/64\rfloor,\quad M=m+2d,\\[0pt]
 R&=2^m-(2M+2),\quad J=\binom Mm 2^m,\quad
 N=\sum_{r=m}^M\binom Mr 4^r.
 \end{aligned} \qquad (4)
```

For use below, $`d\le\log_2 t+2`$, $`16d\lt m`$, $`0\lt R\lt2^m`$ and $`M\le t/32`$. For example $`16(\log_2 t+2)+1\lt t/64`$ at the threshold and the right side grows faster thereafter.

Here are the algebra and size checks for these parameters. Take Schönhage's partial product as in [Coppersmith, version 1, pp. 467–469](https://theory.stanford.edu/~virgi/cs367/papers/copper-rect1.pdf). With local entry names

```math
 A=\begin{pmatrix}a&b&c\\[0pt]0&d&e\end{pmatrix},\quad
 B=\begin{pmatrix}f&g\\[0pt]h&0\\[0pt]i&0\end{pmatrix},\quad
 C=\begin{pmatrix}j&k\\[0pt]l&o\end{pmatrix}
```

the five products expand as follows.

```math
 \begin{aligned}
 P &=(a+b)(h+f)j+(a+c)i(j-l)+(a+d)(h-g)k\\[0pt]
   &\quad +(a+e)(i+g)(k+l)-a(h+i)(j+k)\\[0pt]
   &=\mathrm{tr}(ABC)+bfj-cil-dgk+eil+egk+egl.
 \end{aligned}
```

Form the tensor power on word indices of length $M$, using only allowed entry pairs at each coordinate. A path $l$ specifies one of the five terms at each coordinate. Its forms $`F_l,G_l,H_l`$ on the three arrays have entry coefficients equal to the products of the local coefficients, with the minus sign on the first factor of term five. Distributing the sum over paths therefore multiplies the corresponding local coefficients of the expanded polynomial, even on arbitrary arrays.

Use symbols numbered from one. For a triple $`A_{ij}B_{j'k}C_{k'i'}`$, the local imbalance

```math
 2(\mathbf1_{j'=1}-\mathbf1_{j=1})+\mathbf1_{k'=2}-\mathbf1_{k=2}
```

is zero for each trace term and respectively $`2,1,1,1,1,2`$ for the errors above. Restrict both $`j,j'`$ to the $J$ words with exactly $`2d`$ ones and both $`k,k'`$ to the binary words with exactly $d$ twos. Zero other entries. The sum of imbalances vanishes, so a surviving triple comes entirely from the trace. Further, the fifth term forces a one in $j$. Keep just the $N$ paths with at least $m$ choices from the first four products. This gives

```math
 \sum_l F_l(A)G_l(B)H_l(C)
 =\sum_j\sum_{i\in I_j}\sum_{k\in K_j} A_{ij}B_{jk}C_{ki}. \qquad (5)
```

Here $`I_j`$ consists of binary words $i$ forced to one where $j$ is one. In $`K_j`$ all $d$ twos of $k$ must occur among those same $`2d`$ positions. Thus $`|I_j|=2^m`$ and $`|K_j|=\binom{2d}{d}\ge2^d\ge2t`$, by choosing one from each of $d$ pairs.

Fix binary vectors $`p_i`$ of length $R$ and $`q_k`$ of length $t$ spanning their respective real spaces on **each** of these supports. With independent uniform vectors the probability of a failure modulo two is at most

```math
 J(2^{R-2^m}+2^{-t})\le 1/4+2^{2M-t}\lt1.
```

Indeed, sum over nonzero binary linear functionals annihilating a given support, then over supports, and use $`J\le3^M`$. Odd minors work over the reals. Choose the first successful assignment and bases in a fixed order, before receiving any query.

For an arbitrary $`R\times J`$ matrix $U$ and test vector $z$ of length $J$, put $`b=(2^h)_{0\le h\lt t}`$. Use the selected bases to define the linear maps

```math
 \sum_{i\in I_j} A(U)_{ij}p_i=U_{:j},\qquad
 \sum_{k\in K_j} B(z)_{jk}q_k=z_j b,
```

with unused entries zero. For each input integer take the $t$ binary digits of its magnitude, multiplied by its sign. Write the resulting matrix as $`X\in\{-1,0,1\}^{t\times R}`$, so $`b^\top X=a^\top`$. On every retained $k$ and all $i$ set $`C(X)_{ki}=q_k^\top Xp_i`$. Then (5) evaluates to

```math
 \sum_l F_l(A(U))G_l(B(z))H_l(C(X))=\sum_j z_j b^\top X U_{:j}=a^\top Uz.
```

Take $`D_l`$ and $`v_l`$ to be the coefficients of the first and second forms after the indicated maps, and $`h_l(a)=H_l(C(X))`$. Matrix units and coordinate tests give (2). The inverse maps affect only the two fixed factors. Each $`H_l`$ has absolute coefficient sum at most $`2^M`$. Consequently $`h_l(a)`$ is an integer of magnitude at most $`tR2^M`$, with

```math
 \log_2(tR2^M)\le \log_2 t+m+M\le t/16\lt t'.
```

Every subsequent digit conversion can therefore use the entire signed magnitude, with no discarded carry.

Finally, consecutive terms in the sum for $N$ have ratio $`4(M-r)/(r+1)\le8d/(m+1)\lt1/2`$. The first term equals $`2^m J`$. Therefore

```math
 1\le\frac{N}{RJ}\le
 \frac{1}{1-(2M+2)/2^m}\cdot\frac{1}{1-8d/(m+1)},\qquad
 \log\frac{N}{RJ}=O\left(\frac{\log t}{t}\right). \qquad (6)
```

## Iterate, then tabulate

Begin with $`t_0=\lceil 4\log_2 u\rceil`$, so the entire given alphabet fits. Repeat (4) and (3) until the first $`t_f\lt2^{16}`$. Write $`R_*,J_*,N_*`$ for the three products of the stage sizes. With zero stages the three sizes are one, the address is the scalar input and the fixed factors are one. With any number of stages,

```math
 R_*\le2^{t_0/32}=O(u^{1/8}),\qquad
 J_*\le2^{t_0/8}=O(u^{1/2}),\qquad
 N_*=O(R_*J_*).
```

In fact the active lengths sum to at most $`2t_0`$, and each stage uses $`R\le2^{t/64}`$, $`J\le2^{2M}\le2^{t/16}`$. There is at most one active length in each interval $`[2^k,2^{k+1})`$. Summing (6) costs at most an absolute constant times $`\sum_{k\ge16}(k+1)/2^k`$. This controls the product even for unbounded depth.

Set $`g=\lfloor(\log_2 u)/(t_f+1)\rfloor`$. For $`g\ge1`$ partition the matrix into tiles of $`gR_*`$ rows and $`J_*`$ columns, padding with zeros. Each tile consists of $g$ row slices $`U_r`$. For every tile and final path $l$, store a separate scalar measurement for every vector $y$ of $g$ integers with $`|y_r|\lt2^{t_f}`$,

```math
 W\longmapsto \sum_{r=1}^g y_r \langle D_l,U_r\rangle .
```

The index names include the tile and path. This extends the block tables in [RECURSE's sign control after (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). The table is built only at the last level.

For each tile take the corresponding query slices $`a^{(r)}`$, with zero padding. Select exactly the vector $`y_r=h_l(a^{(r)})`$ at path $l$, where $h$ is the composed map. This pays for every path, even zeros. For local output $e$, multiply each selected reading by $`v_l(e)`$ and sum over paths. By (2) the answer on the tile is $`\sum_r ((a^{(r)})^\top U_r)_e`$. Sum over row tiles in this column block, then discard the padded outputs. The list is independent of $W$, its readings and the requested output. Neither address correlations across paths nor agreement between different slices is needed.

Even counting duplicates, the list and storage costs are respectively

```math
 s=\left\lceil\frac{u}{gR_*}\right\rceil\left\lceil\frac{u}{J_*}\right\rceil N_*,
 \qquad s(2^{t_f+1}-1)^g\le su .
```

For $`g=0`$ or $`s\ge u^2`$ use and charge the $`u^2`$ coordinates instead. Otherwise storage is below $`u^3`$. Since $`1\le t_f+1\le2^{16}`$, we have $`g=\Theta(\log u)`$. Eventually both padded tile dimensions are at most $u$. Then $`s\le4u^2 N_* /(gR_*J_*)=O(u^2/\log u)`$, so the fallback disappears.

## Controls and consequence

1. For a single output the coordinate dictionary needs at most $u$ readings. For any family of up to $`u^2`$ queries the $u$ outputs per query fit in the cubic dictionary directly. The construction above serves all $`K^u`$ queries, $`K=u^4`$, with a single fixed dictionary and a joint charge across the $u$ rows of the decoder for each query.
2. In independent list counting even $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt K^u`$ eventually, before allowing multiple queries per list. Enumerating lists this way cannot detect a lower bound at our scale.
3. Write $`h=\lfloor u/2\rfloor`$ and pad a dictionary to $`L=u^3`$ slots. An $h$-dimensional space contains at most $`K^h`$ grid points by projection to pivot coordinates. The fraction of queries expressible by $h$ or fewer dictionary columns for at least one output position is at most $`uL^hK^{h-u}\lt1`$ eventually. For a remaining query the simultaneous charge is at least $`u(h+1)/q`$ if each dictionary matrix touches at most $q$ columns, since each of the $u$ positions needs at least $`h+1`$ incidences. In the full model $`q=u`$ is allowed.

For an explicit dense test replace every stored matrix by its sum with a fixed constant matrix whose entries exceed every original absolute entry. Add that constant matrix itself as **one** common paid reading. Subtract it from every selected value before decoding, for all outputs. All matrices now have full support. There is room since $`su+1\le u^3`$ on the fast branch and $`u^2+1\le u^3`$ otherwise. One may also apply an invertible right multiplier $P$ to all original dictionary matrices before this operation. Apply $`P^{-1}`$ to the answer, since the changed dictionary reads the original forms on $`WP^\top`$ and returns $`P W^\top a`$.

This upper bound limits the right side $`bT(u)`$ in the [separate transfer](../../../../TRANSFER.md) to $`O(n^3/\log^2 n)`$. It gives no upper bound for either physical cost, no class consequence and no lower bound at this scale. The proof is an author derivation. Formal checks on the earlier one-stage tensor identities and the separate quadratic refutation have the [scope recorded at the parent](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/evidence.md).
