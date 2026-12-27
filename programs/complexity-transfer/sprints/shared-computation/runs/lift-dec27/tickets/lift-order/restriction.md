# Exact threshold for short projections after an arbitrary row restriction

Here is a positive use of **exact** uniformity. It includes a matching limitation on how far one can preserve projections by putting coordinates aside. The threshold measures the damage to projections caused by restricting the rows.

## Statement

Write $`a=\log_2 m`$, $`s=\log_2 n`$, $`m=\lceil s^3\rceil`$ and $`k=\lceil m/a\rceil`$. Fix $`c\ge0`$ and $`0\lt\theta\le1`$. Put $`j=\lfloor\theta s/a\rfloor`$. Use uniform measure on any set of rows $`A\subseteq[m]^n`$ with the exact named projections through $k$. For a subset $U$ of relative mass at least $`2^{-cm-1}`$, let $`\tau(U)`$ be the minimum number of coordinates to put aside so that every pattern on $`i\le j`$ other coordinates has probability within

```math
(1\pm 1/m)m^{-i}
```

under uniform measure on $U$. The retained rows need not be distinct as words on the remaining positions. Probabilities always count their original multiplicities.

**Claim.** Maximizing over $A$ and $U$ as above gives

```math
\max_{A,U}\tau(U)=n^{\min\{1,(1+2c)\theta\}+o(1)} . \qquad (1)
```

For the lower bound it suffices to require that every such pattern occurs at least once. The examples can be made hard on the full domain and on $U$ separately in the graph sense of [clusters.md](clusters.md). The power one in (1) is a logarithmic asymptotic. It does not by itself give a constant fraction.

In particular, below $`\theta=1/(1+2c)`$, every side of the indicated mass recovers the short projections outside a polynomially smaller set of coordinates. Above that threshold [a larger block construction](linear.md) forces a constant fraction of positions to be set aside. In contrast, even with $`1\pm o(1)`$ relative errors initially, for every fixed positive $c$ one may need to set aside linearly many positions just to restore singleton support. Use one of the long boxes in [the simultaneous-order test](scales.md), of mass $`2^{-o(m)}`$.

