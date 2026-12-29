# A list with a varying middle layer

Use the [parent product and error measure](../bit-variable-names/count.md#domain-and-positive-implication) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Set $`n=2^b`$, $`m=n^d=2^\ell`$, $`k=m-n`$ with $`d\gt1/\epsilon`$ an integer and $`0\lt\epsilon\lt1`$. Each of the $2k$ ternary background records has three ordered distinct absolute names in $`\{n+1,\ldots,m\}`$ and a table zero at zero. Identify positions with their absolute names. The table slots stay in printed order. The fixed integers $`a\ge0,w\ge1`$ specify the envelope $M=m^a$ and predicate width. All inequalities below are for sufficiently large $b$ at fixed parameters.

## Fixed anchors

Put

```math
h=\lfloor b/100\rfloor,\quad z=2^h,\quad r=m/z^5,\quad
p=3(1+z(z-1))+1 .
```

Use [the parent's field pools](../bit-variable-names/whole.md#legal-names) at the new block size $h$. With fixed binary bases of the fields of sizes $z$ and $m$, a slot in position $`j\in\{1,2,3\}`$ can use a selector $x$ and index $v$ in the field of size $z$. Take the first $`\ell`$ bits of

```math
v,\ xv,\ x^2v,\ \ldots
```

and add the low-bit string of $n+j$ modulo two, bit by bit. Prepend a zero to print the name. When $`v\ne0`$ the first two blocks recover $v,x$ and the name is greater than $n$. When $v=0$ the name is $n+j$. Indeed $`\ell-2h\ge b+2`$. Thus the three unions over $x$ are disjoint and each has $1+z(z-1)$ names. Their union together with the position $m$ forms the fixed set $H$ of size $p$. This includes the first three background positions. The name $m$ will never be used as an input.

## A catalog of affine subspaces

Use a fixed injective binary linear map $`\iota`$ from the $h$ index bits into the field of size $m$, for example by appending zeros. Take

```math
t_0=100d(a+5),\qquad D_0=2t_0+1 .
```

Enumerate the coefficients of two independent polynomials of degree below $`D_0`$ in this larger field. Evaluate both at the same $r$ distinct labels in coefficient order to obtain pairs $`(\alpha_i,\beta_i)`$. In a uniform enumeration these pairs are $`D_0`$-wise independent and uniform by interpolation. Use the affine subspaces

```math
A_i=\{\alpha_i\iota(v)+\beta_i:\ v\in\{0,1\}^h\},\qquad 1\le i\le r .
```

An entry is usable when $`\alpha_i\ne0`$ and all $z$ of its labels lie in

```math
\Omega=\{n+1,\ldots,m-1\}\setminus H .
```

Interpret field elements as low-bit strings, with the extra printed leading bit zero. Different entries can overlap or coincide. Apply exactly these three checks to the catalog.

1. At least $`9r/10`$ entries are usable.
2. Each usable entry intersects at most $`r/10`$ **other** usable entries, counted by index.
3. For every nonzero binary linear mask on $`\ell`$ bits, at most $`3r/z`$ usable entries have that mask identically zero on their **linear part** $`\alpha_i\iota(v)`$.

Skip a catalog failing a check. The [moment proof](exclusions.md#the-catalog-checks) bounds the skipped fraction by $`o(m^{-a})`$. The layer $D$ is the union of the usable entries. It is disjoint from $H$, with $`|D|\le rz=m/z^4`$. For any usable index in any prescribed slot there are at least $`r^2/4`$ ordered choices for its partners making the three entries pairwise disjoint. Indeed each new index must be usable and avoid at most two sets of $`1+r/10`$ indices. Thus the number $g$ of ordered disjoint usable triples lies between $`r^3/5`$ and $`r^3`$ eventually. These are counts of index triples. Distinctness of the **prints** will follow separately.

## Row selectors

The following constants allow enough independent choices for both kinds of tests. With base-two logarithms put

```math
\begin{aligned}
l&=\lceil\log_2(16M)\rceil,\quad
L=l\ \ (w=1),\qquad L=2^w l\ \ (w\ge2),\\[0pt]
B&=wL,\quad R=\lfloor h/2\rfloor,\quad
K=800d\big(a(1+2^{w+1}w)+2\big),\\[0pt]
Z&=\left\lfloor B/(R-w+1)\right\rfloor,\qquad C=KZ+2K,\\[0pt]
G&=\max\{C,2t_0\},\qquad e=4\ell .
\end{aligned}
```

Here $`R\ge2w`$ eventually and $`G=O_{a,w,d}(1)`$. Enumerate one polynomial of degree below $G$ over the binary field of size $`2^e`$ independently of the catalog. Evaluation on $2k$ distinct labels gives a $G$-wise independent uniform $e$-bit selector for each **record**, conditional on any retained catalog.

* At positions in $`H\cup D`$, use the first $3h$ selector bits as the three field selectors of the fixed anchor construction.
* Elsewhere, use the unsigned selector modulo $g$ to select one triple in lexicographic order. Take the three corresponding affine maps in order. The probability of any given triple is between $`1/(2g)`$ and $`2/g`$ since $`2^e=m^4\ge g`$. In particular every usable index in each slot has probability between $`1/(8r)`$ and $`10/r`$, using the partner count. Independence between the three slots of a record is unnecessary.

Every map is affine in its own $h$-bit index and injective there. Names in a single record are always distinct. Reuse of names between records is unrestricted. Set successor tables on $H$ identically to zero. All other noninitial truth entries are free.

## Loop and closure

For any mutual tail $u$ the successor vanishes on $H$, where predecessor records read only $H$. So $`u_H=0`$. Successor records on $D$ now vanish and the predecessor there also reads only $H$, forcing $`u_D=0`$. Every other predecessor reads $D$ and thus gives zero too. Conversely the origin is a mutual tail. Hence the background has exactly its zero loop. The argument applies to *every* assignment of the free parameters.

For any set of $s$ output positions, include $H$, the positions themselves and all names read by their two records. The set obtained is closed under both maps' input references, since newly included positions are in $`D\cup H`$ and these read $H$. Its size is at most $`p+7s`$. A witness restricted to this set has only its zero loop by the same argument. This bound lets us freeze a small number of records without freezing the whole middle layer.

## Distinct prints and the inner sample

Take the free binary parameters in this order.

1. The $`7(2k-p)`$ noninitial truth entries of the free records, in print order.
2. The $6kh$ index bits of the ordered names, in print order.

The dimension is $`N'=7(2k-p)+6kh`$. Choose the inner sample degree and field size by

```math
t=\left\lceil\log_2\left(64N'Mw^L m^{10t_0+5}\right)\right\rceil,\qquad Q=2^t .
```

Use the [parent nonzero sample](../bit-variable-names/sample.md#parameters-and-enumeration) with this degree and dimension. Enumerate each monic irreducible binary polynomial $f$ of degree $t$ and each nonzero linear functional $y$ on the quotient field. Take bits $`y(T^i\bmod f)`$ for $`0\le i\lt N'`$. Let $`I_t`$ count the polynomials, $`J=(Q-1)I_t`$. The [parent bias calculation](../bit-variable-names/sample.md#counting-and-bias) gives for every affine region absolute error from uniform at most

```math
\beta=4N'/Q\le 1/(16Mw^L m^{10t_0+5}) .
```

For fixed outer coefficients add their binary string of length $`E=2D_0\ell+Ge`$ to truth parameters starting just **after** the first $2t$ bits by exclusive or. This translation preserves the bias bound. Eventually $`2t+E\le7(2k-p)`$. The prefix determines the inner seed by [the basis argument](../bit-variable-names/sample.md#distinctness-and-the-old-incidence-test). In brief, for differing polynomials the multiples of one by the first $t$ monomials form a basis modulo the other, contradicting coincidence of the first $2t$ outputs for nonzero functionals. For one polynomial the first $t$ values already determine the functional. With the inner seed fixed, the next $E$ truth entries distinguish all outer coefficient strings.

This ordering separates even catalogs or selectors that happen to produce identical wiring. Let $A$ be the number of accepted **catalog coefficient strings**. The list size is exactly

```math
J_{\star}=A\,2^{Ge}(Q-1)I_t,\qquad
A=(1-o(m^{-a}))m^{2D_0},\qquad Q/(2t)\le I_t\le Q/t .
```

All entries give distinct backgrounds. The old common-triple test has no hits since there are records reading $H$ and others reading $D$, which are disjoint. The new issue is an arbitrary allowed set for each separate name.
