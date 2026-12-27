# Error controls for the positive shift

Keep the [parity domains and budgets](tradeoff.md). Let $`B=UV`$ with $`U,V\ge0`$ be a sum of $r$ nonnegative outer products on the full odd by even rectangle, with $`\max_{x,y}|B_{xy}-A_\epsilon(x,y)|\le\delta`$. Error is absolute and entrywise. The main [unrestricted bounds](parity.md) concern exact computation. Here we ask how accurately a low-width obstruction would have to distinguish the shift.

* If each column of $U$ is affine on the odd words, the exact exponential cost survives up to a sharp error threshold.
* If $`\mathrm{rank}(U)\le N+1+d`$ with no requirement that the factors be affine, the order $`\Theta(k2^{N/k})`$ in (3) still holds for $`\delta\le\epsilon/(64N^{3/2})`$. This tolerance is sufficient. We do not claim it is necessary.

## The sharp affine threshold

Let $D$ be the largest odd integer at most $N$ and $`\kappa=(D+1)/(D-1)`$. The minimum width with affine columns of $U$ is

```math
 \begin{cases}
 2^{N-1}, & 0\le\delta\lt\epsilon/\kappa,\\[0pt]
 \text{at most }2N, & \delta\ge\epsilon/\kappa .
 \end{cases} \qquad (5)
```

For any affine function $a$ and even $y$, choose $D$ coordinates $T$ and use $`y^S`$ for the word obtained by flipping $S$. Cancellation of the single-coordinate increments gives

```math
 (D-1)a(y)=\sum_{i\in T}a(y^{\{i\}})-a(y^T).
```

