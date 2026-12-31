# One weighted matching test against every decoder policy

**RIGIDITY · unrestricted necessary condition.** The pair test used the probabilities of a particular policy on a particular subgrid. Here a single weight on pairs is fixed **before** choosing the query or its list. The weight is an average of uniform measures on large matchings. A polynomial pointwise lower bound on the paid weight must have positive mean.

Take $`K=u^4`$, $`L=u^3`$, $`P=\lceil16\log u\rceil`$. Suppose one real dictionary serves the whole grid with worst list length $`s\le c u^2/\log u`$ for sufficiently small absolute $c$ and sufficiently large $u$. A feasible list below means any list of length at most $s$ whose span contains $`E_a`$. There are a probability vector $y$ on unordered pairs of indices and a real polynomial $f$ of total degree at most $`4P`$ such that

```math
 \mathbb E_{\rm grid} f(a)\ge c/u^3,\qquad\space
 f(a)\le \sum_{\{i,j\}\subseteq S\setminus D} y_{ij}
 \quad\text{for every }a,\ \text{every feasible } S,\ \text{every } |D|\le u/8 .
 \qquad (26)
```

For a constant $`c_1\gt0`$, the vector $y$ is a convex combination of uniform edge laws on matchings of size $`m=\lfloor c_1 u^2\rfloor`$. In particular its mass incident to any one label is at most $`1/m`$. The polynomial is allowed to take negative values. This is a lower certificate for the cost measured by $y$, not an annihilator of feasible queries.

## Moment robustness of (7)

