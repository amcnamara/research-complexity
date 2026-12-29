# Closing sparse constraints with four-position guards

Take $u$ positions with the [sparse hypotheses](base.md) using $U=u$. In addition, for every possible label $j$ assume at most $`O(u^2z^{-1800})`$ ordered pairs $a,d'$ of distinct positions realize the conflict in (1) below.

```math
(S_a\text{ slot 2}=j)\quad\text{with}\quad(P_{d'}\text{ slot 1}=a). \qquad (1)
```

A slot is numbered from one within its record. One can reserve positions with exceptional $j$ before invoking this estimate. The extra hypothesis is important because (1) describes an incoming link at the position carrying the test. In particular banning every reciprocal link pair takes only $O(u^2)$ conflicts and destroys the previous [two-position guards](../bit-name-exclusions/loops.md#cross-wired-guards).

**Claim.** With $`F_u=1+2u+8(u)_2+128(u)_3`$ and falling factorials, the number of satisfying prints with only the zero loop is at least

```math
F_u^{2u}\exp\big(-O(\textstyle\sum_r\delta_r+z^{600}+\log^2 u)\big). \qquad (2)
```

## Guard equations

Reserve $`g=\lceil\log_2 u\rceil`$ disjoint ordered quartets $`(a,b,c,d')`$. In the first slots of $`S_a,P_b,S_c,P_{d'}`$ place $`b,c,d',a`$ respectively. The second slot of $S_a$ will test a base label $j$. When this quartet is used, make these four outputs

```math
S_a(v)=v_j\land\neg v_b,\quad P_b(v)=v_c,\quad
S_c(v)=v_{d'},\quad P_{d'}(v)=v_a .
```

Set the companion records and all unused quartets identically to zero. On a mutual tail $v$ the equations give $`v_a=v_c=0`$, $`v_b=v_{d'}=v_j\land\neg v_b`$. Thus both remaining guard bits and the tested bit must vanish. The zero base tail extends uniquely by zeros. [Quartets.lean](Quartets.lean) verifies elimination once a covering assignment of tests is supplied.

## Random reservations

Sample the $4g$ positions uniformly without replacement. Sample **all** other guard names, including a default second slot of each $S_a$, independently and uniformly among the $u$ positions. Call this the default plan. For probability upper bounds we can first draw position indices independently and then condition on their distinctness, at cost $1+o(1)$.

With probability $1-o(1)$ the plan has valid distinct names in each triple, no unary ban and no internal or cross-guard conflict. Indeed each literal has a uniform name independent of its own position before conditioning, and each row has small unary load. For any two slots of the plan, their two (position, name) pairs involve at least three independent uniform indices. This follows because the four special links form a directed four-cycle, with neither reverse pairs nor repeated edges. Filler variables are separate even at the same position. Thus each conflict has probability at most $`u^{-3}`$ at a given pair of slots. Sum over $`O(g^2)`$ pairs and $`O(u^2 z^{600})`$ conflicts. Failure of distinctness within a row costs $O(g/u)$.

For a legal plan let the base positions be the other $U=u-4g$ coordinates. Require all their names internal. Ban also all base literals conflicting with default guard choices. The extra normalized unary mass is $`O(gz^{-2000})`$ by the degree bound. Row and column maxima are still $`O(z^{-1800})`$, and the squared sum remains bounded. Thus [the base estimate](base.md) holds uniformly for every such plan. Draw a uniform satisfying base. It has at most a fixed constant $h_0$ nonzero mutual tails with probability at least $3/4$ by Markov's inequality, increasing $h_0$ if necessary.

We show that with probability $1-o(1)$ each label $j$ has at least half of the quartets available for a change of the test name, and that any at most $`h_0`$ tests can be made jointly. Availability means legal with all other names kept at default and with the sampled base. The estimates below bound failures jointly with validity of the default plan. We do not condition on the number of tails when proving them.

## Failures for one label

For fixed $j$, call a quartet unusable locally if placing $j$ in the test slot violates a unary ban, distinctness or any prohibition with a different slot of that quartet. Under independent draws its probability is $`O(z^{-1800})`$.

* The unary bound follows from the column assumption and distinctness failure costs $O(1/u)$.
* For conflicts with the incoming link at $`P_{d'}`$ use (1). For every other guard slot, condition on the test position $a$. At least one independent uniform index, either a filler or the target of a cycle link other than the incoming one, remains in that slot's literal. Its largest point probability is at most $1/u$. The test literal has $`O(uz^{-2000})`$ neighbors if permitted. Banned literals are already counted as local failures.

Take a fixed integer $t$ so large that $`u^2g^{4t}z^{-1800t}=o(1)`$. This is possible at fixed $d$. The chance of at least $t$ local failures for some $j$ tends to zero by independence over quartets before conditioning and a union bound.

Next consider conflicts of a new test with a default name of another quartet. If $3t$ test quartets fail for one $j$, select a blocking quartet for each. There are $t$ failing quartets whose selected blockers all lie outside those $t$. Indeed on the failing quartets draw a directed edge to the selected blocker if inside. Every induced subgraph has at most as many edges as vertices, so it has a vertex of degree at most two. Greedily keeping that vertex and removing it and its neighbors gives the assertion. Fix the $t$ quartets and expose all the others. Each of the $`O(g)`$ exposed literals excludes at most $`O(uz^{-2000})`$ test literals. The independent choices of the $t$ positions $a$ therefore cost at most $`O(gz^{-2000})^t`$. Union over the indices and $j$ is harmless. These bounds can ignore illegal default literals by counting only allowed blockers.

Finally a new test can conflict with a sampled base name. For fixed $j$ and any permitted potential blocking literal $x$ let $d_x$ be the number of possible positions $a$ whose permitted test at $j$ conflicts with $x$. By the literal degree bound in both directions,

```math
\max_x d_x/u=O(z^{-2000}),\qquad
\sum_x d_x/u^2=O(z^{-2000}).
```

For $t$ specified test quartets partition them by identical chosen base blockers. If there are $s$ distinct blockers, after fixing **any** legal default plan the probability of seeing those specified literals in the base is at most $`O_t(u^{-s})`$ by the marginal bound. Inconsistent or unavailable choices contribute zero. Now average over the default plan. For any one part of size $l$, a specified $x$ can block all its independent positions with probability $`(d_x/u)^l`$ before the distinctness condition. The base marginal bound was uniform so it can be pulled outside this calculation. Summing over $x$ including the factor for that distinct blocker gives

```math
\frac1u\sum_x(d_x/u)^l\le
(\max_x d_x/u)^{l-1}\sum_x d_x/u^2=O_t(z^{-2000l}).
```

Multiply over the parts, summing over distinct blockers by dropping the distinctness restriction **after** applying the bound for $s$ specified literals. There are only a constant number of partitions. Union over $j$ and the chosen quartets shows that $t$ such failures for one $j$ have probability $o(1)$. This argument accommodates many tests blocked by one base name and the dependence of the base law on the plan.

## Simultaneous tests and supply

For each pair $`j,j'`$ consider the ordered pairs of different quartets where the two new test literals would conflict. With probability $1-o(1)$ there is no matching of size $t$ among those pairs for any $`j,j'`$. For fixed labels and disjoint pairs of indices the probability is $`O(z^{-2000})^t`$ by exposing the first test position of each pair and using the degree bound on the second. Sum over at most $`u^2 g^{2t}`$ choices. Consequently at most $4tg$ ordered pairs conflict for any two labels, since endpoints of a maximal matching cover the edges.

There are at least $`g-5t`$ viable quartets per label on the good event. Choose one set bit from each nonzero base tail. Independently choosing a viable quartet for each such test has probability $`O_{h_0,t}(1/g)`$ of any reuse or new conflict, by the ordered-pair estimate. Hence simultaneous placement exists. All changes keep the remaining default and base names legal. The equations above exclude every nonzero tail and preserve the zero loop.

The good joint event has probability bounded below by a constant. Thus **one fixed** valid plan works for at least a constant fraction of its satisfying bases. Choose one placement for each of those bases. The bases are read back unchanged. Their count follows from the base supply and $`\log(F_u/(128(U)_3))=O((g+1)/u)`$, with $4g$ positions reserved. This proves (2).
