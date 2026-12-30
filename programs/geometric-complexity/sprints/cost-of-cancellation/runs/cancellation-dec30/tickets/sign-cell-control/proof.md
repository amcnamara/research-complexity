# A centered box beats the near-cubic test for repeated allocations

**Author theorem for the slack obligation.** One polynomial dilation of the centered box in [the contrast test](../dense-mixtures/contrast.md) suffices. Fix positive integral sizes $t,p,q$, let $n=t+p+q$, fix $0\lt\delta\lt1$ and take $P\gt pq(1+\delta)$. Use **all** sign matrices $\sigma$ and **all** binary $t$ by $p$ matrices $A$ repeated across the right labels. On these rows there is a single addition $Q$ with $2pq$ lift inequalities and one exact nonnegative factorization of [the whole paired table (2)](../dense-mixtures/variation.md) of width

```math
 O\big(n^{\log_2 7}\log(2n)\big).
```

Both linked inputs are pinned at `25079de5effcb086fa39e8cff71314ca447e56bd`. The width **plus** the cost of the addition is $`o(n^3/\log^c n)`$ for every fixed $c$. Every column uses one vector across all rows, including losing words, ties and every point inside the box. This is an upper bound on a restricted table. Neither the exact positive sum on other objectives nor the version with unit box radius is settled here.

