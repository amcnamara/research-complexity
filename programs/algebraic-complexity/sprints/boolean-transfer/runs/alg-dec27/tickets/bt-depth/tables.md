# Private tables separate ordinary depths four and five

Here is a second test of the same extra layer. In the [shared pool](binary.md) the proposed depth-five bound nearly retains the depth-four exponent. With the [private index tables of Part, §3.5](https://arxiv.org/pdf/2611.01055v1#page=41), changing the address range gives a different conclusion on a single DNF. This is a candidate comparison independent of [the dense-factor argument](unary.md).

Use the graph, charge, coefficient model and parameters $`n,m,h,\Delta`$ of [depth.md](depth.md#model-and-the-family). Give each edge $e$ a separate table of $q$ bits and its own binary address, where $q$ is the least power of two at least $`2m`$. Write $`z_e`$ for the sign of the selected bit. For every vertex list every tuple of incident addresses with every incident data pattern violating the charge. Each conjunction pins those addresses and their selected bits. No two roles can select the same variable and every address is valid. There are at most $`n q^\Delta 2^{\Delta-1}`$ terms, and $`K=m(q+\log_2 q)=\Theta(m^2)`$ Boolean variables. The shifted count on the whole cube is $`T_\epsilon(z)`$.

At every common shift $`2^{-hn/12}\le\epsilon\le1`$, for all sufficiently large members, the minimum numbers of leaves at the indicated ordinary depths satisfy

```math
\log_2 S_{\le4}=\Omega(m),\qquad
\log_2 S_{\le5}=O\big(\sqrt{m\log m}\big).
\qquad (8)
```

Both claims allow unrestricted fan-in. They also apply to the corresponding gate or wire bounds by constant-depth unfolding for the lower bound and direct construction for the upper bound. The gap is in ordinary layers. The sum-root forms on both sides have two product layers.

## Lower bound via even subsets

Use the [common restriction](depth.md#sum-at-the-root), now choosing one independent uniform location per table and fairly pinning unused data. The rank on every slice is that of the same unlifted tensor. For a fixed set $B$ of data positions, the probability all are live is at most $`q^{-|B|}`$, with probability zero if any two lie in the same table. Thus the wide-factor argument works unchanged with $`w=2\lceil\log_2(2S)\rceil`$ and survival probability at most $`((1+1/q)/2)^w\le(5/8)^w`$ for each wide monomial.

For a narrow top product, consider the partition of all data positions into its factor scopes. Write $`a_j`$ for live positions in factor $j$, and $`C=\sum_j\max(0,a_j-1)`$. The cost $`2^C`$ counts precisely the subsets of the live positions meeting each factor in an even number of elements. Indeed a nonempty set of $a$ positions has $`2^{a-1}`$ even subsets. Pair the chosen positions within each factor. Each even subset has at least one such matching, including the empty one.

There are at most $`mqw/2`$ possible same-factor pairs, since every position has fewer than $w$ partners. A matching of $t$ pairs uses $`2t`$ distinct positions, all live with probability at most $`q^{-2t}`$. Count ordered lists of pairs and divide by $`t!`$ for matchings. This gives

```math
\mathbb E\,2^C\le\sum_{t\ge0}\frac{(mqw/2)^t}{t!}q^{-2t}
=\exp(mw/(2q))\le e^{w/4}.
```

The rest of (1), the product-output argument and (2) in [depth.md](depth.md) apply verbatim. This avoids assuming the new position in a private table is uniform over the whole data pool.

## Upper bound by grouping a prefix parity

Use the identity behind [Part, Lemma 3.27](https://arxiv.org/pdf/2611.01055v1#page=36) and [Lee, Theorem 1.4](https://zenodo.org/records/24668142/files/Main.pdf#page=9). In any vertex order let $`B_i`$ indicate a violation at vertex $i$ and $`H_i=\prod_{j\le i}(1-2B_j)`$. Telescoping from $`H_0=1`$ to $`H_n=-1`$ gives

```math
T_\epsilon(z)=\sum_{i=1}^n B_i(z)(1-\epsilon H_{i-1}(z)).
```

The upper bound below holds for all $`0\lt\epsilon\le1`$.

1. For each $i$ enumerate the violating patterns of its incident selected signs, at most $`2^{\Delta-1}`$. Fixing one such pattern **in the expression** for $`H_{i-1}`$ leaves a constant sign times a parity on a subset of the other roles. Indeed, every edge internal to the prefix occurs twice and the incident edges of $i$ have just been accounted for. Keep the indicator of the chosen pattern as a factor.
2. Split the remaining parity support into at most $`\lceil m/b\rceil`$ groups of at most $b$ roles. Enumerate the two possible parities of each group. For each tuple use coefficient $`1-\epsilon s`$, where $s$ is the resulting full prefix sign. The coefficient is nonnegative. Use one indicator per group for its required parity. A constant prefix needs just the empty tuple. Every assignment violating vertex $i$ selects exactly one pattern and one tuple.
3. On a group of $a$ roles, any indicator of their selected signs is a sum of at most $`(2q)^a`$ unary products. List the addresses of those roles and the accepted sign words. Each term pins the specified raw address bits and the addressed data, and uses the all-ones unary on every other bit of those tables. On the full Boolean domain it counts exactly the indicator. The same construction covers the incident pattern. All these factors have disjoint scopes because whole roles, including their tables, are private. Pad the unused roles with a product of all-ones unaries. In formal variables each all-ones unary is $`x_j^0+x_j^1`$.
4. Sum over vertices, patterns and tuples. This is exactly $`\Sigma\Pi\Sigma\Pi\Sigma`$. The outer product joins disjoint groups, each inner product joins single-bit forms. Constants can be folded into one unary form. Charging all leaves, including padding, gives at most

```math
2K\,n\,2^{\Delta-1+\lceil m/b\rceil}(2q)^{\max(b,\Delta)} .
```

To see the $`2K`$ factor, a group on $a'$ raw Boolean variables costs at most $`2a'`$ leaves per listed product. Those widths sum to $K$ within one outer product, including the padding. If scalar weights are not free, attach one nonnegative constant leaf to each existing outer product. This increases the bound by at most the number of outer terms with no depth change. Taking $`b=\lceil\sqrt{m/\log_2(2q)}\rceil`$ proves (8). This construction cannot be applied directly to a shared pool. Different groups would use the same formal blocks, even when the active locations happen to be distinct.

This comparison concerns exact shifted counts at a common shift. It does not compare the two minima when each proof may choose its own arbitrarily small shift. It also does not distinguish product depths of arbitrary monotone polynomials, as in [the MFCS 2025 homomorphism and colorful subgraph results, Theorems 3 and 25](https://doi.org/10.4230/LIPIcs.MFCS.2025.19). Priority and independent verification remain open.
