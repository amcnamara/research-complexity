# A linear price for any Boolean table of two population counts

Let $`N=2m`$, $`m\ge1`$, and split a word into two disjoint halves. Fix **any** nonconstant table $`F:\{0,\ldots,m\}^2\to\{0,1\}`$ and accept a word precisely when $F$ accepts its ordered pair of Hamming weights. Write $L$ for Hamming distance between all accepting words and all rejecting words, $J$ for all ones and $`r=\mathrm{rank}_+`$ for the minimum exact nonnegative real product count.

**Direct theorem.** At every real shift $`0\lt e\le1/m`$,

```math
 r((L-eJ)^{\otimes 2})^{1/2}\ \le\ r(L-eJ)\ \le\ 5N+2 . \qquad (1)
```

In particular the infimum over $`0\lt e\le1`$ is always linear or smaller. This argument is self-contained. The [one-count construction](https://github.com/amcnamara/research-complexity/blob/3723beb60157075901f7528367d688b46d44e9fd/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-two/counts.md) also gives the stronger conclusion $`O(N)`$ at **every** shift through one, as shown below.

## The simultaneous disagreement test

Use counts $`(i,j)`$ on the row word $x$ and $`(k,\ell)`$ on the column word $y$. Write $`D_1=[i\ne k]`$ and $`D_2=[j\ne\ell]`$. Subtracting both disagreements from Hamming distance subtracts two units when both counts change. Restoring the excess on the cut costs the table $`D_1+D_2-1=D_1D_2`$.

On **all** count pairs the product $`D_1D_2`$ has ordinary rank $`(m+1)^2`$. It is the tensor square of $`J_{m+1}-I_{m+1}`$, which is invertible. More generally, suppose a single nonnegative matrix on all words must restrict without any changes to $`L-eJ`$ for every such $F$ at the same positive shift. Pick one word per count pair. Between distinct representatives the entries are forced to be Hamming distance minus $e$, since some table separates them in the requested orientation. On the diagonal they need only be nonnegative.

Thus on the representatives the matrix equals $`H-eJ`$ plus a diagonal matrix with all entries at least $e$. Here $H$ denotes Hamming distance on these words. The first summand has ordinary rank at most $`N+1`$ by writing $`2H(x,y)=N-s(x)\cdot s(y)`$ for sign words $`s(x)=2x-\mathbf1`$. The second has rank $`(m+1)^2`$. Consequently every such common matrix has rank at least $`(m+1)^2-(N+1)=m^2`$. This includes subtracting the indicator that the pair of counts changes. It leaves open what happens when the factors may depend on $F$.

## Two lists of products for one cut

Now fix $F$ and restrict to $`F(i,j)=1`$, $`F(k,\ell)=0`$. The key value is $`p=F(i,\ell)`$. If $`i=k`$ then $`p=0`$. If $`j=\ell`$ then $`p=1`$. Accordingly

```math
 D_1+D_2-1=(D_1-p)+(D_2-1+p). \qquad (2)
```

Both summands are nonnegative. The first uses the row only through $i$ and the second uses the column only through $`\ell`$. If both counts differ, exactly one of the two summands is one. If just one differs, both summands vanish.

More generally take two tables $`A(i,k),B(j,\ell)`$ such that $`A\ge eD_1`$ and $`B\ge eD_2`$ for a fixed $`e\ge0`$. Then $`A+B-e`$ has the following $`2(m+1)`$ nonnegative products on this cut.

```math
\begin{aligned}
 &\sum_{a=0}^m [i=a] \big(A(a,k)-e F(a,\ell)\big)\\[0pt]
 {}+{}&\sum_{b=0}^m \big(B(j,b)-e(1-F(i,b))\big)[\ell=b]. \qquad (3)
\end{aligned}
```

For each fixed label $a$ the first bracketed price is nonnegative on **every** rejecting column, even before multiplying by the row indicator. Indeed $`a=k`$ implies $`F(a,\ell)=0`$. The analogous statement for each $b$ follows from $`F(i,j)=1`$. The parameter $p$ guides the identity. Neither side observes the other argument. The label and the fixed truth table suffice to evaluate its factor. This is the neighbor inequality of [Hrubeš and Talebanfard, Lemma 5, equation (2)](https://arxiv.org/pdf/2105.11996v1#page=4) in the second term of (2), combined with the nonneighbor terms in the first.

## An explicit small-shift certificate

Let $`H_1,H_2`$ be the distances on the two halves. Take

```math
 A(i,k)=(i-k)^2/m,\qquad B(j,\ell)=(j-\ell)^2/m.
```

These dominate the respective demands in (3) whenever $`e\le1/m`$. We need only pay for $`H_1-A`$ and $`H_2-B`$. Consider the first half. With $`t=i-k=\sum_{h=1}^m(x_h-y_h)`$,

```math
\begin{aligned}
 mH_1-t^2
 &=\sum_{h=1}^m \left(m[x_h\ne y_h]-(x_h-y_h)t\right)\\[0pt]
 &=\sum_{h=1}^m \bigg(
 [x_h=1][y_h=0]\big((m-i)+k\big)
 +[x_h=0][y_h=1]\big(i+(m-k)\big)\bigg).
\end{aligned}
```

Each oriented mismatch has a row margin and a column margin, both nonnegative. Distributing and dividing by $m$ gives four products per bit. This is the [diagonal dominance calculation](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) for $`mI-J`$. The two halves plus (3) cost $`4N+2(m+1)=5N+2`$. They sum to $`H_1+H_2-e`$ exactly. For $`e\gt1/m`$ a count difference of one need no longer cover a requested shift. This is a limitation of this choice of $A$ and $B$.

For the square take ordered pairs of labels from this one decomposition at one and the same $e$. A row factor is the product of its two labeled functions on the two row words. Use the two column words in the other factor. All $`(5N+2)^2`$ labels are charged, including tiny terms. No random seed, approximation or copy limit enters. These factors are permitted when each side may use arbitrary functions of its pair. This proves (1).

## Unit shift and full words

Let $`w_m`$ be the width on the whole $m$-cube of Hamming distance minus weight disagreement. The [earlier author proof](https://github.com/amcnamara/research-complexity/blob/3723beb60157075901f7528367d688b46d44e9fd/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-two/counts.md#total-cost-and-specialization) gives $`w_m=O(m)`$. Pull back two such lists to pay for $`H_1-D_1`$ and $`H_2-D_2`$. Use (3) with $`A=D_1,B=D_2`$ for the rest. Hence

```math
 r((L-eJ)^{\otimes2})^{1/2}\le r(L-eJ)\le 2w_m+2(m+1)
 \quad(0\lt e\le1). \qquad (4)
```

There is also a full-cube statement for **each fixed** $F$. Define $`a=F(i,j), b=F(k,\ell)`$ and $`\sigma=2a-1`$, without any cut restriction. Since $`[a\ne b]=\sigma(a-b)`$, the correction for output disagreement splits as

```math
 A+B-e[a\ne b]
 =\big(A-e\sigma(p-b)\big)+\big(B-e\sigma(a-p)\big). \qquad (5)
```

In the first parentheses a nonzero difference requires $`i\ne k`$ and in the second it requires $`j\ne\ell`$. Both prices are nonnegative. The first can be indexed by the row values $`(i,a)`$ and the second by the column value $`\ell`$. Thus $`3(m+1)`$ labels suffice. Taking the two squared differences divided by $m$ gives full-cube width at most $`4N+3(m+1)`$ for $`e\le1/m`$. Taking the two disagreements gives at most $`2w_m+3(m+1)`$ through shift one. This explains exactly where the table can depend on the predicate while keeping the product count linear.

## Sharp order

For $`m\ge3`$ take $F$ to accept precisely when both counts are odd. This explicit polynomial-time family is in $`\mathrm{NP}`$. It distinguishes $`(1,1)`$ from $`(0,2)`$ at the same total weight. The accepting side contains the product of two odd parity classes and the rejecting side contains the product of two even parity classes. Under the uniform law on either product, each sign and each product of two distinct signs have mean zero. Within a half, flip the sign of interest and a spare sign to preserve parity. Across halves use independence. Consequently the two matrices of rows $`(1,s(x))`$ on the cut have full column rank. The diagonal form between them for $`L-eJ`$ has entries $`N/2-e,-1/2,\ldots,-1/2`$, all nonzero for every allowed shift. The ordinary rank is $`N+1`$, so the ordinary rank of the square is $`(N+1)^2`$. This proves a matching linear lower bound per copy even with arbitrary sharing.
