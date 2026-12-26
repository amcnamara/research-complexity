# Independent derivation before opening either proof

The [first checkpoint](freeze.md) specifies the disclosure and adverse test. I knew the two assigned statements and the names of the pinned files. This calculation and [the exhaustive checks](masks.py) precede reading their contents.

## A functional on the whole board

For $`m\gt n\ge1`$ write $`x_{ij}`$ for a cell of the Boolean board. A mask fixes distinct cells, each to zero or one. Drop contradictory masks, merge equal ones, and label each remaining mask by one violation it fixes. A violation is an empty row or a pair of ones in a row or a column. The single finite real identity $`\sum_W c_W W=1`$ holds on every board. The number of fixed cells $`d_W`$ includes the violation. Write $`M=\sum_W|c_W|`$ and $`D=\max_{c_W\ne0} d_W`$. All logs below are natural.

For a set of cells $P$ let $`X_P=\prod_{e\in P}x_e`$. Call $P$ a matching if no two cells share a row or column. Define the real functional $L$ on these monomials by

```math
L(X_P)=
\begin{cases}
(n-|P|)! & P\text{ a matching},\\[0pt]
0 & \text{otherwise}.
\end{cases}
```

This defines one linear functional on all functions of the board. Indeed monomials evaluated at supports are the inclusion matrix $`1_{P\subseteq Q}`$ with unit diagonal when both indices are ordered by size. Thus pointwise equality suffices, and $`L(1)=n!`$. A function vanishing on all partial matchings has zero coefficients on matching monomials, by induction over their size. It is killed by $L$. In particular, both kinds of collision and all their refinements contribute zero.

Write $`E_i`$ for the indicator of an empty row $i$. On partial matchings it equals $`1-\sum_{j=1}^n x_{ij}`$. Take a monomial off that row. If it specifies a matching of size $`k\lt n`$, exactly $`n-k`$ columns remain available in row $i$. Thus

```math
L(E_i X_P)=(n-k)!-(n-k)(n-k-1)!=0.
```

For a matching of size $n$ the value is one. All other cases give zero, including a required mark inside the empty row. This calculation uses no probability distribution on complete injections from rows to columns.

## Signed refinements give an exact injection count

For a mask labeled by $`E_i`$ let $P$ be its positive cells and $Z$ the forbidden cells outside row $i$. Put $`A=P\cup Z`$, so $`|A|=d_W-n`$. Let $`J(P,A)`$ count matchings $Q$ of size $n$ with $`P\subseteq Q\subseteq A`$. Every such $Q$ specifies an injection from the columns to the rows. Expanding only the forbidden factors gives

```math
L(W)=\sum_{T\subseteq Z}(-1)^{|T|} L(E_i X_{P\cup T})
     =(-1)^{n-|P|} J(P,A). \qquad (1)
```

Use zero for a nonmatching $P$ before forming the last expression. Each surviving choice has the same sign and corresponds to exactly one $Q$. This works for extra complete empty rows as well. If a collision is also present the count is zero. Since the left side depends only on the mask, every admissible assignment of its label works.

Applying $L$ to the identity and taking absolute values gives

```math
n!\le\sum_{W\ \mathrm{empty\ row}} |c_W|\,J(P,A). \qquad (2)
```

Let $`a_j`$ count cells of $A$ in column $j$. Dropping the positive requirements and row distinctness bounds $`J(P,A)`$ by $`\prod_j a_j`$. AM–GM gives the first requested result

```math
n!\le\sum_{W\ \mathrm{empty\ row}} |c_W|
      \left(\frac{d_W-n}{n}\right)^n. \qquad (3)
```

In particular at least one such term occurs. No coefficient symmetry, integrality or sign assumption entered.

## A stronger use of the same count at twice as many rows

Take $`m=2n`$. Remove the obligation to include $P$ but keep distinct rows. Keep all $`2n`$ row positions, including row $i$ which is unavailable to the first $n$ columns. Adjoin $n$ formal places each allowed any row, just for counting. There are exactly $`n!\,J(\varnothing,A)`$ bijections of the $`2n`$ places to rows that respect these choices. Each original injection leaves $n$ rows to order. This introduces no new board variables or identity terms.

Here is a direct geometric mean proof of the count needed for these bijections. Suppose each place $j$ has $`b_j`$ allowed rows, and there is at least one valid bijection. For a fixed order of the places, assign a valid bijection the product of reciprocals of the numbers of available allowed rows at its successive positions. The sum of these weights is at most one. At each prefix its weight can be divided equally among the available next choices, with dead prefixes contributing nothing at full length.

Fix a valid bijection and vary the order uniformly. Among the $`b_j`$ places assigned the allowed rows of $j$, the rank of $j$ is uniform. Its available count therefore runs uniformly from one to $`b_j`$. The geometric mean of the weight over orders is $`\prod_j (b_j!)^{-1/b_j}`$, independently of the bijection. By AM–GM its arithmetic mean is at least that value. Sum over valid bijections and compare with one. This proves the permanent bound directly, without assuming independence of the ranks.

The added places each have size $`2n`$. Dividing by the $`n!`$ orderings gives

