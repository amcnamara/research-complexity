# Short exchanges without a list restriction

Write $`t=w/n\gg\ln n`$, $`k=O(\ln n)`$ and $`\theta_0=1/1024`$. Let $Y$ be any monotone map satisfying $`|Y(x)\setminus x|\le n`$ on every board. For each partial permutation $Q$ of size at most $k$, let $`F(Q)`$ be an arbitrary fixed set of forbidden cells.

**Short exchange lemma.** For uniform $`\pi`$ the following event has probability $`n^{-\omega(1)}`$.

* Some $`Q\subseteq\pi`$ of size at most $k$ has $`|F(Q)|\ge w/2`$.
* There is a permutation $`\sigma_\pi\subseteq Y(\pi)`$ with $`m=|\sigma_\pi\setminus\pi|\le\theta_0 n`$ avoiding $`F(Q')`$ for **every** $`Q'\subseteq\pi`$ of size at most $k$.

Use the same witness in both the counting and the activation argument. We prove the claim by contradiction on a sequence where the event has inverse polynomial probability. Choose a witness on each such permutation. As in [the very few changes case](exposure.md#very-few-changes), $`m\le t/64`$ contributes at most $`\exp(-\Omega(t))`$ uniformly, without any pool condition. Fix a single $`m\gt t/64`$ losing at most a further factor $n$. Use [the reservoir lemma](reservoir.md), with $`M=\ln n`$, $`\theta=m/n`$, $`\chi=n/m`$. We have an inverse polynomial density family with new cells $`D_\pi=\sigma_\pi\setminus\pi`$ in $E$ and hit patterns $`H=\pi\cap E\subseteq R`$. Each such $H$ has size $`h\le K=O(M/\ln M)`$. In particular $`h=o(m)`$. Its pool $`B_H\subseteq E`$ is disjoint from $H$ and has at most $n$ cells.

## The residual experiment with prescribed edges

We first give the conditional version of [the exposure estimate](exposure.md). Fix one $H$. Say $r$ of its pairs change, meaning their rows belong to the $m$ changed rows and their columns to the $m$ changed columns. The other $`h-r`$ pairs are unchanged on the complementary square. These are the only possibilities because both witnesses are permutations. Specify a fixed partial matching $A$ of $`s\le2r`$ new edges in $`B_H`$ covering the row and the column of every changed pair of $H$ and touching no endpoint of the unchanged pairs. In the application $A$ consists of exactly the new edges at these changed endpoints. Discard inconsistent specifications.

Pad $`B_H`$ to $n$ positions. Include $A$ and sample $`m-s`$ further positions uniformly from the other $`n-s`$ positions. Reject dummies, conflicts and edges touching unchanged pairs, keeping a matching $D$ on $I,J$. Draw the two uniform bijections on the changed and complementary squares conditional on $H$, independently. Use $D$ on $I$ and the complementary bijection elsewhere for the tested witness. The input uses both bijections. Allow extra equalities of witness and input. Do **not** condition on any other hits, any circuit output or membership in the original event.

The probability of passing the initial matching test and meeting the forbidden-set requirements of the lemma in this experiment is at most

```math
\exp(-\Omega(t)),                                                    \qquad (14)
```

uniformly in all specifications. We detail why the exposure argument survives. If this failed, pass to a sequence with success probability $`\exp(-o(t))`$.

1. Treat every position conflicting with $A$ or with an unchanged pair as a dummy. For the residual positions put $`\theta'=(m-s)/(n-s)\sim\theta`$. In the [independent sampling estimate](exposure.md#sampling-a-possible-change-set-first) use $`\theta'`$ and $`\lambda=1/128`$. The chance of a valid matching must be at least $`\exp(-o(t))`$. Thus the number of dummies plus the number of edges at heavy vertices of degree at least $`\lambda/\theta'`$ is $`o(t/\theta')=o(n)`$, and there are $`o(t)`$ such vertices. The comparison costs at most $`n+1`$ and $`\theta'\le1/1024`$.
2. Place $A$ first in a fixed order and order the remaining matching uniformly. Reveal the index permutation giving the input bijection in those indices. It is uniform subject to the $r$ specified images among the first $s$ indices, with exactly $`(m-r)!`$ choices for every ordered matching. Show $A$, the unchanged pairs, a fraction $`\delta=10^{-5}`$ of the remaining matching positions and the same fraction of the remaining complementary input pairs, rounding down. Reveal the first positions of the random order and uniform complementary rows. As in [the unconditioned exposure](exposure.md#reveal-without-determining-the-remaining-changes), an input pair on the changed side becomes visible when both corresponding positions are shown.
3. On a successful underlying draw, a witness record of at most $k$ pairs needs at most $`2k`$ extra specified matching positions and $k$ complementary pairs shown. The random order and complementary sampling include them with probability at least $`(\delta/2)^{3k}=\exp(-o(t))`$. This uses $`k=o(m)`$ and a fresh random order after fixing the bijections. Remove the endpoints of all shown positions and pairs, including the initially prescribed ones. For measuring availability discard heavy vertices too. The heavy and specified endpoints alone cost $`o(w)`$ cells and $`o(n)`$ positions in addition to the dummies, since $`(s+h+k)/\theta'=o(n)`$. Each remaining cell or edge has probability at most $`4\delta`$ of further loss. With probability at least one half by Markov, some visible record retains at least $`w/4`$ forbidden cells and at least $`n/2`$ light real edges remain available. Select a record by the reveal alone.
4. Given this reveal, unshown matching positions are uniformly ordered among feasible matchings avoiding all exposed endpoints. All original ordered choices had equal probability. The index permutation and the complementary sample have probabilities independent of the compatible choice, using $`(m-r)!`$ and the fixed complementary size $`n-m-h+r`$. The unshown complementary bijection remains uniform given the full matching. No condition on avoidance has been imposed.
5. The [switching count](exposure.md#switch-the-remaining-edges) still bounds simultaneous coverage of $b$ given light rows by $`(3\lambda)^b`$, and similarly for columns. At least $`n/2-2(m-s)\lambda/\theta'\ge n/3`$ replacements are available and there are at most $`(m-s)\lambda/\theta'`$ preimages. The same exponential moment hence leaves at least $`w/8`$ forbidden cells on the free complementary square except with probability $`\exp(-\Omega(t))`$. There the tested witness is the uniform bijection. Avoidance costs at most $`e^{-t/16}`$.

This contradicts the lower mass of a successful reveal with avoidance. The argument uses a single witness avoiding all certified sets, as the visible record selected in step 3 can differ from the one used to lower bound its success probability. This proves (14).

## Exact price of the prescriptions

For a fixed valid $D$ we need $`\pi(I)=J`$ and the specified images $H$. The first condition costs $`1/\binom nm`$. The second has conditional probability

```math
\frac1{(m)_r(n-m)_{h-r}}\le 2^h n^{-h}\theta^{-r}
```

eventually, where falling factorials are used. The remaining conditional law is exactly the pair of bijections just used. Summing over all $D$ containing the specified $A$ converts the first factor into the subset experiment in (14), times

```math
\binom{n-s}{m-s}\bigg/\binom nm=\frac{(m)_s}{(n)_s}\le\theta^s .
```

For this specification we may therefore charge at most

```math
2^h n^{-h}\theta^{s-r}\exp(-\Omega(t)).                              \qquad (15)
```

We must sum over **all** admissible choices of $H$, its changed pairs and $A$. One cannot simply ignore the term $`\theta^{-r}`$ from the images, and charging two separate edges for every changed pair can count a shared edge twice in the exponent.

## Chains and cycles of prescribed pairs

Order $H$ in $h$ slots. Mark each slot changed or unchanged. On the changed slots draw a directed link from slot $a$ to slot $b$ if the new edge from the row of $b$ goes to the column of $a$. Use a link only when both these endpoints are prescribed by changed pairs. There are no loops since $`B_H\cap H=\varnothing`$. Every slot has indegree and outdegree at most one. Write $l$ for the total number of links. Since $A$ consists precisely of the new edges incident to changed prescribed endpoints, we have $`s=2r-l`$. The exponent $`s-r=r-l`$ is exactly the number of directed paths, including isolated changed slots. Cycles contribute zero to this exponent.

There are at most $`2^h(h+1)^h`$ choices of change flags and links on the slots, by specifying a successor or its absence. We can overcount incompatible assignments. For a fixed such pattern, count cells and incident edges with weight $`\theta`$ for every path. The bounds $`u_i,v_j`$ and the sets $R,E$ are fixed across all assignments by [the reservoir lemma](reservoir.md). An edge at an unlinked endpoint may depend on the entire assignment. Once all hit pairs have been specified, the number of choices at any such endpoint is bounded by its corresponding degree bound, independent of that assignment. We can thus use the product of the degree bounds and sum separately over components.

* An unchanged slot has at most $`|R|=O(n)`$ choices. A cycle of length $a$ can be specified by its $a$ internal edges in $E$, giving at most $`|E|^a`$ choices. Indeed these edges determine every row and column of its slots.
* A path with one slot has one unlinked row and one unlinked column. Its weighted count is at most

```math
\theta\sum_{(i,j)\in R}u_i v_j
\le\theta\left(\sum_j v_j\right)\max_j\sum_{i:(i,j)\in R}u_i
\le n M^{O(1)} .
```

* In a path with $`a\ge2`$ slots specify the $`a-1`$ internal edges in $E$. This fixes all the prescribed pairs except for the first row and last column. In particular it fixes the first column $j$ and last row $i$. By (10) the sum of the first row weights over available neighbors of $j$ is at most $`\chi M^{O(1)}`$, and the last column has the same bound using $i$. The total is at most

```math
|E|^{a-1}\theta\chi^2 M^{O(1)}\le (O(n))^{a-1}\chi M^{O(1)}
\le n^a O(1)^a M^{O(1)}.
```

Thus the sum of the weights for fixed slots and pattern is at most $`n^h M^{O(h)}`$, with value one at $`h=0`$. Using (15) the total family probability is at most

```math
\exp(-\Omega(t))\sum_{h=0}^K 4^h(h+1)^h M^{O(h)}
\le \exp(-\Omega(t)+O(M))=n^{-\omega(1)} .
```

This contradicts the retained inverse polynomial density. All losses from thinning and the sum depend on the original fixed density exponent, which was arbitrary. No union over $`n^{O(\ln n)}`$ pools or record choices is required. This proves the short exchange lemma under just the actual monotone addition constraint. Together with [the template analysis](informative.md#positive-error-per-original-call) it reaches the original cutoff.
