# Permutations, short fields and legal triples

Use the [parent statement](../bit-linear-exponent/evidence.md#exact-claim) at `c94d1d29d58a161ce69153e3285e8b2dbebc9902` throughout. Fix $`0\lt\epsilon\lt1`$ and integers $`d\gt1/\epsilon,\ a\ge0,\ w\ge1,\ h\ge3`$. At $`n=2^b`$ set $`m=n^d=2^\ell,\ k=m-n,\ M=m^a`$. All estimates are eventual at these fixed parameters, and logs have base two. We use [one shared seed](palette.md) of $`(h+a+5)\ell`$ bits. Each of its $`m^{o(1)}`$ colors $c$ defines a permutation $`f_c`$ of all $`\ell`$-bit words. An address in a record can select any of these permutations.

## Scales

```math
\begin{aligned}
 A&=10^{12}(d+1)^2(h+1)^6,\qquad H_h=(A+100)h,\qquad H_{j-1}=H_j+3\ (2\le j\le h),\\[0pt]
 L_0&=4(H_1+10),\qquad \tau=dL_0,\qquad g=\lfloor b/L_0\rfloor,\qquad z=2^g,\\[0pt]
 R_0&=\lceil 3\sqrt{\tau}\rceil,\qquad B_0=10h,\qquad T=z^{1000},\qquad P=2\tau(a+10).
\end{aligned}
```

We have $`z^\tau\le m\lt 2^\tau z^\tau`$ and $`\ell/g\le 2\tau`$ eventually. From $`\tau\le 8dAh`$ one gets $`R_0\le10\sqrt{dAh}`$ and

```math
A/2\gt1000R_0(h+1)+10^5(h+1),\qquad R_0+4\lt L_0/2 .
```

These inequalities pay for the number of labels reachable in $h$ steps together with a factor $`T^{B_0}`$. Eventually all colors and an explicit fallback can be numbered with $g$ bits.

## Blocks of words

Use consecutive bits, highest first, with field blocks of $g$ bits in the monomial basis of the field of size $z$. Partition the $m$ words into blocks of size $`z^{R_0}`$. Denote the first $`R_0`$ field symbols of a word by $`u_1,\ldots,u_{R_0}`$. The remaining bits are a translate of the prefix of

```math
(u_i u_j)_{1\le i\lt j\le R_0}
```

in lexicographic order of the pairs. The available symbols suffice since $`R_0+\binom{R_0}2\ge2\tau`$. The translate, obtained by binary addition, is the block identifier. Each vector of the free coordinates occurs once in that block.

The background positions are $`n+1,\ldots,m`$. Retain the [parent anchors](../bit-linear-exponent/printer.md#catalogs-and-levels). At slot $j$ the anchor name is the prefix of $`(v,sv,s^2v,\ldots)`$ of length $`\ell`$ translated by $`n+j`$, with $s,v$ field symbols. All printed names have leading bit zero. For $`v\ne0`$ the first two symbols recover $v,s$ and the name exceeds $n$, since $`\ell-2g\ge b+2`$. For $`v=0`$ the name is $`n+j`$. These three ranges are disjoint. Let $H$ be their union with $m$.

Make $m$ and all background positions in any block meeting $`H\setminus\{m\}`$ **special**. Denote their set by $`H'`$, with

```math
p'=|H'|\le 1+3(1+z(z-1))z^{R_0}\le z^{R_0+4}=o(n).
```

Call all other background positions main. A main block may contain some words below $`n+1`$. Only its main positions are usable.

## A line through any main name

For center $y$ main with free coordinates $u$, stay in its block and use the new free coordinates

```math
u_i+v s^{e_i},\qquad e_1=0,\quad e_i=3^{i-2}\ (2\le i\le R_0).
```

Use $`s^0=1`$ also at zero. The index $v$ runs over the field. At most one slope $s$ ever takes the line outside the main positions. A bad word must have first two symbols zero. For $`v=0`$ we have $y$ itself. Otherwise the equations force $`v=u_1\ne0`$ and $`s=u_2/u_1`$. Redirect this slope if necessary to the first valid slope. In particular every raw slope gives the required center at index zero.

The binary output is affine in $v$ since the only higher power introduced is $`v^2`$. Uniformly in $y$, every nonzero binary mask on the $`\ell`$ name bits vanishes on the **linear part** with probability $`O_{d,h}(1/z)`$ for uniform raw slope. Take $`\lambda`$ to be the field trace. It is nonzero by the root bound on $`\sum_{i=0}^{g-1}x^{2^i}`$ and satisfies $`\lambda(x^2)=\lambda(x)`$. Each symbol mask has the form $`x\mapsto\lambda(ax)`$ for a unique coefficient $a$, because every nonzero multiplication is bijective. Extend any last partial mask by zeros. Write $`a_i,b_{ij}`$ for the free and pair coefficients. Up to its constant the masked output is

```math
\lambda(A(s)v+B(s)v^2),\qquad
A(s)=\sum_i a_i s^{e_i}+\sum_{i\lt j}b_{ij}(u_i s^{e_j}+u_j s^{e_i}),
\qquad B(s)=\sum_{i\lt j}b_{ij}s^{e_i+e_j}.
```

Hence the linear part vanishes exactly when $`A(s)^2+B(s)=0`$. The pair sums are all distinct and disjoint from the doubles by ternary digits, including the zero exponent. Any nonzero $`b_{ij}`$ therefore certifies a nonzero polynomial. Otherwise some $`a_i`$ does. Its degree is at most $`2e_{R_0}`$, fixed with the parameters. Slope redirection costs at most a factor two. The anchor case is the same root bound on a nonzero polynomial of degree below $`\lceil\ell/g\rceil`$ with no pair terms.

## Decisions at each slot

Short data have separate addresses of three kinds. Their reference law is independent uniform bits.

* Each main block has a level of $`\lceil\log_2(h+1)\rceil`$ bits, interpreted as one through $`D=2^{\lceil\log_2(h+1)\rceil}`$.
* Each record has a local function of block identifiers specified by four field symbols. Regard an identifier as a polynomial in order of consecutive field symbols, padding any last one with zeros. Evaluate at the first symbol of the function description. Apply the polynomial of degree at most two with the other three coefficients. The first two bits of the result designate an owner slot among three, or no owner. For any three or fewer different blocks arbitrary owners can be prescribed. Some evaluation separates the identifiers by the root bound on their pairwise differences of degree at most $`2\tau`$. Interpolate the second polynomial on the distinct evaluations.
* Each slot has $`3g`$ bits for a color code, raw slope and index. Use a separate code for each named color. All other codes mean explicit fallback.

For a main position $x$ and an ordinary code $c$ propose the center $`y=f_c(x)`$. Use its line if $y$ is main, its level is strictly lower, and the owner of its block at this record is the slot in question. In all other cases use the slot's anchor with the same raw slope and index. In particular all special records use only anchors.

Every record now has three distinct names. Two accepted proposals are in different blocks, and no main name is an anchor. The decision at one slot is independent of the codes in other slots. This matters when a prescription fixes only part of a record. A path of length $h$ with shortcuts can use $`h+1`$ levels. A vertex reached both directly and after several steps has one common level. The block ownership test at a record need only accommodate distinct target blocks within **that record**.

Set the initial truth entry at every record to zero and all successor tables on $`H'`$ to zero, leaving $`7(2k-p')`$ free bits. On a mutual edge the successor vanishes on $`H'`$. The predecessor on that block sees only zeros, so the tail vanishes there too. Increasing levels give zero at both ends everywhere. Thus only the zero loop occurs and the first three successor tables are identically zero. Any $j$ positions close under all six names in at most

```math
p'+j\sum_{i=0}^{D}6^i
```

positions including $`H'`$. The proof forces zero on that closed part alone as well.
