# Counting sets of rows through a cover

[Board model and lower bound](stars.md) · [Formal telescope](Cover.lean) · [Board checks](cover.py)

Let $G$ have a vertex cover of size $c$, possibly growing. For $`n\ge2`$ there is an absolute $K$ and one full-board identity with total charge $`T_{\rm up}`$ and empty-row charge $`E_{\rm up}`$ satisfying

```math
\begin{aligned}
T_{\rm up}&\le K^{c+1}n^{5/2}(n/c)^{c/2},\\[0pt]
E_{\rm up}&\le K^{c+1}\sqrt n\,(n/c)^{c/2}.
\end{aligned}\qquad (7)
```

At $`c=0`$ read $`(n/c)^{c/2}`$ as one. We can ignore every within-row pair touching the cover, including pairs with both holes in the cover. The key is to average over sets of $`c+1`$ eligible rows, with a correction for having a different number of eligible rows than expected from the holes.

## Count correction

Call the $`s=n-c`$ holes outside the cover ordinary. All within-row pairs in ordinary holes are available. Put $`d=m-s=n+c`$. On an arbitrary board let

* $a$ count rows with no mark in the ordinary holes,
* $z$ count empty ordinary holes and $`b=d+z`$,
* $P$ count marks after the first in each ordinary hole,
* $Q$ count ordinary marks after the first ordinary mark in each row.

Counting all ordinary marks in both directions gives $`m-a+Q=s-z+P`$, hence $`b-a=P-Q`$. A mark after the first has a column description. Specify its position and the first mark, exclude earlier positions than the first, and require both marks. The price of $`P-Q`$ is at most

```math
R=s\binom m2+m\binom s2 .
```

Write $`(a)_{\underline j}`$ for a falling factorial with empty value one. Take $`k=c+1`$. Since $`b\ge k`$, all denominators below are positive. The following is an identity even if $`a\lt k`$,

```math
1=\frac{(a)_{\underline k}}{(b)_{\underline k}}
 +(P-Q)\sum_{j=0}^{c}\frac{(a)_{\underline j}}{(b)_{\underline{j+1}}}. \qquad (8)
```

Indeed consecutive ratios $`(a)_{\underline j}/(b)_{\underline j}`$ differ, earlier minus later, by $`(b-a)(a)_{\underline j}/(b)_{\underline{j+1}}`$. This telescopes from one. No estimate of how many rows meet their intended capacity appears as a promise in (8).

Each numerator counts ordered tuples of distinct rows. For a specified tuple require every ordinary entry in these rows to be zero. This is a conjunction of literals. The second term of (8) therefore already has a source once the reciprocal is expanded. The first term requires a source for each tuple of $k$ rows.

## A local proof on the cover

On the selected $`c+1`$ rows use a plain pigeonhole identity on the $c$ cover holes. A local collision is an original collision. A local empty row multiplied by the tuple mask is an original empty row. The other rows, covered marks in them and any doubles are unrestricted.

Here are details of the size bound following [Potechin and Zhang, Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=17). Count unmerged terms with unit signs. Partition by the first empty row or all rows active. A hit on a set of holes is one minus the cube excluding every mark there. Thus the first-empty cases cost at most $`2^{c+1}-1`$ empty-row terms. For $`c=0`$ this is the entire identity.

Express the all-active indicator by collisions alone. For one hole and two rows it is a collision. For $`r\ge2`$ holes split them into halves of sizes $`\lfloor r/2\rfloor,\lceil r/2\rceil`$. Split each row hit as a hit on the first half plus a miss there times a hit on the second half. In each of at most $`2^{r+1}`$ products some half has more assigned rows than holes. Keep just one more such row than that side has holes and recurse on their hit indicators. Retain every miss condition, including those on the selected rows. All remaining hits expand for a factor at most $`2^{r+1}`$. The recursion pays $`2^{2(r+1)}`$ at each level as an upper bound, and the largest next size is $`\lceil r/2\rceil`$. The sum of $`r+1`$ along a path is $`O(c)`$ by geometric decay up to rounding. Thus the local identity has price and unmerged length $`L_c=2^{O(c)}`$, with $`L_0=1`$.

## The price of the reciprocal

