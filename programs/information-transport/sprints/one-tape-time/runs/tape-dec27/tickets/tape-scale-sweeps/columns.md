# Turning one donor into many positive words

**Intermediate claim.** For the polynomial source in [the query argument](../tape-scale-queries/queries.md) at `69e938735126c4e58ee2eac0151020e14805ebc2`, a fixed linear transformation of consecutive groups of rows gives many columns. Each column can be written as a separate positive query to the smaller circuit catalogue. Together these columns determine the entire last quarter, even on arbitrary inputs. On any sufficiently small set of groups they are jointly uniform before encoding. This is a property of a particular source. It implies no reduction on all easy inputs.

## Choose the degree first

Use binary logarithms, the gate conventions in [the cut proof](../tape-scale-stream/cut.md) and the [same row law](../tape-scale-stream/travel.md) at `f8d6801feb03ac658231f08659784d708477d615`. Write $`Y_m(u)`$ for all increasing binary order tables on $`m`$ input bits with at most $`u`$ binary AND, binary OR or unary NOT gates. Input and constant wires, fanout and output selection are free.

Fix an integer $`j\ge1`$. Use exactly the powers in [the previous numerical example](../tape-scale-queries/scale.md#where-the-exponent-argument-stops).

```math
\begin{aligned}
\sigma&=1/(2j+2), & \nu&=1/(j+2), & \alpha&=(j+2)\sigma,\\[0pt]
\mu&=1-\sigma/2, & \rho&=\mu-\sigma, & N&=2^n,\\[0pt]
S&=\lfloor N^\mu\rfloor, & a&=\lfloor\alpha n\rfloor, & M&=2^a,\qquad s=\lfloor M^\nu\rfloor .
\end{aligned}
```

Use $`0\lt\delta\le1/3`$ fixed, $`U=\lfloor\delta S\rfloor`$, $`L=N/4`$, $`b=2^{\lceil\log n\rceil}`$ and $`J=\lfloor\sqrt{\mu U/2^{18}}\rfloor^2`$. The last quarter $`z`$ has $`L/b`$ rows of $`b`$ bits. Interpret each row number by its binary coordinates padded with zeros in a fixed basis of $`K=\mathbb F_{2^b}`$. The row at $`x`$ on a donor is $`P(x)`$ in that basis, where $`P`$ has $`J`$ independent uniform field coefficients in degrees $`0`$ through $`J-1`$. All rows at any set of at most $`J`$ arguments are independent uniform field elements by interpolation. The previous circuit proof puts every such $`z`$ in $`Y_{n-2}(U)`$. The prefix $`fff`$ can be any of the fixed ones allowed there, including all zeros. The full donor belongs to $`A=Y_n(S)`$. Nothing is conditioned on the machine's execution.

Use a fixed integer $`c`$, put $`C=2^c`$ and require $`\delta\le64 C\sigma`$. Thus $`c=\lceil\log(1/\sigma)\rceil-4`$ always works. Another useful choice is $`c=-4`$ when $`\delta\le4\sigma`$. All estimates below hold for sufficiently large $`n`$ at the fixed parameters. Put

```math
r=\lceil\rho n\rceil+c,\quad v=2^r,\quad
2^h=L/(bv),\quad q=\lfloor J/v\rfloor,\quad m=\lceil J/v\rceil+1 .
```

Here $`CN^\rho\le v\lt2CN^\rho`$, $`q=\Theta(s)`$, $`h=(3\sigma/2)n-\log b+O_j(1+|c|)`$ and $`2^h\gt m`$. Group consecutive rows in blocks of $`v`$. Their arguments are exactly the cosets $`u+V`$ of the low $`r`$ coordinate subspace in the space of row arguments. Use representatives $`u`$ with those coordinates zero.

## One field value per group per column

For arbitrary received rows $`y(x)`$ define $`v`$ columns by

```math
w_\ell(u)=\sum_{x\in u+V} y(x)x^\ell,\qquad 0\le\ell\lt v . \qquad (1)
```

Take $`x^0=1`$ also at zero. This is multiplication by a Vandermonde matrix on each group. The nodes are distinct, so the transformation on the $`L`$ bits is bijective. For any $`q`$ or fewer groups all their $`w_\ell(u)`$ are jointly independent and uniform under the donor law, since the corresponding original rows number at most $`qv\le J`$.

Let $`D(X)=\prod_{w\in V}(X-w)`$. It is invariant under shifts by $`V`$, as in [Tamo and Barg, Proposition 3.2](https://arxiv.org/pdf/1311.3284#page=4). Its values on different cosets differ since a fiber already has $`v`$ points. It is binary linear as a field map. Indeed start with $`D_0(X)=X`$ and extend a subspace by one basis element $`e`$ at a time. The next product is $`D_i(X)^2+D_i(e)D_i(X)`$. Thus only powers $`X^{2^i}`$ occur. In particular $`D(u)`$ costs $`O(b^2)`$ Boolean gates by a fixed binary linear map.

On a donor the polynomial

```math
R_\ell(X)=\sum_{w\in V}P(X+w)(X+w)^\ell
```

is constant on each coset by permutation of the summands. Its degree is at most $`J-1+\ell\lt mv`$. Interpolate $`Q_\ell`$ of degree below $`m`$ at the distinct $`D(u)`$ for **any** $`m`$ groups, with values $`R_\ell(u)`$. Then $`Q_\ell(D(X))`$ and $`R_\ell(X)`$ agree on those $`mv`$ nodes. Both have degree below $`mv`$, so they agree as polynomials. Hence on all groups

```math
w_\ell(u)=Q_\ell(D(u)). \qquad (2)
```

This proof only needs a sample of full groups. [Columns.lean](Columns.lean) proves the block and group bijections and this degree argument, given the stated permutation, degree, constancy and distinctness hypotheses. It treats the zero polynomial as well.

## Encode the column and count gates

Use a query address consisting of the $`h`$ group bits, three bits selecting one of six chunks and $`d=a-h-3`$ mask bits. Since

```math
d/n\longrightarrow (j+1/2)\sigma\ge3/8,\qquad b\lt2n,
```

six chunks of $`d`$ bits suffice for a field element. Pad its last coordinates by zeros to length $`6d`$. Return the binary dot product of the mask with the selected chunk of $`w_\ell(u)`$ and return zero on the two unused indices. Denote this full $`M`$-bit word by $`E_\ell`$. Its first bit is always zero. Unit masks recover every original coordinate. The mask table lets a circuit obtain any specified binary linear form of the field element with six evaluations, one per chunk.

On donors each $`E_\ell`$ belongs to $`B_M=Y_a(s)`$. To check the constant, pad (2) to $`t^2`$ coefficients with $`t=\lceil\sqrt m\rceil`$, and take $`e=\lfloor(\log t)/2\rfloor`$. By the [row circuit argument](../tape-scale-stream/travel.md#source-parameters-and-gate-cost), based on [Thistlethwaite's source](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243), the full field value needs at most

```math
128bt^2/e+O(tb^2+b^2)
```

gates. Specifically [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31) supplies bilinear rank at most $`8b`$ for large $`b`$. For each rank term use a fixed $`t`$ by $`t`$ binary matrix on the forms of the first $`t`$ powers of the argument. Precompute subset XORs on groups of $`e`$ columns, then XOR selected wires per row. At most four gates per XOR give $`4(8b)\lceil t/e\rceil(2^e+t)\le128bt^2/e`$. Powers, linear maps, recombination and outer Horner evaluation account for the remaining term. Including $`D`$ and the selected dot product adds only $`O(n^2)`$. The rank statement is an existence premise for circuits. The machine will have no advice containing such circuits.

Now $`e/n\to\sigma/4`$, $`t^2\sim J/v`$, $`s\ge(3/4)N^\sigma`$ eventually since $`\nu\le1/3`$, and $`J\le\delta N^\mu/2^{18}`$. Consequently

```math
\limsup_{n\to\infty}\frac{128bt^2}{es}
\le\frac{128\cdot8\cdot4\delta}{3\cdot2^{18}C\sigma}
=\frac{\delta}{192C\sigma}\le\frac13 .
```

All other costs are $`o(s)`$. This proves the claim at the integer threshold. The number of independent payload bits per column on $`q`$ groups is $`bq=\Theta(sn)`$. Summing this over columns gives $`bvq=\Theta(Sn)`$. The full set of $`L`$ bits is recovered from all groups and columns together, with dependencies across groups on the donor law.
