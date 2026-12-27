# One cut count pays for a missing matching edge

FACE · `alg-dec27/bt-asymmetric` · [previous unit ordinary comparison](../bt-face/matching.md) · candidate hand proof

Let $`n=2m\ge6`$, $`N=\binom n2`$ and $`E=E(K_n)`$. Take all perfect matchings $x$ as rows and all simple graphs $y$ with at least one odd-order component as columns, counting isolated vertices. For $`0\le\lambda\le1`$ and $`0\lt t\le1`$ consider the matrix

```math
A_{\lambda,t}(x,y)=|x\setminus y|+\lambda|y\setminus x|-t .
```

The price $\lambda$ measures reverse disagreements. The shift $t$ is subtracted. We count exact nonnegative rank-one terms over the reals on this **entire rectangle**. All row functions below are fixed before a column is given.

## Bound

For positive $\lambda$ let $`B=\lceil t/\lambda\rceil-1`$, the largest integer strictly below $`t/\lambda`$. Define the number $s$ of cuts by the following upper budgets.

* For $B=0$ take $s=0$.
* For $`B\ge1`$ use at most

```math
s=\min\left\{2^{n-1},
\left\lceil 2^{4B+1}\big(1+4B\log(N+1)\big)\right\rceil\right\}.
```

* For $`\lambda=0`$ use all $`s=2^{n-1}`$ cuts up to complementation.

Then

```math
\mathrm{rank}_+(A_{\lambda,t})\le N+N(m+1)s. \qquad (1)
```

In particular **unit shift has polynomial width at the vanishing price** $`\lambda=1/\lceil\log_2 n\rceil`$. Here $`2^{4B+1}\le 2n^4`$ and the displayed count is $`O(n^7\log^2 n)`$. In general the count is polynomial in $n$ times $`2^{O(\min\{n,t/\lambda\})}`$, using infinity for division by zero. For $n=4$ every reject has an isolated vertex and the $N$ original features suffice. At $n=2$ the unique entry is $`1-t`$, and at $n=0$ there are no rejects. The construction is nonuniform. The cut family is fixed by existence, with no coins needed in the factorization.

## Column arithmetic and inexpensive cases

Write $`x(F)=|x\cap F|`$ for an edge set $F$, $`D=|x\setminus y|`$ and $`b=|y|-m`$. Then $`|y\setminus x|=b+D`$, so

```math
A_{\lambda,t}=(1+\lambda)D+\lambda b-t .
```

Use $N$ features $`x_e=[e\in x]`$. Their nonnegative cone contains $1$ as the sum of the bits at any one vertex. Likewise $`1-x_e`$ is the sum at one endpoint omitting $e$. Thus a constant or a complement requires no additional feature.

* If $y$ has an isolated vertex, its star supplies exactly one unit of $D$. Choose such a vertex using $y$ alone. Keep $`1-t`$, the bits of $`E\setminus y`$ outside that star, and $`\lambda(1-x_e)`$ for $`e\in y`$. This includes the possible negative values of $b$.
* Otherwise $y$ is an edge cover. Then $`b\ge1`$, since equality at $m$ edges would make it a perfect matching. When $`\lambda b\ge t`$ the last display uses only the $N$ features.

It remains to treat covers with $`\lambda b\lt t`$. In particular **every positive price allows width at most $N$ by choosing $`t=\lambda`$**, regardless of its size.

## Sharing a family of cuts

Let $P$ consist of all components of $y$ that are single edges, regarded as a matching. Let $W$ be the other vertices, $`H=y[W]`$, $`a=|W|`$ and $h$ the number of components of $H$. Then $a$ is even and $H$ contains an odd component. Every component of $H$ has at least three vertices and on $u$ vertices uses at least $u-1$ edges. Hence

```math
b=|H|-a/2\ge a/2-h,\qquad a\ge3h,
\qquad h\le2b,\quad a\le6b,\quad |H|\le4b,\quad a-h\le4b .
```

We need a vertex set $U$ that on $W$ is a union of components with odd total size. Its restriction outside $W$ is arbitrary. A uniform random subset of all vertices works with probability $`2^{h-1-a}\ge2^{-4b-1}`$. Indeed there are two choices per component and toggling an odd one switches parity. Complementation also preserves success since $a$ is even.

For positive price, $`b\le B`$. There are at most $`(N+1)^{4B}`$ possible graphs $H$, encoded by their edges padded with blanks, since $W$ consists exactly of the endpoints. Sampling the second number in the minimum in (1) independently leaves failure probability at most $`e^{-1}`$ after the union bound. Fix a successful list. Alternatively all cuts suffice. **The number and positions of the isolated pairs never enter the counting argument.** For each remaining column choose just one successful cut from the fixed list.

## The two signs

For this cut write $`C=\delta(U)`$ and $`q=|P\cap C|`$. The row count $`c=x(C)`$ satisfies

```math
c\equiv |U|\pmod 2,\qquad q\equiv|U\setminus W|\pmod 2 .
```

Each matched internal pair contributes two vertices to its shore. Thus $`c-q`$ is odd. All crossing edges of $y$ lie in $P$. If $`c\gt q`$, subtract one from the crossing count difference to obtain

```math
D-1=(c-q-1)+\sum_{e\in P\cap C}(1-x_e)
           +x\big(E\setminus(y\cup C)\big). \qquad (2)
```

If $`c\lt q`$, use instead $`D=|P|-x(P)+a/2-x(H)`$. Then

```math
\begin{aligned}
D-1={}&(q-c-1)+x(C\setminus P)
       +\sum_{e\in P\setminus C}(1-x_e)\\[0pt]
 &+\frac12\sum_{v\in W} x\big(\delta(\{v\})\setminus H\big).
\end{aligned}\qquad (3)
```

The last sum with its half factor equals $`a/2-x(H)`$ by the unit degrees. Every term in its applicable case has nonnegative coefficients using the incidences and star identities. In particular a matching that abandons outside pairs is covered even when the crossing count **decreases**.

For each listed cut and $`j=0,\ldots,m`$ include exactly the $N$ features

```math
[\,x(C)=j\,]\,x_e,\qquad e\in E .
```

For a column use its chosen cut, put $c=j$ in (2) or (3), and set the coefficients to zero for $j=q$, an impossible count for this column's cut. Multiplying the resulting coefficients by $`1+\lambda`$ and adding the nonnegative constant $`1-t+\lambda(b+1)`$ gives $`A_{\lambda,t}`$. This constant can use the original incidence features. The coefficients for other cuts are zero. The count (1) follows, without any dependence of the chosen test on $x$.

## A common lower floor

For all parameters $`\mathrm{rank}_+(A_{\lambda,t})\ge N-n+1`$. The empty column and the single-edge columns are allowed, and their differences give $`\lambda-(1+\lambda)x_e`$. The empty column is the positive constant $`m-t`$, so these span every incidence function. The matching incidence vectors have linear span of dimension $`N-n+1`$. To see this, a vector of edge weights $w$ orthogonal to all perfect matchings has equal pair sums under every switch of two disjoint edges, by using the same matching elsewhere. Thus for distinct $i,j$ outside vertices $1,2$, $`w_{i1}-w_{i2}=w_{j1}-w_{j2}`$. Choose $`r_1,r_2`$ with that difference and sum $`w_{12}`$ and put $`r_i=w_{i1}-r_1`$. The same switches yield $`w_{ij}=r_i+r_j`$ for all pairs. Orthogonality says $`\sum_i r_i=0`$. These $n-1$ degrees of freedom are independent, since all pair sums determine the individual weights on vertices. This proves the dimension and the floor by ordinary real rank.
