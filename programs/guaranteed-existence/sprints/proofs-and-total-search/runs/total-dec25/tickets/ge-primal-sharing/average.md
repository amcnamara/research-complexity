# Charging columns that survive many winner choices

**Claim.** Adding every outward fan from the earlier [all-choices example](../ge-primal/limits.md), with arbitrary literal refinements, to a proof with boundedly many choices per split does not improve the leading exponent. Partial fans and much more general terms can be admitted too. The argument below charges the complete signed identity, including the columns needed to repair errors on mixed triangles. It gives no general lower bound of this order. One reversed attachment already defeats the averaged estimate on individual columns.

## Model and scope

Use [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, section 4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). On a labeled tournament the literal $`x_{uv}`$ says that $u$ beats $v$. A column is the indicator of an outgoing star or a directed triangle, refined by fixing more comparisons. Delete inconsistent columns and repeated literals. Degree counts distinct unordered pairs in the **whole** column. Require pointwise equality to one on all tournaments. Let

```math
F(V)=1-\sum_{v\in V}\prod_{u\in V\setminus\{v\}} x_{vu}.
```

Analyze the representation of $F$ by triangle columns after fixing bare stars of coefficient one. This is without loss at degree at most $n$ on $n$ vertices. Indeed the multiplier at any star is affine in the other comparisons, equals one on transitive orders of the other labels and hence equals one everywhere by swapping adjacent pairs. Collapsing the group costs at most its original absolute mass. At **arbitrary degree** the result here requires this star normalization or a separate argument giving it. Triangle refinements themselves have no degree cap. Coefficients can be signed reals, so the lower bounds also apply to integers. Sum the absolute coefficients after merging identical columns. In the normalized model add $n$ for the full stars. The cost of each literal is included in degree and no auxiliary variables are used.

For a column $W$ use the directed graph of **all** its required literals. A vertex is reachable from a cycle if a directed path, possibly of length zero, leads to it from any vertex of a directed cycle in this graph. Write $`d^+_W(v)`$ for the number of outgoing literals at $v$. A matching means edges with disjoint endpoints, ignoring directions.

## Averaging the restriction

On $m$ labels choose $d$ disjoint ordered blocks of $b$ vertices each and a final core of size $`s=m-bd`$. Take the labeling uniformly at random. At step $h$ discard its block $B$ and keep $R$, the union of all later blocks and the core. Use the first vertex $i$ of $B$ as pivot. Within $B$ impose the given transitive order. Subtract the second evaluation below from the first.

1. Every vertex of $R$ beats $B$.
2. The pivot beats $R$, and $R$ beats the rest of $B$.

The difference sends $F$ to $F(R)$. On each column it removes all literals incident to $B$, multiplying by a scalar in $`\{-1,0,1\}`$. The same residual occurs in either evaluation. Any triangle meeting $B$ fails in both, since $R$ is an interval surrounded by a transitive order. Thus a nonzero residual of a triangle column still contains its triangle. No product of choices raises the magnitude of a single signed occurrence.

Compose all differences, average independent fair comparisons on the core and average the labeling. Call the functional $`\Lambda`$. For $`s\ge4`$,

```math
\Lambda(F)=1-s2^{1-s}\ge\tfrac12,\qquad |\Lambda(W)|\le1. \qquad (1)
```

There is a useful second description. If $j$ pivots were put first, the result is a transitive prefix of length $j$, then the fair core, then a transitive suffix. Every earlier part beats every later part. After uniform relabeling the law depends only on $j$. With $`E_j`$ denoting expectation under that law,

```math
\Lambda=\sum_{j=0}^{d}(-1)^j\binom dj E_j. \qquad (2)
```

Thus one may use either the columnwise unit bound (1) or the sum of $`2^d`$ branch bounds in (2). The distinction is important when composing with another test.

## Three ways a column is suppressed

Take any integer $`d\ge1`$ with $`m\ge 10^4d^2`$. Put $`b=\lfloor m/(2d)\rfloor`$, so that $`s\ge m/2`$, and $`t=8d`$. Then

```math
|\Lambda(W)|\le4^{-d} \qquad (3)
```

