# Why a list cannot avoid a large family with small links

Use [the printer parameters](printer.md#scales). Patterns here are feasible prescriptions at distinct background name slots. Each literal specifies an arrow from the position of its record to the prescribed absolute name, with map and slot retained. A print realizes a pattern if all its prescribed names are present. It avoids a family if it realizes no member. Everything below is uniform over families fixed after the list is made.

## Large families

Let $`1\le r\le h`$ and let $`\mathcal A`$ consist of different size-$`r`$ patterns. Suppose

```math
|\mathcal A|\ge m^r z^{Ar},\qquad
\#\{e\in\mathcal A:C\subseteq e\}
\le m^{r-j}z^{A(r-j)}\quad(1\le j=|C|\le r).
```

The fraction of the list avoiding $`\mathcal A`$ is $`O_{a,d,h,w}(z^{-p_*})`$. We give the proof, extending the [two-field moment argument](../bit-paired-exclusions/incidence.md) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7`.

Delete any pattern involving an anchor as a position or target. At most $12m$ literals involve any one specified position as source or target, so the loss is $`O(pz^{-A})`$ in proportion. Also discard patterns containing any directed cycle, including a self arrow. For each length $t\le r$ there are $`O_h(m^t)`$ possible simple cycles with slots specified, so the proportion lost is $`O_h(\sum_{t=1}^r z^{-At})`$ by the link bounds. Let $N$ remain and put $`\mu=N/m^r,\ \Delta=z^{A(r-1)}`$. Thus $`\mu\ge z^{Ar}/2`$ eventually. The maximum fraction of the remaining patterns involving a particular label as position or target satisfies $`q\le O_h(z^{-A})`$.

## Placement in the top catalogs

In each remaining acyclic pattern assign to each vertex $x$ of the arrows the number $d(x)$ of links in a longest directed path ending there. A source with no incoming arrow has depth zero. On each arrow depth increases by at least one and at most $h$. Require a depth-zero vertex to lie outside all usable entries. Every other vertex $x$ must occur in just one usable entry across all catalogs, in catalog $`T+1-d(x)`$. Require the assigned entries for different targets to be pairwise disjoint. Call such a pattern placed.

Every placed arrow can be selected by its source record. When several slots are prescribed in one record their labels are distinct by feasibility, and their assigned entries are disjoint. The distances for different slots can be chosen together. Repeated targets in different records use a common catalog occurrence but can choose their own indices.

Here is a lower bound for the number placed. For each pattern sum over assignments of distinct entry indices in the prescribed catalogs to its distinct targets. Indices include the catalog number. For an assignment multiply the required membership indicators, then multiply by one minus the following violation count.

* For every vertex count all usable entries containing it except its designated occurrence, if any.
* For every pair of designated entries count one if they intersect.

Sum the results to form $X$. A good assignment is unique. Any other assignment has contribution zero or negative. On expanding, every signed summand is, up to sign, an indicator on at most $h+1$ distinct entries. Each entry it uses must contain at least one specified vertex of the pattern for the indicator to be one.

This calculation is before catalog checks. The chance that a particular eligible target occurs in a usable entry is $`(1-o(1))z/m`$. Conditional on a nonzero multiplier and inclusion before checking usability, the multiplier is still uniform nonzero. Each other point of this translated subspace is individually uniform off the target. Thus unusability has conditional probability at most $`(z-1)(n+1+p)/(m-1)=o(1)`$. Given the required usable memberships, another specified point occurs in an assigned entry with probability $O(z/m)$. A pair of assigned entries meets with probability $`O(z^2/m)`$ by checking the first entry's points against the second, including the chance of containing the second target. The expected number of violations from unassigned entries is $`O_h(z\sum_i r_i/m)=o(1)`$. These calculations require at most $h+1$ independent entries at a time.

All the prescribed catalogs have size at least $`m/z^{8h}`$. For $v$ distinct targets there are at least $`(m/(2z^{8h}))^v`$ choices of indices, and $v\le h$. Consequently

```math
\mathbb E X\ge c_h N z^{-8h^2}
```

for some positive constant. This remains a calculation before filtering.

## Placement moment

Expand the centered moment of order $`2p_*`$ by centering each signed summand separately. Up to $`2p_*(h+1)`$ distinct entries occur, within the interpolation guarantee. Group by equalities of entry indices and choices of their roles, catalog numbers and violation types. These pattern counts are bounded at fixed parameters, including the number of possible catalogs. Connect two factors sharing an index. Any isolated factor has zero contribution by independence and centering.

In a surviving pattern order each connected component from a root outward so every nonroot has an earlier shared index. There are at least $`p_*`$ nonroots. For $f$ abstract distinct indices the total number of concrete assignments is at most $`(2m)^f`$. At fixed types, the law of the independent entry data does not depend on these concrete indices.

For an absolute centered factor use the unsigned indicator plus its expectation. If the factor introduces $l$ new indices, with earlier data fixed, the summed bound over choices of its requirement is as follows.

* A root costs at most $`2N(z/m)^l`$ by the required memberships.
* At a nonroot retain one old index. Its entry has at most $z$ points and must contain a vertex of the pattern in the indicator term. At most $zqN$ patterns qualify. The subtracted expectation costs at least one further probability factor $z/m$. Thus the combined bound is $`N(z/m)^l z(q+1/m)`$.

Apply these conditional bounds by summing the final factor first. All new indices there are absent from previous factors. Dropping consistency restrictions on its choice of requirement only enlarges the upper bound. The use of absolute values occurs after isolated-factor cancellation. As $`f\le 2p_*(h+1)`$, this yields

```math
\mathbb E |X-\mathbb E X|^{2p_*}
\le C N^{2p_*} z^{2(h+1)p_*} (z(q+1/m))^{p_*}.
```

Here and below constants $C$ can depend on all fixed parameters. Fewer than $`Nz^{-9h^2}`$ placements therefore have probability at most

```math
C\big(z^{16h^2+2h+3}(q+1/m)\big)^{p_*}=O(z^{-p_*}).
```

Conditioning on catalog acceptance preserves that order.

## Realization in the records

Fix a retained catalog tuple with at least the stated number of placements. Use actual selectors but uniform independent name indices. Count realized placed patterns by $Y$. For each placed pattern the [entry probabilities](printer.md#choosing-names) give probability at least $`c_h'/m^r`$. Indeed prescribe the required catalog numbers, complete the selector choices with disjoint entries, and use one index probability $1/z$ for each name. Thus $`\mathbb E Y\ge c_h'\mu z^{-9h^2}`$.

For any $l$ literals of one placed pattern the realization probability is at most $`(z^{10h}/m)^l`$ for large dimensions. Each label has a unique occurrence, the menu probabilities apply, and the relevant catalogs have size at least $`m/z^{8h}`$. The same bound holds for the literals in fresh records after other records are exposed within the independence order.

Expand the centered moment of order $`2p_*`$ for $Y$. Here connect factors sharing a **record**. Again isolated factors vanish. At most $`2hp_*`$ records are involved. Order each component with each nonroot sharing a record with an earlier factor. For a fixed pattern of record equalities, eliminate the last factor first as above.

* For a root the sum of absolute centered bounds over patterns is at most $`2z^{10h^2}\mu`$.
* For a nonroot let $l\ge1$ be the number of its required literals on old records. The realized part has boundedly many choices for these literals because the old records each supply three fixed values. For any such choice the number of extensions is at most $`m^{r-l}\Delta`$, and the probability on fresh records is at most $`(z^{10h}/m)^{r-l}`$. For the subtracted mean use the fact that one fixed old record participates in at most $`3m\cdot m^{r-1}\Delta`$ patterns. Multiplying by the individual probability bound gives total cost $`O_{h,p_*}(z^{10h^2}\Delta)`$ for a nonroot.

These sums already include concrete record choices. Earlier records remain fixed in each last-factor bound. Limited independence suffices because each term's joint law agrees with the independent law on its used records. Since there are at most $`p_*`$ roots and $`\mu\ge\Delta`$ eventually, division of the moment by the mean to that power $`2p_*`$ gives at most

```math
C\left(z^{38h^2}\Delta/\mu\right)^{p_*}=O(z^{-p_*}).
```

Finally replace the inner cube by the enumerated sample. For fixed outer data each product in the centered expansion uses at most $`2hp_*g`$ index bits, keeping the comparison means. Its absolute value is at most one. Sum the affine bias bound over assignments to those bits. The change in the unnormalized moment is at most

```math
(6m^2)^{2hp_*}z^{2hp_*}\beta_*=O(z^{-p_*}).
```

The comparison mean exceeds one. At $Y=0$ the centered power equals that mean to power $`2p_*`$. Adding the placement exception proves the avoidance assertion.
