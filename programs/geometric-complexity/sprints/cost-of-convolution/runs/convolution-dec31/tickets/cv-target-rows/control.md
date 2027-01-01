# What separate lifts can pay without any mixed motion

**First adverse test.** On [the supplied binary join](../cv-edge-control/joins.md) at `e4f1c43a39c87f716c5831f360959bda307934ae`, the mixed differences can all be zero at the counting budget. The affine **dependencies** of the target columns on each fixed negative slice then have to pay the full order $`D\log D`$ on almost every tested certificate. An affine section of the target coordinates themselves would contribute zero on those dependencies.

## A count for arbitrary target ties

Use the [exact model](rows.md#exact-model), allowing any target polytope. Fix a list $X$ of target vertices, a list $V$ of negative vertices and a table of positive preimages. Use any prices for which a vertex in $X$ and a vertex in $V$ win on the respective bodies. Let $d$ be the affine dimension of $X$. For a tested price write $Z$ for its tied winners in $X$ and $`k=d-\dim\mathrm{aff}(Z)`$. For any nonnegative integer $j$,

```math
 \#\{Z:\ \text{some certificate support } I
              \text{ has } r_{G(X,V)}(I)+k\le j\}
                       \ \le\ B(b,j)=\sum_{i=0}^j\binom bi .        \qquad (8)
```

Indeed let $`M_I`$ be the row differences on the space $L$ spanned by within-slice target differences. These rows vanish on the differences over $Z$ at any winning $`q_*\in V`$ because their coefficients in the certificate are strictly positive. Their kernel in $L$ therefore projects onto at least $`d-k`$ dimensions. The kernel of projection in $L$ is $`G(X,V)`$. By rank-nullity, or the [two-map identity](../cv-micro/ranks.md#rank-on-each-certificate),

```math
            \mathrm{rank}(M_I|_L)\le k+r_{G(X,V)}(I).
```

Reduce the nonnegative combination giving the supporting slack **on differences in $L$** to a nonnegative combination on independent rows from $I$. If the used restricted rows are dependent, subtract a multiple of a dependence, choosing its sign to have a positive entry and stopping at the first zero coefficient. This preserves the combination on $L$ and decreases support. The final set $J$ has at most $j$ indices.

The set $J$ alone determines $Z$ by the test

```math
          x\in Z\quad\Longleftrightarrow\quad
       \exists q\in V\ \ \forall i\in J,\quad s_i(z(x,q))=0 .
```

The forward implication uses $`q_*`$. For the converse fix any $`x_*\in Z`$. At the given $q$ the reduced combination evaluated at $`z(x,q)`$ minus its value at $`z(x_*,q)`$ is the target deficit, since the difference belongs to $L$. If every selected row vanishes at the former, nonnegativity makes the difference nonpositive. This forces zero deficit. No witness $q$, anchor, real coefficients or choice of maximizing prices has to be encoded with $J$. The empty subset selects the whole list. Counting the possible index sets gives (8). The reduced combination need only agree on the stated differences.

## The supplied control and the costs

Write $`D=6m-1+r`$, $`0\le r\le5`$. The supplied binary target is the join of three cardinality indicating polytopes $`H_m`$ and $r$ vertices in its full-dimensional coordinates. A block has vertices $`(\mathbf1_S,e_{|S|})`$. For any prescribed edge choose an untouched block as in [the common-price test](../cv-edge-control/joins.md#the-same-pair-at-every-edge). Its order price is $`m+1-2i`$ at position $i$ and $`-j(m-j)`$ on size $j$. The first $j$ bit values sum to $`j(m-j)`$. The tight sets are precisely the prefixes. On the joining face the ties are the join of the edge with the prefix simplex. Already $`m!/2`$ distinct target ties suffice here. On the open wall with the extra penalty the target winner set is constant, so this argument uses the closed wall. The target tie itself has dimension $`m+2`$ in the varying version. The bounded ambient losses of at most 24 in the supplied calculation concern the two visible summands.

Use the supplied [row accounting](../cv-edge-control/joins.md#total-price-and-the-minimum). For $s$ comparators the target lift costs $`c=3(2s+m+1)+r`$ inequalities, the negative lift $`a\le6s+6m+10+2r`$. The positive product costs $`b\le c+a`$. Thus the total is at most $`18s+15m+23+5r`$ with $`s=O(m\log m)`$. This includes the repeated negative lift. The external size inputs are [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [Ajtai–Komlós–Szemerédi, Combinatorica 3, abstract](https://link.springer.com/article/10.1007/BF02579338). The cardinality-indicating variant is the supplied reverse-comparison argument with the sizes carried along. We use its given bounded product presentation, independently of any minimum claim.

For each target vertex take any one preimage $`u_x`$ in its own lift, and for each negative vertex take one $`v_q`$ in its own lift. Then $`z(x,q)=(u_x,v_q)`$ has the required output and every mixed difference is zero. The representation and these choices are common to every price. On the other hand at **any** $`b=O(D\log D)`$ positive lift and **any** fixed preimage table, (8) with $`k\le D`$ and $`j=D+\lfloor\delta D\log D\rfloor`$ shows that almost every one of the distinct target ties forces $`r_G(I)=\Omega(D\log D)`$ for all supporting certificates. Indeed for a sufficiently small positive constant $`\delta`$ the binomial bound from [the rate substitution](rows.md#substitution-and-sampling-convention) is at most $`\sqrt{m!/2}`$. In the product section this rank is entirely on the target-slice dependencies, identically at every $q$. The upper bound $b$ gives the matching order.

Changing columns can introduce mixed variation. For instance append one independent hidden interval to the positive lift and choose its coordinate to be the product of a target indicator and a negative indicator. With two different values of each indicator the alternating coordinate is nonzero, at a cost of two displayed rows. The certificate can ignore these rows. Even in a fixed lift, arbitrary changes of preimages are accommodated by repeating (8) with the new table. Any common added polytope and change of the two lifts preserve (8) with the new costs. For the binary example a product with a separately supplied additional lift of size $f$ on both sides adds at most $`2f`$ rows and still allows a separate choice on the negative body, hence zero mixed differences.

This separates the two charges on a different target. For the actual correlation target the mixed conclusion in [equation (5)](rows.md#the-simultaneous-assertion) uses the two-level slack on the additional tight part. A count of many different target ties alone cannot give that conclusion. No upper bound on the unrestricted correlation cost is inferred here.
