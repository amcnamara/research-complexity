# The linear span of the transformed words

Use the [December order, gates and transformed donor calculation](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1`. Assume throughout

```math
n=2^p\ge64,\quad N=2^n,\quad d=n-p,\quad M=2^d=N/n,\quad
2^{21}n^3\le S\le N/(64n).
```

Put $`r=\lfloor S/(64n^2)\rfloor`$, $`g=\lfloor\log_2 r\rfloor`$, $`K=gr`$, $`\ell=\lfloor\log_2 K\rfloor`$. Let $`F=\mathbb F_{2^n}`$ in the given power basis, with $U$ the binary subspace on the first $d$ coordinates. Use consecutive rows of $n$ bits for elements of $F$. The low $p$ address bits select the lane and the high $d$ bits give $`u\in\mathbb F_2^d`$ in ordinary binary order.

The full catalogue $Y$ charges one per binary AND or OR or unary NOT. Constant wires, inputs, reuse and output choice are free. Each ordered binary basis $`v=(v_1,\ldots,v_d)`$ of $U$ corresponds to one permitted hidden invertible row change. The donors are all words

```math
u\longmapsto P(L_v(u)),\qquad L_v(u)=\sum_{i=1}^d v_i u_i,\qquad \deg P\lt K.
```

By the linked calculation the matrix, polynomial and selector cost at most $`4n^2+38n^2r+7n^2\le S`$. This includes all the words we sample, without increasing the threshold or supplying the matrix. Also $`|Y|\le 2^H`$ with $`f=\lfloor\log_2 S\rfloor`$ and $`H=(2f+6)S+f+2`$.

## Exact closure

Let $`V_t`$ be all $F$-valued multilinear polynomials in the binary row variables of degree at most $t$. Each coefficient is an arbitrary element of $F$, so all lanes are independent. Write $`B(d,t)=\sum_{j=0}^t\binom dj`$. The $F$-dimension is $`B(d,t)`$ by triangular evaluation on indicator vectors. The binary dimension is $`nB(d,t)`$. See [the degree comparison](../tape-source-degree/rows.md#first-missing-field-power) at `62684ab7a3b914058b252b1cddf9aba94dc51227` for the power bound and the top coefficient for one fixed basis.

**Claim.** The binary linear span of all donors is precisely $`V_\ell`$. It is also the intersection of all affine sets containing them, since they include zero. More generally for $`1\le t\le\ell`$, put $`e=2^t-1`$. Already

```math
b+a L_v^e,\qquad a,b\in F,\qquad v\text{ an ordered basis of }U
\qquad (1)
```

span $`V_t`$. With $`b=0`$ they span its subspace vanishing at the zero row. In particular, the single power orbit spans the entire homogeneous quotient over $F$ at degree $t$.

For containment, the power of exponent $j$ has degree at most the number of ones of $j$, since each Frobenius power is binary linear. No exponent below $K$ has more than $`\ell`$ ones. For the reverse inclusion use formal variables $`Z_1,\ldots,Z_d`$. Reduce the row variables using $`u_i^2=u_i`$. Then

```math
L_Z(u)^e=\prod_{j=0}^{t-1}\left(\sum_{i=1}^d Z_i^{2^j}u_i\right)
=\sum_{1\le |J|\le t} C_J(Z)\prod_{i\in J}u_i .
\qquad (2)
```

Each function from the $t$ factors to the $d$ indices contributes one monomial. The exponent on $`Z_i`$ records precisely the subset of factors sent to $i$ in binary, so distinct functions give distinct monomials even in characteristic two. Their images are exactly the nonempty $J$ of size at most $t$. Consequently all $`C_J`$ are nonzero, homogeneous of degree $e$, with disjoint monomial supports. Every nonzero weighted sum of these polynomials over $F$ is nonzero.

## Restricting to invertible changes

Let $Q$ be such a nonzero weighted sum. First take independent uniform $`v_i`$ from $U$. The probability of $`Q(v)=0`$ is at most $`e/M`$ by the polynomial root bound. For example, split off the last variable of degree $h$. The leading coefficient has total degree at most $`e-h`$, giving probability at most $`(e-h)/M`$ of its vanishing by induction. Otherwise there are at most $h$ roots in $U$. The argument only requires a finite subset of the field.

The probability of an ordered basis is $`\prod_{j=1}^d (1-2^{-j})\ge1/4`$. Keep the first factor and use $`1-\sum_{j=2}^d 2^{-j}\ge 1/2`$ on the rest. Thus for uniform ordered bases,

```math
\Pr[Q(v)=0]\le \delta_t=\frac{4(2^t-1)}{M}
\lt \frac{4K}{M}\le \frac{1}{1024n}.
\qquad (3)
```

Indeed $`g\le n`$ and $`K\le S/(64n)\le M/(4096n)`$. No nonzero $F$-linear functional on the nonconstant coefficient space vanishes on the whole orbit. This proves the spanning statement over $F$. Since (1) allows every scalar, binary sums already give that span, and constants supply the last coordinate.

A consequence for the proposed basis comparison is stronger than counting members of a translated basis. The fraction of directions $`L_v^e`$ in any proper $F$-subspace of the zero-constant space is at most $`\delta_t`$, by a single nonzero functional annihilating it. The same bound applies in the top quotient. This does not directly control arbitrary binary affine tests. They can constrain only one bit of a field coordinate.

## Finite margin above the catalogue

We show $`nB(d,\ell)\ge 2H`$ even at the first admissible dyadic length. Here $`H\le3nS\le 3N/64`$, $`r\ge2^{15}n`$, $`g\ge p+15\ge21`$ and $`\ell\ge p+19`$. If $`2\ell\ge d`$, symmetry gives $`nB(d,\ell)\ge N/2`$. Otherwise

```math
\frac{2H}{n}\le 6S\lt768 n^2 r\lt\frac{1536}{g}n^2 2^\ell
\lt 128 n^2 2^\ell.
\qquad (4)
```

* For $`\ell\ge3p+7`$, use $`\binom d\ell\ge4^\ell/(2\ell+1)`$. The ratio $`2^\ell/(2\ell+1)`$ increases and at $`3p+7`$ is $`128 n^3/(6p+15)\ge128n^2`$ since $`2^p\ge6p+15`$ for $`p\ge6`$.
* If $`p+19\le\ell\lt3p+7`$ then $`p=6`$ is impossible. At $`p=7`$ we have $`d=121\ge4\ell`$, so $`\binom d\ell\ge(d/\ell)^\ell\ge4^\ell`$ and $`2^\ell\ge2^{26}\ge128n^2`$. For $`p\ge8`$, $`d=2^p-p\ge8(3p+6)`$ by induction. Thus $`\binom d\ell\ge8^\ell`$ and $`4^\ell\ge 2^{38}n^2`$.

This proves the claimed margin. It also gives a smaller exponent. Set $`t_*=\min(\ell,\lfloor d/2\rfloor)`$. Then $`nB(d,t_*)\ge 2H`$ since $`B(d,\lfloor d/2\rfloor)\ge 2^{d-1}`$. This makes (3) exponentially small even at the top of the window.

At $`S=2^{21}n^3`$ even $`t=3`$ suffices for all sufficiently large $n$, since $`n\binom d3`$ grows as $`n^4/6`$ and $`H=O(n^3\log n)`$. The binary degree two family fits inside $Y$ by [the gate bound](../tape-source-degree/rows.md#charging-the-original-catalogue). Thus there the first excluded power $`X^7`$ suffices asymptotically for the opposite comparison.