```math
J(P,A)\le J(\varnothing,A)
\le\sqrt{\binom{2n}{n}}\prod_{j=1}^n (a_j!)^{1/a_j}
\le 2^n\prod_{j=1}^n (a_j!)^{1/a_j}. \qquad (4)
```

If any $`a_j=0`$ take the bound to be zero before taking roots. The last inequality uses the sum of all binomial coefficients.

## Uniform constants, including narrow columns

For every integer $`a\ge1`$, integration and the lower trapezoid sum for the concave logarithm give

```math
a\log a-a+1\le\log(a!)\le a\log a-a+1+\tfrac12\log a.
```

For the left inequality use right endpoints on each unit interval starting at one. For the right inequality the trapezoid sum differs from $`\log(a!)`$ by $`\tfrac12\log a`$. Both inequalities hold at one. Write $`v=1+\tfrac12\log a\le\sqrt a`$ by the tangent inequality applied to $`\sqrt a`$. For $`0\le y\le1`$ the exponential series gives $`\exp y\le1+y+(e-2)y^2`$. Thus

```math
e\,(a!)^{1/a}\le a\exp(v/a)
\le a+v+(e-2)v^2/a\le a+\tfrac12\log a+e-1 .
```

No assumption that every column has size of order $n$ is needed. Put $`b=\tfrac12\log(2n)+e-1`$. By (4) and AM–GM,

```math
J(P,A)\le\left[\frac{2}{e}\left(\frac{d_W-n}{n}+b\right)\right]^n.
```

Combining with (2), $`d_W\le D`$ and $`n!\ge(n/e)^n`$ gives

```math
D\ge n+\frac{n^2}{2 M^{1/n}}-nb . \qquad (5)
```

In particular, for any family with $`M\le C n^k`$ eventually, with fixed $`C\ge1`$ and $`k\ge0`$, use $`M^{-1/n}\ge1-(\log C+k\log n)/n`$ to obtain

```math
D\ge\frac{n^2}{2}-\frac{k+1}{2}\,n\log n
    -\left(e-2+\frac{\log(2C)}{2}\right)n . \qquad (6)
```

A fixed polynomial bound in the board area also has the stipulated form at $`m=2n`$. The multiplicative constant in the asymptotic loss can depend on the mass bound. There is no uniformity requirement on how the lists are produced.

## Dependency check

Both estimates use (2). Equation (3) relaxes row distinctness and by itself yields only $`D\ge n+n(n!/M)^{1/n}`$, with leading coefficient $`1/e`$ at polynomial mass. For a numerical control, one empty-row entry of absolute weight one and $`n\lceil2n/5\rceil`$ extra fixed cells meets (3) for all sufficiently large $n$. There is room for these cells and $`(n!)^{1/n}/n\to1/e\lt2/5`$ by the displayed integral estimates. Its leading degree coefficient is $`2/5\lt1/2`$. This tests the numerical inequality alone. Such a single entry cannot be a pointwise identity. The stronger result uses the injection constraint in (2) through (4), and in this derivation needs no invocation of (3).

## Exhaustive adverse tests

For replay, `python3 -B masks.py` uses only the standard library. It determines signed weights on partial matching boards by solving the moment equations from largest size down. Given $k$ fixed nonconflicting marks, the number of extensions by $j$ marks is $`\binom{m-k}{j}\binom{n-k}{j}j!`$. Equivalently, by inclusion-exclusion the weight on a particular matching board of size $k$ is

```math
\sum_{j=0}^{n-k}(-1)^j\binom{m-k}{j}\binom{n-k}{j}j!(n-k-j)!
=(-1)^{n-k}(n-k)!\binom{m-k-1}{n-k}.
```

The last equality follows by Pascal's identity and telescoping. All other boards have weight zero. The program independently sums these weights over every completion of each legal mask and compares with (1) for every possible empty-row label. It checks zero on every mask admitting either collision, including overlap with empty-row labels.

On four rows and two columns the weights for zero, one and two marks are $`6,-2,1`$. Of 6,561 masks, 5,616 are legal, 3,672 have multiple labels and 1,362 admit both an empty row and a collision. There are 2,916 empty-row label incidences and 11,664 collision label incidences. Among 175 fully fixed boards with an empty row, exactly 21 carry nonzero weight. The table fixes row zero empty and uses zero-based cell coordinates.

| Additional ones | Additional zeros | Signed value |
|---|---|---:|
| None | None | 0 |
| None | $`(1,0),(2,0)`$ | 0 |
| None | $`(1,0),(2,1)`$ | 1 |
| None | $`(1,0),(1,1)`$ | 0 |
| $`(1,0)`$ | $`(2,1)`$ | −1 |
| $`(1,0),(2,1)`$ | None | 1 |
| $`(1,0),(1,1)`$ | None | 0 |
| $`(1,0),(2,0)`$ | None | 0 |

The other exhaustive mask sizes are $`2\times1`$, $`3\times1`$, $`3\times2`$ and $`4\times3`$. The last has 531,441 masks, of which 473,600 are legal. On $`2n\times n`$ for $`n=1,2,3`$ the program also checks every possible support outside one designated empty row by clearing the powers in (4) to compare integers. At six rows and three columns these are 32,768 supports, of which 3,562 permit no injection. The tests check finite counts. The proofs above give the general inequalities.
