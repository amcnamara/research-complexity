# Retaining the unrestricted leading price at half the board degree

[Exact literal implementation](windows.py) · [Layer algebra](Layers.lean) · [Benchmark](../ge-surplus-cube/price.md)

For the full $`2n`$ by $n$ model in [the degree test](width.md), degree $`n^2+3n`$ suffices for a rational list with the unrestricted leading price. In particular

```math
T_{n^2+3n}(2n,n)=
 \left(\frac{3\sqrt\pi}{2}+o(1)\right)n^{5/2}. \qquad (12)
```

Use the actual board degree as an additional cap if smaller. The lower side of (12) is exactly the [unrestricted result (8)](../ge-surplus-cube/cube.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`, reviewed in [the independent comparison](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`. The construction below needs only the elementary counting upper in [price (1)–(2)](../ge-surplus-cube/price.md). In fact it increases that bound by at most an exponentially small additive amount. It changes the high-degree part of the exact identity, without truncating it.

Write $`m=2n`$. Let $`Z_j`$ indicate that hole $j$ is empty, and $`z=\sum_j Z_j`$. Following [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6), use the signed list $B$ of hole excess plus empty rows minus row excess, where excess counts marks after the first. Each excess is a sum of pair sources with negatives before the first mark. Thus $`B=n+z`$ on the full cube, degree at most $m$ and mass $`O(n^3)`$. The unrestricted proof multiplies this by the reciprocal of $`n+z`$ in the basis of products of the $`Z_j`$.

## Short tests with local corrections

For the layer of $k$ factors take a fixed grid $`L=512`$, and let

```math
a_0=L,\qquad a_k=\min\left(L,\left\lfloor\frac{Ln}{2k}\right\rfloor\right)
\quad(k\ge1),\qquad A_k=2L/a_k-1 .
```

Use rows numbered from zero. A window starting at $`u\in\{0,\ldots,L-1\}`$ takes row indices from $`\lfloor um/L\rfloor`$ inclusive to $`\lfloor(u+a_k)m/L\rfloor`$ exclusive, reduced modulo $m$. Denote this list by $`W_{ku}`$. These are unions of $`a_k`$ successive grid intervals. Every row occurs in exactly $`a_k`$ windows, including multiplicities of identical windows. Each window has at most $`q_k=\lceil m a_k/L\rceil`$ rows. In particular $`kq_k\le n^2+k`$ and $`q_k`$ is nonincreasing.

In hole $j$ let $`U_j(W)`$ indicate a hit on $W$, and $`C_j(W)`$ count the excess marks there. The hit is one minus a single negative cube. Use

```math
\begin{aligned}
P_{kj}&=1-\frac1{a_k}\sum_{u=0}^{L-1} U_j(W_{ku}),\\[0pt]
R_{kj}&=Z_j-P_{kj}
 = C_j(\text{all rows})-\frac1{a_k}\sum_{u=0}^{L-1} C_j(W_{ku}).
\end{aligned} \qquad (13)
```

To see the second line substitute hit equals marks minus excess. The linear mark sums cancel by the coverage count. Thus $`R_{kj}`$ is a list of collision terms of degree at most $m$ and mass $`O(n^2)`$, identically zero for $`2k\le n`$. Also $`Z_j P_{kj}=Z_j`$. Expanding $`P_{kj}`$ gives a constant $`1-L/a_k`$ and negative cubes with positive coefficients of total weight $`L/a_k`$. Its ordinary price is at most $`A_k`$, between one and three. For $`2k\le n`$ simply use $`P_{kj}=Z_j`$.

## Correcting only adjacent layers

Write $`P_k(S)=\prod_{j\in S}P_{kj}`$, $`G_k=\sum_{|S|=k}P_k(S)`$, $`G_{n+1}=0`$ and

```math
c_k=\frac{(-1)^k}{n\binom{n+k}k},\qquad
G=\sum_{k=0}^n c_k G_k .
```

Define $`D_k`$ by the exact identity

```math
zG_k=kG_k+(k+1)G_{k+1}+D_k . \qquad (14)
```

We need a cheap **collision list** for $`D_k`$. For each $S$ of size $k$ expand $z$ by holes.

* If $`j\in S`$, subtract $`P_k(S)`$ from $`Z_j P_k(S)`$. This gives $`R_{kj} P_k(S\setminus\{j\})`$ by (13).
* If $`j\notin S`$, subtract $`P_{k+1}(S\cup\{j\})`$ from $`Z_j P_k(S)`$. The result is
```math
R_{k+1,j}P_k(S)
 +P_{k+1,j}\big(P_k(S)-P_{k+1}(S)\big).
```
  In the difference of products change one factor at a time in increasing hole order. At the changed position $i$ the factor is $`P_{ki}-P_{k+1,i}=R_{k+1,i}-R_{ki}`$. Each other position uses one short test at one of the two scales.

The two subtractions sum to the first two terms on the right of (14). There is no comparison of an entire dense product against a short one. Each correction uses **one** full hole for a collision and at most $k$ factors of width at most $`q_k`$. The list $`B G_k`$ has the same degree bound $`m+kq_k\le n^2+3n`$. Multiplying a source by any literal product retains the source or gives zero.

Since $`nc_0=1`$ and $`(n+k)c_k+kc_{k-1}=0`$ for $`1\le k\le n`$, (14) yields

```math
B G-\sum_{k=0}^n c_k D_k=1 . \qquad (15)
```

Everything in (15) expands to original source refinements. The same vector works on all boards, including multiple marks in every line. No sampling, extension or approximation remains.

## Why the correction price stays small

For $`k\lt\lfloor n/2\rfloor`$ all corrections vanish and the original list is unchanged. Charge that part by the full unmerged benchmark after discarding contradictions. For $`k\ge\lfloor n/2\rfloor`$, including the first potentially nonzero corrections, set $`x=k/n`$ and $`l=\min(k+1,n)`$. By (13) and the two expansions in (14), both lists at this layer together cost at most a polynomial in $n$ times

```math
\frac{\binom n k}{\binom{n+k}k}A_l^k . \qquad (16)
```

There are at most $`n(k+1)`$ differences per set in (14), each involving at most two collision lists. The other factors cost at most $`A_l^k`$ because $`a_k`$ is nonincreasing.

Define $`f(x)=(1-x)\log(1-x)+(1+x)\log(1+x)`$ with $`0\log 0=0`$. By Stirling's bounds the binomial ratio in (16) is at most $`n^{O(1)} e^{-nf(x)}`$ uniformly up to $`x=1`$. The floor in the grid gives

```math
A_l\le \max(1,4x-1)+4/n+8/(L-2).
```

Indeed before rounding the grid count is at least $`L/2`$, and rounding it down loses at most one. Therefore its contribution to $`\log A_l`$ above $`\log\max(1,4x-1)`$ is bounded by $`4/n+8/(L-2)`$, using $`\log(1+y)\le y`$.

For $`1/2\le x\le1`$ use the Taylor lower bound for $f$ (integrate $`f''(x)=2/(1-x^2)`$ twice) and the tangent to the log at $`4x-1=2`$. They give

```math
\frac{f(x)}x-\log(4x-1)
 \ge \frac32-\log 2-x+\frac{x^3}{6}+\frac{x^5}{15}
 \gt \frac1{30}.
```

The right side before the strict inequality decreases up to one, where the comparison follows from $`\log 2\lt 7/10`$. For $`1/3\le x\le 1/2`$ the gap against $`\log\max(1,4x-1)=0`$ is at least $x$ since $`f(x)\ge x^2`$. As $`8/(L-2)\lt 1/60`$, (16) is exponentially small uniformly in these layers for large $n$. This proves the claimed additive price bound and (12).

## Representation cost

Each test uses at most $`L+1`$ ordinary terms, each correction $`O(Ln^2)`$ source terms. Formula (15) has at most $`2^{O(n)}`$ occurrences and can be enumerated in $`2^{O(n)}`$ bit operations. The common denominator can be taken to be $`(2n)!\,(L!)^{n+1}`$. Indeed $`|c_k|=(n-1)!k!/(n+k)!`$, and each of the at most $`n+1`$ further factors has denominator dividing $`L!`$. After merging, absolute peak is at most the total mass, all coefficients use $`O(n\log(n+1))`$ bits, and each mask uses $`O(n^2)`$ bits. This preserves polynomial real mass at a quadratic cap with exponential support allowed. The [integer construction](groups.md) and the lower bounds are separate.
