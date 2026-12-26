# A barrier for correlated counts

LIFT · candidate obstruction to attaining the fixed leading term by extending [the common-law construction](common.md)

The random-shift obstruction uses high-order intersections. Here the directions may be dependent, the number of candidates unrestricted and all multiplicities chosen after the directions. The restriction is on the form of the main supports and on the statistics used by either the law or the coverage.

## Statement

In each sign block partition its coordinates into at most $b$ groups, with $b$ fixed while $n$ grows. The groups and their sizes may change with $n$. Use the vector of negative counts in the groups as the statistic. One can first flip any fixed signs preserving both block products. For example, finitely many specified sign directions can be recorded by grouping sites with identical columns across the directions.

Suppose for contradiction that a sequence of laws attains $`b_n^2 V(Q)\to7/150`$ and the necessary [packing (15)](rigidity.md) can be supplied by shifted count products. More precisely, each $`S_j`$ has symmetric difference $`o(N)`$ uniformly from a product $`R_j`$ of two shifted count slices in $C$. Suppose at least one of the following holds.

* The heavy law $`Q_z`$ depends only on the statistic, even if the directions and their weights have no such symmetry.
* The coverage $`p_z`$ in (15) depends only on the statistic, even if the law is arbitrary.

**These conditions are impossible.** The same proof permits total error $`\sum_j\lambda_j |S_j\mathbin{\triangle}R_j|=o(m)`$ when the product sizes are uniformly $`(1+o(1))N`$. In the second alternative it suffices that coverage have mean absolute distance $o(1)$ to its count average.

This does not assume that an arbitrary near-sharp quadratic threshold is close to a count product. Establishing such a restriction, or working without it, would require a further argument.

## The size and the two competing requirements

Write $`\bar p`$ for the average of the product coverage $`\sum_j\lambda_j\mathbf1_{R_j}`$ at each value of the statistic under the uniform law on $C$. Each product has size $`(1+o(1))N`$. Thus each individual count is $`n/2+o(\sqrt n)`$ uniformly, since each binomial coefficient is bounded by $`B_n`$ and the ratio at fixed nonzero distance in units of $`\sqrt n`$ is bounded away from one by Stirling and unimodality.

The requirements on $`\bar p`$ are

```math
 \mathbb E_C\bar p\to\alpha,\qquad
 \mathbb E_C(\bar p-1)_+\to0,\qquad
 \mathbb E_C[\bar p\mathbf1_D]\to0
 \quad\text{for some }D\text{ with }\Pr_C(D)\ge4/225-o(1).
 \qquad (28)
```

Indeed the mean change from the product approximation is $o(1)$ and averaging preserves the mean and cannot increase the positive excess. In the first alternative take $`D=\{Q_z\le(1-\delta_n)h\}`$ inside $C$. This set is count measurable, has the indicated size by the loss calculation at the end of (15), and the original packing misses it. In the second alternative take the zero set of the original packing. Averaging changes it in mean absolute coverage by $o(1)$ under the stated hypothesis.

## Nearly aligned directions overload the center

For one block let $`r_i`$ be the number of negative signs of a shift in group $i$, whose size is $`n_i`$. Call that block aligned at tolerance $`\eta`$ if $`\sum_i\min(r_i,n_i-r_i)\le\eta n`$. Such a shift differs in at most $`\eta n`$ positions from one of at most $`2^b`$ directions constant on groups. For a uniform point of its shifted slice, its sum along that constant-on-groups direction differs from the prescribed signed sum by twice a sum on the changed sites. The latter is a sample without replacement from the prescribed signs. Its expectation is $`o(\sqrt n)`$ and its variance at most $`2\eta n`$ by the sampling variance formula.

Consequently for any fixed $`a\gt0`$, all but $`O(\eta/a^2)+o(1)`$ of this slice is in the band of absolute signed sum at most $`a\sqrt n`$ in that direction. The union $U$ of these bands for both blocks and all constant-on-group directions is measurable by the counts. Under uniform measure in $C$, its probability is $`O_b(a+n^{-1/2})`$ by the central binomial bound, even after conditioning on parity.

Choose $a$ sufficiently small that the limiting upper probability of $U$ is below $`\alpha/8`$, and then $`\eta\gt0`$ sufficiently small that every product aligned in either block places at least half its mass in $U$ eventually. The total mean coverage on $U$ is at most $`\Pr_C(U)+o(1)`$ by (28). Hence products aligned in either block contribute at most $`\alpha/4+o(1)`$ in total mean, leaving at least $`\alpha/2`$ for products with neither block aligned.

## The other directions reach every typical count

Fix a large constant $R$. Call a count vector typical if each group of size $`n_i`$ has negative count $`k_i`$ satisfying $`|k_i-n_i/2|\le R\sqrt n`$. By Chebyshev, a union bound and conditioning on the two parities, the atypical probability can be made smaller than $`1/225`$ by choosing $R$ large enough.

Consider an unaligned block at any such realized count vector. There is a group $j$ with $`\min(r_j,n_j-r_j)\ge\eta n/b`$. Conditional on the counts, within each group the overlap $`U_i`$ between negative sites of the word and of the shift is hypergeometric, independently across groups. To hit the prescribed shifted layer $s$ one needs

```math
 \sum_i U_i=\frac{\sum_i(k_i+r_i)-s}{2}.
```

The right side is an integer since the slice has the prescribed product and the word has that product. Its distance from the expected sum is $`O_{b,R}(\sqrt n)`$. Indeed twice that difference equals $`n/2-s+\sum_i(k_i-n_i/2)(1-2r_i/n_i)`$ for nonempty groups. With probability at least half the sum of the overlaps outside group $j$ is within $`2\sqrt n`$ of its mean by the variance bound. Thus the remaining required overlap is an integer $`u`$ within $`O_{b,R}(\sqrt n)`$ of $`k_j r_j/n_j`$. Uniformly for these integers,

```math
 \Pr[U_j=u]=\frac{\binom{r_j}{u}\binom{n_j-r_j}{k_j-u}}{\binom{n_j}{k_j}}
 \ge c_{b,R,\eta}/\sqrt n
```

with a positive constant. Both numerator sites have size at least $`\eta n/b`$ and their counts differ from their centers by $`O_{b,R}(\sqrt n)`$. The bound follows from the same Stirling estimate as (21), with the denominator bounded by the central coefficient. In particular there is no lattice hole.

Multiply the conditional probabilities for the two blocks. Each product unaligned in both contributes conditional probability at least a constant times $`1/n`$ throughout the typical region. Their total multiplicity is of order $n$ since each unconditional probability is $`(1+o(1))/T`$ and their mean contribution is at least $`\alpha/2`$. Thus $`\bar p`$ is bounded below by a fixed positive number at every typical count. The last condition in (28) fails since $D$ has a positive fraction in this region.

**Consequence.** A leading equality using the same main slices as (19) cannot follow merely by changing the correlated shifts, adding finitely many count statistics or refining the light-cell payments under this count symmetry. This argument permits all other labels in the fractional list. It constrains the near-sharp sets extracted in (15).
