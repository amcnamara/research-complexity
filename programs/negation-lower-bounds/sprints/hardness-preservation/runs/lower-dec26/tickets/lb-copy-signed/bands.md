# An upper bound independent of the supplied rank

There is a genuine escape using only binary AND and OR, constants, wires and the reader's own NOTs. It works simultaneously for every $Q$ and every rank since the circuit can ignore the comparison interface. This is a structural size calculation. It uses the ordinary polynomial circuit size of fixed-host matching, which follows by hardwiring the graph in the standard polynomial-time [bipartite matching bound](https://web.eecs.umich.edu/`pettie/matching/Hopcroft-Karp-bipartite-matching.pdf#page=1) and using polynomial-size Boolean simulation.

Put $`m=3h`$. For a positive integer $`k\le m`$ the costs are

```math
q_k=\left\lceil\log_2\left\lceil\frac{m+1}{k}\right\rceil\right\rceil,\qquad
s_k\le (m+1)^{O(1)}\sum_{j=0}^{k-1}\binom mj .
\qquad (15)
```

Use [Kardeş v1, §5](https://arxiv.org/pdf/2612.00464v1#page=10) for the weight partition idea. The count here retains the set of deleted positions, as in [the shared peeling proof](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/peeling.md#sharing-in-the-recursion). See also [the mask construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) and [its independent review](https://github.com/amcnamara/research-complexity/blob/fe6688bebaf823a245d48492a5da273d60beb975/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks/review.md). Here there is no short-witness assumption and we need only singleton deletions. The proof below counts all Boolean gates and uses no free multislice gates.

## Positive circuits for intervals

For an increasing bit $f$ of ordinary polynomial size partition weights $`0,\ldots,m`$ into consecutive groups of at most $k$. For each group starting at $a$, make a positive output clipped to zero below $a$ and one above $`a+k-1`$, agreeing with $f$ inside the group. Each subproblem fixes a subset $U$ to one, removes these positions from the weight count, and uses span $`e=k-1-|U|`$ with unchanged base $a$. Let $`p=m-|U|`$, $w$ be the live weight and $`f_U`$ the restricted function. If $`a\gt p`$ return zero.

First make the clipped output for just weight $a$. On $`w=a`$, the complement of a live bit equals the threshold that at least $a$ **other live bits** are one. Supply these thresholds and the original bits to the ordinary circuit with both signs propagated internally. Each binary gate needs at most two positive gates by duality. A NOT just interchanges these two wires. Constants give both signs of fixed positions. AND the answer with $`[w\ge a]`$ and OR with $`[w\gt a]`$ to clip it. This is correct on the entire cube even though the complementary wires need only be truthful at $a$. All integer count thresholds use polynomially many binary positive gates, for instance by updating unary counts after each successive bit.

For $`e=0`$ stop. Otherwise AND this clipped single layer with the threshold that at least $`p-a`$ of the $p$ child subproblems $`U\cup\{i\}`$ return one.

* Below $a$ the first test rejects. At $`w=a`$ it decides correctly and, on a yes word, all $`p-a`$ inactive positions yield true children by monotonicity.
* At $`a\lt w\le a+e`$ an accepting word gives all true children. For a rejecting word every active position gives a false child since its new weight is $`w-1`$ and the assignment is unchanged. At most $`p-w\lt p-a`$ children are then true.
* Above $`a+e`$ all children are above their intervals.

One subproblem is shared for each $U$, regardless of the deletion order. This proves the size estimate in (15), absorbing the number of groups, positive simulations and count thresholds in the fixed polynomial. Finally search the group number by the [level flags](recovery.md#a-rank-interval-sufficient-for-every-reader-design-problem) using ordinary positive weight thresholds as the split results and the clipped outputs at the leaves. This uses exactly $`q_k`$ actual inversions and includes weight zero.

## Ambient polynomial price

Let $`L=\log_2 N`$, $`z=h/L\to\infty`$, with $h$ polynomially bounded in $N$ as in the selector regime. Choose $`k=\max\{1,\lfloor L/\log_2 z\rfloor\}`$. Then $`m/k=O(z\log z)`$. For $`k\ge2`$ and large $z$, $`k\le m/2`$ and

```math
\log_2\sum_{j=0}^{k-1}\binom mj
\le k\log_2(\mathrm e m/k)
=O(k\log_2 z)=O(L).
```

The binomial inequality follows by weighting the sum with $`(k/m)^j`$ and using $`(1+k/m)^m\le \exp(k)`$. For $`k=1`$ the sum equals one. Thus (15) yields polynomial size in $N$ at

```math
q_k\le \log_2 z+\log_2\log_2 z+O(1).
\qquad (16)
```

For the **larger** model allowing arbitrary clipped increasing tables on span $`\lfloor L\rfloor`$, one can use $`k=\lfloor L\rfloor+1`$ and give each group its clipped table for one gate. The same selection uses $`\log_2 z+O(1)`$ NOTs. A general unknown rank need not supply those tables. [Equation (12)](recovery.md) reaches that latter budget with only comparisons when $`2^Q=O(N/L)`$.

These upper bounds use the ambient price $`N^{O(1)}`$. At $h$ polynomially large in $N$, (16) allows about $`\log_2 h`$ NOTs. It makes no growing-saving claim at a fixed polynomial price in $h$ for arbitrary increasing functions.
