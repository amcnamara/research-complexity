# An exact identity for disjoint omitted pairs

[Surplus register](../../../../../../OBLIGATIONS.md) · [Finite checks](upper.py)

Take $`m=2n`$ rows and $n$ even holes. In every row omit the same matching of $b$ within-row pairs, $`0\le b\le n/2`$. Retain all $m$ empty rows, $`n\binom m2`$ same-hole pairs in different rows and $`m(\binom n2-b)`$ remaining within-row pairs as sources. A column is a source indicator times **any** conjunction of board literals, including the empty conjunction. Write $`T(n,b)`$ for the minimum sum of absolute real coefficients in a linear combination equal to one on all $`2^{mn}`$ boards. Use the pointwise twin-literal model of [Potechin and Zhang, Definitions 5–9 and Proposition 12](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). There is no promise, degree cap, error or auxiliary variable.

**Claim.** There is an absolute $C$ such that for $`n\ge2`$,

```math
T(n,b)\le C n^{5/2}\left(1+\frac{b^2}{n^{3/2}}\right)
\exp(4b^2/n). \qquad (1)
```

An ordinary cube is an arbitrary conjunction of literals without a source requirement. We charge ordinary expansions at the same absolute coefficient rate. Products of ordinary expansions cost at most the product of the charges, since each intersection is another ordinary cube or zero. The same rule holds with one factor a column expansion, preserving its source.

## Count groups rather than marks

Partition the holes into $`n-2b`$ singletons and $b$ pairs, the omitted matching. For a group $G$ write $`h_G=|G|`$, $`a_G`$ for the number of rows with a mark in $G$. A row hitting both holes of a pair contributes once. The expression

```math
B=m-\sum_G a_G=n+\sum_G(h_G-a_G)
```

has column cost at most $`m+m(\binom n2-b)`$. Indeed it counts empty rows minus the number of active groups after the first in each row. Order the groups and count a later active group by prescribing it and the first active group and excluding all earlier groups than the first. Prescribe activity in each of these two groups by its first marked position in a fixed order, with earlier positions there excluded. The two positive pins are in distinct groups and therefore give an available source. There is one term per cross-group hole pair per row.

## Local polynomials and a derivative

For $`0\le x\le1`$ put $`v=1-x`$. In the following formula $`a=a_G`$ and $`f_G`$ is a polynomial in $x$ with board-dependent coefficients,

```math
f_G(x)=
\begin{cases}
1-v\mathbf1_{a=0} & h_G=1,\\[0pt]
1+v-4v\,2^{-a}+v(1+v)\mathbf1_{a=0} & h_G=2 .
\end{cases} \qquad (2)
```

The value $`2^{-a}`$ is the average of $`2^m`$ ordinary cubes. Choose a uniform subset of rows and require every entry there in $G$ to be zero. This is an exact finite sum. Hence the ordinary costs in (2) are at most $`1+v`$ and $`1+6v+v^2`$, respectively. For every $`a\le h_G`$ direct substitution gives $`f_G=x^{h_G-a}`$. Set

```math
D_G=x f_G'-(h_G-a_G)f_G .
```

This is zero on those low counts. We allow the other values to be arbitrary and pay explicitly for the difference.

Differentiate $`x^n\prod_G f_G`$ and integrate from zero to one. Its endpoint values are zero and one for every board. Thus

```math
1=\int_0^1 x^{n-1}\left(
 B\prod_G f_G+\sum_G D_G\prod_{J\ne G} f_J
 \right)\,dx . \qquad (3)
```

This extends the empty-hole calculation in [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6). It avoids expanding an exact capacity-two deficit as a product of tests for a unique active row. Only the local $`D_G`$ terms still need a source.

## Corrections using actual collisions

For a singleton $`D_G=(a-1)_+`$. Count each mark after the first by specifying it, the first mark and zeros above the first. This costs $`\binom m2`$.

For a pair let $`D(a)`$ denote $`D_G`$. We use $`D(0)=D(1)=D(2)=0`$ and the exact difference for $`a\ge1`$,

```math
D(a+1)-D(a)
=1+v+(-2-4v)2^{-a}+2v a\,2^{-a}. \qquad (4)
```