[The continuous control (32)](../dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c` already supplies this width with a freely designed summand. The point here is to prescribe the sign-only box, give it a lift with $2pq$ inequalities and give the common factors explicitly. The construction evaluates the cut at the signs supplied by the column. The remaining signed error contains a matrix product. We change coordinates in the squared loss of the box so that it pays for the signed error of **each** scalar product. The extra squares used in the change of coordinates stop after one step. That is what keeps the exponent below three.

## Prices and actual cost

Use selector bits $`y_i`$ with count $k$, left bits $`S_a`$ and right bits $`R_j`$. For $`X_{aj}=1+\delta\sigma_{aj}`$, pay weight to the right when $`A_{ia}=1`$, to the left otherwise. Write

```math
 b_{ia}=(1-A_{ia})\sum_j X_{aj},\qquad c_{ij}=\sum_a A_{ia}X_{aj}.
```

The word score in singles and pairs is

```math
 W=P(1-(k-1)^2)+\sum_{aj} X_{aj} S_a R_j
       -\sum_{ia}y_i b_{ia}S_a-\sum_{ij}y_i c_{ij}R_j.                \qquad (1)
```

At $k=1$ the loss $P-W$ is the nonnegative sum of cut payments described below. At $k\ne1$ we have $`W\le\sum X_{aj}\lt P`$. Taking one selector and empty payload attains $P$. The tuple is readable from the prices because $`b_{ia}=0`$ exactly when $`A_{ia}=1`$.

Pad to $`N=2^d`$, the least power of two at least $\max(t,p,q)$. Use the integer

```math
 B=1+tN+N^2 7^d.
```

Let $\lambda$ be the first selector's singleton price divided by $P$, so $\lambda=1$ on the list. Write $`X_{aj}`$ also for the corresponding linear price coordinate. Take the linear image $z(v)$ of the box $`-1\le v_{aj}\le1`$ specified by

```math
 w\cdot z(v)=2B\sum_{aj}(X_{aj}-\lambda)v_{aj},\qquad Q=\{z(v)\}.
```

Thus the pair coordinates of $z$ are $`2Bv_{aj}`$ on payload edges, its first selector coordinate is $`-(2B/P)\sum v_{aj}`$, and all other coordinates vanish. The $2pq$ inequalities and free equations implement exactly this image. The dilation $2B$ has $O(\log(2n))$ bits. If one evaluates the added support, the two endpoints per edge take one physical binary maximum per edge, shared across the entire list. The proof below counts factors directly and uses no price-evaluation circuit as a substitute for a lift.

At a sign corner $\tau$ the additional deficit equals

```math
 h_Q(w)-w\cdot z(\tau)
   =2B\delta\sum_{aj}(1-\sigma_{aj}\tau_{aj})
   =B\delta\|\sigma-\tau\|_F^2.                                     \qquad (2)
```

Every optimum of the box has $v=\sigma$. The proof will use the squared expression only on corners.

## A scalar factorization for signed corrections

Let the row know an integer $u$ and scalar $x$, and let the column know an integer $v$ and scalar $y$, with $`|u|,|v|\le N`$, $`|x|\le L`$, $`|y|\le T`$ and $L,T$ fixed positive bounds. For $D=u-v$ we can factor the following quantity in at most $8(d+2)$ nonnegative products.

```math
 LT D^2 + x y D                                                     \qquad (3)
```

For $`\epsilon,\eta\in\{-1,1\}`$ take weights $(L+\epsilon x)/2$ on the row and $(T+\eta y)/2$ on the column. The sum over the four labels of their product times $`D^2+\epsilon\eta D`$ equals (3).

To factor the last polynomial, start at $a=2u+\epsilon\eta$, $b=2v$. Its value is $`((a-b)^2-1)/4`$. Fold both numbers about centers $0,2N,N,\ldots,2$ in order, meaning $0$ followed by descending powers of two from $2N$ through $2$. At center $c$ put $l=a-c$, $r=b-c$ and replace the numbers by $`|l|,|r|`$. The decrease in value is

```math
 \frac{(l-r)^2-(|l|-|r|)^2}{4}=l_+(-r)_+ + (-l)_+ r_+ .              \qquad (4)
```

These are two nonnegative products with the two signs fixed as coordinate labels. After the first fold both numbers lie in $[0,4N]$. Each further fold halves the range. At the end the first number is odd and the second even in $[0,2]$, so the remaining value is zero. This gives (3). Multiplying by a nonnegative constant preserves width. To pay for a square alone use $x=y=0$.

The folding precedents are [Hrubeš, Theorem 1 and Section 4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) for the integer squared-distance matrix and [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) for the consecutive parabola polygon. In particular $`D^2\pm D`$ are consecutive-edge slacks on a sufficiently extended integer grid. The formula here makes the side of each variable and the separate sign weights explicit.

## The baseline and the three errors

First take $k=1$ and a corner $\tau$. Per edge at the active selector the loss multiplier is

```math
 H=(1-A_{ia})S_a(1-R_j)+A_{ia}(1-S_a)R_j
   =S_a(1-R_j)-A_{ia}S_a + A_{ia}R_j .
```

This follows by subtracting $`S_aR_j`$ from the bit of the paid endpoint. Use the first expression with weights $`X'_{aj}=1+\delta\tau_{aj}`$ supplied by the column. The resulting baseline takes only $2tp$ nonnegative products, namely the two per $i,a$ given by

```math
 (1-A_{ia})\left[y_i S_a\sum_j X'_{aj}(1-R_j)\right]
   + A_{ia}\left[y_i(1-S_a)\sum_j X'_{aj}R_j\right].                  \qquad (5)
```

With $Z=\sigma-\tau$ and $`C_{ij}=y_iR_j`$, subtract (5), summed over $i,a$, from the original word loss and divide by $\delta$. The second expression for $H$ gives exactly

```math
 \sum_{aj} S_a(1-R_j)Z_{aj}
 -\sum_{ia} A_{ia}y_i S_a\sum_j Z_{aj}
 +\langle AZ,C\rangle_F .                                            \qquad (6)
```

We give each summand a specified part of $`B\|Z\|_F^2`$. In every reading $D$ of $Z$ used in (3), the same linear form on $\sigma$ gives $u$ on the row and on $\tau$ gives $v$ on the column. Multiply the resulting factors on one side by $\delta$.

**Individual signs.** Use one copy of (3) per edge with $`D=Z_{aj}`$, $x=1$, $`y=S_a(1-R_j)`$ and $L=T=1$. This spends $`\|Z\|_F^2`$.

**Row sums.** For each $i,a$ use $`D=\sum_j Z_{aj}`$, $`x=-A_{ia}`$, $`y=y_i S_a`$ and $L=T=1$. Complete the all-ones row to the $N$ by $N$ sign matrix with entries $`(-1)^{\langle b,c\rangle}`$ for $d$-bit indices, using dot product modulo two. Zero-pad the right labels. Two distinct columns are orthogonal by flipping a bit on which their indices differ. For each $a$, add the other $N-1$ squared readings of its row of $Z$ with multiplier $t$ using (3) with $x=y=0$ and $L=T=1$. The total spent is $`tN\|Z\|_F^2`$.

## Completing the seven products

Pad $A,Z,C$ by zeros to square size $N$. Use [Strassen's seven products, pages 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1) in the following trilinear form. Write the quadrants of the three matrices in reading order as $(a,b,c,d')$, $(e,f,g,h)$ and $(U,V,W',J)$. The scalar labels in this display stand for blocks. At each step sum the seven pairings of the product of the first two entries against the third,

```math
 \begin{array}{ccc}
  a+d' & e+h & U+J\\[0pt]
  c+d' & e   & W'-J\\[0pt]
  a    & f-h & V+J\\[0pt]
  d'   & g-e & U+W'\\[0pt]
  a+b  & h   & V-U\\[0pt]
  c-a  & e+f & J\\[0pt]
  b-d' & g+h & U
 \end{array}                                                        \qquad (7)
```

Distributing recovers $`\langle AZ,C\rangle_F`$ and preserves the order of matrix products. Recurse down to scalars. At the $`7^d`$ leaves write the entries as $(x,D,y)$. Each linear form has integer coefficients and absolute coefficient sum at most $`2^d=N`$, by doubling at most once per level. Thus $`|u|,|v|,|x|,|y|\le N`$ and $u,v$ are integers. Use $L=T=N$ in (3). These products pay $`N^2\sum D^2`$ while supplying the last term of (6).

**Why the seven squares alone fail.** If $f=g=0$ at scalar size the sum of the squares in the middle column contains $2eh$. For $e=h=2$ and $e=2,h=-2$ we obtain different sums despite equal norms, and both arise from sign differences. Bounding these squares by a multiple of the box deficit would leave an unfactored remainder.

**Exact completion.** To the seven middle squares in (7) append the squares of

```math
  e-h,\quad f+h,\quad g+e,\quad e-f,\quad g-h,\quad f,\quad g          \qquad (8)
```

with weights $1,1,1,1,1,3,3$. By expansion their combined total with the original seven is $`7(e^2+f^2+g^2+h^2)`$ entry by entry. At a node with $s\ge1$ levels remaining, **stop on (8)**. Take its squares entrywise, with the displayed weights times $`7^{s-1}`$. Recurse only on the seven original middle blocks. Inductively, including all the extra squares, each child contributes $`7^{s-1}`$ times the squared Frobenius norm of its input block. The entrywise identity then gives $`7^s`$ times the squared norm at the parent. At a leaf the reading itself is squared with unit weight, establishing the induction base.

Each extra reading still has absolute coefficient sum at most $N$, since its last combination uses at most two entries. Use (3) with $x=y=0$, $L=T=N$ and multiply the resulting square term by the indicated weight. Including all original and extra squares we have spent exactly $`N^2 7^d\|Z\|_F^2`$. The number $`E_s`$ of extra scalar readings obeys

```math
 E_0=0,\qquad E_s=7E_{s-1}+7\cdot4^{s-1},\qquad
 E_d=7(7^d-4^d)/3.                                                  \qquad (9)
```

Thus the three expenditures add to (2) after restoring $\delta$. The baseline and all corrections give the desired paired entry even when the original word loses and the column translation has the wrong signs.

## Every word and every translate

Use the preceding coordinates only for $k=1$, setting their column values to zero otherwise. For $k\ne1$ write the word loss as

```math
 \left(P-\sum_{aj}X_{aj}\right)
  +P((k-1)^2-1)
  +\sum_{aj}X_{aj}(1-S_a R_j)
  +\sum_{ia} b_{ia}y_iS_a+\sum_{ij}c_{ij}y_iR_j .                    \qquad (10)
```

This has $2+pq+t(p+q)$ nonnegative products. For (2) here use two more per edge, splitting $`1-\sigma_{aj}\tau_{aj}`$ by the two indicators of the row sign. Mask all these column factors by $k\ne1$. In total our displayed width is at most

```math
 2tp + 8(d+2)\big[pq+tp+p(N-1)+7^d+E_d\big]+2+3pq+t(p+q).            \qquad (11)
```

Finally, for each $v$ choose once a convex combination of corners with mean $v$, for instance using independent signs of means $`v_{aj}`$. At every word take the same convex combination of the corner vectors. This is a deterministic definition with no sampling or error. Affinity of the **original** paired entry in $z(v)$ gives equality across all rows. There is no use of the generally false interior version of the last square in (2). The dot product vanishes exactly at every winning word paired with $v=\sigma$. If a sum point has several presentations, one may fix any of their vectors since the entry depends only on the sum. No tie is broken. This proves the theorem.
