# Large classes of chunks with few labels

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** The historical equations allow many distant chunks to reuse a small table. Here is an explicit partition, chosen independently of the seed. The next issue is the price of visiting those classes in input order.

## Parameters and conclusion

Use the [two-level source](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58`, with the [aligned convention](../tape2-prefix/windows.md#why-alignment-matters) at `dbc4640bce7f24ff86a42c920a4cd3e0e1a48716`. All logs are binary. For integer $`256n\ell\le S\le n^2`$ set

```math
\begin{aligned}
N&=2^n,\quad \ell=\lceil\log n\rceil,\quad
k=\lfloor(S/(256n))^{1/3}\rfloor,\\[0pt]
a&=2^f=2^{\lceil\log(nk/\ell)\rceil},\quad
q=2^j=2^{\lceil\log(k\ell)\rceil},\quad
t=aq,\quad H=tq,\quad b=n-f-j .
\end{aligned}
```

A chunk has high address $u$ of $b$ bits. Regard it as a polynomial $`F_u`$ over the binary field of size $a$ by reading coefficients of $f$ bits from low to high, with high zero padding. For a field element $z$ write $`G_z`$ for the polynomial obtained from its coordinate bits in the same way with width $j$ over the field of size $q$. Use the specified polynomial bases. The fair seed is $`U_{x,y,v}`$. The chunk reads one bit in each of $t$ slots,

```math
U_{x,y,c_u(x,y)},\qquad c_u(x,y)=G_{F_u(x)}(y).
```

Fix arbitrarily large **constant** positive integers $`D,R,B`$ with $`B\ge 3`$. For all sufficiently large lengths there is a binary linear subspace $W$ of the chunk addresses with the following properties.

* Its outer constant coefficient ranges independently over a space $E$ of size $M$. The other coefficients give $D$ free field elements of size $a$. Thus $`|W|=M a^D`$. Only $`O_D(f^2)`$ bit positions outside the constant coefficient can occur in its support.
* For each coset of $W$, each slot uses at most $m$ labels, all in a translate of the **same** space spanned by the lowest $`d=\log m`$ bits of the inner field. In particular all chunks in the coset together inspect at most $`tm`$ seed bits.
* For $`k\ge\ell^B`$ we take $`M=m=\Theta_D(k)`$ and $E$ is the bottom $d$ bits. For $`k\lt\ell^B`$ we take $`m=\Theta_R(kj)`$, $`M=mq^R`$. In this case $E$ includes the bottom $d$ bits independently, with only $`O_R(j^2)`$ other possible bit positions. Here $`j=O_B(\log\ell)`$. In both cases $`m=o(q)`$.

In particular the grouping bound of order $`Nk`$ from [the earlier argument](../tape2-prefix/result.md#one-prefix-and-separate-products) cannot be raised to $`Nq`$ by asserting that every choice of polynomially many chunks gives a fixed fraction of $H$ distinct coordinates. Choose $D$ above twice the polynomial degree since $`f\ge\ell/2`$. This obstruction coexists with perfect coverage by each aligned set of $q$ consecutive chunks. Even within any aligned block of $`q^2`$ chunks two different chunks overlap in at most $`t/q`$ slots. Indeed eventually $`f\ge 2j`$, so their difference in the inner polynomial is a nonzero affine polynomial in $y$. The difference bound there is local in input order.

## Prescribing an image

The next fact is the binary linear case of [Ben-Sasson and Kopparty, March 2010 text, Lemmas 3.6 and 3.7](https://sites.math.rutgers.edu/~sk1233/affine-disperser.pdf#page=12). They credit Berlekamp. I include the construction to keep its degree, support and cost explicit.

In a binary field of size $A$ let $J$ be any binary subspace of size $L$. There exists a polynomial $P$ with terms only at exponents $`1,2,4,\ldots,A/L`$, degree exactly $`A/L`$, and value set $J$ on the entire field.

To see this let $`V(T)=\prod_{v\in J}(T+v)`$. Starting from $T$ and adjoining one basis vector $w$ at a time replaces the old polynomial $`V_0`$ by $`V_0(T)^2+V_0(w)V_0(T)`$. This proves inductively that the powers are powers of two and the polynomial is additive. It is monic with kernel $J$.

Cancel the highest terms of $`T^A+T`$ successively by adding $`V(cT^{2^i})`$ while the remaining degree is at least $L$. The leading coefficient can be matched since $`c\mapsto c^L`$ is a bijection. The residual is $`T^A+T+V(P(T))`$ with $P$ the sum of the cancelling arguments. On the field it takes values in the image of $V$, of size $`A/L`$. A nonzero residual of degree less than $L$ could have fewer than $L$ roots over each such value, too few to cover the field. The residual has no constant term, hence vanishes identically. Consequently the values of $P$ lie in $J$ and its degree forces at least $L$ different values. The first cancellation gives the stated degree. All the field computations here are polynomial in the field size, including finding roots of Frobenius maps by repeated squaring.

## The two stages

For large $k$ take $m$ the least power of two at least $`32(D+1)k`$. Eventually $`m\lt q`$. Choose $E$ as stated so that evaluating its inner constant at any $y$ stays in the bottom $d$ bits.

For small $k$ take $m$ the least power of two at least $`32(R+1)kj`$. Again $`m\lt q`$ eventually. Apply the image construction in the inner field with target the bottom $d$ bits, denoted by $J$, and write $`P_1`$ for the result. Let $E$ consist of the coefficient vectors of

```math
c+P_1\left(\sum_{i=1}^R z_i Y^i\right),
\qquad c\in J,\quad z_i\in\mathbb F_q .
```

The vector fits in $f$ bits. Its degree is at most $`Rq/m`$, and $`(Rq/m+1)j\le\ell/16+j\lt f`$ eventually. The map from parameters is binary linear and injective. For the highest differing $i$ the leading term of the difference at degree $`iq/m`$ has nonzero coefficient, and the constant term is independent. There are at most $`R(1+j)`$ possible nonconstant exponents because the polynomial is additive. Its value at every $y$ belongs to $J$. This proves all the asserted properties of $E$.

Now take the outer image polynomial $`P_2`$ onto $E$ in the field of size $a$. Let $W$ consist of coefficient vectors of

```math
e+P_2\left(\sum_{i=1}^D v_i X^i\right),
\qquad e\in E,\quad v_i\in\mathbb F_a .
```

In either case $`M\ge 32(D+1)k`$ eventually. The degree is at most $`Da/M`$, with $`(Da/M+1)f\le n/8+f\lt b`$ using $`a\lt2nk/\ell`$ and $`f\le2\ell`$. The same leading-term argument gives injectivity. At most $`D(1+f)`$ nonconstant exponents occur. At every $x$ the evaluation belongs to $E$, so the next evaluation lands in $J$. Both evaluation maps are binary linear. Adding one coset representative proves the label claim.

## Indexing the classes

Use binary elimination from the most significant bit downwards to obtain a basis with a distinct top bit for each vector and zeros at every other pivot. Do this separately inside the independent constant part and outside it. Distinguish the free bottom $d$ bits as pivots. Write $p$ for the total number of pivots. In compact form a chunk has coordinates $`(r,z)`$.

1. Read its actual pivot bits in significance order to form $`z\in[0,2^p)`$. XOR the corresponding basis vectors into the chunk address and delete the now zero pivot bits to get its representative index $`r\in[0,2^{b-p})`$.
2. For the inverse, insert zero pivot bits in $r$ and add the basis combination for $z$. For fixed $r$, the actual addresses are strictly increasing with $z$. The highest changed pivot determines the highest changed bit, by the top-bit property. Hence any interval of input chunks sees a consecutive segment of each class's counter. Its initial counter can be found by binary search.
3. At a fixed slot and fixed $r$ the label is a fixed offset plus a binary linear map of $z$ into the bottom $d$ bits. The table of $m$ possible values can contain duplicates. One may thus prepare slot predictions with $m$ data bits in addition to control data. Any cost of the addressing computation, moving between the classes and constructing those tables still needs to be paid.

The bases, masks and linear maps can be computed from the polynomial moduli in polynomial time in $n$. For example take the images of binary unit vectors and evaluate them one at a time. This procedure describes the representation, with no free data-dependent preparation.
