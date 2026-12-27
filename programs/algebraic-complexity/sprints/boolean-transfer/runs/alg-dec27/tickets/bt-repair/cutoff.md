# An exact threshold for additive correction

Let $J$ denote the all-ones matrix. Nonnegative rank counts nonnegative outer products over the reals and is infinite for a matrix with a negative entry. The ordinary rank is over the reals. A supplied product $B$ approximates $`M-\epsilon J`$ with signed error $`E=M-\epsilon J-B`$. Keeping all of $B$, one may append a nonnegative factorization of $`E+tJ`$. The resulting shift is $`\epsilon-t`$, which is admissible only for $`0\le t\lt\epsilon`$.

**Claim.** Fix integers $a\ge1$ and $C\ge2$. For every sufficiently large integer $p$, take the full yes and no sets of the dictator on $`N=O_a(\log p)`$ bits. For every $`0\lt\epsilon\le1`$ there are errors of both signs, $E$ and $-E$, of ordinary rank $p$, with

```math
 \delta=\max_{x,y}|E_{xy}|=\epsilon D/q,\qquad
 D=6a,\qquad \sqrt p/2\lt q\le\sqrt p .
```

For either choice of sign $`\sigma\in\{-1,1\}`$ the product $`B_\sigma=M-\epsilon J-\sigma E`$ costs at most $2N-2+2p$ terms. The **minimum** spend $t$ at every correction budget between $2p$ and $`w=Cp^a`$ is exactly $\epsilon$,

```math
 \begin{aligned}
 \mathrm{rank}_+(\sigma E+tJ)&\gt w &&(0\le t\lt\epsilon),\\[0pt]
 \mathrm{rank}_+(\sigma E+tJ)&\le 2p &&(t\ge\epsilon).
 \end{aligned}
```

The hard array is nonconstructive. Its normalized entries, the full predicate and the number of bits are independent of $\epsilon$. Only the scale of the error changes. All affordable repairs here spend at least the entire available shift, even along arbitrarily small positive shifts. The matrix $`M-\epsilon J`$ itself always has width at most $2N-1$ on this predicate. A new factorization is free to discard $B_\sigma$.

## A counting bound with no positive margin assumption

Let $`v_1,\ldots,v_m\in\mathbb R^p`$ satisfy $`\langle v_i,v_i\rangle=q`$. Define $K=p+1+w$. Suppose

```math
 \big(24(w+1)m\,2^{K+w+1}\big)^{K^2}\lt 2^{m-1}. \qquad (1)
```

There is a nonempty proper subset $S$ of the indices for which **every** real $\tau\lt q$ satisfies

```math
 \mathrm{rank}_+\Big((\tau-\langle v_i,v_j\rangle)_{i\in S,\ j\notin S}\Big)\gt w. \qquad (2)
```

In fact fewer than half the subsets can have such a factorization for even one $\tau\lt q$.

To prove this, suppose the block at some $\tau\lt q$ has a nonnegative factorization of width at most $w$, padded to width $w$. Write its factors as row vectors $u_i$ and column vectors $z_j$. For a prospective point $v$ ask if there exists $`u\in\mathbb R^w_{\ge0}`$ with

```math
 \langle z_j,u\rangle=\tau-\langle v_j,v\rangle
 \quad\text{for every } j\notin S.
```

At $v=v_i$ with $i\in S$ use $u_i$. For $i\notin S$ the equation with $j=i$ has right side $\tau-q\lt0$. Thus the test recovers $S$ exactly. This step only needs nonnegativity and equality on the displayed block.

Each equation is homogeneous in $(1,v,u)$, a vector of length $K$. A row basis of the equations, padded with zeros, gives the **same** test in the form $`H(1,v,u)^\top=0`$ with a single $K\times K$ real matrix $H$. Allow all choices of its $K^2$ entries. This overcounts the possible tests and absorbs the choice of $\tau$, the complement and every numerical factor. No precision bound on them is needed.

