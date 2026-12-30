# Conditioning on equal-weight histograms

[Bound (4)](boundary.md#the-information-available-at-selected-intervals) uses a generic box center so that the derivative tests are valid even on ties. For **complete sign records** we can use all edge weights equal to one. This improves the exponent for balanced parameters. We give the exact charge for moving from that argument back to a partial interval basis.

## A cubic bound on the true grid

Keep one signed graph with the all-real, uniform-error convention. Take the grid of $`a=tp`$ positions as before. Let $`U`$ be uniform and set $`X=\mathbf1`$ entrywise. Use $`P\gt pq`$. Write $`Z`$ for the $`t`$ histograms of the numbers of left labels in each of the $`q+1`$ positions. Put

```math
 H_0=t\log_2\binom{p+q}{p},\qquad
 S^0=\text{the full ternary comparison record at equal weights}.
```

We have $`H(Z)\le H_0`$ by counting weak compositions. With $`Z`$ fixed, every selector-right price is fixed by the cumulative counts. The only varying raw inputs are the $`a`$ negatives of the positions at selector-left coordinates.

**The full record still determines the grid point.** If an order at one selector puts a left label before a right label and another order reverses that comparison, the first order has a winning prefix containing the left one alone of the two. It loses at the other order by positivity. Thus the true winning faces differ. The directional derivative of the homogeneous scalar graph is determined in every direction by the record. Use the winning slot on a strict comparison and the maximum of the two directional derivatives on a tie. For the target, that derivative is the support of the winning face. This is [the whole-face argument](../scalar-records/records.md#3-signed-scalar-work) at `4912abeb9d7a7895ca7728534c7d49556113ffff`. It needs no slope stability on a weight box.

Partition the graph into consecutive pieces of length at most $`\ell`$. As in (3), take $`M`$ to be the nonlinear coefficient rows into the pieces, deleting within-piece entries. One can also subtract any local strictly lower triangular matrices instead. Let $`\mu=\mathop{\mathrm{rank}}M`$ and $`b=a+\mu`$. For each fixed histogram value the stacked input dimension is at most $`b`$. Write $`m\le 2^{\ell-1}G`$ for the total number of preceding-word forms, taking all formal words if desired. The ternary arrangement proof of (4) applies separately for each histogram. Thus

```math
 a\log_2(q+1)-H_0
 \ \le\ H(S^0\mid Z)
 \ \le\ \log_2\left(\sum_{i=0}^{\min(b,m)}2^i\binom mi\right).           \qquad (20)
```

The first inequality uses injectivity and the entropy chain rule. Any uniform upper bound on the actual affine dimensions **within each histogram**, including the raw inputs, can replace $`b`$.

If $`t,p,q`$ are proportional to $`n`$ and $`\mu\le c a`$ for fixed $`c\ge0`$, then $`H_0\le t(p+q)=O(a)`$ and $`G\ge a\log_3(q+1)`$ from distinct records. Taking all formal words ensures $`m\ge G`$. Using $`b\le(1+c)a`$ in (20) for sufficiently large sizes gives

```math
 G=\Omega_c\left(2^{-\ell}a(q+1)^{1/(1+c)}\right).                       \qquad (21)
```

Indeed $`m\ge (1+c)a\cdot 2^{(a\log_2(q+1)-H_0)/((1+c)a)}/(2\mathrm e)`$ by the binomial bound and monotonicity. The same calculation with $`b=a+O(a/\log q)`$ loses just a constant factor from the exponent. In particular

```math
 \mu=O(D/\log n)\quad\Longrightarrow\quad
 G=\Omega(D^{3/2}/2^\ell).                                                \qquad (22)
```

This gives cubic work at bounded local length and the polylogarithmic loss for $`\ell=O(\log\log n)`$. It applies at arbitrary actual graph depth with raw skips. Even $`G=O(D\log D)`$ would require $`\mu=\Omega(D\log n/\ell)`$ for every partition with $`\ell=o(\log n)`$, by the same reasoning as (6).

For the observed version the scale in (22) is attained on the [binary family](paths.md) at $`p=t=q`$ and $`\ell=2`$. Take any common constant edge weight in $`(1,2)`$ there. The signs recover every position. Conditioned on $`Z`$, [the actual stacked values (19)](width.md#formal-and-observed-incoming-ranks) have affine dimension at most $`a+1`$ since the selector-right totals are fixed. That graph uses $`\Theta(aq)`$ gates. Its combined **formal** incoming rank is large. This example tests the observation bound, with a different target and ambient dimension.

## The price of using just a basis

Return to the correlation hull. Pick a generic center arbitrarily close to equal weights, close enough to preserve every strict equal-weight sign simultaneously. Form a spanning choice $`E`$ as in (2) on the generic table. Keep the same labels, and let $`S_E^0,S_E^*`$ denote their records at the equal and generic centers. Define

```math
 \delta=\min\left\{
 H(S^0\mid S_E^0,Z),\space
 H(S_E^*\mid S_E^0,Z)+a\log_2(1+4C/a)
 \right\}.
```

In (20), if only the selected labels are used for the upper count, the lower bound becomes $`a\log_2(q+1)-H_0-\delta`$. In fact the first option for $`\delta`$ simply restores the whole record. For the second, (2) gives $`H(U\mid S_E^*)\le a\log_2(1+4C/a)`$ since $`S_E^*`$ is a function of the grid point. Apply the chain rule after providing $`S_E^*`$ as additional information. The rank in the upper count now needs only the selected subdivisions on the **equal** centers with fixed histograms.

The first loss is at most $`(G-|E|)\log_2 3`$. In the second, the refinement entropy is at most $`\log_2 3`$ times the expected number of selected equal-weight ties. Only ties can change. Thus (22) still applies with $`O(a)`$ total loss and the selected rank budget. A loss $`O(a\log\log n)`$ costs at most a polylogarithmic factor. This is a separate sufficient condition. The signs of a partial basis at equal weights need not determine its refined signs.

## A large refinement loss on a fixed partition

Here is a separate binary control showing why the second charge above matters. It concerns **every basis of a specified partition** on one minimum graph. The [path test (12)](redesign.md) has the stronger redesign quantifier for a different statement.

Start with [the two-bank graph (8)–(11)](paths.md), $`p=t=q`$. Remove all path edges and spacers, keeping the data vertices and complements with their clique neighborhoods. Use the same prices (9). Since the winning data choices never used a spacer, (10) and (11) still hold. Add two independent vertices for each $`i,j,h`$, $`1\le h\lt p`$. One is adjacent to every option in the positive bank, the other to every option in the negative bank. Give both the identical linear price

```math
 d_{ijh}=C_{ij}-C_{i,j-1}-\frac{2X_{hj}+X_{h+1,j}}3,\qquad C_{i0}=0.    \qquad (23)
```

Here $`C_{ij}=\sum_l A^j_{il}(u)X_{lj}`$ as in (9). Every option loses the same extra amount. It is less than $`2p\,tq(p-1)`$, within the spare bonus in (10). The comparison of the two options still gives (11), since at either ordering the two new vertices have equal prices and availability is interchanged. At a tie choose the two copies consistently for that comparison. The generic experiment below has no such ties. The target remains a split graph. Eliminate the independent vertices first and the options last. This is minimum by dimension on all real prices.

In this order make each eight data gates at one threshold consecutive and group them. Pair the corresponding complementary vertices across banks. These groups give zero off-column entries by (14). Leave **each new gate separately** and use singleton clique gates. At generic weights the two gates for (23) give opposite whole-gate matrices on all pairs. The clique gates give zero, by the equal option prices after elimination.

Take first all weights $`3/2`$. Each new gate sees just the size of bucket $`j-1`$ relative to one. Now perturb to $`X_{lj}=3/2+\epsilon l`$ with $`\epsilon\gt0`$ sufficiently small. The first two terms of (23) then sum, with their indicated signs, to the total weight of the labels in that bucket. For an empty bucket the sign is negative and for size at least two positive. For a singleton it compares its label to $`h+1/3`$. Every test is strict. A further arbitrarily small generic perturbation preserves these finitely many signs.

For each triple $`i,j,h`$ take two orders with a single label in bucket $`j-1`$ of selector $`i`$, first $`h`$ and then $`h+1`$. All other labels go in bucket $`q`$. Exactly this one paired sign changes among (23). Its off-column entry is nonzero. The output vector after contraction is a nonzero multiple of the all-ones vector, and the input coefficient at column $`j`$ is an integer minus $`4\cdot 2^{h-1}/3`$, nonzero. Thus the paired matrices have one independent direction per triple. Every basis contains precisely one of the two gates per triple and nothing else.

In particular $`S_E^0`$ is determined by $`Z`$ for every such basis. The generic signs identify the occupants of all singleton buckets except possibly bucket $`q`$. Given the histogram at one selector, if $`s`$ of the first $`q`$ buckets are singletons then these labels are uniformly distributed over $`p!/(p-s)!`$ ordered choices, by relabeling. The logarithm in bits is at least $`s(\log_2 p-\log_2\mathrm e)`$ by averaging the largest $`s`$ logs and bounding $`\ln(p!)`$ by the integral from below. We have $`\mathbb E s=q p (1-1/(q+1))^{p-1}/(q+1)=\Theta(q)`$ since $`p=q`$. Summing over independent selectors gives

```math
 H(S_E^*\mid S_E^0,Z)=\Omega(a\log q).                                   \qquad (24)
```

[refine.py](refine.py) checks all 64, 625 and 7,776 position assignments in one selector at sizes three, four and five respectively, including isolation of the 6, 12 and 20 paired directions. This is a control of the passage between two centers. Another ordering that pairs the two new gates cancels them locally, and the example uses cubic work. It cannot force a large refinement loss on every optimized partition.
