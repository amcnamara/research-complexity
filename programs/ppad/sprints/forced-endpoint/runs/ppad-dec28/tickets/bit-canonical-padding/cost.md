# Length comparisons in the affine case

Keep the [positive certificate assumption](list.md#structural-hypothesis) with $w=1$ and $`h=\lceil\log_2(8M)\rceil`$. At sufficiently large lengths a term either has no targeted hits by the [completion count](blocks.md), or is contained in an affine subspace of codimension $h$. This note compares list lengths. No change to the original print measure or canonical mapping is needed.

## An advice benchmark

Choose independent uniform truth vectors on the $D$ available slots. There are at most $`2^{(D+1)h}`$ systems of $h$ affine equations. For each rank-$`h`$ system the hit count $H$ in $J$ draws satisfies

```math
\mathbb E\,2^H=(1+2^{-h})^J\le \exp(J/(8M)),\qquad
\Pr[H\ge J/(4M)]\le \exp(-J/(24M)).
```

The second bound uses Markov and $`2\ln 2-1\gt1/3`$. Thus $`J=24M(D+1)h`$ suffices to have fewer than $`J/(4M)`$ hits on every such system simultaneously, by a union bound. The same base-six name convention makes all prints distinct. This is an $`O(Mk\log(2M))`$ **existence** estimate. Supplying the $JD$ bits at every length would be advice. The [adverse test](adverse.md#a-necessary-length-for-a-common-list) requires $`\Omega(Mk)`$ entries.

## A shorter uniform list for small term budgets

Here is an optional deterministic refinement of the [basic powering list](list.md#generating-distinct-products). It uses conditional expectations only on vectors of logarithmic dimension. Take

```math
t=\lceil\log_2(16MD)\rceil,\quad q=2^t,\quad A=32M,\qquad B=(t+2)A^2.
```

Keep the first field element uniform over all $q$ possibilities. Use a list of $`B'=\min(B,q)`$ possible second arguments with every nonzero binary parity biased by at most $`2/A`$. If $`B\ge q`$ take all elements. Otherwise use the deterministic choice below. Each parity of the output slots then has bias at most

```math
(D-1)/q+2/A\le1/(8M)
```

for nonempty masks. The first term charges roots, and at every other field element the parity is nonzero as a linear form on the second argument. The same bound on targeted hits and the same guarantee of at least three quarters clean follow. Encode the pair of **indices** by name permutations as before, including repeated values of the second argument. The list has length

```math
qB'=O\left(\min\{M^2k^2,\ M^3k\log(2Mk)\}\right).
```

For fixed $M$ this uses $`O(k\log k)`$ prints, within a logarithmic factor of the elementary lower bound. This refinement is an application of standard small-bias and conditional-expectation methods. No optimality among explicit small-bias spaces is claimed.

### Deterministic choice

For every nonzero binary mask $v$ of length $t$ and each sign $`\sigma\in\{-1,1\}`$, keep a weight initially one. For each chosen vector $y$ multiply this weight by

```math
1+\sigma(-1)^{v\cdot y}/A .
```

For a fresh uniform $y$ the expected sum of weights is the old sum. Choose bits in order, always taking the smaller conditional sum, breaking ties by zero. Only masks whose last nonzero coordinate is the current bit acquire a newly fixed sign. Earlier masks have fixed signs and later ones still have mean zero for that sign. All comparisons are exact after clearing the common power of $A$. The final sum is at most $`2(q-1)`$.

If some parity had absolute empirical bias above $`2/A`$, choose the sign making its signed mean positive. The corresponding log weight would exceed $`B/A^2=t+2\gt\ln(2q)`$, using $`\ln(1+x)\ge x-x^2`$ for $`|x|\le1/2`$. This is impossible.

With sequential scans, at most $t$ comparisons of sums over $`2(q-1)`$ weights specify each vector. The integers, including partial sums, have $`O(t+B\log_2 A)`$ bits. Direct scans and ordinary multiplication by $`A\pm1`$ cost $`O(qBt(t+B\log_2 A))`$ bit operations altogether when $B\lt q$. In the [full clock](canonical.md#consequence-and-explicit-cost) add this preprocessing term in that case and replace $`q^2`$ by $`qB'`$ in the cost of the copies, using the updated field size. Nothing in this choice depends on the core, the bad sets or the readout circuit. [short.py](short.py) checks the potential and all sign sums for small parameter sets, including shortened lists with repeated entries.
