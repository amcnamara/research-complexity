# One execution also forces many ancestor pairs

The [later one-execution test](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` uses combinations of tight gap slopes and counts nonzero coefficients after signed paths have been summed. Its Cauchy matrix example exhibits many pairs in a particular optimal graph. The [matching support here](construction.md) forces the following **together after redesign**.

For every exact graph with $`M=O(D\log D)`$ physical maxima there is one full-dimensional execution incident to a nonzero price with

* $`\Omega(D\log D)`$ distinct labels tied at that price, strict on the execution, each having $`\Omega(D)`$ different earlier labels with nonzero total active path coefficient to its gap, and
* a basis of $`\Omega(D)`$ tight slot-gap slopes, every nonzero combination of which needs $`\Omega(D)`$ raw rows. Each basis label has $`\Omega(D)`$ outside ancestors even counting only paths avoiding the basis internally.

The first assertion gives $`\Omega(D^2\log D)`$ ordered pairs. The second gives $`\Omega(D^2)`$ pairs with the stated internal avoidance. The two sets of destinations need not coincide. For $`M\le D^a`$ with any fixed $a$ the same argument replaces both raw-row and per-destination guarantees by $`\Omega_a(D\ln\ln D/\ln D)`$. All path coefficients here are for slot differences. A coefficient at the final scalar output can cancel.

## A longer list at constant fractional dimension

In the [price-last selection](escape.md) put $`\lambda=1/2`$ and now take $k$ largest even at most $`D/4`$. In its notation $`r-k+1\ge D/4`$. The failure bound for a single space of dimension at most $`D/2`$ is then at most

```math
2^D q^{-D/4} \le \exp\big(-(1/4-o(1))D\ln\ln D\big).
```

Thus the **entire** $k$-dimensional difference span $A$ of the selected product face avoids all spaces on a list of length up to $`\exp(D\ln\ln D/8)`$, except at zero. The branch count is still $`R=bk/2`$.

Normalize the competing graph in topological order using raw input rows $`a_i`$, biases $`\beta_i`$ and hinges

```math
z_i=\left[\beta_i+a_i\cdot w+\sum_{j\lt i}B_{ij}z_j\right]_+.
```

Here $B$ denotes this graph's coefficients. Take all spans of $p$ raw rows. Smaller subsets are covered by extending them, since $`M\ge G`$. At comparable size take $`p=\lfloor D/16\rfloor`$. Then

```math
\ln\binom Mp\le p\ln(eM/p)\le(1/16+o(1))D\ln\ln D.
```

At polynomial size take $`p=\lfloor D\ln\ln D/(16(a+1)\ln D)\rfloor`$, using $`\ln\binom Mp\le p\ln M`$. Either choice fits, even with room for the original list from [the simultaneous test](../scalar-records/simultaneous.md). No nonzero vector in $A$ uses at most $p$ raw rows.

## The two counts on one cell

Use the long branch execution from [the arbitrary graph proof](escape.md#arbitrary-exact-graphs-including-redundant-comparisons). On this open cell write $`\sigma_j=1`$ for a positive gap and zero otherwise, resolving open ties to zero. The slopes $`d_i`$ of the gaps satisfy

```math
d_i=a_i+\sum_{j\lt i} B_{ij}\sigma_j d_j.
```

Every one of the $R$ branching labels has nonzero $`d_i\in A`$. Expand completely. The coefficient on any earlier raw row is the sum over active paths from that label of the products of the displayed multipliers. If fewer than $p$ earlier nonzero rows have nonzero coefficients, the row itself and those earlier rows represent $`d_i`$ with at most $p$ rows. This proves the first count even after all signed cancellations in that expansion.

For clarity, the extra step to obtain a basis is the tight-row argument of [the one-execution test](../scalar-records/execution.md#an-open-cell-contains-all-the-required-ancestors). Every nonzero tight row on this cell lies in $A$ by genericity. Conversely any direction annihilating those rows permits small steps of both signs from the tying price within the closed weak inequalities of the frozen mask. The scalar output is the same vertex form on that closure. Its excess over every other vertex of the exposed face is nonnegative and vanishes at the price. Hence the direction annihilates every difference from that vertex and belongs to $`A^\perp`$. So these tight rows span $A$. Choose a basis indexed by $S$ from them.

For $`i\in S`$ stop the same expansion at every previous basis label. It gives

```math
d_i-\sum_{h\in S,\ h\lt i}C_{ih}d_h
=a_i+\sum_{j\notin S,\ j\lt i}P_{ij}a_j .
```

The left side is in $A$ and nonzero by independence. The right side must therefore have at least $p$ outside labels with nonzero row and nonzero coefficient. By the stopping rule $`P_{ij}`$ sums exactly the paths with no internal basis label. This proves the second count. The same support has an explicit graph of size $G$, so both incidence conclusions coexist with that small physical cost. In particular an argument multiplying destinations by ancestors still needs a bound on how many destinations can use one source.