whenever **at least one** of the following holds.

1. The column contains a matching of size $t$.
2. Some vertex reachable from a cycle has at least $t$ outgoing literals.
3. Every vertex has fewer than $t$ outgoing literals.

**Matching.** Each branch law is exchangeable. Swapping the endpoints independently flips the prescribed matching edges and permutes no other matching edge. Thus the probability of matching all $t$ directions is $`2^{-t}`$. Apply (2).

**Reachability.** Every cycle in a matching assignment must be wholly in the fair core. No path from the core reaches the prefix. Thus the specified vertex $v$ is in the core or suffix. Mark $t$ outgoing neighbors. If $k$ of them are in the core, a suffix vertex cannot beat even one of those $k$, and a core vertex must satisfy $k$ independent fair comparisons. Conditional on the positions the probability of the column is therefore at most $`2^{-k}`$, also for $`k=0`$. This bound does not condition the fair bits on the cycle occurring.

Select a random subset of the $t$ neighbors by independent fair coins. Its probability of missing the core conditional on the positions is $`2^{-k}`$. Conversely a fixed subset of size $r$ misses a uniform core with probability at most $`(1-s/m)^r`$ by sampling without replacement. Averaging the coins gives

```math
E_j[W]\le \mathbb E[2^{-k}]\le(1-s/(2m))^t\le(3/4)^t.
```

Multiplying by $`2^d`$ gives (3), since $`2(3/4)^8\lt1/4`$. The argument allows arbitrary other literals, even many large vertices outside the reachability set.

**Small outdegrees.** Assume the matching test fails. The endpoints $C$ of a maximal matching cover every edge and number fewer than $`2t`$. Let $Z$ contain $C$ and all outneighbors of $C$. Then $`|Z|\le 2t^2`$ and **every edge head** belongs to $Z$. There is no indegree hypothesis.

Condition on block sets, leaving pivots independently uniform in their blocks. One may first sample a random auxiliary order per block and then move the chosen pivot to the front. A positive difference at the step requires an edge from the retained side to the pivot, hence the pivot lies in $Z$. A negative difference requires a nonempty set of edges going from the block to the retained side, all from the pivot. Such a pivot is unique if possible. These tests concern only the original edge set restricted to the current labels, which is independent of earlier choices. Even with arbitrary internal literals the number of possible pivots is at most $`|Z\cap B|+1`$. Hence the probability of surviving all choices is bounded by

```math
\prod_{h=1}^{d}\frac{|Z\cap B_h|+1}{b}
\le \left(\frac{2t^2+d}{bd}\right)^d
\le 4^{-d}.
```

The first inequality is arithmetic-geometric mean and disjointness. The second uses $`bd\ge m/2-d`$. This proves (3).

In particular, if all columns satisfy the union of these tests on the original set, triangle mass is at least $`4^d/2`$. One may take $`d=\lfloor\sqrt m/100\rfloor`$. This special case only concerns restricted supports. A cheap certificate has to include a column with a small matching, a large outward degree and **no** equally large outward degree reachable from a cycle.

## Mixing with the earlier recursive class

Write $`L=\log_2 n`$ and now use $`d=\lceil L^2\rceil`$. For sufficiently large $n$, start with the fixed chain from [equation (5) of the previous ticket](../ge-primal/limits.md), halving the retained size, and stop just before another halving would leave fewer than $`10^4 d^2`$ labels. Thus the remaining size $m$ is $`\Theta(L^4)`$. Fix the sets and auxiliary orders, average independent uniform pivots, and finish on those $m$ labels with the test above. The roles of fixed and random sets are separate here.

For any original triangle column $W$ let $`W_*`$ be its residual on the last $m$ labels. For fixed-chain step $h$ let $`a_h`$ be the discarded size and $`q_h(W)`$ the number of pivots producing nonzero difference on the current residual. The absolute value of the combined test on $W$ is at most

```math
\left(\prod_h\frac{q_h(W)}{a_h}\right)|\Lambda(W_*)|. \qquad (4)
```

