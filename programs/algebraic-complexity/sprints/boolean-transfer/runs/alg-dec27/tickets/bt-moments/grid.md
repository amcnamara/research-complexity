# Linear excess fails on sparse grids for every growing local cap in the band model

**GRID · formal · candidate.** This closes the growing-cap question in [bt-bands](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/return.md) for the stated all-input class of products, including mixed orientations and arbitrary overlapping dependence within bands. The argument uses the sparse promise to constrain individual coefficients.

## Statement

On the nearest-neighbor square grid of side $r$ let $`d=r^2`$ and give each edge an alphabet of size $`Q\ge2`$. The original range was $`Q=q+2`$ with $`\log_2 q\ge d^3`$. The lower bound here also works with $Q$ growing arbitrarily slowly. There is one Boolean bit $`X_{v,u}`$ per vertex $v$ and tuple $u$ of labels on its incident edges. Write $Z$ for the parity of compatible choices of one enabled tuple at each vertex. Formally it sums the product of the corresponding table bits over all edge labellings.

Consider a binary arithmetic DAG over $`\mathbb F_2`$, allowing affine leaves and sharing. Suppose its output has total degree $`D=d+h`$ after formal cancellation, without a bound on intermediate degrees. The argument also applies with $D$ the degree after Boolean reduction. Let $P$ be its function on the cube. Require the following two properties.

1. **Agreement.** On every input with at most $k$ enabled tuples per vertex, including blank tables, $`P=Z`$.
2. **All-input representation.** On every Boolean input the function is of the form

```math
 P(X)=\bigoplus_\nu \lambda_\nu\left(\prod_j f_{\nu j}(X)\right),
 \qquad R=\sum_\nu [F_\nu:\mathbb F_2].
 \qquad (17)
```

Here each $`F_\nu`$ is a finite extension, $`\lambda_\nu`$ is binary linear, and each factor has values in that extension. Its input tables lie in at most $`L+1`$ consecutive rows or at most $`L+1`$ consecutive columns. Span $`L\ge1`$ may vary with $r$ in the finite bound. There is no restriction on factor complexity, number of uses of a table, dependence on one shared table, or choice of orientation among factors of a single product.

For fixed $L$, $`R\le (dQ)^{O(1)}`$ and $`k\to\infty`$ with $`k\lt Q`$, we obtain

```math
 h=\Omega_L\left(d\,\frac{\log k}{\log\log k}\right).
 \qquad (18)
```

