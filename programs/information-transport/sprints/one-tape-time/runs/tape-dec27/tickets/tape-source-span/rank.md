# How much rank can the next hidden change add?

The [small-bias proof](affine.md) gives a stronger probability bound than the two scales asked for. Here we test the proposed mechanism itself. In the [same notation](span.md) write $`W_v`$ for the space of all $K$-coefficient field donors at one basis $v$. Ranks in this note count **field** dimensions. The conclusions hold for all sufficiently large dyadic $n$, uniformly over the December window.

**Increment claim.** For any prior subspace $T$ of the row functions with $`\dim T\le4H/n`$, some basis $v$ has

```math
\dim(W_v+T)-\dim T\ \ge\ b=2^{\ell-2}\gt K/8 .
\qquad (1)
```

Only coefficients of positive binary degree are needed. The same estimate holds in expectation over the next uniform change, so the basis can be chosen after fixing $T$. The common constant functions may be put into $T$ from the start.

## Average intersection in one degree

Let $`E_s=V_s/V_{s-1}`$ for $`1\le s\lt d`$. It has dimension $`\binom ds`$. Substituting invertible binary row changes acts irreducibly on this quotient over $F$. For context see [Hou, introduction and Theorem 3.9](https://arxiv.org/pdf/2209.00169#page=2) on the prime-field result. The following direct proof includes the output field extension.

Subtract the identity from substitution $`u_i\mapsto u_i+u_j`$ for $`i\ne j`$. On a squarefree monomial of degree $s$ in the quotient, the result replaces $i$ by $j$ if $i$ occurs and $j$ does not. The result is zero otherwise, because a repeated variable reduces the degree. Composing with the reverse difference projects onto exactly the monomials with $i$ present and $j$ absent. For a target support take the product of these projections over all indices inside paired with all indices outside. This isolates its coefficient. An invariant space containing a nonzero vector therefore contains some basis monomial, then all by permutation.

For an irreducible finite group action on a nonzero finite dimensional space $E$ over a finite field, fix subspaces $`L,D`$. With $A$ uniform in the group,

```math
\mathbb E_A\dim(D\cap AL)\le \dim D\cdot\frac{\dim L}{\dim E}.
\qquad (2)
```

Indeed $`f(D)=\mathbb E_A\dim(D\cap AL)`$ is invariant and supermodular, because $`(D\cap AL)+(D'\cap AL)\subseteq(D+D')\cap AL`$ and dimensions satisfy the sum formula. Let $c$ maximize $`f(D)/\dim D`$ for nonzero $D$. The function $`f-c\dim`$ is nonpositive, supermodular and zero at zero. Its zeros are closed under sums. Thus the sum of all maximizers is itself a maximizer and is nonzero and invariant. It equals $E$, giving (2). This is the finite case of [Breuillard and de Saxcé, Lemma 2](https://ems.press/content/serial-article-files/48218#page=7) applied with the opposite sign.

## The contribution from the high degrees

For $`0\le j\lt\ell`$ the functions $`L_v^{2^j}`$ are independent linear forms over $F$. A nontrivial relation would be a nonzero one-variable polynomial of degree at most $`2^{\ell-1}`$ vanishing at all $M$ arguments. Extend these forms to a basis of the linear forms. For every $s$, products of $s$ distinct basis forms give a basis in the degree $s$ quotient. Indeed expand the original degree $s$ monomials in the new forms. Repeated forms drop the degree since a square of a linear form on binary inputs is linear. The distinct products span and their number is the dimension.

Consequently products chosen among the first $`\ell`$ forms alone give a space $`L_{v,s}`$ of dimension $`\binom\ell s`$ in $`E_s`$. All have representatives in $`W_v`$ since their exponents are below $`2^\ell\le K`$. Uniform $v$ gives uniform group translates of one such space. Let $`T_s`$ be the image of $`T\cap V_s`$ in $`E_s`$. Then $`\sum_{s=1}^\ell\dim T_s\le\dim T`$.

Set $`a=\lceil\ell/2\rceil`$ and $`\lambda=\binom\ell a/\binom da`$. Applying (2) in each degree gives

```math
\begin{aligned}
\mathbb E_v[\dim(W_v+T)-\dim T]
&\ge \sum_{s=a}^\ell\left(\binom\ell s-\mathbb E_v\dim(L_{v,s}\cap T_s)\right)\\[0pt]
&\ge 2^{\ell-1}-\lambda\dim T .
\end{aligned}
\qquad (3)
```

For the first line choose representatives independent modulo $`T_s`$ in each degree. In a relation modulo $T$ take the largest degree occurring with nonzero coefficient. Its image would be a relation modulo that $`T_s`$. This argument uses the **same** basis in every degree. The second line uses the decreasing ratios $`\binom\ell s/\binom ds`$ and binomial symmetry.

## Checking the threshold dependence

Write $`z=d-\ell`$. Uniformly we have $`128 n\le H/(nK)\le1152 n`$. Indeed $`g\le f\le g+2p+6\le3g`$, $`64n^2 r\le S\lt128n^2r`$ and $`2fS\le H\le3fS`$. We verify $`\lambda(4H/n)\le 2^\ell/4`$ eventually.

* If $`z\le8p`$, use $`\lambda=\binom{d-a}z/\binom dz\le(1-a/d)^z\le 2^{-z}(1+z/d)^z=(1+o(1))2^{-z}`$ as an upper bound. Here $`z^2/d\to0`$ uniformly. Since $`H\le3N/64`$, the product is at most $`(3/16+o(1))2^\ell`$.
* If $`z\gt8p`$ and $`\ell\ge d/2`$, the same bound gives $`\lambda\le(3/4)^z\le n^{-2}`$.
* If $`\ell\lt d/2`$, use $`\lambda\le(\ell/d)^a`$. For $`\ell\ge4p`$ this is at most $`2^{-2p}`$. For $`p\le\ell\lt4p`$ use $`4p/d\le1/16`$ eventually and $`a\ge p/2`$.

In the last two cases $`4H/(n2^\ell)=O(n)`$ suffices. These estimates prove (1) by (3).

## An odd sum fixed before the schedule law

Suppose $`2h`$ donor subspaces of dimension $b$ are in direct sum, where $h$ is the least odd integer at least $`3H/(2nb)`$. Choose one word independently and uniformly in each. The sum on any $h$ indices is uniform on a space of size $`2^{nhb}`$. Hence the probability that **some** such sum is in $Y$ is at most

```math
\binom{2h}h\,2^{H-nhb}\le2^{2h-H/2}\lt1.
```

Fix the $`2h`$ words so every such sum is outside $Y$. Under the given schedule law, at least $h$ are accepted in expectation. The probability of accepting at least $h$ is at least $`1/(h+1)`$, by bounding the count by $`h-1`$ on failure and $`2h`$ on success. An affine flat contains each odd sum of its members. Among the fixed list of sums some single NO word therefore has acceptance probability at least

```math
\frac{1}{(h+1)\binom{2h}h}\ \ge\ 2^{-3h}.
\qquad (4)
```

Here are the two instantiations, in increasing order of rank.

1. **Single directions.** Take $`b=1`$. The [single power span](affine.md#one-distribution-of-positive-inputs) supplies independent field lines of donors without using (1). Indeed $`nB(d,\ell)\gt4H`$ already at all admitted lengths. In the [dimension estimates](span.md#finite-margin-above-the-catalogue), symmetry still suffices for $`2\ell\ge d`$. Otherwise $`4H/n\lt(3072/g)n^2 2^\ell\lt150 n^2 2^\ell`$. For $`\ell\ge3p+7`$ use $`2^p\ge(6/5)(6p+15)`$ for $`p\ge6`$, giving a factor of at least $`128\cdot6/5\gt150`$ in place of $`128`$. The other two cases there already give factors at least $`4096`$. The exponent in (4) is $`O(H/n)`$.
2. **Whole spaces.** Take $`b=2^{\ell-2}`$. Start $T$ with the constants. At each step use (1) to choose a $b$-dimensional subspace of $`W_v`$ independent modulo $T$, then add it to $T$. The dimension stays at most $`1+2hb\le 1+3H/n+4b\le4H/n`$ by the threshold estimates. This produces the required direct sum and exponent $`O(H/(nK))=O(n)`$. The first choice of $b$ also satisfies the same budget.

The list in the second comparison has size at most $`2^{O(n)}`$. It is an existence statement. The argument fixes it by avoiding the entire catalogue and gives no efficient refuter. The proof of (4) uses closure under odd sums only on the selected words.
