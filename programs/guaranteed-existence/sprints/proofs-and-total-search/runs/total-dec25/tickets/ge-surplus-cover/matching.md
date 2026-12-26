# The largest cost at a given matching number

[Model and stars](stars.md) · [Cover identity](cover.md) · [Finite interpolation](masks.md) · [Graph checks](matching.py) · [Formal remainder](Remainder.lean)

Write $k$ for the maximum number of disjoint edges in the common graph $G$ of missing within-row pairs. In this note $k$ is the matching number, so the number of selected rows will be $`k+1`$. The following refines (7) even when the minimum cover is larger than $k$.

**Claim.** For an absolute $B$ every $G$ has a single identity with

```math
\begin{aligned}
T_{\rm up}&\le B^{k+1} n^{5/2}(n/k)^{k/2},\\[0pt]
E_{\rm up}&\le B^{k+1}\sqrt n\,(n/k)^{k/2}.
\end{aligned}\qquad (16)
```

The second price counts empty-row charges only. At $`k=0`$ use (7) and read the power as one. Merely covering by both endpoints would put $`2k`$ in place of $k$ and lose a factor two in the leading logarithm for growing sublinear matching size.

## One endpoint and a small exceptional set

Fix a maximum matching and let $U$ be its unmatched vertices. They form an independent set. For each matched edge $xy$, if both endpoints have neighbors in $U$, they must have the same single neighbor there. Any two distinct choices would replace $xy$ by two disjoint edges. Put one endpoint into a set $C$, choosing the one with neighbors in $U$ when only one has any. Put the other endpoint and any of its neighbors in $U$ into a set $H$. Then

```math
|C|=k,\qquad h=|H|\le2k .
```

Every remaining hole has all its neighbors in $C$. Thus outside $C$ we may ignore all within-row sources internal to $H$, while keeping every pair of ordinary holes and every ordinary-exceptional pair. Here the $`s=n-k-h`$ holes outside $`C\cup H`$ are ordinary. This argument uses no structure of edges inside $H$.

## A reciprocal defined on all inputs

Set $`d=n+k`$. Write $r$ for the number of rows hitting $H$, $z$ for the number of empty ordinary holes, and $a$ for the number of rows missing both the ordinary holes and $H$. Put

```math
b=d+h+z-r .
```

With $`P,Q`$ counting column and row excess respectively on the ordinary holes as in (8), let $D$ count rows hitting both ordinary and exceptional holes. The count of rows missing the ordinary holes is $`a+r-D`$, so

```math
b-a=P-Q-D .
```

The extra term costs at most $msh$ available columns by specifying the first hit on each side and the earlier zeros on that side. Thus this difference costs $`O(n^3)`$ without any empty-row term.

If $`r\le h`$ then $`b\ge d\ge k+1`$ and the factorial denominators in (8) are safe. In general $b$ may even be nonpositive. For example with $`n=4`$, $`k=h=1`$, let every row hit the exceptional hole and make both ordinary holes nonempty. Then $`b=-2`$. The following polynomial replacement works on the whole board.

For $`h\ge1`$ let $`t_i=i/h`$ for $`0\le i\le h`$. Define

```math
W_i(x)=\prod_{\ell\ne i}\frac{1-t_\ell x}{t_i-t_\ell},
\qquad
J(x,r)=\sum_i W_i(x)t_i^r .
```

For $`0\le r\le h`$ we have $`J(x,r)=x^{h-r}`$ by interpolating $`t^r`$ at $`1/x`$ and multiplying by $`x^h`$, with the polynomial identity extending to zero. On $`[0,1]`$ we have $`\sum_i|W_i(x)|\le (2e)^h`$ since each numerator factor is at most one in modulus and the absolute denominator is $`i!(h-i)!/h^h`$. Write

```math
G_{-1}=1,\qquad
G_j=\frac1{j!}\int_0^1 x^{d-j-1}(1-x)^j x^z J(x,r)\,dx,
\quad 0\le j\le k. \qquad (17)
```

By (9) this equals $`1/(b)_{\underline{j+1}}`$ for $`r\le h`$. The expression is finite at every $r$. Define the remainder $`A_j=G_{j-1}-(b-j)G_j`$. For arbitrary values of these proxies the identity is

```math
1=(a)_{\underline{k+1}}G_k+
 (b-a)\sum_{j=0}^k (a)_{\underline j}G_j
 +\sum_{j=0}^k(a)_{\underline j}A_j . \qquad (18)
```

Indeed at each index $j$ the last two sums contribute $`(a)_{\underline j}G_{j-1}-(a)_{\underline{j+1}}G_j`$. This is the [formal telescoping lemma](Remainder.lean) with sequence beginning at $`G_{-1}`$. The first two terms in (18) have the cover expansion in (8). The selected rows now miss **all** holes outside $C$, making the local empty-row terms valid. The last sum requires separate collision charges.

## Paying for every residual term

