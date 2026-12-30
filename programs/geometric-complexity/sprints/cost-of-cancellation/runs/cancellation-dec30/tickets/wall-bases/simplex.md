# How much can the presentation alone force on the actual correlation walls?

**Structural counterexample for a fixed lift at unrestricted size.** Start with the ordinary simplex on $`2^n`$ labels. Its output prices are restricted to scores on binary words from the singles and pair products, so its output polytope is $`C_n`$. Set $`Q=\{0\}`$. For one fixed extension of this simplex, simultaneously on **every** edge $e$ of the output,

```math
 \log_2\kappa_e=\Theta(n^3).
```

With [Baldi and Vershynin, Theorem 1.1](https://arxiv.org/pdf/1803.10868v3#page=4) the sharper value is $`(1/2+o(1))n^3`$. This counts the smallest cover of the pulled-back cone by active bases as in [the section bound](cover.md). Every displayed inequality of the extension is irredundant. Returning to the ordinary simplex gives $`\kappa_e=1`$ on every edge. Both descriptions already pay exponentially for the label list. The example tests a budget-independent upper bound. It leaves the counting-scale question on the full target open.

## Paired coordinates of a simplex

Let $`\lambda`$ be the nonnegative coordinates summing to one. Fix any matching of some of the labels. For a matched pair $a,b$ replace its two nonnegativities by

```math
 \lambda_a\ge\pm y_{ab},\qquad \lambda_b\ge\pm y_{ab}.
```

There is just one real auxiliary coordinate per pair. These are the homogenized sides of a square. Setting the new variables to zero attains the whole simplex. In the affine hyperplane of normalization there is a point with all inequalities strict. For each side of each pair take just its designated coordinate equal to $`|y_{ab}|\gt0`$ with the indicated sign, the partner strictly larger, all other coordinates positive and other auxiliary variables zero, then normalize. For an unpaired row set just its coordinate zero. This proves irredundancy for the large label sets used below. With $`m_0`$ pairs the budget is $`2^n+2m_0\le2^{n+1}`$, all coefficients on these rows being units with signs. The usual vertex table has $`O(D2^n)`$ binary entries for $D=n(n+1)/2$. The extension is of the elementary simplex itself. No method of finding an optimizing word is used.

Fix an edge with endpoint labels $u,v$. In the entire inverse image of that edge only these two labels can carry mass, since all word images are distinct vertices and an edge is a face. Every pair outside them contributes four active rows of rank three. A pair meeting just one endpoint contributes two active rows on the other label, independent. A pair consisting of the endpoints contributes none. Unpaired labels outside the edge contribute one each. These are independent blocks in the sense of a direct sum of spans. Indeed none of the active rows involves either endpoint coordinate. Restricting to the normalization space therefore introduces no new dependence.

Write $`g_i`$ for the price of the winning endpoint minus that of label $i$. For a price in the closed wall, the representation by active rows is a representation of the nonnegative slack $`\sum_i g_i\lambda_i`$, with zero coefficient on every new variable. Its coefficients on the labels outside the edge are uniquely specified even modulo normalization, by the two zero entries at the endpoints. In one four-row block the basis takes three rows. If it takes both rows on $a$ and one on $b$, feasibility is equivalent to $`g_a\ge g_b`$. In fact the coefficient on the single row must be $`g_b`$, leaving the two others $`(g_a+g_b)/2`$ and $`(g_a-g_b)/2`$ in the appropriate order. Doubling $b$ gives the reverse comparison. Equalities are allowed on both sides. The partial pairs introduce no ambiguity since their two coefficients just split one gap equally.

Thus two price points with opposite strict comparisons at any matched pair outside the edge cannot use the same basis. Conversely one basis per ternary sign record on all outside pairs suffices, choosing either side on ties. The number of such records in $D-1$ dimensions is at most $`A(2^{n-1},D-1)`$ by the elementary arrangement estimate of [equation (1)](cover.md). This gives the upper logarithm $`(1/2+o(1))n^3`$. On the ordinary simplex each exterior label instead supplies only one active row and all are independent.

## One matching before the edge is chosen

The key property concerns only relative scores of labels that lose together. We specify disjoint pairs of such labels within fixed two-coordinate slices of the cube.

Let $`h=\lceil\log_2(16\binom n2)\rceil`$. Reserve the first $h$ coordinates as tags. For **each** choice of two positions and two prescribed binary values choose its own $h$-bit tag consistent with any prescriptions on tag positions. This is possible successively since even two prescribed tag bits leave at least $`2^{h-2}\ge4\binom n2`$ choices, the total number of requests. Assume $n$ sufficiently large.

For each request at least $n-h-2$ positions remain outside the tags and prescriptions. Use one flag and $m+1$ cyclic positions where $m=n-h-4$. For each $`x\in\{0,1\}^m`$ take the pair with these data

```math
 (1,(x,0))\,,\qquad (0,\sigma(x,0)),
```

where $`\sigma`$ rotates the cyclic positions by one step. Both words have the prescribed tag and two values and all remaining bits zero. Within a request the pairs are disjoint by the flag and the bijection. Across requests the tags ensure disjointness. Include all these pairs in the one matching.

**Score differences.** On the pairs of any one request, an arbitrary multilinear quadratic $p(x)$, including constant and linear terms, occurs as first score minus second score using just singles and pairs on the flag and cyclic positions. Put the constant on the flag. On the cyclic positions, the coefficient of each monomial in the difference is its score coefficient minus that of its cyclic successor (or predecessor with the opposite rotation convention). In each orbit of singleton or distinct-pair monomials, the image of this difference map consists of exactly the coefficient lists summing to zero, by telescoping and successive partial sums. Each orbit contains a monomial involving the last position. Its source value is zero. Thus the desired coefficients on the first $m$ positions extend to a zero-sum list in each orbit by using a vanishing monomial. This proves the claim.

**Inside each prescribed wall.** If the endpoints differ in at least two positions, use these two after complementing as needed to make their values $(1,0)$ and $(0,1)$. Denote the positions by $s,t$ and the remaining words by $z$. With endpoint tails $a,c$, use the score

```math
 s+t-3[st+s\,d_H(z,a)+t\,d_H(z,c)].
```

This is the [exposed join test](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. The two endpoints alone attain one. All words in the request $s=t=0$ score zero. Prescriptions refer to the corresponding original bit values. If the endpoints differ only at $t$, use a different position $s$ complemented if necessary to be one at both. Their remaining tails are identical, say $a$. Use $`s(1-2d_H(z,a))`$, with the same conclusions.

Add a sufficiently small positive multiple of the requested difference score. Before scaling, equalize its two endpoint values by a correction on $s$ in the first case or $st$ in the second. This preserves the requested score differences since both corrections vanish on the slice. All corrections are linear on correlation coordinates up to constants. Finiteness and the strict gap keep exactly the original edge. In particular the target is fixed throughout this test. No choices of a winning vertex on the wall need to be reconciled.

## Size and dependency

The basis lower bound is now the number of strict sign functions of quadratic polynomials on $`m=n-O(\log n)`$ bits. Distinct such signs correspond to opposite strict gap comparisons somewhere. Even without an external theorem the log count is $`\Omega(m^3)`$. Split the $m$ bits into $`k=\lfloor2m/3\rfloor`$ data bits and $m-k$ binary digits of an integer $z$. Price the data pairs by independent half-integers chosen from $`1/2,3/2,\ldots,2^{m-k}-1/2`$ and subtract $z$. The signs on two-data-bit words determine every threshold, giving at least $`2^{(m-k)\binom k2}`$ patterns. Add a fixed quarter to avoid any zero on other words. This changes no two-bit comparison.

For the leading coefficient use the established external result [Baldi and Vershynin, v3, Theorem 1.1, p. 4](https://arxiv.org/pdf/1803.10868v3#page=4), 23 July 2019, [SIAM Journal on Mathematics of Data Science, 2019](https://doi.org/10.1137/19M1257792). For degree two and large $m$ they bound the binary log of the count below by $`(1-C/\log m)^2m(1+m+\binom m2)`$ for an absolute $C$. The polynomial has no cube zeros. The affine change from signs to bits and multilinear reduction preserve degree at most two and all signs. This proves the sharper claim. I use the published count as an input and have not audited its proof.

**Boundary.** The lower bound concerns actual minimum covers of the fixed, irredundant presentation. Its origin is the extra square variables, removable even without a common summand. There is one projected negative winner. The scalar answer never needs to read the comparisons of losing labels used in this proof. In particular the logarithm of this cover cannot be charged to scalar work by this argument.

[Finite replay](orbits.py) · Run `python3 -B orbits.py`. It checks 3,848 disjoint tag assignments across three sizes, 4,960 transfers of individual singleton or pair monomials for up to 30 free positions and 1,156 choices of square coefficients including zero gaps and ties. These tests concern the linear identities. They do not enumerate threshold functions.
