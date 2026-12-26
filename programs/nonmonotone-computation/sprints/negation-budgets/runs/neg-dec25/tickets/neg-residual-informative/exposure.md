# The fixed pool can be used adaptively

Here is a refinement of [the short calculation](short.md). It removes the cost of summing over partial permutation records. It does **not** require any original cells to be kept. The chosen subset of added cells may depend on all earlier replies.

Take $`t=w/n\gg\ln n`$, $`k=O(\ln n)`$, a fixed pool $B$ of at most $n$ cells and arbitrary fixed sets $`F(R)`$ indexed by partial permutations of size at most $k$. Let $`\theta_0=1/1024`$. For a uniform permutation $`\pi`$, consider the following event.

1. At least one $`R\subseteq\pi`$ has $`|R|\le k`$ and $`|F(R)|\ge w/2`$.
2. A permutation $`\sigma`$ with $`D=\sigma\setminus\pi\subseteq B`$ and $`m=|D|\le\theta_0 n`$ avoids $`F(R')`$ for **every** $`R'\subseteq\pi`$ of size at most $k$.

Its probability is

```math
\exp(-\Omega(t))                                                     \qquad (8)
```

or smaller, uniformly over the sets and the pool. We give a proof by contradiction along any sequence with probability $`\exp(-o(t))`$. There is then a single $m$ costing only another factor $`n+1=\exp(o(t))`$.

## Very few changes