For related work on the event of avoiding a collection of disjoint patterns, [Benjamini, Gurel-Gurevich and Peled, Section 4.2, Theorems 11–13](https://arxiv.org/pdf/1201.3261#page=6) analyze balanced binary Tribes. Their comparison uses moments of the number of hits. The construction here needs a lower example with a growing alphabet and a polynomially large expected number of hits. It lifts the moment calculation to **all named individual-letter projections**. The fourth-moment and realization arguments below supply that direction. No priority claim.

## Universal upper estimate

At each order $`1\le i\le j`$ take a maximal disjoint collection of bad coordinate sets, selecting one offending pattern on each. It suffices to discard all coordinates used by these collections. Consider one order, write $L$ for its collection size, $`p=m^{-i}`$ and $`r=2\lfloor k/(2i)\rfloor`$. Let $X$ count selected patterns attained in a random row of $A$. Any $r$ of the indicators are independent, so the centered moment through order $r$ is exactly binomial.

Under $U$ at least half of the patterns err in the same direction. Restrict the collection to that half or more, of size $M$. Still write $X$ for the reduced count. With $`\mu=Mp`$ and $`\delta=1/m`$, Jensen gives

```math
2^{-cm-1}(\delta\mu)^r
\le\mathbb E_A (X-\mu)^r
\le r^{r+1}\max(1,\mu^{r/2}).
```

For the last inequality expand the binomial centered moment in ordered tuples. Each used index occurs at least twice in any nonzero term, and each distinct centered indicator to a power at least two contributes at most $p$ in absolute expectation. With $t$ distinct indices there are at most $`M^t r^r`$ tuples. Sum for $`t\le r/2`$.

Consequently $`L\le m^i 2^{2(cm+1)/r}\mathrm{poly}(m)`$ including the case $`\mu\lt1`$. Uniformly for the orders considered,

```math
\log L\le ia+2cmi/k+o(s)\le(1+2c)\theta s+o(s)
```

when $L$ is nonzero. Rounding $r$ costs $`O((cm+1)i^2/k^2)=o(s)`$ in this bound. Summing $iL$ costs only a polynomial in $m$ and one can always discard all positions. This proves the upper bound.

## Matching restrictions on disjoint blocks

Take any fixed $`\beta\lt\min(1,(1+2c)\theta)`$ with $`\beta\gt0`$ and $`\beta\ne\theta`$. We will make $`L=\lfloor n^\beta\rfloor`$ disjoint blocks of $j$ positions each, so $`h=Lj=o(n)`$. In $U$ none of their all-zero patterns occurs, indexing the alphabet from zero. At least one position in every block must be discarded. Let $`\beta`$ approach the claimed exponent.

If $`\beta\lt\theta`$, take the whole product and impose these omissions. Their union has probability at most $`Lm^{-j}=o(1)`$, so more than half the rows remain. The suffix stays unrestricted.

Suppose now $`\beta\gt\theta`$. The following argument supplies a probability law on the prefix, uniform through order $k$, under which avoiding all the block patterns has probability at least

```math
2^{-\left((\beta-\theta)/(2\theta)+o(1)\right)m}. \qquad (2)
```

This is enough since $`(\beta-\theta)/(2\theta)\lt c`$. The constraint is independence of the individual letters. Just constructing independent block indicators through order $`\lfloor k/j\rfloor`$ would not verify the needed mixed projections.

## A fourth-moment estimate on symmetric functions of blocks

Use product uniform measure on the prefix in this section. A function has letter degree at most $k$ if it is a linear combination of functions each depending on at most $k$ letters. Similarly define block degree, which is no larger. For any function $P$ invariant under permutations of the $L$ blocks and of block degree at most $k$,

```math
\|P\|_4\le 2^{O(k)}\|P\|_2\qquad\text{if } Lm^{-j}\ge 2k^2. \qquad (3)
```

Here blocks are independent single letters on the alphabet of size $`M=m^j`$. In our application $`L/M=n^{\beta-\theta+o(1)}`$.

Expand in an orthonormal product basis starting with the constant on each block. The part $`P_r`$ involving exactly $r$ blocks has the form

```math
P_r=\sum_{|I|=r} f(X_I),\qquad
\|P_r\|_2^2=\binom Lr\|f\|_2^2
```

for one symmetric kernel $f$ with mean zero in each argument separately. Indeed permutations identify the basis coefficients, and integrating out any used argument kills every term of its component.

In the fourth power any contributing quadruple of sets uses each index at least twice. Write $v$ for the union size, so $`r\le v\le2r`$. The absolute expectation of its product is at most

```math
M^{2r-v}\|f\|_2^4 .
```

To verify this, integrate one index at a time in the absolute product. If it occurs in $d$ factors use Hölder with exponent $d$ and bound each resulting one-variable norm by $`M^{1/2-1/d}`$ times the corresponding second norm. This costs $`M^{d/2-1}`$ and replaces factors by their partial second norms. Iterate over the original incidence sets, allowing factors constant in a remaining index. The sum of the exponents is $`2r-v`$.

For fixed $v$ there are at most $`\binom Lv16^v`$ quadruples by specifying the membership vector of each index. For $`r\ge1`$ divide the resulting bound by $`\binom Lr^2`$. Using $`\binom Lr\ge(L/2)^r/r!`$, the coefficient for $v$ is at most

```math
4^r16^{2r}\frac{(r!)^2}{v!}(M/L)^{2r-v}
\le 4^r16^{2r}(2rM/L)^{2r-v}.
```

The second inequality follows from $`(r!)^2\le(2r)!`$. Sum over $v$ and take fourth roots. The constant part is immediate, and summing over $r$ by the triangle inequality and orthogonality proves (3). In particular for **nonnegative** $P$,

```math
\|P\|_2\le 2^{O(k)}\mathbb E P \qquad (4)
```

by $`\|P\|_2\le\|P\|_1^{1/3}\|P\|_4^{2/3}`$.

## A comparison law with no lower-order terms inside a block

Let $`\psi(0)=1`$ and $`\psi(x)=-1/(m-1)`$ elsewhere. It has zero mean and second moment $`1/(m-1)`$. Form a density relative to uniform

```math
f(X)=\prod_{i=1}^L\left(1-\prod_{a=1}^j\psi(X_{i,a})\right).
```

It is nonnegative with expectation one, and vanishes whenever any block is all zero. Every nonconstant factor in the product expansion has **pure** letter degree $j$. Terms for different sets of blocks are orthogonal. Thus the orthogonal projection onto letter degree at most $k$ has squared norm

```math
\|f_{\le k}\|_2^2=\sum_{r=0}^{\lfloor k/j\rfloor}\binom Lr (m-1)^{-jr}.
```

Its log is at most $`((\beta-\theta)/\theta+o(1))m`$. Indeed $`\log(L/(m-1)^j)=(\beta-\theta+o(1))s`$, while $`k/j=(1+o(1))m/(\theta s)`$. Bounding each binomial coefficient by $`L^r`$ suffices.

For any nonnegative $P$ of letter degree at most $k$ average it over block permutations first, which preserves its expectation both under the uniform law and under $f$. By (4) and Cauchy–Schwarz,

```math
\mathbb E[fP]=\mathbb E[f_{\le k}P]
\le \|f_{\le k}\|_2\, 2^{O(k)} \mathbb E P .
```

Take $`\lambda=(2^{O(k)}\|f_{\le k}\|_2)^{-1}`$ using the actual upper constant in (4). Then the functional $`P\mapsto \mathbb E P-\lambda\mathbb E[fP]`$ is nonnegative on every pointwise nonnegative function in the letter-degree space. It is representable there by nonnegative weights on prefix words. Indeed, the cone spanned by the evaluation vectors is finitely generated and closed. Separation of the functional from that cone would give such a nonnegative $P$ with negative functional. Adding mass $`\lambda`$ of the law with density $f$ gives a probability law agreeing with uniform on the whole degree space. This includes every named pattern through order $k$. Its avoidance probability is at least $`\lambda`$, proving (2) since $`k=o(m)`$.

## Distinct rows and the graph control

It remains to realize those probabilities to sufficient accuracy while retaining **exact** projections. Optimize the avoidance probability subject to the moment conditions. Symmetrize by permuting blocks, permuting positions inside each block and independently relabeling nonzero symbols at every position. The objective and constraints are preserved. A law invariant under these operations is uniform on each orbit conditional on its orbit label.

Under this symmetry it suffices to match probabilities of all-zero patterns of size at most $k$. Inclusion-exclusion then matches every binary zero/nonzero pattern, and nonzero labels are conditionally uniform. An all-zero pattern type is specified by its counts of blocks using each of $`1,\ldots,j`$ positions. Including the empty type, the number of constraints is at most

```math
R=\binom{k+j}j\le(e(k+j)/j)^j=n^{2\theta/3+o(1)} .
```

For each type use the **integer** function counting all placements of that type which are zero, constant on an orbit. Entries are bounded by $`(h+1)^{k+1}`$ and the right-hand sides have common denominator $`m^k`$. Equality for this sum enforces equality per placement by invariance. A maximizing basic feasible solution thus has rational orbit weights with common denominator of log size $`O(R(k\log(h+1)+\log R)+k\log m)=o(n)`$ by the determinant formula. Equivalently use a maximizer of minimal support and an invertible minor on its independent columns.

To convert orbit weights to word weights, all orbit sizes divide the order of the acting group

```math
L!\,(j!)^L\,((m-1)!)^h .
```

Its logarithm is $`O(L\log L+h\log j+hm\log m)=o(n)`$ since $`\beta\lt1`$ is fixed. Replicate prefix labels at the resulting common denominator. Give each label a disjoint translate of the exact hard suffix array from [clusters.md](clusters.md). There are just $`2^{o(n)}`$ labels and the array itself has size $`2^{o(n)}`$, so greedy disjointness holds. This produces a set of distinct rows. The suffix is uniform through $k$ on every label, preserving the mixed projections. Use for $U$ all labels with no all-zero block. Its relative mass satisfies (2). The full table lower bound on a single label follows by the same width-preserving restriction as in the cluster construction. It survives an eighth of erasures on either set by averaging.

The extremum in (1) uses fixed $`\beta`$ approaching the claimed power. No interchange of a uniform error estimate with that limit is needed. The result gives a sharp guarantee for all small coordinate restrictions on any one row side. Neither the exceptional coordinates nor the support of a particular pattern must persist after passing to another vertex. In particular the recovered order is much less than $k$, and this theorem alone does not supply the graph exponent in the question.

## A consequence at every large rectangle

Fix $`0\le c`$ and $`0\lt\theta\lt1/(1+2c)`$. For each such restricted row side $U$ one can put aside a single set of at most $`n^{(1+2c)\theta+o(1)}`$ coordinates, independently of the columns. For **every** nonempty column set $B$ with $`D=-\log_2\nu(B)\le m`$, the following holds for at least a fraction

```math
1-D/m-o(1)
```

of the rows in $U$. On this row, **simultaneously on every request of at most $j$ other coordinates**, the decoded words on $B$ realize every bit pattern. The good rows may depend on $B$. The leading loss is sharp. At a position not set aside, fix $`\lfloor D\rfloor`$ table cells to zero. Even a singleton request then fails on those addresses.

To see the claim, use the upper estimate just proved and [the integral argument](integral.md) on the missing requests of rank at most $j$. Here are the parameter changes. Use that argument with $`D'=\max(D,m/2)`$ for the comparison estimate alone and keep the **actual** divergence bound $D$ for the flags. Use the same $`\alpha,\zeta,p,J`$, halve from rank $j$ and stop when empty. In the short-remainder price calculation use $`r=m/(1+1/m)`$. Since all orders through $j$ are available, charge every remainder at its full price and omit the large-remainder calculation entirely. The total variation bound still holds since $`D'\le m`$. The expectation of the number flagged is at most $`(1+o(1/b^2))D`$, where $`b=\log_2\log_2 m`$. Thus (including $D=0$) there is a cover with at most $`(1+1/(4b^2))D`$ exceptional cells and remaining total price at most $`1/(4b^2)`$.

Any compatible set of $i$ cells off the discarded coordinates is selected by a row with probability at most $`(1+1/m)m^{-i}\le r^{-i}`$ for $`1\le i\le j`$. An incompatible set is never selected. Apply the union bound to the cover of all missing sets to obtain the claimed fraction. There is no union bound over requests or over vertices.

For example, at a fixed exponential graph budget $`2^{c_0 m}`$ with $`0\lt c_0\lt c\lt1`$, visit each vertex once and globally delete either current live side of mass below $`2^{-cm}`$ at loss $`2^{-(c-c_0)m}`$ per player over the whole sweep. Every retained rectangle at its turn has the conclusion above with fraction at least $`1-c-o(1)`$. In the near-uniform long-box example no such conclusion is possible after putting aside a sublinear set of coordinates. At a remaining restricted position fix all accessible cells to zero, using $`o(m)`$ bits. This defeats every row of that cluster.

The use of a different exceptional set at different row sides still costs something. An output bit outside the exceptional set at one vertex may be in it at the next, and the guaranteed request length does not pay for a whole new memory. This is the remaining transfer issue.