For $`0\le j\le c`$ beta integration gives

```math
\begin{aligned}
\frac1{(b)_{\underline{j+1}}}
&=\frac1{j!}\int_0^1 x^{d-j-1}(1-x)^j x^z\,dx,\\[0pt]
x^z&=\prod_{h\ {\rm ordinary}}
 (1-(1-x)\mathbf1_{h\ {\rm empty}}).
\end{aligned}\qquad (9)
```

Each product of chosen empty-hole tests is a literal cube. A subset of size $u$ has coefficient $`(-1)^u(j+u)!(d-j-1)!/(j!(d+u)!)`$. In particular multiplication by this expansion preserves any previously given source. The sum of absolute values uses $`(2-x)^s`$ in place of $`x^z`$ in (9).

After the $j$ ordered row choices, write the charge as

```math
F_j=\binom mj\int_0^1 (1-v)^{d-j-1}(1+v)^s v^j\,dv,\qquad v=1-x .
```

In the first term of (8) there is one extra row choice beyond $`j=c`$. Consequently the two prices on this same expansion satisfy

```math
\begin{aligned}
T_{\rm up}&\le (m-c)L_c F_c+R\sum_{j=0}^c F_j,\\[0pt]
E_{\rm up}&\le (m-c)(2^{c+1}-1)F_c.
\end{aligned}\qquad (10)
```

No column in the count correction is charged to empty rows. The first term incorporates all cover collisions through the local proof.

Since $`d-j-1\ge n-1`$ and $`s\le n`$, the weight before $`v^j`$ in the integral is at most $`2\exp(-(n-1)v^2)`$. For $`j\ge1`$ use $`v^j e^{-(n-1)v^2/2}\le(j/(e(n-1)))^{j/2}`$ and $`\binom mj\le(em/j)^j`$. Integrate the remaining Gaussian. For an absolute $`D\ge1`$ this gives

```math
F_0\le D/\sqrt n,\qquad
F_j\le\frac{D^{j+1}}{\sqrt n}(n/j)^{j/2}.
```

For $`1\le j\le c`$ one has $`j\log(n/j)\le c\log(n/c)+c/e`$ since $`j\log(c/j)\le c/e`$. As $`R=O(n^3)`$, (10) proves (7).

## Costs and comparison

Before merging the tuple multiplicities one may use at most

```math
2^s\left((m)_{\underline k}L_c+
 R\sum_{j=0}^c (m)_{\underline j}\right)
```

terms. Order each selected set increasingly and use that order alone for the local expansion. Then collecting its permutations replaces each falling factorial in this count by a binomial coefficient and multiplies the terms by the appropriate factorial. This gives $`2^{O(n)}`$ terms, including the reciprocal subsets. Each is a source times literals on at most $`2n^2`$ bits. Equation (9) gives a common denominator $`c!\,m!`$ since $`d+u\le m`$. Numerators and denominators, including after merging, take $`O(n\log n)`$ bits each. Each absolute coefficient is at most the total price in (7). The indicated recursions and nested set choices with exact integer arithmetic enumerate the construction in $`2^{O(n)}`$ bit operations. The bound concerns absolute mass and makes no promise of a polynomial number of terms.

The [earlier cover split](../ge-surplus-pairs/blocks.md) prescribed mark positions in the cover separately. The common reciprocal in (9) replaces that cost by the $c$-th moment of a Gaussian upper bound. Together (1) and (7) give, for all pairs touching a specified $c$-set omitted, and also for the balanced stars of (1),

```math
\begin{aligned}
\log E_*&=\tfrac12\log n+\tfrac c2\log(n/c)+O(c+1),\\[0pt]
\log T&=\tfrac c2\log(n/c)+O(c+\log n).
\end{aligned} \qquad (11)
```

For incident sets larger than $`n/4`$ the error in (11) absorbs the main term. The explicit large-density lower estimate following (6) gives $`\log T=\Theta(n)`$ there. For $`c\to\infty`$ with $`c=o(n)`$ we get $`\log T\sim(c/2)\log(n/c)`$, since $`c\log(n/c)`$ dominates both $c$ and $`\log n`$. At a fixed cover size (11) identifies the power of $n$ in the empty-row price.