For each fixed $i$ rearrange the test as $`A u=b_i`$ with $u\ge0$. The $K\times(w+1)$ augmented matrix $`[A\ b_i]`$ has entries linear in $H$. The signs of all its square minors, **including zeros**, decide membership.

* A zero right side is detected by the entries. Otherwise any feasible solution of minimum support uses linearly independent columns of $A$. Given a dependence on the support, orient it to have a positive coordinate and subtract the largest possible multiple that keeps all coefficients nonnegative. This removes at least one coordinate.
* For each proposed nonempty independent support of size $s$, a nonzero minor on $s$ rows certifies independence. The minors of size $s+1$ on that support and $b_i$ test consistency. With consistency, the signs of the $s$-row Cramer determinants and of the denominator test nonnegativity. Column reorderings have fixed signs.

There are at most $`L=m\,2^{K+w+1}`$ polynomials for all the tests by counting row and column subsets. Degrees are at most $w+1$. Pad by zero polynomials up to $L$, so $2L\ge K^2$. The Warren–Alon sign bound as stated in [Hrubeš and Talebanfard, v1, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7) gives at most

```math
 \left(\frac{8e(w+1)L}{K^2}\right)^{K^2}
 \le \big(24(w+1)L\big)^{K^2}
```

labelings. By (1) some labeling is missed. A contradictory constant equation gives the empty labeling and $H=0$ gives the full one. A missed labeling therefore gives (2). Crucially, taking $\tau$ arbitrarily close to $q$ cannot evade this count. Rounding at fixed accuracy would require a separate argument near the boundary.

## Graphs and anchors

