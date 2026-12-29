# What the two-field projections can certify

These are obstructions to **clean majorities against all permitted error sets** on the same split. They apply to arbitrary lists of products in the specified slice at one length. Fixing a core suffices. The same arguments work when core prints vary, even if list indices repeat.

## Budget for a marking

Choose a family of at most $M$ conjunctions of binary conditions on names. Mark every loop background satisfying at least one of them, for every promised core. This gives the required error implication with zero pinned records. For an upper bound on the number marked, relax the loop condition, keeping three distinct ordered names and the initial zero in each table. All $2k$ records are now independent and uniform, with $`128(k)_3`$ choices each. Within a record a first name is uniform on $k$ labels, and the first two names are uniform on $`q=k(k-1)`$ ordered pairs, each with $k-2$ possible final names. The two fields are dependent.

It suffices for each conjunction to have probability at most $`e^{-2m^\epsilon}`$ under this comparison law. Even taking a union over all cores, the [promised count](clock.md#distinct-promised-mass) gives a fraction at most

```math
(2F_n)^{2n} M F_k^{2k} e^{-2m^\epsilon}/B_m
\le 2^{-\gamma m-2(\log_2 e)m^\epsilon+O(n\log m)}
\le 2^{-\gamma m-m^\epsilon}.
```

We use natural logarithms below. All estimates are eventual at the fixed [parameters](layers.md).

## List length from all projections

Given a group of indices, for **every two distinct name slots** allow exactly the ordered pairs that occur in the group. Conjoin all these tests. This is expressible by one clause per forbidden pair, and contains each grouped print. It is the smallest possible set given only unary and binary conjunctions containing the entire group, since any condition in such a conjunction must allow each projected value it sees. An empty group can be dropped.

Take $`f=\lceil qm^\epsilon/k\rceil`$. Suppose a list has length

```math
J_0\le\frac{q\ln(q/(2f))}{-\ln(1-1/(2M))}.
```

Color each index independently and uniformly with one of $2M$ colors. Fix a color and the first two slots of one record. For symbol counts $`c_i`$ on this pair, the expected number of missing symbols in the color is

```math
\sum_{i=1}^q(1-1/(2M))^{c_i}\ge q(1-1/(2M))^{J_0/q}\ge2f
```

by convexity. The indicators over symbols are independent because they involve disjoint sets of **indices**, even with repeated prints. The lower-tail Chernoff bound gives probability at most $`e^{-f/4}`$ of fewer than $f$ missing. A union over the $4Mk$ choices costs $o(1)$. Fix a successful coloring.

For each group its full conjunction is contained in the restriction to these $2k$ record pairs alone. Thus its comparison probability is at most $`(1-f/q)^{2k}\le e^{-2m^\epsilon}`$. The $M$ largest groups mark at least half the indices within budget. Consequently any universal strict-majority list needs $`\Omega_\epsilon(M k^2\log m)`$ copies, charging a full product at each index. This strengthens the [single-field grouping test](../bit-name-exclusions/adverse.md#a-necessary-list-length) at `08640bbcb545680505fe123c19ff1e2015314e63`.

## Arbitrary length with small supports

Let $`f_1=\lceil 8m^\epsilon\rceil=o(k)`$. The tests below choose $M$ independent conjunctions. If each print has probability at least $`(2M)^{-1/2}`$ of passing one random conjunction, the expected marked fraction exceeds one half since $`1-\exp(-\sqrt{M/2})\gt1/2`$. Thus some choice marks over half, whatever the list length.

**First names.** Suppose each print uses at most $u$ distinct names in the first slots of its $2k$ records, with

```math
u\le k\sqrt{\ln(2M)/(8f_1)}.
```

The set may vary arbitrarily. Choose a uniform matching of size $`f_1`$ on the labels. Require that no matched pair appear together anywhere among the first slots, by testing every ordered pair of distinct slots. For every matching the passing comparison prints must omit at least one endpoint of each edge. Choosing one omitted endpoint per edge bounds the probability by $`2^{f_1}(1-f_1/k)^{2k}\le e^{-2m^\epsilon}`$. For a fixed listed print and successive random disjoint edges, conditional on any history the chance of a forbidden edge is at most $`u^2/(k-2f_1)^2\le 2u^2/k^2=o(1)`$. Thus the chance of passing is at least $`\exp(-4f_1u^2/k^2)\ge(2M)^{-1/2}`$.

**Second names along a path.** For each print let $V$ be the set of values obtained by taking the first name in each predecessor record and reading the first name of the successor record at that position. Suppose every print satisfies

```math
|V|\le k\ln(2M)/(8f_1).
```

Choose a uniform set of $`f_1`$ labels to avoid in $V$. For every predecessor record and label $c$ require that either its first name differs from $c$ or the successor's first name at $c$ avoids the chosen set. These are always distinct slots. The passing probability for a listed print is at least $`\exp(-4f_1|V|/k)\ge(2M)^{-1/2}`$ by drawing the labels successively. Under the comparison law, the probability of fewer than $k/4$ distinct first predecessor names is at most $`2^k(1/4)^k`$, by containment in a subset of size $`\lfloor k/4\rfloor`$. Otherwise the probability that all the indicated successor records avoid the set is at most $`(1-f_1/k)^{k/4}\le e^{-f_1/4}`$. To absorb the exponentially small first term, use the sharper inequality $`(1-f_1/k)^{k/4}\le \exp(-f_1/4-f_1^2/(8k))`$. The sum meets the same budget. This tests a moving anchor set just as well as a fixed one, even with no designated anchor layer.

## A boundary for the new list

A larger syntax permitting a disjunction on $`T+1`$ name slots detects [these layers](layers.md#choosing-a-record). Write $g(c)$ for the first name of the successor at position $c$. Require $`g^{T+1}(c)\in H`$ at every position. For each possible path with final name outside $H$ forbid its conjunction of field equalities by a single clause. Discard inconsistent paths and collapse repetitions. Every listed background passes because levels strictly descend to $H$, which is closed.

For $`L'=T+1`$ let $`b_0=1`$ and $`b_{i+1}=\exp(-4/b_i)`$. The number of steps is bounded at fixed $d$, so eventually $`|H|\le b_{L'}k`$ even if the depth varies within that bound. Some successive image sets must have sizes at least $`b_i k`$ and at most $`b_{i+1}k`$ respectively. For fixed sets this inclusion costs at most $`b_{i+1}^{b_i k}=e^{-4k}`$ under the independent first-name law. A union over at most $`L'4^k`$ choices meets the budget. This last test uses a larger width. It leaves open what happens with just three-field exclusions and a redesigned list.

All these markings are combinatorial. They neither implement particular errors by a polynomial-time bit computation nor preclude a different uniform separator.