This follows by conditioning on the pivot sequence. The residual is independent of the surviving sequence, apart from the product of its signs. A failed step contributes zero.

Allow each column separately to meet either of these conditions, on one common fixed chain.

* It has at most a constant $K$ choices per fixed-chain step.
* Its residual satisfies **any** of the three tests for (3).

For the first kind use (1). If the number of fixed steps is $r$, then $`r=L-O(\log L)`$ and $`\log_2 a_h=L-h-1+O(1)`$ for indices starting at zero. The product in (4) is at most $`2^{-L^2/2+O_K(L)}`$, since the omitted end of the arithmetic sum costs only $`O((\log L)^2)`$. For the second kind use (3) and bound each fixed-chain ratio by one. The combined value on $F$ remains at least one half. By linearity and the triangle inequality **every** such proof has triangle mass at least

```math
2^{L^2/2-O_K(L)}. \qquad (5)
```

In particular this permits **all** triangle-rooted full fans and their arbitrary refinements at once. If a fan survives the first chain, its triangle remains and its center has at least $`m-2`$ outgoing edges there. Even a directed path to a large partial fan suffices if retained. A column with every large vertex reachable before the cuts still meets the condition after any surviving cut. A path from a retained cycle to a retained vertex cannot leave and reenter the retained interval. No new outedges arise.

This is a strict enlargement. A triangle in the final core with one of its vertices beating all other labels outside the triangle survives every fixed-chain pivot. Even if one can choose the chain after seeing the support, including these fans for all labeled triangles defeats every bounded-choice chain. The enlarged family can include them regardless of chain. Even actual identities can witness strict inclusion at degree $n$. To the earlier pivot construction add, for each fan, the zero relation obtained by splitting the fan with one outward leaf edge omitted into its two literal refinements. Use the two refinements positively and the shortened column negatively. A surviving projection of each term retains at least $`m-3`$ outward edges at the cycle vertex. The full fans retain positive coefficients after merging since every negative addition has smaller degree and the original coefficients are at worst minus one, taking two copies of each zero relation. This observation concerns class containment only and offers no saving. Literal restrictions, negative signs and multiplicities of all repair terms are charged in (4)–(5). A repair outside both conditions remains a possible escape.

The [earlier pivot construction](../ge-primal/proof.md) belongs by its single surviving pivot property and matches the leading exponent. The cheaper [direct difference benchmark](../ge-primal/difference.md) costs $`2^{(L^2+L)/2+O(1)}`$ with signed units at degree $n$. These are upper bounds on the unrestricted optimum. The present comparison concerns its possible improvement within the enlarged class.

## A source that escapes the average

Take one oriented triangle on three labels and distinguish a fourth vertex $y$. Require $y$ to beat every vertex outside the four and one designated triangle vertex. This is a connected column of degree $m$ with a unique triangle. Set $`p=\binom{s}{3}/(8\binom{m}{3})`$. The triangle must occur inside the core, with probability $p$. Conditional on this, for $`j\ge1`$ the only way to satisfy the column is for $y$ to come first, with probability $`1/(m-3)`$. For $`j=0`$ it must be in the core and win $`s-3`$ independent comparisons there. Equation (2) gives

```math
\Lambda(W)=\frac{p}{m-3}\left(\frac{s-3}{2^{s-3}}-1\right). \qquad (6)
```

For the chosen sizes this has magnitude $`\Theta(1/m)`$. Reversing only the connecting literal instead makes $y$ reachable and (3) applies. In fact the outward triangle fan itself has response $`p\,2^{-(s-3)}`$. Thus treating all connected triangle terms as reachable, or using just the largest degree without the orientation, would be unsound. This failure occurs already at the minimum degree. It refutes the uniform estimate for this test, without exhibiting a cheaper identity.

[Exact control](average.py) compares the two descriptions on eight labels, two blocks of two and a core of four. It gives $`1/224`$ on the triangle-rooted fan and $`-1/1120`$ on the source example. It also checks all $`3^9`$ literal patterns meeting a three-by-two cut and verifies the explicit numerical inequalities on larger parameters. Run `python3 -B average.py` from this directory. The asymptotic bounds are hand arguments.
