# Simultaneous obstruction to choosing the projection order

This test concerns a possible passage through sets of attainable source words. It rules out a local requirement on those sets even when the order can depend on the row. It also strengthens [the adaptive example](adaptive.md) after small deletions. It does not give a small graph.

## Why test two different orders?

For a set $S$ of Boolean words let $`H_q(S)`$ consist of all words whose every restriction to at most $q$ coordinates agrees with some word in $S$. Equivalently this is the strongest conjunction of clauses of width at most $q$ holding throughout $S$. In particular $`H_q(S)`$ is unchanged by taking that closure twice.

Here is a sufficient condition for a width simulation. Fix a row $x$ throughout a graph. At each vertex let $S_v$ be the source words attainable on the rectangle with that row, or the empty set for an absent row. Suppose one could choose sets $T_v$ with

```math
S_v\subseteq T_v\subseteq H_{2q}(S_v), \qquad
C_0(T_v)\le q,\qquad C_1(T_v)\le t, \qquad (1)
```

for fixed positive integers $q,t$. A certificate for membership fixes bits forcing membership on the entire resulting subcube, and likewise for nonmembership. The costs $`C_1,C_0`$ are maximum minimum certificate sizes for those two answers, with empty maxima zero. The root must have $T_v$ equal to the whole cube, automatic with the original full tables.

Then the source has width at most $`3qt`$. Indeed the original sets $S_v$ satisfy the binary covers even with merges. The two sets $T$ of the children cover the parent's $T$ as well. A word outside both child sets has a joint rejection certificate on at most $`2q`$ bits and so is outside the parent hull. A sink answer remains valid since its falsification fixes individual literals. For an empty $S_v$ the hull is empty.