At $`h=O(d)`$, in fact $`R\ge Q^{\Omega_L(d)}`$. For $`k\ge Q`$ a direct evaluation below already forces this dimension at every degree. Thus no unbounded choice of local cap can work at linear excess and polynomial total dimension for fixed span. For a nonmonotone unbounded sequence apply the conclusion along a subsequence tending to infinity. In the original large-alphabet range the [earlier fixed-cap construction](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/circuit.md) supplies polynomial size and dimension with linear excess for each bounded cap. The distinction concerns per-vertex caps. Bounded **total** weight has a different [upper bound](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/allpaths.md#total-weight-by-differences-of-local-caps).

## Separated paths, both orientations

Take $m$ vertex-disjoint simple paths of length at least two such that no allowed band meets both a start and an end, even of different paths. With only horizontal bands we can use vertical segments of length $`L+1`$ edges starting in rows $`0,2(L+1),4(L+1),\ldots`$ within complete periods, in each column. This gives $`r\lfloor r/(2(L+1))\rfloor`$ paths. Transpose for only vertical bands.

For the full mixed model, use [the earlier placement](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#one-test-for-all-band-positions). In each complete tile of side $`4(L+1)`$ place a path for $`0\le i\le L`$ from $`(0,i)`$ down to $`(3L-i,i)`$ and then right to $`(3L-i,3L)`$, in local coordinates. Earlier paths turn lower and farther left, so they are disjoint. The start and end ranges in each coordinate differ by at least $`2L`$ within a period and at least $`4(L+1)-3L`$ across periods. Thus both orientations are separated. The count is

```math
 m=(L+1)\left\lfloor\frac r{4(L+1)}\right\rfloor^2 .
 \qquad (19)
```

Assume $`m\ge1`$. Let $I$ be the internal vertices of the paths and $`p=|I|`$, so $`m\le p\le d-2m`$. These $p$ vertices will be **independent seams**. In particular we pay for the extra vertices.

Index rows and columns by $`a,c\in[Q]^m`$. At the terminals allow only the respective path labels $`a_i,c_i`$. Keep at each internal vertex $v$ the $Q$ equal-label tuples on its two path edges as independent bits $`x_{v,u}`$. Use a fixed default on every other edge. At each vertex $`v\notin I`$, including unused vertices, multiply the unique prescribed tuple by its own bit $`y_v`$. Then the true grid polynomial becomes

```math
 Z_{a,c}(x,y)=[a=c]
 \left(\prod_{v\notin I}y_v\right)
 \prod_i\prod_{v\text{ internal to path }i}x_{v,a_i}.
 \qquad (20)
```

The equality on path edges forces the unique possible labelling. This step is a restriction of the actual grid.

## Individual moments recover the diagonal

Reduce positive powers in each restricted output to first powers, obtaining a squarefree polynomial of degree at most $D$. For **every** monomial involving at most $k$ bits of each table, the coefficient is the XOR of the values on the subsets of that support. This follows by counting the appearances of each smaller support. All these values, including those with blanks, are promised. Hence these coefficients agree separately with (20). A diagonal monomial gives $`D\ge d`$.

Apply the following linear operations to the restricted output.

* Sum over the $`2^d`$ masks that independently leave each whole vertex table alone or set it to zero. This retains precisely monomials involving all vertices. Set the exterior bits to one. Every remaining monomial uses a nonempty support $`S_v`$ at every internal vertex and satisfies
```math
 \sum_{v\in I} (|S_v|-1)\le D-d=h .
 \qquad (21)
```
* Use a rule of the form (1) from [the moment problem](interpolation.md#moment-problem) on all $p$ independent seams at this excess. Any monomial with a support above $k$ has zero moment. All other coefficients already agree with (20), whose only nonzero entries use singleton supports in every seam. These have moment one.

This gives the identity of size $`Q^m`$. It is legitimate to use the whole output degree after cancellation, since both operations are applied to that output. The only role of agreement is the subset argument **before** applying the rule. Many settings used by the rule can be outside the promise.

One can alternatively tie together all internal tables on a path after masking, using union of the supports after Boolean reduction. A support above $k$ still has union above $k$, but the excess budget for $m$ seams can then be as large as $`h+p-m`$. Distinct singleton labels at two internal vertices already illustrate the extra unit. The independent-seam version (21) retains the original budget and needs no such adjustment.

## Rank charge

For one fixed setting and one blanking mask, every factor in (17) depends on at most one of the two terminal vectors. Thus a product equals $`U(a)V(c)`$ over its extension. Expand $U$ in a binary basis and absorb each basis element into the projected right factor. This bounds its binary rank by the extension degree. The entire matrix at this setting has rank at most $R$. The settings and masks are common to all terminal pairs. Rank subadditivity gives the finite bound

```math
 Q^m\le 2^d R T .
 \qquad (22)
```

For $`k\ge Q`$, simply enable all retained bits. This is promised and (20) already gives the identity, so $`Q^m\le R`$ directly.

For $`k\lt Q`$ take $b$ as in [the branching rule (15)](branching.md#exponent) and use (14) with $`t=b`$ and $p$ in place of the seam count. Equations (21)–(22) give

```math
 m\le \log_Q R+d\log_Q2+
 \left\lfloor h/b\right\rfloor
 \left(2+\log_Q(2pb)+3b\log_Q2\right).
 \qquad (23)
```

This displays the losses for growing span via (19) and for extra vertices via $p$. For fixed span, $`m=\Omega_L(d)`$. In the original large-alphabet range $`d\log_Q2=o(1)`$, and for $`k\to\infty`$ the bracket tends to two while $`b\sim\log k/\log\log k`$. For smaller alphabets use the sharper count below. The independent [moving-gap estimate](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#forcing-a-gap-for-every-choice-of-high-filters) of order $kr$ may be stronger at larger caps. Both apply. A general arithmetic circuit need not have a small representation (17). In particular an unrestricted circuit on the pinned paths can directly compare the two terminals of each path. The argument establishes a cost for **every** output obeying the all-input band hypothesis, without giving a lower bound for arbitrary Boolean circuits.

## Removing the large-alphabet hypothesis in the lower bound

For the prefix rule at depth $b$ put $`J=\lfloor h/b\rfloor`$, $`N=pbQ`$ and $`U=8^b Q`$. These bound the number of selected prefixes, available prefixes and choices per selected prefix respectively. In (10) it is **unordered** sets of nodes that are counted. Use the binomial generating function at $`1/z`$, with $`z=bQ`$. Since $`zU\ge1`$,

```math
 T\le\sum_{j\le J}\binom Nj U^j
   \le (zU)^J \sum_{j=0}^N\binom Nj z^{-j}
   \le (b\,8^b Q^2)^J \exp(p).
 \qquad (24)
```

This absorbs the seam count into a single exponential in $p$ even when $J$ is much smaller than $p$. It also holds for $`J=0`$, when the exact support is one. In the moment question itself take $`p=m`$. For arbitrary $`Q\to\infty`$, $`k\to\infty`$ and $`h=O(m)`$ it gives $`T=Q^{o(m)}`$, using the dense setting directly when $`k\ge Q`$.

For the grid combine (22) and (24) to obtain

```math
 m\le \log_Q R + d\log_Q2 + p\log_Q\mathrm e
       + \lfloor h/b\rfloor \left(2+\log_Q b+3b\log_Q2\right).
 \qquad (25)
```

Here $`\mathrm e=\exp(1)`$. For $`k\lt Q`$ tending to infinity, $`b\log b\le\log k\lt\log Q`$ implies $`b/\log Q=o(1)`$. One can also impose $`b^2\le\log_2 Q`$ by choosing a slower growth for $b$, but it is unnecessary. The bracket in (25) is $`2+o(1)`$. At fixed span the two mask and counting terms are $`o(d)`$ and $`\log_Q R=o(d)`$ when $R$ is polynomial in $dQ$. In particular

```math
 h\ge (1/2-o(1))\,b m .
 \qquad (26)
```

This proves (18) without comparing the speed of alphabet growth to the side. Equivalently, at linear excess the finite rank charge forces $`R\ge Q^{m-o(d)}`$ for every such growing alphabet and cap. The alternative $`k\ge Q`$ already gives the direct estimate. These deductions concern only lower bounds. The size estimates for earlier upper constructions relying on enumeration of exponentially many layouts or cap vectors have not been changed.