Choose a prime $`\sqrt p/2\lt q\le\sqrt p`$ by Bertrand's postulate applied to $`\lfloor\sqrt p/2\rfloor`$. For large $p$, $q\gt D$. Take all $`m=q^{D+1}`$ univariate polynomials of degree at most $D$ over the field of $q$ elements. Use the indicator vectors of their graphs on $q^2$ points, with zeros appended to reach dimension $p$. Each has $q$ ones. Distinct graphs intersect in at most $D$ places by the root bound for their difference. These are [DeVore's vectors, Section 3, proof of Theorem 3.1](https://doi.org/10.1016/j.jco.2007.04.002).

At $`w=Cp^a`$, the base-two logarithm of the left side of (1) is $`O_{a,C}(p^{3a})`$, while $`m\ge 2^{-(6a+1)}p^{3a+1/2}`$. Hence (1) holds for large $p$. Fix a missed labeling $S$.

Use row labels $a_x$ consisting of the $v_i$ for $i\in S$ and $D e_\ell$ for each coordinate $\ell$. Use column labels $b_y$ consisting of the $v_j$ for $j\notin S$ and $e_\ell$ for each coordinate. On both sides include the negatives as well. Here $e_\ell$ denotes a standard basis vector. The resulting inner product array $G$ has entries bounded by $D$ in absolute value. Its anchor submatrix is $D I_p$, so its maximum absolute entry is exactly $D$ and its rank is exactly $p$. Negating $G$ just permutes the rows. These facts persist on padding by zero labels. Both $`\tau J-G`$ and $`\tau J+G`$ have nonnegative rank greater than $w$ for $\tau\lt q$ by (2).

## Paying for the endpoint

For any row $a_x$ and column $b_y$ above, $`\lVert a_x\rVert_1\le q`$ and $`\lVert b_y\rVert_\infty\le1`$. If $\tau\ge q$, start with $`m_\ell=|a_{x\ell}|`$ and add all spare mass $`\tau-\lVert a_x\rVert_1`$ at coordinate one. Then

```math
 \tau-\langle a_x,b_y\rangle
 =\sum_{\ell=1}^p
 \left(
 \frac{m_\ell+a_{x\ell}}2(1-b_{y\ell})+
 \frac{m_\ell-a_{x\ell}}2(1+b_{y\ell})
 \right). \qquad (3)
```

These are $2p$ nonnegative outer products including all padding. Replacing $b_y$ by $-b_y$ gives the opposite sign. At equality the generators also work on the missing diagonal, where the value is zero and the exclusion step fails.

## Full Hamming realization

Credit for the dictator control goes to the sprint supervisor. The defining bit supplies a unit of distance on the entire cross matrix. To cover $\epsilon=1$ as well, reserve **one more** oriented disagreement. Set

```math
 N=2+\lceil\log_2(2(m+p))\rceil,\qquad f(x)=x_1,\qquad
 X=f^{-1}(1),\qquad Y=f^{-1}(0).
```

Assign the row labels within $`X_*=\{x\in X:x_2=1\}`$ and the column labels within $`Y_*=\{y\in Y:y_2=0\}`$. Each side has $`2^{N-2}`$ available positions. Give **all** unused words zero labels, also outside the rectangle. Write $`G_{xy}=\langle a_x,b_y\rangle`$ for this full array. Take $`E=-(\epsilon/q)G`$. The anchor check proves the rank and error claims. The scaled corrections are

```math
 \sigma E+tJ=\frac{\epsilon}{q}\left(\frac{tq}{\epsilon}J-\sigma G\right).
```

Thus (2) and (3) prove the exact threshold, since positive scaling leaves nonnegative rank unchanged.

For the supplied product $B_\sigma$, use the constant $(1-\epsilon)J$, the reverse mismatch $`[x_2=0][y_2=1]`$ and both oriented mismatches for every bit after bit two. For the remaining part use

```math
 [x\in X_*][y\in Y_*]\frac{\epsilon}{q}
 \left(\frac{q}{\epsilon}+\sigma G_{xy}\right). \qquad (4)
```

Apply (3) with $`\tau=q/\epsilon\ge q`$ and multiply each side's factors by its own mask. Since $G$ vanishes off this rectangle, (4) supplies exactly the forward mismatch and $`-\sigma E`$. Total cost is at most $`1+1+2(N-2)+2p=2N-2+2p`$. Swapping signs uses the same domain and error scale. Any larger input length also works by assigning the labels on the enlarged rectangle and using zero labels elsewhere. In particular one can take $N\ge p$ to get $r=O(N)$.

For comparison, simply retaining both mismatch terms for every bit after the dictator, together with the constant, already gives an exact factorization of $`M-\epsilon J`$ in at most $2N-1$ terms. The obstruction concerns appending to a **given** product. It gives no unrestricted Boolean lower bound.

## Checks and scope

[Exact replay](cutoff.py) checks every full pair on seven bits at three shifts in both signs, graph intersections, the anchor block, the endpoint payment and examples satisfying (1). The small split is a test of the identities only. At $q=101$, $p=10201$, $a=1$, $C=2$, $N=50$, the rounded upper bound on the count in **bits** is $`47\,835\,217\,767\,568`$, below $`m-1=107\,213\,535\,210\,700`$. Existence does not require enumerating the labelings. [Lean](Cutoff.lean) checks the two local implications recovering a labeling and paying (3) given the norm bounds. Counting, the construction and the full transfer are hand arguments.

[Hrubeš, CCC 2024, Theorem 13 and Lemma 14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.13/LIPIcs.CCC.2024.13.pdf#page=8) already give the asymptotic counting input for arbitrary test sets via quantifier elimination and the slack formulation. Inequality (1) is a direct finite version with constants. The count adapts the sign method of [Hrubeš and Talebanfard, Lemma 15 and Theorem 16](https://arxiv.org/pdf/2105.11996v1#page=9) to prescribed points and arbitrary offsets using the column equations directly. Compare [Rothvoß, Theorem 3](https://arxiv.org/pdf/1105.0036v1#page=6) for basis selection and rounding with a separation gap. The only non-elementary counting input here is the established polynomial sign bound. Independent verification and priority remain open.