To convert this cover to subcubes, enter a vertex with a membership certificate of size at most $qt$. Decide both child memberships at cost at most $`2qt`$ probes. The standard certificate product argument decides such a function in $qt$ probes. Compare [Buhrman and de Wolf's survey of decision trees](https://homepages.cwi.nl/~rdewolf/publ/qc/dectree.pdf). Query an available one-certificate and, on a failure, repeat on the restricted function. Every compatible zero-certificate conflicted with that one-certificate on at least one newly queried bit, so the zero cost drops by one. Constants stop immediately. This argument builds a finite source derivation. Use the child trees computed without the incoming certificate, reusing known values. At a decision leaf one child accepts. Its own transcript is a certificate of size at most $qt$. Keep just this transcript and forget the rest. Root and sinks need no additional probes.

But a rejection certificate bound of $q$ forces $`H_q(S_v)\subseteq T_v`$. Consequently (1) is impossible whenever a missing pattern on a set of size in $`(q,2q]`$ has the following witnesses. A word with that pattern can be corrected to an attainable word by flipping **any one** of its specified bits. Such a word belongs to $`H_q(S_v)\setminus H_{2q}(S_v)`$. We will arrange this simultaneously at many orders, including after small deletions.

## Realizing many witnesses with a common suffix

Use one of the clusters from [clusters.md](clusters.md). The prefix has $h$ positions, each with a list $`S_i`$ of accessible addresses. Conditional on the cluster the prefix law is product with probabilities between $`1/m`$ and $`1/\lceil\log_2 m\rceil`$ on each supported letter for the choices below. Additional positions can depend arbitrarily on this prefix. The cluster has ambient row mass $`2^{-o(m)}`$.

For each of $`2^{o(m)}`$ prescribed prefix words $z$, specify some of its zero positions as mandatory. Require all accessible table cells on those positions to be zero. The total cost of this requirement is $`o(m)`$ bits per word, uniformly. Assume that these mandatory zeros alone guarantee the desired column event $V$ for that word. Then after arbitrary ambient row and column deletions of masses at most $`2^{-\delta m}`$ each, fixed $`\delta\gt0`$, the following holds.

**For all but a fraction $`2^{-\delta m+o(m)}`$ of the cluster, the row survives and there is one suffix word for which every prescribed prefix occurs with that same suffix on surviving columns of $V$.** Columns may differ between words.

For one word draw the mandatory table cells as prescribed, and all other bits fairly and independently, further conditioning at each other prefix position that some accessible cell agrees with its target bit. This costs a factor $`1+o(1)`$ in density since in our uses $`\min_i |S_i|\gg\log n`$. Thus this table law has likelihood ratio at most $`2^{o(m)}`$ relative to the full cube.

Couple the row by picking an agreeing address at each prefix position with its correct marginal. At mandatory positions this is immediate. Elsewhere a uniform nonempty subset of accessible letters is available. For any nonempty proper subset of $j$ letters, its probability of meeting the available set is at least $`1-2^{-j}`$. The target mass on it is no larger. For $`j\ge\lceil\log_2 m\rceil`$ use the minimum mass of a letter outside it. For smaller $j$ use the maximum atom bound. In detail, $`j/(1-2^{-j})`$ increases with $j$, and for $`J=\lceil\log_2 m\rceil`$ one has $`(J-1)/(1-2^{-(J-1)})\le J`$ for large $m$. The full subset has meeting probability one. These inequalities suffice by the finite matching theorem, duplicating letters and available subsets according to their rational probabilities at a common denominator. A subcollection of copies only decreases the required mass with its set of letter names fixed.

Use independent couplings at different positions, then draw the row suffix from its conditional law without using suffix tables. The decoded suffix is uniform independent of the entire row. Thus the common marginal on row and decoded suffix is the same for every prescribed prefix word. Under this marginal the probability of having no surviving witnessing table for a particular word is at most $`2^{-\delta m+o(m)}`$, by the table density bound. Union bound on this common space and add the conditional row loss. This proves the assertion. The proof does not require making every witness table equally likely or reusing its bits in other witnesses.

For [the earlier example](adaptive.md) request all $`g^L=2^{o(m)}`$ prefixes with exactly one zero per group, making these zeros mandatory. The adversary answering ones until the last probe in each group now has all its completions on a common suffix. Hence the full $`L(g-1)=\omega(m)`$ query lower bound holds for almost every cluster row even after the deletions, strengthening the bound for every surviving row there.

## Exact projections and simultaneous orders

Let $`a=\log_2 m`$, $`Q=\lfloor m\,2^{\sqrt a}\rfloor`$. Use disjoint groups of sizes $`2,4,\ldots,2^{\lceil\log_2(Q+1)\rceil}`$ and take the prefix to consist of their union. Use $`\lceil a^4\rceil`$ coarse symbols. The construction of [clusters.md](clusters.md) applies with this length. Indeed $`h=O(Q)`$, $`\log(h\lceil a^4\rceil/k)=O(\sqrt a)`$, and $`h\log m=o(k\log n)`$. Each accessible list has size $`\Theta(m/a^4)`$ and the largest conditional letter mass is at most $`\lceil a^4\rceil/m`$. The exact domain still costs $`\Theta(k\log n)`$ bits of index and has hard suffixes.

Let $V$ require a whole accessible position to be zero in every group. The column cost of prescribing one such position per group is $`O(am/a^4)=o(m)`$. For each group consider the word that is one on precisely that group and zero elsewhere in the prefix. Demand all its individual corrections to zero within the group. Make the corrected position and one zero in every other group mandatory. There are only $h$ demanded words. On a common suffix the uncorrected word is impossible even if all rows of the cluster are allowed. Each correction is attainable on the same surviving row. The group of size the smallest power of two strictly larger than $q$ supplies the forbidden pattern described after (1). This gives **every integer order** $`1\le q\le Q`$ at once.

## Near-uniform projections up to a linear number of positions

Here is a different choice under a $`1\pm o(1)`$ relative error on all named projections through the very same $k$. Fix a width fraction $`0\lt\gamma\le1`$. We can make (1) fail up to some $`Q=\Omega_\gamma(n)`$, still exposing a cluster of mass $`2^{-o(m)}`$ and a column side of density $`2^{-o(m)}`$. The row set in this example is large. This strengthens the range of the obstruction, with no claim of optimal sample size.

Take $`Q=\lfloor\gamma n/64\rfloor`$ and $`J=\lceil\log_2(2Q+1)\rceil`$. Form $J$ disjoint stars, numbered from zero, the $i$-th having $`1+2^i`$ leaves. In addition form disjoint guard groups of sizes $`2,4,\ldots,2^{\lceil\log_2(J+1)\rceil}`$. The prefix length $`h=2^J-1+2J+O(J)`$ is below $`\gamma n/4`$ eventually. Use lists of size $`w=\lfloor m/a^4\rfloor`$ and the random boxes in [mass.md](mass.md), now at this longer prefix length. The same projection concentration proof applies since $`(1+m)^h\le(1+m)^n`$. The number of boxes has logarithm $`O(\log n+k\log a)=o(m)`$.

Use the entire product of the lists in each box, times a distinct disjoint translate of the exact hard suffix set from [clusters.md](clusters.md) per box. This needs only one translate per box. Disjointness follows from the same greedy estimate on $`n-h=\Omega(n)`$ positions. The joint projections have the required relative error and each cluster has uniform independent prefix letters. The width-preserving restriction leaves linear width, so the full graph lower bound persists.

Let $V$ require an all-zero accessible position in every guard group and, in addition, some star edge with both endpoints all zero on accessible cells. This condition can be certified using $`2+O(\log J)=O(\log m)`$ positions, so the prescribed cells cost $`o(m)`$. For $`q\lt J`$ use a guard group as before, also making both endpoints of one star edge mandatory in each corrected word.

For larger $q$ use minimal vertex covers of the star forest. Taking either the center or all leaves of each star gives an inclusion-minimal cover of every size

```math
J+\sum_{i\in I}2^i,\qquad I\subseteq\{0,\ldots,J-1\}.
```

For each $`J\le q\le Q`$ take one of size $`q+1`$ and put ones just on this cover. Such a word is impossible since no edge has two zero endpoints. Correcting any single one to zero uncovers an edge by minimality. Use both endpoints of that edge and one position per guard as mandatory zeros. There are at most $`O(n^2)=2^{o(m)}`$ test words altogether, so the coupling applies simultaneously. This proves the claim.

## Scope of the obstruction

Each test rectangle can appear after a binary split by row membership and a binary split by table membership. In particular these are admissible internal states. At that rectangle almost every row of the cluster fails the local condition for **every** order in the stated interval, even when the order is chosen after seeing the row and the deletions. A method requiring the condition on all surviving rows cannot be rescued just by the small ambient deletions. This does not exclude choosing a rare different row, changing the test, or omitting that rectangle altogether. The examples are hard with full tables. They do not separate the two hypotheses by their graph complexities.
