# A hard part of an expander using few vertices

[Application to binary row promises](obstruction.md)

For an undirected simple graph $G$ of maximum degree at most $`\Delta`$, write $`\partial A`$ for the edges with exactly one endpoint in $A$. Say that $G$ has edge expansion $`h\gt0`$ if $`|\partial A|\ge h|A|`$ whenever $`|A|\le |V(G)|/2`$. Constants below can depend on $`\Delta,h`$. Logs are natural unless marked.

**Claim.** Let $G$ have $n$ vertices and expansion $h$. Mark any $t$ of them, $`1\le t\le n`$. There is a subgraph $W$ with all $t$ marks, at most $`O(t\log(2n/t))`$ vertices and the following property. Every cut of $W$ with at least $t/8$ marks on each side crosses at least $ct$ distinct edges, for a constant $`c\gt0`$ independent of $n,t$. The subgraph may be taken induced. We prove this even when the proportion $t/n$ tends to zero.

In particular, at every fixed positive fraction of the original vertex budget, there is a linearly large connected expander that fits the budget. At variable fractions we will use the marked cut statement directly. All graph choices concern existence and take place before the communication inputs are chosen.

## Lazy walks with endpoints among the marks

Let $S$ be the marks, $p=t/n$. Put transition probability $`1/(2\Delta)`$ on each neighbor and the rest on staying put. This matrix $P$ is symmetric and stochastic. It contracts the mean-zero subspace of uniform $`L^2`$ by some $`\lambda\lt1`$ depending only on the two fixed parameters. Take $`0\lt\lambda\lt1`$ even if the optimal bound is zero.

Here is the elementary spectral argument. For a nonnegative function $g$ supported on at most half the vertices, integrate the edge boundary of the superlevel sets of $`g^2`$. This gives

```math
h\sum_u g(u)^2\le\sum_{uv\in E}|g(u)^2-g(v)^2|
\le\left(\sum_{uv\in E}(g(u)-g(v))^2\cdot 2\Delta\sum_u g(u)^2\right)^{1/2}.
```

Use the positive and negative parts about a median for an arbitrary real function. Their energies sum to at most its energy, and the squared deviations from a median sum to at least those from the mean. The energy is $`2\Delta`$ times the quadratic form of $I-P$ in counting measure. Thus the spectral gap is at least $`h^2/(4\Delta^2)`$. Laziness makes the spectrum nonnegative since $2P-I$ is also symmetric stochastic.

Choose an odd length $L=2b+1$, where $b$ is the least integer with $`\lambda^b\le p/16`$. Thus $`L=O(\log(2/p))`$. Run a stationary walk of length $L$, conditional on the event $D$ that both ends are in $S$. For any $A,B$ of densities $a,b'$,

```math
\left|\Pr[X_0\in A,X_L\in B]-ab'\right|
\le \lambda^L\sqrt{ab'}.
```

This follows by subtracting means in the uniform inner product and applying the contraction. Consequently $`p^2/2\le\Pr[D]\le2p^2`$. For disjoint $`A,B\subseteq S`$ each of size at least $t/8$, we have $`\sqrt{ab'}\ge p/8`$. The unconditioned directed crossing probability is at least $`ab'/2\ge p^2/128`$. The conditional probability is at least $1/256$.

Take $M=4096t$ independent conditional walks. For a fixed balanced partition of the marks, the mean number going from its first side to its second is at least $16t$. The probability of fewer than $8t$ is at most $`\exp(-2t)`$ by the binomial lower tail bound. There are at most $`2^t`$ partitions with ordered sides, so the simultaneous failure probability is less than $1/2$.

## Charging an edge shared by many walks

Let $`q_e`$ be the conditional probability that one walk uses the undirected edge $e$ at least once. We need

```math
\sum_e q_e^2=O(1/t). \qquad (1)
```

A bound by the maximum load alone would lose a factor for sparse marks. Instead put $`f_j=P^j1_S`$. It takes values in $[0,1]$ with $`\|f_j-p\|_2\le\lambda^j\sqrt p`$, in uniform probability measure. On ordered pairs take the stationary one-step law $`\mu(u,v)=P(u,v)/n`$, including stays. Its two marginals are uniform. At step $j$ to $j+1$, by reversibility and the Markov property the unconditioned probability of the step $(u,v)$ **and** $D$ is