All evaluations on the right are at odd words. Thus an affine error bounded there by $\delta$ is bounded at $y$ by $\kappa\delta$. In the first case every column of $B$ extends to a function strictly negative at its own excluded word. At least one row-side generator must be negative there, and one cannot serve two words by [the midpoint argument](parity.md#a-finite-certificate). Factoring the exact matrix through the identity attains this width.

For the second case use $`B=(1-2\epsilon/(D+1))M`$ where $M$ is the unshifted matrix. Its error at distance $h$ is $`\epsilon(1-2h/(D+1))`$, attaining the two endpoints at $h=1,D$. This is a nonnegative scaling of the $2N$ oriented disagreement summands. The drop from exponential to at most linear is strict for $N\ge5$. The upper bound at the threshold need not be optimal.

## Repairing a signed error with positive summands

For any real matrix $E$ of ordinary rank $p$ with $`|E_{xy}|\le\delta`$,

```math
 \mathrm{rank}_+(E+\delta\sqrt{2p}\,J)\le 4p. \qquad (6)
```

At $p=0$ this needs no summands. Otherwise choose at most $2p$ columns $e_i$ so that every column of $E$ is a linear combination with coefficients satisfying $`\sum_i|c_i|\le L=\sqrt{2p}`$.

This selection is the real case of [Mikhalev and Oseledets, v4, Theorem 4.2](https://arxiv.org/pdf/1502.07838v4#page=5), applied to the matrix with rows the coordinates of the columns in their $p$-dimensional span. Here is a direct verification. If there are fewer than $2p$ columns take them all. Otherwise take $2p$ coordinate rows with maximum Gram determinant and let $G$ be their positive definite $p\times p$ Gram matrix (sum of their outer products). Append another coordinate vector $v$. Deleting each of the $2p+1$ rows in turn gives a total of $(p+1)\det(G+vv^\top)$ across the resulting Gram determinants, by Cauchy–Binet since every squared minor survives exactly $p+1$ deletions. Each is at most $\det G$. The determinant lemma gives $`v^\top G^{-1}v\le p/(p+1)`$. For the selected row matrix $C$, the vector $`CG^{-1}v`$ expresses $v$ in those rows and has this squared norm. Cauchy–Schwarz gives the claimed bound. A selected row can represent itself.

Use the two nonnegative generators $`\delta\mathbf1+e_i`$ and $`\delta\mathbf1-e_i`$ per chosen column. Give them weights $`\max(c_i,0)`$ and $`\max(-c_i,0)`$ respectively. Split the unused mass $`L-\sum_i|c_i|`$ equally between the two signs of the first generator. The result is the desired column plus the same constant everywhere. This proves (6). Compare [Hrubeš, Lemma 3.9](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15), which gives width $p+1$ for a sufficiently large positive rank-one addition. Here the amount of shift consumed is explicit.

Taking $`E=A_\epsilon-B`$ gives an exact factorization at a smaller positive shift whenever $\delta\sqrt{2p}\lt\epsilon$,

```math
 \mathrm{rank}_+(A_{\epsilon-\delta\sqrt{2p}})\le r+4p,
 \qquad p\le N+1+r. \qquad (7)
```

No restrictions on $U$ or $V$ are needed for (7). For a prescribed positive shift the new shift depends on the approximation. This does not provide an exact factorization at the original shift.

## Retaining the dimension budget

First bound the number of independent row-side functions **modulo** the space $L_X$ of affine functions. Assume

```math
 \dim(L_X+\mathrm{im}\,U)-\dim L_X\le d.
```

Take $p$ to be the dimension of the error columns **modulo** $L_X$. Then $p\le d$. Apply the same selection in this quotient. Use the actual selected error columns as the generators before adding the constant. For each column $y$ the residual $`a_y=E_y-\sum_i c_{iy}e_i`$ is affine and has absolute value at most $(1+L)\delta$ on $X$. The repaired product has at most $r+4p$ summands, with row-side functions still in $`L_X+\mathrm{im}\,U`$. Its column at $y$ is the affine function

```math
 h(x,y)-\epsilon+\delta L-a_y(x).
```

At $x=y$ this is at most $`-\epsilon+\delta[L+\kappa(1+L)]`$. This also covers $p=0$ by using no correction and $L=0$. As soon as the bound is strictly negative, the repaired factors give an arbitrary separator with at most $d$ auxiliaries. Indeed, use a basis of the row-side functions modulo $L_X$ and impose their lifted generator inequalities as in [the exact conversion](tradeoff.md#exact-conversion-for-the-shifted-inequalities). The column identities are affine, so all coefficients of extra variables cancel for every real lift. Thus

```math
 \delta\big[\kappa+(1+\kappa)\sqrt{2d}\big]\lt\epsilon
 \quad\Longrightarrow\quad S_d\le r+4p. \qquad (8)
```

The quotient condition is automatic from the ordinary rank cap for an **exact** factorization because $`L_X\subseteq\mathrm{im}\,U`$. It needs a separate argument under approximation.

## When only the ordinary factor rank is bounded

Assume $`\delta\le\epsilon/(64N^{3/2})`$ and $`\mathrm{rank}(U)\le N+1+d`$. Use mean-square norms under the uniform laws on $X,Y$ and ordinary Euclidean norms on coefficient vectors. Let $S_X,S_Y$ be the isometries from coefficient space into functions given by the constant and $N$ individual sign characters. Matrices on $X\times Y$ act by averaging over $Y$. A star denotes the adjoint for these norms. With $`D_0=\mathrm{diag}(N/2-\epsilon,-1/2,\ldots,-1/2)`$, we have $`A_\epsilon=S_XD_0 S_Y^*`$ and $`\lVert D_0^{-1}\rVert\le 2`$.

For $`\ell=S_X b\in L_X`$ set $`T\ell=B S_Y D_0^{-1} b`$. Its image lies in $`W=\mathrm{im}\,U`$. By Cauchy–Schwarz on each row of the error,

```math
 \lVert T\ell-\ell\rVert_\infty\le 2\delta\lVert\ell\rVert_2 .
```

For orthogonal projection $P$ onto $L_X$, the operator $PT$ differs from the identity by norm at most $2\delta\lt1/2$. Consequently $`\lVert(PT)^{-1}\rVert\le2`$, $r\ge N+1$, and $`\dim(W\cap\ker P)\le d`$.

For $u\in W$ write $`a(u)=(PT)^{-1}Pu`$, so $`u-Ta(u)\in W\cap\ker P`$. If $u$ is nonnegative with mean $\bar u$, every sign coefficient is at most $\bar u$ in absolute value. Hence

```math
 \lVert a(u)\rVert_2\le2\sqrt{N+1}\,\bar u,\qquad
 \widehat u=u+(I-T)a(u)+\alpha\bar u\,\mathbf1\ge0,\qquad
 \alpha=4\delta\sqrt{N+1}.
```

Here $I$ includes affine functions into all functions. The transformation is linear, and the new functions lie in $`L_X+(W\cap\ker P)`$. Apply it to the columns of $U$, keeping $V$ fixed. Then column $y$ of the product is $`\widehat{B_y}`$. Pay one more nonnegative term with constant row factor and column value $`\alpha(N/2-\overline{B_y})`$, nonnegative because $`\overline{B_y}\le N/2-\epsilon+\delta`$. The resulting matrix approximates a shifted target with parameters

```math
 \epsilon'=\epsilon-\alpha N/2\gt\epsilon/2,\qquad
 \delta'\le\delta+4\delta N\le5N\delta .
```

Indeed, the additional error after the constant adjustment is $`(I-T)a(B_y)`$, of sup norm at most $`4\delta\lVert B_y\rVert_2\le4\delta N`$ since $0\le B_{xy}\le N-\epsilon+\delta$. For $0\le d\le N-3$, the bracket in (8) is at most $`6\sqrt N`$. Its product with $\delta'$ is at most $30\epsilon/64\lt\epsilon'$. Thus $`S_d\le r+1+4d\le5r`$. For larger $d$ the linear lower bound $r\ge N+1$ already suffices. The exact block construction supplies the upper bound in both cases.

This proves the claimed order under small absolute errors. The tolerance in this last argument shrinks with $N$ even at fixed shift. It gives no sharp threshold under the ordinary rank cap alone. See [the finite replay](sensitivity.py) for a perturbation preserving ordinary rank while changing the affine span, and [the Lean payment](Repair.lean) for the algebra after selection.
