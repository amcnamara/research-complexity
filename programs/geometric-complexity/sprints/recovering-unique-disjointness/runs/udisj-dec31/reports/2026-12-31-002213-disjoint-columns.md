# Rank from the variation on disjoint columns

**Supervisor candidate · 31 December 2026 · [slack and recourse](../../../../../OBLIGATIONS.md).** This strengthens the [profile argument](2026-12-31-001913-profiles.md) on main `dfec13608c8157249c256d0d4855190a2e658097` when the payments on the disjoint columns have limited variation. We allow one optimizing translation per row and arbitrary dependence on that row.

For the full ordinary embedding on $k$ bits, let $`f_{i,A}(B)`$ be the nonnegative contribution of inequality $i$ to row $A$ on column $B$. Use one fixed optimal support dual per row and one preimage of each translated column for all inequalities. The contributions sum to $`(1-|A\cap B|)^2`$. Only the two layers of intersection zero and one and nonnegativity elsewhere are needed. Let $`r_i`$ be the rank across rows of these profiles after subtracting the value at the empty column. This is at most the corresponding dimension of the used slack profiles, since the dual multiplier is a row scalar.

**Claim.** If $`b=k^{O(1)}`$ and each contribution on the subcube disjoint from its own row is affine in the bits, some $`r_i=\Omega(k^2)`$. This includes the case of preimages affine in singles and pairs separately at each translation. A high rank can occur in one coordinate. The claim does not exclude a cheap lift.

## Measured version and proof

At fixed $A,i$ abbreviate the contribution by $f$. Write $`c=f(\varnothing)`$. Use first and second differences at the empty column,

```math
 v_j=f(\{j\})-c,\qquad
 h_{jl}=f(\{j,l\})-f(\{j\})-f(\{l\})+c .
```

Use $`H_{i,A}`$ for the Euclidean norm of all $`v_j`$ and unordered $`h_{jl}`$ with every index outside $A$. Suppose $M$ nonempty rows satisfy $`\sum_i H_{i,A}\le K`$. If $`1\le s\le k`$ and $`M\gt b\sum_{j=0}^{s-1}\binom{k}{j}`$, then

```math
 \max_i r_i\ \ge\ \frac{\binom s2}{1+2K^2}. \qquad (1)
```

Indeed $`\sum_i c_i=1`$ on each such row. Some index has $`c_i\gt0`$ and $`H_{i,A}\le Kc_i`$. Assign the row to it. The largest assigned family shatters a set $T$ of $s$ coordinates by [Sauer's theorem](https://doi.org/10.1016/0097-3165%2872%2990019-2). For completeness, on deleting a coordinate take the union and intersection of the two trace families. Their sizes sum to the original size. If the original avoids shattering $s$, the union still does and the intersection avoids shattering $s-1$, since either choice of the deleted coordinate could be restored. Induction by Pascal's identity gives the stated binomial bound, starting with one trace in dimension zero and no traces if shattering zero is forbidden.

For the one chosen index take a row for each pair $`P\subset T`$ whose trace on $T$ equals $P$. Make a square matrix with these rows, reading the second differences at every pair in $T$. Its rank is at most $`r_i`$ since these are linear readings which annihilate constants. All contributions vanish on singleton hits, so the diagonal entry is $`f(P)+c\ge c\gt0`$. An entry with exactly one endpoint in $P$ is $`-v_j`$ for the outside endpoint $j$. Each such $`v_j`$ occurs twice. The remaining entries are the measured outside pair differences. After dividing each row by its diagonal the squared norm per row is at most $`1+2K^2`$. For any square real matrix $X$, $`|\mathrm{tr}\, X|\le\sqrt{\mathrm{rank}\, X}\,\lVert X\rVert_F`$ by taking its Frobenius inner product with the orthogonal projection onto its column space. The normalized matrix has trace $`\binom s2`$. This proves (1), with the zero-size case immediate.

**Affine disjoint columns.** Then all outside pair differences vanish. Nonnegativity on the subset of outside indices with negative coefficient gives $`\sum_j(v_j)_-\le c`$ there, where the negative part is taken positive. At each outside singleton the first differences sum to zero over the inequalities. Hence the total positive part is at most one as well and $`\sum_i H_{i,A}\le2`$. For profiles quadratic on the whole cube, fix any one hit inside $A$ and vary the outside bits. The result vanishes identically. Comparing second differences on outside pairs shows their quadratic coefficients vanish also with no hit. This proves the assertion about affine preimages in the correlation display.

With all nonempty rows and polynomial $b$, take $`s=\lfloor k/4\rfloor`$ for large $k$. The binomial sum is at most $`(4/3)^k3^{k/4}=o(2^k/b)`$ by weighting levels by $`3^{-j}`$. Thus the claim follows. The same argument works if a fixed positive fraction of rows meet the variation bound.

## Adverse cases and scope

The [one-segment example](2026-12-31-001913-profiles.md#what-every-cheap-positive-lift-must-do) has identically constant disjoint payments and one profile space of dimension $`k(k+1)/2`$. The quadratic order in the claim is attainable in the abstract grouped model. In the other direction split a single exact row payment between two functions according to the parity of $`|B|`$. On the disjoint cube one has first differences of magnitude one and all second differences of magnitude two, with the other giving their negatives. The sum stays constant while $`\sum_i H_{i,A}`$ grows linearly in the number of outside bits. Thus cancellations of differences matter. These controls do not furnish a cheap true pair. No assumption forces an affine selection in every lift.

This is a hand proof. No additional Lean coverage or independent verdict. Compare the [earlier pivot argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/affine-fibers/isolation.md) at the opening revision. It shatters coefficient choices for a rectangle count. Here each pair is read back on the same inequality, with the off-diagonal cost measured from disjoint columns. Priority open.