```math
\mu(u,v) f_j(u)f_{L-1-j}(v).
```

Let $`R(u,v)=\sum_{j=0}^{L-1}f_j(u)f_{L-1-j}(v)`$. For $`j\le b`$ use $k=L-1-j$ and split the later factor about its mean. We obtain

```math
\|f_j(u) f_k(v)\|_{L^2(\mu)}
\le p(p+\lambda^j\sqrt p)+\lambda^k\sqrt p .
```

The last term uses $`f_j\le1`$. The remaining steps have the same estimate with the two indices interchanged. Summing the norms, the mean terms cost $`Lp^2=O(p^{3/2})`$, the early deviations cost $`O(p^{3/2}/(1-\lambda))`$, and the late deviations cost $`O(\sqrt p\,\lambda^b/(1-\lambda))`$. Hence $`\|R\|_{L^2(\mu)}=O(p^{3/2})`$.

The conditional probability of ever using an oriented edge is at most $`\mu(u,v)R(u,v)/\Pr[D]`$. Square, sum and add both orientations using $`(x+y)^2\le2(x^2+y^2)`$. Since $`\mu(u,v)\le1/n`$, this gives

```math
\sum_e q_e^2\le\frac{2\|R\|_{L^2(\mu)}^2}{n\Pr[D]^2}
=O(1/(np)),
```

as required. Write $`m_e`$ for the number of sampled walks using $e$, counted once per walk even on a repeat visit. By independence the expected sum of $`\binom{m_e}{2}`$ is $`\binom M2\sum_e q_e^2=O(t)`$. Markov's inequality gives a choice with this sum at most $C t$ for a fixed $`C\ge1`$, and with every balanced partition crossed by at least $8t$ walks.

Use the vertices in the walks and the marks, at most $(1+4096L)t$ vertices. For any cut separating the required numbers of marks, let $B$ denote the set of crossing edges. Then

```math
8t\le \sum_{e\in B} m_e
\le |B|+\sqrt{2|B|Ct},
```

by Cauchy–Schwarz on the positive excesses, since $`(m_e-1)_+^2\le2\binom{m_e}{2}`$. Either $`|B|\ge4t`$ or $`|B|\ge8t/C`$. This proves the claim. Adding other edges induced on these vertices preserves it.

## Two consequences

**A connected part.** One component contains more than $7t/8$ marks. Otherwise a component has between $t/8$ and $7t/8$, or we can group small components until first reaching $t/8$. Both would give a cut with no edges. Keep the large component $`W_0`$. Every cut with at least $t/8$ marks on both sides of it still costs $ct$, by assigning the omitted components to either side.

**An ordinary expander.** Let $`B_0=1+4096L`$. Starting with $W$, split a current part of more than $7t/8$ marks along any cut with fewer than $`c/(2B_0)`$ times the smaller side's vertex count in crossing edges. Continue in the unique part with more than $7t/8$ marks. Charge the edges of a split to the discarded part, even if it was the larger side. If neither part qualifies, stop, charging the smaller side for this last step. Across all splits these charged vertex sets are disjoint, so fewer than $ct$ edges have been removed. The same grouping argument rules out stopping with no qualifying part. Thus some induced part of more than $7t/8$ marks has edge expansion at least $`c/(2B_0)`$.

For every fixed $`\eta\gt0`$ choose a small constant $`\rho\gt0`$ and $`t=\lfloor\rho n\rfloor`$. Since $`\rho\log(2/\rho)`$ tends to zero, $`B_0 t\le\eta n`$ for large $n$. The resulting expansion is a positive constant depending on $`\eta,h,\Delta`$.

We can start more generally from a simple graph where every cut with both sides at least $n/3$ has boundary at least $`\beta n`$. Delete sets of size at most half the current graph with boundary less than $`\beta`$ times their size until none exist. If the total deleted first reaches $n/3$, the deleted union has size at most $2n/3$, and its boundary in the original graph is at most the sum of deletion boundaries, less than $`\beta n`$. This is impossible. The remainder is an expander on more than $2n/3$ vertices. A bounded multiplicity graph first loses at most that multiplicity factor when parallel edges are merged. Loops never participate in these cuts.