If $`m\le t/64`$, every set in the second condition has at most $m$ hits in $`\pi`$. Use the [partial reveal and thinning argument](https://github.com/amcnamara/research-complexity/blob/94f982c50be57e45a760625a20451e1e5022cbff/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-additions/repair.md#a-permutation-hitting-at-most-a-few-certified-zeros) with the following constants. Reveal $`\lceil n\sqrt{k/t}\rceil`$ random rows for $`k\ge1`$. This contains any fixed witness with probability $`\exp(-o(t))`$ and, conditional on its inclusion, leaves at least $`w/3`$ of its cells off the exposed endpoints with probability at least half. This follows from the $`2kn`$ loss at the witness and expected further loss at most $`2\lceil n\sqrt{k/t}\rceil |F(R)|/(n-k)`$. Choose the largest remaining set among revealed witnesses. When $k=0$ just use the empty record. On the remaining square of side $M$ the permutation is uniform. If $J$ counts hits in the chosen $v$ remaining cells, the elementary avoidance estimate applied after retaining each independently with probability one half gives

```math
\Pr[J\le m]\le 2^m\left(\frac{1+e^{-1/(2M)}}{2}\right)^v
\le \exp((\ln2)t/64-(1-o(1))t/12)
```

for $`v\ge w/3`$. This rules out the proposed sequence. No fixed pool was needed in this case.

## Sampling a possible change set first

Now $`t/64\lt m\le\theta_0 n`$. Pad $B$ with dummies to $n$ positions. Draw an ordered uniform sample of $m$ different positions. Reject unless they form a real matching $D$. Write $I,J$ for the used row and column sets. Choose the bijection $`\pi:I\to J`$ by an independent uniform permutation of these $m$ indices, sending each sampled row to the column of its image index. Complete $`\pi`$ independently and uniformly on the complementary square.

The probability of the original event at this $m$ is bounded by the mass in this experiment where the two requirements hold with this $D$, allowing even a dummy change on which the input and witnessing edge coincide. Indeed for each fixed candidate $D$ the original permutation must take $I$ to $J$, of probability $`1/\binom nm`$, then has exactly this conditional law. Sum the probabilities over candidates. In particular the initial matching test passes with probability at least $`\exp(-o(t))`$ under the contradiction hypothesis.

Put $`\theta=m/n`$, $`\lambda=1/128`$. Call a vertex heavy if its degree in $B$ is at least $`\lambda/\theta`$. Then the total number of dummies plus edges incident to heavy vertices is $`o(t/\theta)=o(n)`$, and there are $`o(t)`$ heavy vertices. To see this sample independently with probability $`\theta`$ and condition on the count as in [the fixed test](short.md). Dummies give a factor at most $`e^{-\theta}`$ each. For a row of heavy degree $b$, partition its incident cells into disjoint groups of $`g=\lfloor\lambda/\theta\rfloor\ge8`$ cells, ignoring any remainder. Each full group has probability at least

```math
\binom g2\theta^2(1-\theta)^{g-2}\ge c_\lambda\gt0
```

of at least two selections, since $`g\theta\ge\lambda/2`$. There are at least $`b/(2g)`$ such groups. Disjoint groups give independent obstructions, hence the real matching probability is at most $`(n+1)\exp(-c'_\lambda\theta\sum b)`$ over heavy rows. Do the column bound separately. This proves both conclusions by $`\ln n=o(t)`$.

## Reveal without determining the remaining changes

Fix a small constant $`\delta=10^{-5}`$. Expose the index permutation and the first $`\lfloor\delta m\rfloor`$ positions of the ordered matching. This reveals a pair of $`\pi`$ whenever both indices of that pair are exposed. Also expose the pairs of $`\pi`$ on $`\lfloor\delta(n-m)\rfloor`$ uniform rows of the complementary square, independently given the sample and permutation. Remove the two endpoints of every exposed matching position and every exposed complementary pair. For measuring available area only, discard the heavy vertices too.

Look for an eligible record $R$ from the visible pairs whose $`F(R)`$ retains at least $`w/4`$ cells after this removal. Require also at least $`n/2`$ real pool edges still available after removal. If successful choose one such $R$ by a fixed rule.

On any draw satisfying the two requirements, the reveal succeeds with probability $`\exp(-o(t))`$ or greater. To make the random order explicit one can choose the unordered matching, the two bijections and then a uniform ordering of the matching, expressing the first bijection in those indices. For a chosen witness it suffices to sample at most $`2k`$ prescribed matching edges and at most $k$ complementary pairs. The cost is at most $`(2/\delta)^{3k}`$ in inverse probability since $`k=o(m)`$. The heavy endpoints and the required positions remove $`o(t)n=o(w)`$ cells and $`o(n)+O(k\lambda/\theta)=o(n)`$ pool edges, using the degree bound on light vertices. For every other cell or pool edge the probability to lose an endpoint to a further sample is at most $`4\delta`$ eventually, by counting the at most two positions touching it. Markov leaves both counts above their required levels with probability at least one half.

Given only a successful reveal, the remaining matching positions are uniformly ordered among matchings of the required size avoiding the exposed endpoints. They are allowed to use heavy vertices. The original probability of any ordered matching was constant. For every compatible choice the exposed index permutation has the same probability, and so does the prescribed sample of complementary pairs, since the sizes of those two complementary shores are fixed. All tests on the reveal involve only exposed information. Conditional on the remaining matching, the unexposed complementary bijection is uniform.

## Switch the remaining edges

Under this conditional law any $r$ specified light rows are simultaneously covered by remaining matching positions with probability at most $`(3\lambda)^r`$. Given a matching covering them, remove the edge of the first prescribed row and replace it in its position by an available edge of light endpoints disjoint from the other positions. There are at least

```math
n/2-2m\lambda/\theta\ge n/3
```

choices since each other position can exclude at most $`2\lambda/\theta`$ edges of the light pool. Every resulting matching still covers the other prescribed rows. It has at most $`m\lambda/\theta`$ preimages with choices, by choosing the position and the old edge at that row. This gives the ratio $`3\lambda`$ per step. Likewise for columns.

Take row weights $`u_i`$ equal to counts of the selected surviving cells divided by $n$, and write $`U=\sum_i u_i\ge t/4`$. With $`Z_i`$ indicating coverage by remaining matching positions, expanding the exponential as a product of $`1+(e^{u_i}-1)Z_i`$ yields

```math
\mathbb E[e^{\sum_i u_i Z_i}]
\le\prod_i(1+3\lambda(e^{u_i}-1))
\le\exp(3\lambda(e-1)U).
```

As $`3\lambda(e-1)\lt1/4`$, the chance of losing a quarter of the weight to rows is $`\exp(-\Omega(t))`$, and similarly to columns. Otherwise at least $`w/8`$ selected cells lie on the unexposed complementary square. There $`\sigma`$ agrees with $`\pi`$. The [elementary fixed-set estimate](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#two-counting-facts-for-a-single-call) bounds avoidance by $`e^{-t/16}`$. Thus the successful reveal and avoidance cost $`\exp(-\Omega(t))`$, contradicting the lower mass $`\exp(-o(t))`$. This proves (8).

## Consequence for the circuit

In [the circuit argument](informative.md), split at $`m=\theta_0 n`$ in place of $`n/4`$. In [the template estimate](templates.md), for $`\theta\ge\theta_0`$ replace the constant eight in the conditional price by $`2/\theta_0`$, and take the smaller positive minimum for the collision exponent on $`[\theta_0,1)`$. Increase the fixed $K$ accordingly. The proofs through (4), the segment estimate and the simultaneous trees are unchanged.

For the small side use (8). A spurious representation outside the earlier errors has one eligible base record, and the same true matching avoids every certified zero set. Thus the original polynomial cutoff $`w=O(n\ln n)`$ follows whenever at each site the additions on successful permutations lie in one of a **polynomial list of fixed pools**, each of at most $n$ positions. The list can be particular to the site and draw. This hypothesis concerns only the new edges of one selected witness per permutation. Arbitrary adaptive deletion, activation, reuse and choice among the pools are permitted. The high-side fixed mask upper uses no new cells and applies as before. For unrestricted additions (8) removes the certificate factor from (5). The cost of selecting the pool still matters.