Indeed at positive $a$ insert $`f_G=1+v-4v\,2^{-a}`$ into the definition of $`D_G`$. The last factor $`a2^{-a}`$ has ordinary cost at most $`\sqrt m`$. In the random subset test for $`2^{-a}`$, weight the selected set $S$ by $`m-2|S|`$. Conditional on missing all $a$ active rows, the mean weight is $a$. Its unconditional second moment is $m$, giving the cost by Cauchy–Schwarz. This still applies after fixing entries to zero.

Write $`A,B_2`$ for the sets of marked rows in the first and second holes. Put $`c=|B_2|`$ and $`\Delta(a)=D(a+1)-D(a)`$. Truncate only $A$ to its first mark, removing later marks in decreasing row order. Sum the value before each deletion minus the value after it. For a deletion at $i$ specify the first mark $`j\lt i`$ in $A$ by prescribing the two marks and zeros before $j$. This gives a same-hole collision. Require also $`i\notin B_2`$, since otherwise the count does not change. After deletion the active count is $`a=|(A\cap[i-1])\cup B_2|\ge1`$. Multiply by (4) at this count. The restriction in the first hole is a fixed mask, so the price per choice is at most $`8+2v\sqrt m`$.

For the remaining value let $`F_i`$ indicate that $i$ is first in $A$. By distinguishing whether it also occurs in $`B_2`$, the exact residual is

```math
D(c)+\mathbf1_{A\ne\emptyset}\Delta(c)-
 \sum_i F_i\mathbf1_{i\in B_2}\Delta(c). \qquad (5)
```

Each term has a cheap expansion using collisions in the second hole.

1. Count $`D(c)`$ by removing later marks of $`B_2`$ in decreasing order, using (4) on the remaining prefix at each step and $`D(1)=D(0)=0`$. The first and later marks cost $`\binom m2`$ choices.
2. Since $`\Delta(0)=\Delta(1)=0`$, partition the second term by the first **two** marks of $`B_2`$. These are $`\binom m2`$ literal cubes with collision pins. Multiply by (4) on $`B_2`$ and the ordinary cost-two test for a nonempty $A$.
3. In the final sum one pin in $`B_2`$ is already $i$. Specify just the first other mark there, for $`m(m-1)`$ choices in total. The condition $`F_i`$ is an ordinary cube. Again use (4) on $`B_2`$.

Thus a pair defect costs at most $`6\binom m2(8+2v\sqrt m)`$ including the first pass. This calculation covers all multi-hit rows and all column occupancies. In particular it does not require a source for the two marks of a row in its own pair.

## Integrated price

Define

```math
W_b(v)=(1-v)^{n-1}(1+v)^{n-2b}(1+6v+v^2)^b .
```

Each ordinary factor price in (3) is at least one as an upper bound, so a missing factor may be restored when estimating the defect terms. Equations (2)–(5) bound the total cost by

```math
\int_0^1 W_b(v)\left(
m+m\left(\binom n2-b\right)+(n-2b)\binom m2
+6b\binom m2(8+2v\sqrt m)\right)\,dv. \qquad (6)
```

Pointwise expansion under the integral is legitimate. The masks are independent of $x$, and one integrates each coefficient in the finite list. All averages have dyadic weights. Before merging there are at most $`2^{O(n(b+1))}`$ terms, each of board degree at most $mn$. The polynomial coefficients in $x$ have degree $`O(n)`$ and arise by multiplying at most $`O(n)`$ bounded-degree factors. A denominator dividing $`2^{O(n(b+1))}(O(n))!`$ suffices, with $`O(n(b+1)+n\log n)`$ bits per unmerged rational coefficient. This construction optimizes the mass bound without requiring a short list.

Since

```math
W_b(v)=(1+v)(1-v^2)^{n-1}
 \left(1+\frac{4v}{(1+v)^2}\right)^b
\le 2\exp(4bv-(n-1)v^2),
```

the zeroth moment is $`O(n^{-1/2})\exp(4b^2/n)`$ and the first is at most this bound times $`O(1/\sqrt n+b/n)`$. Indeed the Gaussian center is $`2b/(n-1)`$ and the difference $`4b^2/(n-1)-4b^2/n`$ is bounded. Inserting both estimates into (6) proves (1).
