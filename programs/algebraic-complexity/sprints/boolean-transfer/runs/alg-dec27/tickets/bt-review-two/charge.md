# A linear charge for one designated factor

**Separate candidate, pending independent review.** This is an alternative calculation for the sum-output step of [the pinned argument](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md#L18-L62). The CHECK verdict covers the assigned quadratic bound only. The change is to count surviving monomials of one factor in each summand. This lets the other factors use a rank bound measured in the number of repeated hits. There is no need to make every wide factor vanish.

## Claim and premises

Take $m\ge 1$ roles, $N\ge 2m^2$ Boolean data positions and further Boolean address bits that can select every injection of the roles into the data positions. An assignment picks one variable from each pair of formal variables. Assume the following.

* The formal output is set-multilinear on these pairs. Its coefficient table restricts to the same nonnegative tensor $T$ on $m$ bits, indexed in role order, for **every** injection and **every** assignment of the $N-m$ unused data bits.
* A nonnegative real $`\Sigma\Pi\Sigma\Pi`$ formula with $S$ leaf occurrences computes this exact polynomial. Consecutive like gates may be flattened and short paths padded by unary gates. Constant factors and scalar weights are permitted. After pruning, the factors of each top product have disjoint sets of bit positions, as follows by extending monomials to the root. Every factor is an explicit sum of monomials.

Write $R(T)$ for the minimum number of nonnegative products of unary tables adding to $T$. Then the candidate bound is

```math
R(T)\le \sum_P s_P\le S .
```

Here $P$ ranges over the top product occurrences. Within $P$, choose a factor of largest **data** width $r$ before looking at addresses. Break ties arbitrarily but fix the choice. Write $s_P$ for its leaf occurrences. Every designated monomial contains a data variable because $r\ge1$. There are at most $s_P$ such monomial occurrences even with repetitions and weights. Distinct top products spend disjoint occurrences in the formula.

## One common restriction and one charge per monomial

Draw a uniform ordered injection and then fix all unused data bits independently and uniformly. Use the same draw across the entire formula. Within $P$, let $k$ be the number of hits to the chosen factor. Let $D$ be the total number of draws that land in a factor hit earlier. Thus $D$ is $m$ minus the number of hit factors. Let $a$ count the repeat hits outside the chosen factor. Then $k+a\le D+1$, including the case $k=0$.

The designated factor has restricted rank at most its number of surviving monomials. Conditioned on the injection each such monomial must match $r-k$ independent fair bits. Its address tests can only eliminate it. For a different factor with $j\ge1$ hits, slice its coefficient table on $j-1$ bits. Each slice gives a product of indicators and one unary table, costing one rank term, so the factor costs at most $2^{j-1}$. A scalar costs at most one. These are deterministic caps for all unused-bit fixings. Multiplication across disjoint scopes gives products of unary tables. If $Z_P$ counts the surviving designated monomials times $2^a$, then

```math
\mathbb E[Z_P\mid\text{injection}]\le s_P\,2^{k-r+a}\le s_P\,2^{1-r+D}.
```

After $i$ draws at most $i(r-1)$ **unselected** locations belong to already hit factors. The weight $2^D$ doubles on a repeat and stays fixed otherwise. Averaging one step at a time gives

```math
\mathbb E\,2^D\le\prod_{i=0}^{m-1}\left(1+\frac{i(r-1)}{N-i}\right)
\le\exp\left(\frac{(r-1)m(m-1)}{2(N-m+1)}\right)
\le e^{(r-1)/4}\le 2^{r-1}.
```

Consequently $`\mathbb E Z_P\le s_P`$. For every full draw the same $T$ has a decomposition with at most $`\sum_P Z_P`$ terms. Take expectations and use linearity. This proves the candidate inequality. In particular, the expectation concerns the **cost of a decomposition of a fixed tensor**. Averaging the entries of different tensors with small rank would not justify the conclusion.

The signed-functional calculation that suggested the charge also works separately. Fix the injection and average the unused bits. Each factor averages independently because the data sets are disjoint. If the designated table had maximum $M$ after fixing addresses, its averaged table has sum of entries at most $s_P M 2^{k-r}$ by sparsity. Decompose it into point indicators. For every other factor, the slices above have maximum at most its original maximum. The maxima of the original factors multiply to the maximum of $P$ on this address slice, bounded by the maximum of $T$ by domination. This gives the same charge times $`\max T`$ for the sum of maxima of unary products. The survival argument above also bounds their number.

## Finite and formal checks

[BlockCharge.lean](BlockCharge.lean) checks the counting inequality with natural numbers. Set $q=r-1$. Its `total` sums over ordered injections by extending a selected set one location at a time. The terminal cost can depend on the image. For the application use the address-independent upper bound on the sum of $Z_P$ over all unused-bit words for one fixed injection,

```math
C=s_P\,2^{(N-m)-(r-k)}2^a .
```

The exponent is nonnegative since the unselected part of the factor fits inside all unused positions. `image_bound` checks $`2^q C\le (s_P 2^{N-m})2^D`$ from these integer premises. `step` removes at least one used location per seen label. `designated` proves the total cost is at most $`s_P 2^{N-m}`$ times the number of ordered injections under the terminal inequality and width and pool hypotheses. It replaces the exponential estimate with an integer inequality $`(2m+q)^m\le 2^q(2m)^m`$. The interpretation of monomials, the slicing and the rank argument are hand proofs. The Lean check covers no claim of novelty.

[Exact profiles](slices.py) also compute the moments by multiplying subset generating polynomials. For a block of size $b$, the coefficient at degree $j$ is $`\binom bj 2^{\max(0,j-1)}`$. The second calculation replaces that power by $2^j$ on the chosen block. At degree $m$, divide the second coefficient by $`\binom Nm 2^r`$ for the upper charge per designated monomial. The maximum over tested profiles was $5/8$ for $(m,N)=(2,8)$, $35/64$ for $(3,32)$, $67/128$ for $(6,128)$ and $265/512$ for $(9,256)$. The first two cover all integer partitions. For each larger pool and every possible maximum size, the tests include packed blocks with one possible remainder and a single largest block with singleton remainder.

The candidate uses explicit monomial occurrences, one fixed data partition per product, an injection independent of those choices, and free scalar weights. Replacing a designated factor by a compact representation with exponentially many monomials would lose the leaf charge. No direct linear accounting in shared gates, lower bound at every positive shift or unrestricted-depth statement follows here.
