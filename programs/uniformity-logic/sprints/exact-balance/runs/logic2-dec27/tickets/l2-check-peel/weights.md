# Recovering the choice weights without seeing the components

This checks the representative calculation in [Sections 2 and 4 of the pinned count](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md#2-choosing-relations-without-testing-equality-of-distant-names). The palette here is auxiliary. It must be independent of the vertex colours that appear in the requested histogram.

## Why the extraction works

Fix an oriented pairing, the two signed lists and all surviving choices except the auxiliary colours. The conflict components needing representatives have sizes $`s_1,\ldots,s_h`$ between one and the constant $b$. Suppose there are $r$ representative marks. Every required component has at least one, so $`r\ge h`$. The full weight in the auxiliary variables has the form

```math
Y^r\prod_{j=1}^h p_{s_j},\qquad
p_i=\sum_{a=1}^b X_a^i.
```

Each component independently chooses one of the $b$ colours and contributes one occurrence of its variable for each tag in that component. This grouping is legitimate even if the decorated block types and compatibility tests distinguish the colours. For fixed pairing and fixed other choices, each legal assignment of these colours induces exactly one set of bounded trees. The colour equality check uses precisely the conflict edges. No other acceptance test depends on their values. One groups completed objects here, before looking at their population vectors.

The parent's coefficient recovery is valid. The Jacobian of $`p_1,\ldots,p_b`$ has entries $`i X_a^{i-1}`$. Its determinant is, up to sign, $`b!`$ times a Vandermonde product, a nonzero polynomial. A nonconstant relation of least degree would give a strictly smaller nonzero relation by differentiation and inversion over the rational function field. This proves independence over the rationals. Thus products of these power sums have unique coefficients. Recover them separately at each power of $Y$ and each remaining output index.

For a factor with $`m_i`$ components of size $i$, keep it precisely when $`r=\sum_i m_i`$. This deletes every overmarked case, even if some overmarked choices already failed a structural check. The surviving choices mark exactly one tag per required component. After pivot averaging, each such choice must contribute the same base weight, since the signed lists still control the histogram and the order factors have been cancelled. Multiplying by $`\prod_i i^{-m_i}`$ divides by exactly the number of choices. This includes no required components, with factor one.

## Independent check by specialization

I checked this operation another way. Substitute $`p_i=z/i`$ for $`1\le i\le b`$. In the coefficient of $`Y^r`$ take the coefficient of $`z^r`$, then sum over $r$. Each completed object contributes $`z^h/\prod_j s_j`$ apart from its other weights. This immediately gives both the test and the reciprocal factor.

Here is an explicit way to apply the substitution directly to ordinary monomials. It needs no component boundaries. Work over $`\mathbb Q[z]`$ and set $`e_0=1`$. For $`1\le j\le b`$ form

```math
j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}p_i .
```

Take the $b$ roots, with multiplicity, of the formal polynomial with coefficients $`1,-e_1,e_2,\ldots,(-1)^b e_b`$ in descending order. Such roots exist in an algebraic closure of $`\mathbb Q(z)`$. The elementary symmetric functions of these roots are the $`e_j`$. The displayed identities follow by comparing coefficients in the logarithmic derivative of $`\prod_a(1+X_a t)`$, so the roots have exactly the prescribed first $b$ power sums. For higher powers, the equation of each root gives

```math
p_m=\sum_{j=1}^b(-1)^{j-1}e_j p_{m-j}\qquad (m\gt b).
```

No roots need to be computed. For a tuple $`\lambda`$ of positive exponents let $`D(\lambda)`$ sum the monomials placing its entries at distinct colour indices, in order. Set $`D(())=1`$. Separating collisions of the first index with the remaining ones gives

```math
D(a,\lambda)=p_aD(\lambda)-\sum_{j=1}^{|\lambda|}D(\lambda+a\mathbf e_j),
```

where $`\mathbf e_j`$ is a coordinate vector. A monomial orbit under coordinate permutation has sum $`D(\lambda)/\prod_t c_t!`$, where $`c_t`$ counts entries equal to $t$. This correction counts repeated exponents, including the case where several conflict components have the same size. The input polynomial is symmetric by the independent palette argument, so use the coefficient of one sorted ordinary monomial per orbit. This accounts even for powers larger than $b$ from coincident colours.

With total degree $N$ linear in the number of vertices, only powers through $N$ occur. The tuple recursion has depth at most $b$. The $`e_j`$ are fixed rational polynomials, and the higher power recurrence increases degree by at most the index increment. More explicitly, $`\deg e_j\le j`$ gives $`\deg p_m\le m`$ by induction. A common multiple of the denominators of the initial polynomials raised to $`O(N+1)`$ clears all denominators. After clearing, the sums of absolute coefficients grow at most exponentially in $`N+1`$ by the fixed linear recurrence. Tuple products have bounded arity. Thus this independent extraction also uses polynomial bit time for fixed $b$.

## Reproduction

Run `python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-peel/palette.py`. The [test](palette.py) generates signed rational contributions for every allowed component size partition at fixed total degree, retaining all single-mark choices and omitting some excess choices independently of colour. It sums into ordinary colour exponents and a mark count, forgets the component partition, and uses the specialization above.

All 40 tests passed for $`1\le b\le4`$ and degrees zero through nine. The largest input had 1,396 indexed entries. This is an algebraic test of the extraction. Its hypotheses about closure, component size, choice coverage and independence of auxiliary colours require the graph argument.
