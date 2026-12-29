# Three symbols at every length

**Result for alternative.** With three symbols, the [adaptive cycle game](adaptive.md#the-finite-game-at-any-length) costs exactly

```math
A_3(r,p)=C_3(\max(0,r-p)).
```

Here the cost counts all rejected tests and the final list. Questions may read the entire endpoint. The guarantee is deterministic, exact and worst case over choices of a witness on each call, with identical questions answered consistently. There are no other probes. This comparison leaves the numerical values of many ordinary covering numbers unknown.

The proof below uses a [finite certificate](base.md) and the published ordinary lower bounds at lengths seven through nine listed there. Those published computations have not been reproduced here. The [comparison through nine](fibres.md) and the [eventual comparison](eventual.md) hold separately without those numerical premises.

## Notation and two bounds on lists

Let $`\rho=3/2`$, $`\alpha=\log 3/\log\rho`$, $`T=353/200`$ and $`\lambda=(T/2)^\alpha`$. For a list of $m$ words let $s$ count the [whole boxes covered](capacity.md#a-necessary-covering-by-lists). Strip all constant columns, leaving $d$ varying columns. Call a list balanced here if no digit in any varying column has frequency above $`13/20`$.

The induction proves both bounds below in arbitrary dimension.

```math
\begin{aligned}
s &\le (m/T)^\alpha && (m\ge230),\\[0pt]
s &\le \max\left\{(m/2)^\alpha,3^d\left(\frac{m}{T\rho^d}\right)^4\right\} && (m\ge800,\ \text{balanced}).
\end{aligned}
```

The [finite start](base.md#checks-on-the-table) covers both ranges through $m=4600$. Proceed by strong induction above that size. For any varying column, write $h$ for its greatest multiplicity, $b$ for its second greatest and $`a=m-h`$, so $`b\ge a/2`$. Projecting after the respective deletions gives lists of sizes $a$ and $m-b$. Write their counts as $`s_1,s_2`$. The [section formula](capacity.md#counting-in-any-dimension) gives $`s\le 2s_1+s_2`$. In dimension zero the power bound is immediate.

For the first bound, if $`a\ge230`$, set $x=a/m$ to apply induction and convexity.

```math
s/(m/T)^\alpha\le\Phi(x)=2x^\alpha+(1-x/2)^\alpha\le1,\qquad 0\le x\le2/3.
```

Both endpoints give one. Otherwise let $U(a)$ be the table's dimension-free bound. The table checks $`4U(a)/a\le (m/2)^\alpha/m`$ at $m=4600$ and this right side increases with $m$. Hence

```math
2s_1\le (a/(2m))(m/T)^\alpha,\qquad
s_2\le (1-a/(2m))^\alpha(m/T)^\alpha.
```

Adding proves the first bound.

## The balanced induction

Take a column of greatest digit multiplicity anywhere in the list. Now $`7/20\le x\le2/3`$. Normalize counts by $`(m/T)^\alpha R`$ where

```math
R=\max\left\{\lambda,\left(\frac{m}{T\rho^d}\right)^{4-\alpha}\right\}.
```

The second bound is exactly that the normalized count is at most one. Each child in the section formula has size $tm$ with $`x\le t\le z`$, where $z=x$ for the first child and $`z=1-x/2`$ for the second. Both sizes exceed 800. Put $`y=1-x`$. Any other column has maximum count at most $ym$ even before deleting rows.

We claim each child's count in the **parent's normalization** is bounded by

```math
G(x,z)=\max\left\{z^\alpha,\ \frac{27}{16}z^4,\ \frac{\min(z,y+1/20)^\alpha}{\lambda},\ \frac{2\max(0,z-y)^\alpha+((z+\min(z,y))/2)^\alpha}{\lambda}\right\}.
```

1. If $`t\le y+1/20`$, the first inductive bound gives the third term. This includes any loss of another varying column.
2. Otherwise every other column still varies. If the child is balanced, the second inductive bound at dimension $d-1$ gives the first two terms, since $`\rho^{4-\alpha}=27/16`$.
3. In the remaining case a child column has greatest multiplicity $`(1-u)tm`$ with $`1-y/t\le u\lt7/20`$. Splitting there leaves at least $`utm\ge(t-y)m\gt230`$ rows in each grandchild. The first inductive bound gives a child count at most $`(tm/T)^\alpha\Phi(u)`$. By convexity the maximum is at one of $`1-y/t,7/20`$. Since $`\Phi(7/20)\le\lambda`$, the latter endpoint gives the first term. For the former, multiply by $`t^\alpha`$ to get $`2(t-y)^\alpha+((t+y)/2)^\alpha`$, increasing in $t$ here. This gives the fourth term.

For $`7/20\le x\le61/100`$ we have

```math
2G(x,x)+G(x,1-x/2)\le1.
```

Indeed the left side is convex on each subinterval cut by $`1/2,21/40`$. On each, all bases of powers are nonnegative affine functions. The cuts account for $`x=y`$ and $`x=y+1/20`$. For the second occurrence of $G$, $`1-x/2\ge y+1/20`$ throughout this range. At the four endpoints, [ternary.py](ternary.py) gives upper bounds strictly below $`0.946,0.965,0.990,0.918`$, respectively.

For $`61/100\le x\le2/3`$ all remaining columns necessarily vary and are balanced, since $`y/t\le39/61\lt13/20`$. Only the first two terms are needed, even when $`t\le y+1/20`$. The corresponding sum is convex on this entire interval. At the left endpoint the bound just proved suffices. At the right endpoint all three contributions are exactly $1/3$. Applying the section formula finishes the induction.

## Excluding every saving

Write $k=r-p$. The case $`k\le9`$ is [settled separately](fibres.md), including the trivial case $p\ge r$. For $`k\ge10`$ let $`L=C_3(k)`$ and $`B=3^k/L`$. By the [ordinary upper construction](limit.md#ternary-specialization-and-proof-status), $`L\le2\rho^k-1`$. We prove $`s\le Bm`$ by induction for $`1\le m\lt L`$. With $d\le k$ this follows from [random replacement](limit.md#how-efficiently-can-a-list-cover-whole-boxes), padding with constant columns up to $k$ if necessary.

Suppose $d\ge k+1$. For a balanced list with $`m\le4600`$, use the [finite slope check](base.md#checks-on-the-table). Otherwise for a balanced list, $`m/(T\rho^d)\le4/(3T)`$, and $`(4/(3T))^{4-\alpha}\le\lambda`$. The second bound above gives $`s\le(m/2)^\alpha\le Bm`$, using $`m\lt L\le2\rho^k`$.

If some digit has frequency above $13/20$ in a varying column, split there. We have $`a\lt7m/20`$, $`s_2\le B(m-b)`$ by induction. It suffices to show $`4s_1\le Ba`$ since $`b\ge a/2`$.

* For $`m\le4600`$ this is the second finite slope check.
* For larger $m$ and $`a\lt230`$, use the table's $`4U(a)/a\le(m/2)^\alpha/m\le B`$.
* For larger $m$ and $`a\ge230`$, use the first power bound. Indeed
  $`4(a/T)^\alpha/a\le (m/2)^\alpha/m`$ follows from $`4(7/20)^{\alpha-1}\le\lambda`$.

This proves $`s\le Bm\lt3^k`$ for every short list, contradicting the [necessary count for an adaptive tree](capacity.md#a-necessary-covering-by-lists). Asking one local question per removed block and using an ordinary cover achieves equality. The proof uses the same witness throughout only as a legal adverse test. The upper strategy tolerates unrelated witnesses, and the numerical proof needs no enumeration of trees or functions.
