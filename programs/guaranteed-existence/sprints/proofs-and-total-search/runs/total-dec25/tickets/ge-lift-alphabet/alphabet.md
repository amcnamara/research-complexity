# The alphabet cost of the rank test

Use [the earlier transfer, (1)–(2)](../ge-lift/transfer.md) at [the completed parent revision](https://github.com/amcnamara/research-complexity/commit/f7ab8a78912dbadd3921825716f27799f513d98a). A label is a falsified clause. Over a field $K$, let $d$ be the least width of a pointwise linear combination of indicators of literal refinements of these falsifiers equal to one. A refinement fixes the falsifying literals and any further consistent literals. The rank count $`\chi_K`$ minimizes the number of rank-one summands of the all-ones matrix with each nonzero support contained in a region valid for its own fixed answer. Both factors can take arbitrary field values. There is no error.

## Dense prefix matching really is below the threshold

Use the parent's full family on $`K_{p-1,2p-1}`$, prime $p$, with $`N=3(p-1)(2p-1)`$ independent bits including all prefixes. Every edge is selected by a one. Per vertex in incidence order the clauses require $`s_i=s_{i-1}\lor x_i`$, forbid $`s_{i-1}=x_i=1`$ and require the last prefix to be one. At position one use the two equivalence clauses for $`s_1=x_1`$. This is also the prefix convention below.

The earlier lower premise is $`d\ge p`$ in characteristic $p$. The following upper estimate is over **every** field, for arbitrary orders.

```math
d\le p+2+\lceil\log_2(2p)\rceil . \qquad (A)
```

1. At any vertex $`1-\sum_i x_i`$ has a width-three expansion by $`1-s_{\mathrm{last}}`$ and $`s_i-s_{i-1}-x_i`$ with $`s_0=0`$. Each term vanishes on its legal local patterns. Enumerate the other patterns with their field values.
2. At a vertex of degree $D$, a collision $`x_i x_j`$ for $`i\lt j`$ has width at most $`4+\lceil\log_2 D\rceil`$ in the same sense. Split by $`s_i`$ and $`s_{j-1}`$. The case $`s_i=0`$ or $`s_{j-1}=1`$ exposes an immediate local error. In the remaining case there is a one-to-zero drop. Bisect the interval, retaining opposite ends with these values, until a consecutive pair exposes an implication failure. If $`i=j-1`$ the remaining case is impossible. The leaf indicators on the collision subcube are disjoint refinements and sum to the product.
3. Order any $p$ vertices of the larger side. For every injection $M$ of the first $i$ of them to the smaller side, write $`X_M`$ for the product of its selected edge bits. With $u$ the next vertex, telescope the sums at levels zero through $p$. There is one empty injection and none at level $p$. Thus

```math
1=\sum_{i=0}^{p-1}\ \sum_{M}
 X_M\left(1-\sum_{v} x_{uv}+\sum_{v\in\mathrm{im}(M)}x_{uv}\right).
```

The middle sum runs over all holes. The first two parts in parentheses cost at most $i+3$ bits after multiplying. Each correction uses a collision at $v$ with the already selected incident edge in $M$, plus $i-1$ other bits. This proves (A). No estimate on the number of injections is needed for this width upper bound.

For the full Index gadget with $m$ addresses, Alice holds $N$ addresses and Bob holds $N$ independent tables of $m$ bits. One decoded bit costs $`\lceil\log_2 m\rceil+1`$ deterministic bits. The per-summand allowance in (1) divided by the full row count $`m^N`$ for an answer of width $w$ is exactly

```math
m^{-w}\Pr[\mathrm{Bin}(N-w,1/m)\ge d-w]. \qquad (B)
```

Indeed the binomial counts missing coordinates. For fixed $m$ and $`1\le w\le3`$ the mean has order $`p^2`$ and (A) is $O(p)$. Chebyshev's inequality gives probability tending to one, uniformly in the label and field. For the scalar bound obtained from (1) by taking the largest allowance, the minimum width is one, hence the bound tends to $m$ before rounding. Even the smallest allowance stays bounded away from zero. For $`m=o(p)`$ the probability still tends to one and the largest allowance yields only $`(1+o(1))m`$. This diagnoses that inequality **alone** even if the true degree is supplied. It leaves the dense family's actual small-alphabet complexity open.

## A sufficient regime and a binary variant

For any $N$ with $`d\ge\gamma N\gt0`$, the earlier bound gives

```math
\chi_K\ge m^d/\binom Nd\ge(m\gamma/e)^d .
\qquad (C)
```

In particular a fixed power of two $`m\ge 2e/\gamma`$ suffices for exponential count. In the reverse direction an identity of width $d$ with $s$ terms gives at most $`sm^d`$ summands by splitting each term on the fixed coordinates' addresses. A deterministic base tree of depth $T$ gives at most $`(1+\lceil\log_2 m\rceil)T`$ bits of ordinary deterministic communication. The count upper bound alone supplies no protocol.

There is a more economical way to spend those address bits in odd characteristic. Put $`m=2^k`$ and replace each logical bit by the parity of $k$ independent bits **before** applying binary Index to every physical bit. The answer is still any failed original clause on the resulting logical word. This changes the base relation for binary Index. It does not assert (C) at $m=2$ for an unchanged base. Alice uses $kN$ bits and Bob $2kN$. A logical query costs $2k$ bits. An identity still costs at most $`sm^d`$ summands because each logical bit has $m$ possible Alice words.

**Rank proof for the modified gadget.** In (1) the full-rank step uses a multilinear $h$ on the logical bits with full coefficient one. Such an $h$ comes from a separating functional for widths below $d$ by multiplying point weights by $`(-1)^{N-|z|}`$. On a falsifier of width $w$ its remaining degree is at most $N-d$, by the coefficient formula in the parent. For each logical coordinate choose a mask $`c\in\{0,1\}^k`$. Bob can make the decoded parity equal $`c\cdot a\bmod 2`$ on the local Alice word $a$ by taking each table to be either zero or the identity. Flipping one table's two entries complements that parity. Subtract the original column from the complemented column in this coordinate. Taking the iterated difference in all $N$ coordinates cancels every proper monomial of $h$. The full monomial yields

```math
\prod_{i=1}^N(-1)^{c_i\cdot a_i}.
```

These columns for all masks form the Walsh basis over any field with $`2\ne0`$, since their Gram matrix is $`2^{kN}I`$. Thus the full rank is again $`m^N`$. On the support of one labelled summand, substitute its fixed logical bits into $h$ before multiplying entrywise by that summand. Each column then lies in the row factor times the sum of the spaces of functions on subsets of at most $N-d$ of the $N-w$ free address blocks. There is arbitrary dependence within each subset. The dimension before row scaling is

```math
\sum_{j=0}^{\min(N-w,N-d)}\binom{N-w}{j}(m-1)^j ,
```

by taking constants and $m-1$ complementary basis functions per block. Rank subadditivity gives the same (1) and (C). This argument uses only columns legal in the full product input. There is no input promise requiring Bob to choose linear tables.

One may instead demand physical CNF outputs by expanding each clause falsifier into all patterns of its parity blocks with the specified parities. Each pattern has a unique original clause tag and each failed original clause has exactly one such pattern on any fixed input. Forgetting the pattern transfers the lower bound. A local protocol can read all $kw$ physical bits and use separate reporting vertices for the possible patterns at constant cost for fixed $k,w$. The original-label version needs no refinement.