Allow any probability distribution on triples $`(a,S,D)`$ as in (26) whose $a$ marginal matches all grid moments up to degree $`4P`$. Use a feasible decoder row space for each triple and impose zero coefficients on $D$ as local suppression. The group statement [rank.md (7)](rank.md#stronger-statement) still holds with smaller absolute constants. We verify every distribution-dependent change.

Put $`x_j=2a_j/(K-1)-1`$. On the uniform grid, coordinates are independent, symmetric, bounded by one in magnitude, with variance $`(K+1)/(3(K-1))\ge1/3`$. After centering, all the needed high probability statements use polynomials of degree at most $`4P`$.

1. For any real vector $v$, the $`2P`$-th moment of $`x^\top v`$ is at most $`2(2P\|v\|^2)^P`$ on the grid. Indeed the sign exponential moment bound still holds conditional on the absolute values. Integrate its two-sided tail, using $`P!\le P^P`$. The same estimate with $`\|v\|^2=u`$ holds for $`\sum_j(x_j^2-\mathbb E x_j^2)`$ by Jensen, subtracting an independent copy of the squares and conditioning on the magnitudes of the symmetric differences. These two moment inequalities carry over to the matched law. Hence $`\|x\|^2\ge u/6`$ outside probability $`u^{-30}`$, by Markov for large $u$. In particular the zero query has negligible mass as well, by the same upper deviation estimate at squared norm $u$. For any fixed nonzero $v$, the squared linear form exceeds $`1024\log u\,\|v\|^2`$ with probability at most $`2(2P/(1024\log u))^P\le u^{-30}`$.
2. The [target proof](rank.md#protecting-the-target-from-a-fixed-discarded-space) up to (10) is deterministic given the finite law, using the zero-query bound just proved. Take $`\delta=10^{-5}`$. For $`X(x)=P_H(x\otimes\cdot)`$ consider $`\mathrm{tr}((X(x)^\top X(x))^P)`$, a polynomial of degree $`2P`$. Its expectation on the grid is at most $`u^2(65\pi\delta u/2)^P`$. Indeed, condition on magnitudes, multiply the $`X_i`$ in [the moment proof](rank.md#moment-proof-of-11) by those magnitudes and keep the same two variance upper bounds. There the expected operator norm to power $`2P`$ is bounded by $`u(65\pi\delta u/2)^P`$. Passing to trace loses at most another $u$. Thus under the matched law the probability of $`\|X(x)\|_{\rm op}^2\gt u/12`$ is at most $`u^2(390\pi\delta)^P\le u^{-30}`$.
3. On the good event projection off $H$ therefore retains half the squared norm on the sign-replacement space $`x\otimes V'`$. For each fixed matrix $A$ in the upper energy estimate, its squared projected norm onto that space is $`\|x^\top A\|^2/\|x\|^2`$, at most $`6144(\log u)\|A\|_F^2/u`$ outside an exceptional probability at most $`(u+2)u^{-30}`$. The bounds after (12) hold with changed absolute constants. The floor on the weights absorbs the exceptional terms as before. The balancing, rank and lower energy steps impose no independence between the list, suppression or query.

This gives (7), including its fixed global deletion allowance, for every such law. Taking the uniform law also extends the matching conclusion in [rank.md](rank.md) and the hierarchy test to the entire grid. For [the hierarchy proof](hierarchy.md), replace $`2^{-u}`$ in the omitted mass by $`u^{-30}`$ and increase the upper-energy constant as above. The fact that the arbitrary law has finite support is enough for (21).

## Exchange of quantifiers

For any matched triple law, form the graph of edges whose survival probabilities $`\Pr[i,j\in S\setminus D]`$ exceed $`\epsilon/(4u^3)`$, using the smaller constant in (7). This graph has no vertex cover of size $`\epsilon u^2`$ or less. Otherwise ignore that cover and use singleton weights $`w_i=(\mu_i+s/L)/(2s)`$ with $`\mu_i=\Pr[i\in S]`$. The weight sum is at most one, $`\mu_i\le 2s w_i`$ and every survival probability off the cover is at most $`\epsilon/(4u^3)\le \epsilon u^3w_iw_j`$ since $`w_i\ge1/(2L)`$. Then all three inequalities hold if $`c\le\epsilon/2`$, impossible. Endpoints of a maximal matching cover the graph, so there is a matching of size $m$ for $`c_1=\epsilon/4`$.

Minimize over triple laws with the fixed moment constraints and maximize over uniform edge laws on matchings of size $m$. The payoff is the expected weight surviving inside $`S\setminus D`$. For every triple law the maximum is at least $`\epsilon/(4u^3)`$. Both strategy sets after mixing are nonempty compact polytopes. Finite minimax yields a single mixture $y$ attaining this guarantee against every triple law. For this $y$ the minimization is a finite linear program with equality constraints for monomials of degree at most $`4P`$, including the constant, and nonnegative triple weights. It is feasible and bounded. Its dual has one free coefficient per monomial, objective the polynomial's grid mean, and one upper constraint per triple exactly as in (26). Strong duality proves (26) with $`c\le\epsilon/4`$.

## Why this is still insufficient

Even the [prescribed flow lists](boundary.md) pass this stronger necessary condition when the only policies tested are the prescribed lists and their deletions. For each matched pair of graph vertices and each matching symbol, there are $q$ possible local labels at each endpoint consistent with it. Choose a uniform bijection between those two sets. Together these bijections give a perfect matching on the $`L'`$ used labels. Keep a uniform subset of $m$ matched edges. This is possible for large $u$ since $`L'/L\to1`$. Use the resulting average of uniform laws as $y$.

Each nonzero query contains one compatible label pair per graph matching edge. A fixed such pair has mass $`2/(L'q)`$. At least $`n/2-u/8`$ pairs survive, so their total mass is at least $`1/(2q^3)`$, which is at least $`1/(2u^3)`$. At zero use the empty list. The linear polynomial $`f(a)=\sum_j a_j/(2u^4(K-1))`$ fits below these payments and has grid mean $`1/(4u^3)`$. This calculation tests the matching and moment requirements, not the unavailable global dictionary. A further argument must use more than a common weighted certificate on those incidences.

## Even changing the query law cannot force (7) on the larger example

In fact the larger family of [boundary.md](boundary.md), with $`n=4\lceil100u\log^2 u\rceil`$, can evade the grouping and hierarchy frequency tests simultaneously for **every** law matching the grid moments through degree $`4P`$. Two details strengthen the uniform marking estimate.

First fix a marking rule at one of the finitely many thresholds there. Its probability of catching at least $`\beta n`$ incidences on any one random nonzero query list is at most $`2^{-2n}`$. Across the $`u^{4u}`$ queries the probability that $`u^3`$ or more distinct queries are caught is at most

```math
 (u^{4u} 2^{-2n})^{u^3}.
```

Independence is needed only across **different queries**, even if their lists happen to agree. This bound beats $`2^{3nq}`$ choices of marks since $`q=O(u)`$. Thus simultaneously every such rule has fewer than $`u^3`$ exceptional queries. Intersect this high probability event with the earlier expansion and impossibility events.

Second, every fixed grid point $`x^0`$ in centered coordinates has probability at most
```math
 2(288P/u)^P=u^{-\Omega(\log u)}
```
under every matched law. Indeed on the grid $`Z_j=(x_j-x_j^0)^2`$ are independent in $`[0,4]`$, each with expectation at least $`1/3`$. The same independent-copy argument gives $`\mathbb E|\sum_j(Z_j-\mathbb E Z_j)|^{2P}\le 2(32Pu)^P`$, which transfers by moment matching. At the fixed point the absolute deviation is at least $`u/3`$.

Hence even polynomially many marking rules have negligible total exceptional mass for any such law. The remainder of the cut argument (24)–(25) uses only the probabilities under the chosen law and its expected budgets, so survives unchanged. This strengthening concerns the larger prescribed lists. It makes no assertion about arbitrary fitted dictionaries. It uses no identification of a grid point from its moments.
