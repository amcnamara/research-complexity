# A rank or cancellation requirement for arbitrary grouped products

The [common projection argument](projection.md#linear-algebra-of-the-saved-equations) can be made without assuming any mask or any tensor product within a label. It gives a necessary condition on **every** exact grouped factorization at the proposed price. The condition has a cancellation alternative, which remains a possible escape.

Keep $`M=2^n`$, $`K=2^{n/3}`$, accepting and rejecting word sets $A,B$, $`X=X_e=H-eJ`$ with $`0\lt e\le1`$. Fix any constant $`C\ge1`$. For all sufficiently large $n$ outside a fraction $`2^{-\Omega(M)}`$ of the labelings, the following holds for all choices of the shift and all lists of $`r\le CK`$ products giving the exact entries

```math
 X(x,y)X(u,v)=\sum_{i=1}^r f_i(x,u)g_i(y,v). \qquad (19)
```

Choose **any** $n$ real linear probes of the second row argument, collected into $`L:\mathbb R^A\to\mathbb R^n`$. Define

```math
 a_i(x)=L f_i(x,\cdot),\qquad
 d_i=\dim\mathrm{span}\{a_i(x):x\in A\},\qquad D=\sum_i d_i,\qquad
 t=\left\lfloor\frac{K}{1024(C+1)^2}\right\rfloor .
```

**Theorem.** There is a single subspace $`S\subseteq\mathbb R^n`$ of dimension at most $`(D+n+1)/t`$ with the following property. For every $`h\perp S`$ and every real vector $`k\in\mathbb R^B`$,

```math
 h^{\mathsf T} L X k\gt0
 \quad\Longrightarrow\quad
 \exists i,x,y:\quad
 (h^{\mathsf T}a_i(x))\,(g_i(y,\cdot)^{\mathsf T}k)\lt0. \qquad (20)
```

Here $x,y$ are actual inputs in $`A,B`$. Despite the original factors being nonnegative, this operation must create a negative product somewhere. For a fixed $h$ the implication says exactly that

```math
 -X^{\mathsf T}L^{\mathsf T}h\ \in\ \mathrm{cone}\{(h^{\mathsf T}a_i(x))g_i(y,\cdot):i,x,y\}. \qquad (21)
```

Indeed the dual of the indicated finitely generated cone consists of the $k$ making all the products nonnegative. The implication gives precisely the dual inequalities for (21), and the cone is closed. This restatement by finite-dimensional separation is optional.

**Meaning at the target scale.** The ordinary real matrix rank of $`(f_i(x,u))_{x,u}`$ bounds $`d_i`$ from above. If the sum of these ranks is $`o(nK)`$, the exceptional subspace has dimension $`o(n)`$. In particular for separated row factors $`f_i(x,u)=p_i(x)b_i(u)`$ its dimension is $`O_C(1)`$. One can choose $L$ with $`\mathrm{rank}(LX)=n`$ on typical cuts for every admissible shift. Indeed the two colors affinely span by [restriction of constants and singletons](probes.md#why-the-restrictions-are-injective), and the shifted Hamming form in sign coordinates is invertible on their augmented space when $`n\ge3`$. Then the premise of (20) is achievable for every nonzero $`h\perp S`$. So if a proposed construction preserves nonnegative products under such probes along a subspace of $`\Omega(n)`$ independent directions, its row factors must have total internal rank $`\Omega_C(nK)`$. As the individual projected ranks are at most $n$, this requires $`\Omega_C(K)`$ factors of rank $`\Omega_C(n)`$. The result also applies with the copies exchanged, and to column factors by transposing and complementing the labeling. The exceptional sets can be united.

No assumption about charge for signed products has been added to (19). The necessary negative term is a condition on how the positive representation reacts to a linear operation. It does not itself add to the original price.

## Proof by projecting both column inputs together

We prove a slightly more general form. Fix features $`z(w)`$ of dimension $`d\le K/n^2`$ including the constant and bits. Put $`l_v=L X(\cdot,v)`$. Allow a remainder in the equality after applying $L$,

```math
 X(x,y)l_v=D_0(x,y,v)+\sum_{i=1}^r a_i(x)g_i(y,v), \qquad (22)
```

where each $`D_0(\cdot,y,v)`$ is linear in the features, with $`D_0(y,y,v)=0`$ for every rejecting $y$ and every $v$. This is an actual extension requirement. In (19) take $`D_0=0`$ and $d=n+1$. In (20) the conclusion then uses the displayed factors of (22) and the dimension bound becomes $`(D+d)/t`$.

Choose $`B_i\in\mathbb R^{n\times d_i}`$ giving a basis of each span. Use free coefficient vectors $`w_i\in\mathbb R^{d_i}`$ and denote their concatenation by $w$. For each cube word $p$ define the following matrix with $n$ rows and columns indexed by **pairs** $`(y,v)\in B^2`$,

```math
 Z(p,w)_{\cdot,(y,v)}=(H(p,y)-e)l_v-D_0(p,y,v)
             -\sum_i B_i w_i\,g_i(y,v). \qquad (23)
```

All these matrices belong to one linear space of dimension at most $`D+d`$. The terms independent of $w$ are linear in $`z(p)`$, so only $d$ fixed matrices are needed for them. The other terms require at most $D$ more. Apply the [maximal-rank lemma](projection.md#linear-algebra-of-the-saved-equations) with $t$ columns. It gives a matrix $T$ and a space $S$ of dimension at most $`(D+d)/t`$ such that whenever $`Z(p,w)T=0`$, we have $`h^{\mathsf T}Z(p,w)=0`$ simultaneously for **all** $`h\perp S`$. This implication is valid also when the dimension bound is vacuous.

Suppose (20) fails for a pair $h,k$. To test a word $p$ require

```math
 \exists w:\quad Z(p,w)T=0,\qquad
 (h^{\mathsf T} B_i w_i)\,(g_i(y,\cdot)^{\mathsf T}k)\ge0
       \quad\text{for every }i,y. \qquad (24)
```

For each $i$ all the signs on $y$ reduce to just **one** condition on $`h^{\mathsf T} B_iw_i`$. It is unrestricted, nonnegative, nonpositive or zero according as the second factor is identically zero, has just positive nonzero signs, just negative nonzero signs or both signs. This choice is recorded with two bits. Each condition needs at most one nonnegative slack.

At an accepting word the actual coefficients for $`a_i(p)`$ work by (22) and the assumed failure of (20). At a rejecting word $p$, put $y=p$ in the unprojected identity $`h^{\mathsf T}Z(p,w)=0`$ and sum over $v$ with weights $`k(v)`$. This gives

```math
 0=-e\,h^{\mathsf T}LXk-\sum_i (h^{\mathsf T}B_i w_i)\,(g_i(p,\cdot)^{\mathsf T}k)\lt0,
```

a contradiction. Thus **one** failure of (20) outside the indicated space recognizes the whole labeling.

## Counting equations with many free variables

Here is the detail that keeps the estimate independent of the number of signs of arbitrary free variables. For a fixed word consider

```math
 A_0 w+U s=b,\qquad s\ge0,
```

with $m$ equations, any number of free variables in $w$, $R$ slack variables and all entries polynomial of degree at most two in the parameters. Feasibility is determined by signs of at most

```math
 (m+1)(R+4)2^R+(m+1)
```

polynomials of degree $`O((m+1)(R+1))`$. In particular there is no factor exponential in the number of free variables.

To see this put $`G=A_0 A_0^{\mathsf T}`$ and let $j$ be the least exponent with nonzero coefficient in $`\det(G+uI)`$. This is detected by $m+1$ signs. The coefficient of $`u^j`$ in $`u\,\mathrm{adj}(G+uI)`$ is a positive scalar times the orthogonal projection onto $`\ker A_0^{\mathsf T}`$. Diagonalize the real positive semidefinite $G$ and use $`u(G+uI)^{-1}`$ in the limit from above. This also yields the zero matrix if $j=0$. Call the coefficient $P$. Then existence of $w$ is exactly $`PU s=Pb`$.

For each possible $j$ and each support of $s$, test independence of the chosen columns of $PU$ by the Gram determinant and consistency by the Gram determinant after adjoining $Pb$. With independent columns, the first determinant is positive and consistency requires the second to vanish. Use the normal equations on those columns and the signs of their Cramer numerators for nonnegativity. Empty support tests just $`\|Pb\|^2=0`$. A feasible solution of minimum support has independent columns by the usual dependence subtraction, so these tests suffice. The entries of $P$ have degree at most $4m$ and all Gram and replacement determinants have order at most $R+1$, giving the stated bounds.

## Counting the projected data

Pad the list to $`R=\lceil CK\rceil`$. The $`d_i`$ and sign cases have at most $`(4(n+1))^R`$ choices. For fixed choices, the following real parameters suffice for (24).

* The $`nD`$ entries of the $`B_i`$ and at most $D$ more coefficients for the linear sign conditions.
* The $`tR`$ scalar entries of the projected column data, namely $R$ vectors of length $t$ obtained by applying $T$ to $`(g_i(y,v))_{(y,v)}`$.
* The $`ntd`$ coefficients of the projected part of (23) linear in $`z(p)`$. These include the effect of the shift and the remainder.

In the second item $T$ acts on the right of a row vector. No matrix indexed by all the rejecting words is stored. The data give $`m=nt+R`$ equations with entries of degree at most two, allowing padding, and at most $`v_0=nD+D+tR+ntd`$ parameters.

Let $`\tau=1/(1024(C+1)^2)`$. As $`D\le nR`$, for sufficiently large $n$ we have $`v_0\le 2(C+1)\tau K^2`$. Across the $M$ words, the log of the number of sign tests above is at most $`R+O_C(n)`$ and the log of their maximum degree is $`O_C(n)`$. The [Warren–Alon bound including zeros](https://arxiv.org/pdf/2105.11996v1#page=7) therefore gives at most $`3R v_0`$ bits of sign patterns after padding, for large $n$. This is at most $`6(C+1)^2\tau M`$. The discrete choices add $`o(M)`$ bits. Even allowing the parameters to vary over all real values, fewer than $`2^{M/16}`$ labelings admit this test. This proves (20).

The estimate does not require a union bound over real probes, choices of $T$ or shifts. It counts only the projected equations and sign conditions they could produce. With no remainder the conclusion applies to the original grouped factors themselves, independently of the scope restrictions in [the test routing argument](routing.md).
