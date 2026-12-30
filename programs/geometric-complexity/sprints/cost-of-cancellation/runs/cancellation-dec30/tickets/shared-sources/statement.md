# Statement for testing the strict source count

Let $`C_n`$ be the convex hull of the vectors consisting of the single coordinates of binary words on $`n`$ labels and all their unordered pair products. A graph has arbitrary real linear operations and $`G`$ physical binary maxima, with arbitrary depth, fan-out and skips, no randomness and a scalar output. All edges are acyclic. Fix any such graph equal to the support function on all real prices. The statements also concern the homogeneous limit of a real affine graph of finite uniform absolute error on all prices. Count every maximum once in $`G`$.

Choose positive sizes $`t,p,q`$ summing to $`n`$, $`q\ge2`$. Write $`y,x,z`$ for the corresponding selector, left and right bits with specified labels and ordering. Put $`a=tp`$ and $`d=t(q-1)`$. For $`u\in\{0,\ldots,q\}^{t\times p}`$ and positive $`X\in\mathbb R^{p\times q}`$ use the price obtained by expanding

```math
 8pq(1-(\mathbf1^\top y-1)^2)
   + x^\top Xz-y^\top Bx-y^\top Cz,\qquad
 B_{il}=\sum_{j\le u_{il}} X_{lj},\qquad
 C_{ij}=\sum_{l:u_{il}\lt j}X_{lj}.
```

Expand squares using the binary relations. Use a common $`X_0`$ with entries within $`1/32`$ of one. Require for every order that at $`X_0`$ every comparison gap under every formal binary word which vanishes there vanishes identically on its weight patch. Use the actual ternary signs at each price. A resolution keeps the true strict choices and selects either slot of every tie, consistently at every consumer.

For order $`u`$ count in $`Z_u`$ each strict maximum $`j`$ whose scalar output, perturbed additively at all consumers after the maximum, has a nonzero total coefficient at a later tied comparison's slot difference on some resolution. The coefficient sums all signed paths of the resolved graph. It need not be nonzero at the scalar output.

**Claim A.** Each such $`j`$ has a fixed receiving tie with the same nonzero coefficient on every resolution, fixing slot orientations. For every nonempty subset $`F`$ of orders,

```math
                \sum_{u\in F}2^{-|Z_u|}\le 2^a\binom Gd.
```

In particular for $`q=\lfloor n/(\log_2 n)^2\rfloor`$, $`t=\lfloor(n-q)/2\rfloor`$, $`p=n-q-t`$ and any polynomial graph size, all but a $`2^{-a}`$ fraction of the full grid have at least $`(1/4-o(1))n^2\log_2 n`$ such distinct strict labels.

**Claim B.** For these asymptotic sizes let $`g`$ be the unknown minimum exact all-price cost and assume it is polynomial. There is an equivalent graph of cost $`O(g)`$, a family of orders of log size at least $`a\log_2(q+1)-O(n\log n)`$ and a common generic $`X_0`$ such that the following holds. At all but a $`2^{-a}`$ fraction of this family, use the same order and matrix on all $`n!`$ permutations of the ordered labels. A common set of at least $`(1/4-o(1))n^2\log_2 n`$ physical labels is strict on every copy and has the property of A with the same respective receiver and coefficient on every copy. All gradients on incident open regions are genuine winners with the original pair products. The shared subgraph holding these labels is minimum for agreement on ambient neighborhoods of the family's equal-weight centers on each copy, keeping the interface fixed. Individual slot fixes can have different failing centers. No global minimality of this equivalent graph is asserted.

**Claim C.** Every supplied graph has another equivalent expression of cost at most $`5G+2n-1`$ such that at any price with a zero single coordinate every comparison strict at that price has zero total outgoing coefficient to the scalar on every full-dimensional open incident continuation. The choices resolve each open cell's persistent ties arbitrarily, respecting shared uses. In this expression one physical counterpart of every old comparison can simultaneously preserve the failure of any individual old slot fix on neighborhoods of each of finitely many specified finite lists of such prices.