For a subset $S$ of ordinary holes let $`Z_S`$ require that they are all empty. Write $`G_j=\sum_S Z_S g_{j,S}(r)`$ by expanding $`x^z`$ in (17). Then $`g_{j,S}`$ is a linear combination of values $`f(t_i)`$ of $`f(t)=t^r`$. For $`j=-1`$ use only $`g_{-1,\emptyset}=f(1)`$. Let $`\gamma_j`$ be the sum over $S$ of the absolute coefficient sums in these displayed value expansions, with $`\gamma_{-1}=1`$. Set

```math
F_j=\binom mj\int_0^1 x^{d-j-1}(2-x)^s(1-x)^j\,dx .
```

Summing the absolute subset weights and using the bound on $`W_i`$ gives

```math
(m)_{\underline j}\gamma_j\le(2e)^h F_j . \qquad (19)
```

These $`F_j`$ satisfy exactly the estimates following (10) since $`s\le n`$ and $`d-j-1\ge n-1`$.

In $`A_j`$ the coefficient of $`Z_S`$ is

```math
g_{j-1,S}-(d+h-j+|S|)g_{j,S}
 -\sum_{u\in S}g_{j,S\setminus\{u\}}+r g_{j,S}. \qquad (20)
```

Here the two subset contributions use $`z=\sum_u Z_{\{u\}}`$ and $`Z_V Z_W=Z_{V\cup W}`$. The last term is a derivative test by $`r f(t_i)=t_i f'(t_i)`$, including $`r=0`$. Hence each expression (20) is an instance of (12).

It matters that **every subset coefficient** annihilates low degrees. Fix any integer $`0\le r\le h`$. By (17) the remainder $`A_j`$ is zero for every choice of empty ordinary holes. This computation uses just $r$ and the chosen empty-hole set as parameters. Thus each sum of (20) over $S$ contained in a prescribed set is zero. Induction on its size forces every coefficient to vanish at $`f(t)=t^r`$. These monomials span degree through $h$.

Across all subsets, the absolute coefficient sums in (12) for (20) total at most $`\gamma_{j-1}+O(m)\gamma_j`$. In particular each $`g_{j,V}`$ appears in the inner sum at most $s$ times and each derivative receives a factor $`t_i\le1`$. Apply (13), multiply by the $`Z_S`$ masks and sum over ordered row choices. The collision price for the final sum of (18) is at most

```math
C^h m^2\sum_{j=0}^k(m)_{\underline j}
       \left(\gamma_{j-1}+O(m)\gamma_j\right)
\le C_3^h O\left(m^2+m^3\sum_{j=0}^k F_j\right) .
```

We used (19) and $`(m)_{\underline j}\le m(m)_{\underline{j-1}}`$ for $`j\ge1`$. Every term here is a collision in $H$, with additional literals. The price of the first two terms of (18) is bounded as in (10) with the additional factor $`(2e)^h`$ and the additional $msh$ cross-pair allowance. Only the first term uses empty rows. Since $`h\le2k`$, this proves (16).

All constructions use a single list for each graph. Enumerating the finite bin assignments in (14), bin subsets, active groups, extrapolation steps and row tuples gives at most $`2^{O(n\log n)}`$ unmerged terms. Indeed a row has at most $`2h+2`$ bin choices, there are $`O(m)`$ scales and the grouped local proofs use $`m^2 2^{O(h)}`$ terms. As in (9), integrals in (17) are sums of rational polynomial moments. All scalar factors have polynomial bit length, including the products of at most $m$ dyadic differences in (15). The bin probabilities are rational with $`O(m+\log(h+1))`$ bits each and are multiplied over $m$ rows. Thus polynomial bits per unmerged coefficient and $`2^{O(n\log n)}`$ bit operations suffice, including finding a maximum matching by enumeration. Degree is at most $`2n^2`$ and individual coefficient magnitudes are bounded by the total in (16). The list uses only original literals and sources.

## Extremal consequence

Write $`T_{\max}(n,k)`$ and $`E_{\max}(n,k)`$ for the respective maxima of $`T(G)`$ and $`E_*(G)`$ at matching number exactly $k$. For $`1\le k\le n/2`$ the graph omitting all pairs meeting a specified $k$-set has matching number exactly $k$. It contains the stars of (1) when $`k\le n/4`$ and the smaller star packing described after (6) otherwise. Hence

```math
\begin{aligned}
\log T_{\max}(n,k)&=\tfrac k2\log(n/k)+O(k+\log n),\\[0pt]
\log E_{\max}(n,k)&=\tfrac12\log n+\tfrac k2\log(n/k)+O(k+1).
\end{aligned}\qquad (21)
```

In particular $`\log T_{\max}(n,k)=\Theta(\log n+k\log(n/k))`$. For $`n/k`$ larger than a sufficiently large constant use (6), for the bounded ratios use the positive exponential bound following (6). Independently, uniform maps scaled by $`n^2`$ give the elementary lower bound $`T(G)\ge n^2`$ for every graph, since only collisions can have nonzero mass and each has unscaled probability $`1/n^2`$.

This is an extremal statement. At the same $`k=\lceil\log\log n\rceil`$, the graph consisting just of a matching has polynomial mass by [the paired construction (1)](../ge-surplus-pairs/upper.md), while the star packing in (1) of [this ticket](stars.md) has superpolynomial mass. Thus matching number alone cannot classify the cost graph by graph.
