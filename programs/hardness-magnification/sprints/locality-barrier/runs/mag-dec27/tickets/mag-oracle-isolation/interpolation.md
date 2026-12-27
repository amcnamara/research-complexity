# Exact isolation at zero for one odd weight residue

Take $m$ raw bits and one test of weight modulo an odd integer $`d\ge 3`$. Then the binary isolation degree at zero is exactly
```math
 k=\lfloor m/d\rfloor . \qquad (21)
```
For the lower bound, split off $k$ disjoint sets of size $d$ and toggle their bits together, one switch per set. All $`2^k`$ words preserve the residue. A binary point indicator on this cube has degree $k$, which the affine substitution cannot increase.

For the upper bound let $`e_i`$ be the elementary symmetric polynomial of degree $i$, including $`e_0=1`$. On the words of weight $`dj`$, its value is $`\binom{dj}{i}\bmod 2`$. The evaluation matrix with rows $`0\le j\le k`$ and columns $`0\le i\le k`$ is invertible. Indeed, its rows are the coefficient vectors of
```math
 (1+t)^{dj}=(1+u)^j,\qquad u=(1+t)^d-1,
 \qquad\text{modulo }t^{k+1}.
```
The powers $`1,u,\ldots,u^k`$ form a basis because $u$ has linear coefficient one and zero constant coefficient. Changing to the powers of $`1+u`$ is again a triangular change with unit diagonal. Thus some linear combination of $`e_0,\ldots,e_k`$ is one at weight zero and vanishes at all other multiples of $d$ up to $m$. Its degree is at most $k$.

Consequently for **any** partition reporting these residues the exact price at zero is the sum of the partwise floors, by the product identity or the disjoint switches and product of the isolators. Adding other observations only decreases this price. This sharpens [the earlier example](residues.md#sharpness-of-the-leading-coefficient) from specially chosen lengths to all lengths.

In particular, for the [high-girth two-partition example](../mag-oracle-simultaneous/overlap.md#a-control-for-overlapping-affine-spaces), with or without its $`O(L)`$ extra parities, the zero table itself satisfies
```math
 N/3-O(\sqrt{N(L+1)}+L)\ \le\ I_A(0)\space
 \le\ \sum_{U\text{ on the left}}\lfloor |U|/3\rfloor
 \le N/3 .
```
The lower bound is [the product cancellation bound](residues.md#applying-the-product-bound). For the upper bound it suffices to use a single side. The constant is therefore sharp on the specific example at this positive, independently of the chosen incidence graph. For mixed backgrounds the local zero switches need not apply.

## Relating the two local degrees

More generally on any nonempty subset $F$ of the $m$-cube and at $`x\in F`$, let $i$ be its isolation degree and let $c$ be the least degree of a function supported in $F$ taking value one at $x$, as in [the local condition](entropy.md). Then $`c+i=m`$. The product gives the full point indicator, proving the lower bound. For equality choose a binary functional on $F$ killing all monomials of degree below $i$ and taking value one on that point indicator. This exists by the definition of $i$. Extend its coefficient function by zero to the rest of the cube. Under summation of products it is orthogonal to the degree-below-$i$ space. The orthogonal complement is precisely the space of degree at most $`m-i`$. Indeed every product in the pairing then misses the top degree and sums to zero, and the dimensions add to $`2^m`$ by binomial symmetry. The coefficient function is therefore a witness of the claimed degree. This argument includes $`i=0`$ with the lower-degree space zero.
