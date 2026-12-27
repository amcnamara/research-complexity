# Matching the two copies of a sparse table

**GRID · formal · direct construction.** Keep the [earlier grid and strip conventions](https://github.com/amcnamara/research-complexity/blob/9ef75adcdb7945b5d330f9afded7ff617e97d1de/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/threshold.md). Let $G$ be the nearest-neighbor square grid of side $`r\ge 2`$, let $`d=r^2`$ and take $`Q=q+2`$ edge labels with $`\log_2 q\ge d^3`$. The construction also works with $`Q=q`$. Each vertex $v$ has a table $`X_v`$ indexed by the $`n_v=Q^{\deg(v)}`$ tuples on its incident edges $`E(v)`$. For $`N=\sum_v n_v`$ input bits the target over $`\mathbb F_2`$ is

```math
 Z(X)=\sum_{\alpha\in [Q]^{E(G)}} \prod_v X_{v,\alpha|_{E(v)}} .
```

We require exact parity on every input having at most $k$ ones **per table**, blanks included. Take $`1\le k\le Q^4`$ without loss for positive sparsity. Zero sparsity gives the zero function. Count binary arithmetic gates with free constants, affine leaves and DAG reuse. Degree means the total degree of the formal output after cancellation. No intermediate cap is needed.

## Construction and cost

Use $`a=\lceil (r-1)/L\rceil`$ horizontal strips for an integer $`L\ge1`$. Divide the vertical steps into consecutive intervals of length $L$ except possibly a shorter final interval. A strip contains both end rows of its interval. Each vertical edge belongs to its own interval. Give each horizontal edge to just one strip containing it. There are $`s=r(a-1)\le d/L`$ shared vertices. Put $`\ell=\lceil\log_2(Q^4)\rceil`$. There is an unconditional circuit of degree and size bounded by

```math
 \begin{aligned}
 D &\le d+ks, \\[0pt]
 S &\le O\!\left(\ell^3 d
      \left(kQ^8+k^2Q^4+k^s(Q^4+Q^{3L+2})\right)\right).
 \end{aligned}
 \qquad (1)
```

For every fixed positive $k$ and every $`\epsilon\gt0`$ take $`L\ge k/\epsilon`$ constant. This gives $`D\le(1+\epsilon)d`$ and polynomial size in $N$, since $`s\log_2 k=O(d)`$ and $`\log_2 q\ge d^3`$. Even for growing $k$, a fixed $L$ still gives polynomial size if $`s\log_2 k=O(\log Q)`$. The excess paid in (1) grows with $k$.

Work temporarily in the field $`F=\mathbb F_{2^\ell}`$. At a shared vertex, enumerate its full tuples and assign them distinct constants $`a_i\in F`$. Write $`x_i=X_{v,i}`$. For each tuple $j$ form the following truncated product in a formal argument $T$. The brackets keep terms of total degree at most $`k-1`$ in the table variables.

```math
 C_j(T)=
 \left[\prod_{e\ne j}\left(1+x_e\frac{T-a_j}{a_j-a_e}\right)\right]_{\le k-1}
 =\sum_{h=0}^{k-1} c_{jh}(x) T^h .
 \qquad (2)
```

Only inverses of nonzero **constants** occur. Whenever $`x_j=1`$ on the promise, at most $`k-1`$ other factors can contribute nonconstant terms. The evaluated product is the Lagrange cardinal polynomial at $`a_j`$ for just the enabled tuples. Its value at $`a_j`$ is one, and if a different $i$ is enabled then the factor $`e=i`$ vanishes at $`T=a_i`$. Consequently

```math
 \sum_{h=0}^{k-1} (x_i a_i^h)\,(x_j c_{jh}(x))
   = x_i\,{\bf 1}_{i=j}
 \quad\text{on the promise}.
 \qquad (3)
```

Here $`a_i^0=1`$ also at zero. The left and right vectors in each summand have degrees at most one and $k$, respectively. Their evaluations depend only on that table, including away from the promise.

Give each shared vertex its own index $h$ and sum over the $`k^s`$ joint index choices. For a fixed choice, use the first vector in (3) as the table in the odd strip and the second in the even strip. Leave private tables unchanged. Within a strip, sum each table over omitted incident labels, retaining its entries on the edges owned by that strip. Compute the strip state sum with these marginals. Multiply the strip values, then add over index choices.

To verify the result, expand the marginals before summing over indices. A shared vertex contributes two full tuples, possibly different, with each copy constrained on its own edges. The independent sums in (3) kill all unequal pairs and keep exactly one copy of the weight on equal pairs. This restores precisely the globally consistent choices, also when a blank makes their number zero. Each product before summing has degree at most $`(d-s)+(k+1)s`$. No use of the promise was made for the degree bound.

For (2), compute the elementary symmetric polynomials of orders zero through $`k-1`$ in $`x_e/(a_j-a_e)`$ for $`e\ne j`$, starting with the constant one at order zero. Appending a variable $z$ changes order $`u\ge1`$ from $`b_u`$ to $`b_u+z b_{u-1}`$ using the old values. Multiply order $u$ by $`(T-a_j)^u`$ and collect coefficients by a fixed linear map. This costs $`O(k n_v+k^2)`$ field operations per $j$. Reuse all the resulting vectors. Marginalization costs $`O(dQ^4)`$ per index choice. Sweeping a strip by columns, enumerate the two boundary assignments of at most $`L+1`$ labels each, and at most $L$ vertical labels between them in the column. Multiply the preceding value by the corresponding table entries and sum for the outgoing boundary. Start and finish with empty boundaries. There are at most $2d$ vertex occurrences across the strips, giving $`O(dQ^{3L+2})`$ field operations per index choice including the products and final sum.

Finally use a binary basis of $F$ containing one. Each coordinate of a sum is a binary sum. A product uses the fixed bilinear multiplication table, at most $`O(\ell^3)`$ binary operations for all coordinates. The coordinate of one is the desired bit by (3). Coordinate extraction is linear, so the same formal degree bound holds for the resulting division-free binary circuit. This is a nonuniform construction. It uses no input-dependent choice of constants, no randomness and no interpolation oracle.

## The parity check that forces matching

With all other labels fixed, keep two vertical choices at a shared vertex, written as pairs of upper and lower labels. Force the neighbors to require $0$ above and $1$ below. Enabling $`(0,0)`$ and $`(1,1)`$ gives no compatible tuple. The two separate strip marginals each accept one, giving product one. In the other direction, require $0$ on both sides and enable $`(0,0)`$ and $`(1,0)`$. There is one compatible tuple and the lower marginal cancels. These errors persist on any positive number of independent columns with all horizontal labels fixed. For the first example there is just one spurious joint choice even with many conflicts. For the second there are $`2^b`$ separate choices against one real choice on $`b\ge1`$ columns. If both neighbors instead allow both labels and the two diagonal tuples are enabled, the real count is $`2^b`$ and the independent count is $`4^b`$. Parity agrees at zero despite the false pairings. Identity (3) handles all three cases before counting parity.
