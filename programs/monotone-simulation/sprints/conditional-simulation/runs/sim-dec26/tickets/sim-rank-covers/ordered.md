# Reading the supplied list on a native copy

**Claim.** Suppose the [directional conditions (1)](diagonal.md) hold at order $`v=3u`$ with $K$ levels, $`K\le\binom u2`$, and guards touching at most $d$ vertices apiece, $`d\ge 2`$ fixed. Give the entries at each rank **any fixed order**, including the possibility of sorting by name and breaking ties. There is a single positive native embedding at which $`O_d(K)`$ entries suffice to retain **every prefix test** across the ranks. A joint circuit with $`\lceil\log K\rceil+O_d(1)`$ NOTs can give all of the following on every data input.

* The smaller HC answer and its complement.
* The original rank and first enabled entry at a fixed embedding, including a default when the list is empty or inactive.
* Even the first enabled entry of **each** list at that embedding, irrespective of the rank reached. It can also report the corresponding choices on the [diagonal](diagonal.md#a-diagonal-that-eliminates-the-tie).

The entries retain their original identities. This can read the least enabled weight. Direction alone gives no assurance that the weight names a feasible completion. The statement concerns a restriction of a supplied list, with the choice of embedding allowed to depend on the list. It gives no such bound for reading that same list over the entire larger cube. The claim needs no ordinary size premise. The full price below is polynomial for jointly polynomial rank price and list length. It also applies under the hypothetical ordinary bound $`n^A`$ at one fixed $A$.

## An ordered restriction

On a pool of $`2u`$ vertices erase a uniform $u$-set $H$, setting edges meeting it to one. Retain the vertices $D$ outside $H$. An edge set $T$ projects to the trace $`T[D]`$ internal to $D$. Consider an ordered sequence of positive conjunctions of edge sets with at most $d$ endpoints each. Call an entry useful if it can occur first for some assignment of the retained bits. This is equivalent to

```math
\text{no earlier }U\text{ has }U[D]\subseteq T[D]. \qquad (7)
```

Necessity follows from implication and sufficiency by turning on exactly $`T[D]`$. In particular, equal traces only allow the earliest entry. Removing the other entries that are never first preserves every prefix OR, since any nonempty prefix of enabled entries has a first one in the original sequence.

Let $L$ count the useful entries. With $`c=4^{-d}`$, define

```math
B_d=d2^d\sum_{j\ge 1}\exp(-cj/(2d)),\qquad
C_d=\sqrt 2\sum_{r=0}^d B_d^r .
```

Then $`(\mathbb E L^2)^{1/2}\le C_d`$, independent of the number of vertices and the length of the sequence. Moreover all inclusion-minimal traces across **all prefixes** together use at most $`\binom d2 L`$ edges. Each such trace comes from a useful entry by taking its earliest occurrence.

This strengthens the [single DNF restriction in LIMIT](https://github.com/amcnamara/research-complexity/blob/f2f7757e934c7be460b6883a14b0e3aac6ca46a2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-guards/restriction.md#a-one-sided-vertex-restriction) in the ordered setting. A final DNF alone forgets the entire order. For instance after appending an empty term, its relevant support is empty, even though every earlier singleton on a distinct retained edge can be first. The notion of useful index and a bound for independent, unbiased bit fixings appear in [Lovett, Wu and Zhang, Lemma 2.12](https://arxiv.org/pdf/1909.10658v2#page=10). Here fixings are one-sided, act jointly on all incident edges and erase exactly half the vertices.

### The tree depends on the order

A node consists of a core $S$ and an ordered subsequence of candidates. All have $S$ among their endpoints and have the same trace on $S$. The root has the empty core and the original list. A petal is the set of candidate endpoints outside $S$.

Scan the candidates in their given order. Stop at the first empty petal. Until then select each petal disjoint from all previously selected ones. For the $j$-th selection make a group of children. For each vertex $z$ of that petal extend $S$ by $z$, keeping **all** candidates at this node containing $z$ and grouping by the extended trace. A group has at most $`d2^d`$ children, because only the edges from $z$ to $S$ need to be specified. Each step adds a vertex, so depth is at most $d$. Build the whole tree before seeing $H$.

Reach the root. From a reached node reach the children of group $j$ only when **the first** $j$ selected petals all meet $D$. Later petals play no part in that decision.

Follow a useful entry $T$ at a reached node. If its trace is inside $S$, stop. Otherwise, up through its position, every candidate has a petal meeting $D$. Indeed an earlier candidate with a fully erased or empty petal has trace equal to the common trace restricted to $`S\cap D`$, contradicting (7). The tracked candidate has a surviving endpoint outside $S$ itself. Thus the scan gets to it and it is either selected or intersects an earlier selection. A reached child contains it. Iterating, each useful entry stops at some reached node. A node can be the stopping place for at most one such entry, since all traces lying inside its core are identical. This injects useful entries into reached nodes, including a possible empty trace.

### Cost of reaching a node

For a given group $j$, erase vertices first independently with probability $`1/4`$. The first $j$ selected petals are disjoint, so the probability they all meet the retained set is at most $`(1-c)^j`$. The event decreases with erasures. The independent count is at most $u$ with probability at least half by Markov's inequality. Conditional on that count the erased set is uniform. Coupling by nested initial segments of a permutation gives a bound $`2\exp(-cj)`$ at exactly $u$ erasures.

A reached node at depth $r$ on a path with group numbers $`j_1,\ldots,j_r`$ needs the event at the largest of those numbers. Its reach indicator has second-moment norm at most

```math
\sqrt 2\exp(-c\max_i j_i/2)
\le \sqrt 2\prod_{i=1}^r\exp(-cj_i/(2d)).
```

Use the empty product for the root. There is no independence assumption between levels. The sum of product weights grows by at most $`B_d`$ per level. The triangle inequality for the second-moment norm proves the claim.

## One embedding and one selector

Fix the $u$ outside vertices, with no edges to the pool and a predetermined chain of $`m=\binom u2`$ optional edges internally. For each rank $i$ take two lists, one on the copy with no optional edges and one on the copy with $`ai`$ optional edges, $`a=\lfloor m/K\rfloor`$. Before erasure, drop terms requiring a fixed zero and remove fixed ones from the other terms. The remaining sequences on the pool are independent of the choice of $H$. The clique made by $H$ joins all $u$ data vertices as required for [the diagonal](diagonal.md#native-realization).

By the moment bound there is **one** $H$ with $`\sum L_j^2\le 2KC_d^2`$ over the $`2K`$ lists. By Cauchy–Schwarz their total useful count $`L_*\le 2KC_d`$. Fix this embedding and retain only the useful entries in each list for the purpose of reporting first choices. The diagonal scalar computation still uses the original lists, since a supplied order can differ from increasing name order. When ordered by increasing name the first entry suffices for the scalar too.

Use as positive bits the following.

* $`K-1`$ nontrivial thresholds for the rank on the fixed copy, at cost at most one copy of the original rank price $S$.
* $`2K-1`$ nontrivial cuts for $`2\rho+F'`$, with $F'$ the data answer, computed by the diagonal using the interleaved rank and clipped answer cuts. Their price is at most $`KS+D_0+2M+2m^2+3K`$, where $`D_0`$ counts raw edge occurrences and $M$ is the full number of original entries.
* The $`L_*`$ surviving conjunctions. These cost at most $`2D_0`$ more, even with no sharing between copies.

Call the number of bits $`t=3K-2+L_*`$. Use their sum as the new rank. Counting all bits together and omitting each one in turn costs at most $`2t^2+2t(t-1)^2`$ binary gates. Bisection of the $`t+1`$ levels costs at most $`4t`$ binary gates and $`\lceil\log(t+1)\rceil`$ NOTs. At level $s$ a wire is zero exactly when its omitted count reaches $s$. Mask those thresholds by the level flags and OR them to obtain all complemented wires in at most $`t(2t+1)`$ more gates. This is a single shared count, even if the same wire is listed several times.

With both signs available, use adjacent cuts to read both integer ranks in one-hot form and the parity of $`2\rho+F'`$ in both signs. For each ordered list scan by AND of preceding failures and mask the current success. The last failure flag gives the default. Unreachable positions are constant zero. Select the two actual entries by the corresponding rank flags. Grouping by name uses one OR per additional contributing entry, even with repeated labels. These final operations use $`O(t+K+M)`$ binary gates including both reports. Thus at bounded $d$ and $`K=o(n)`$ the growing saving is preserved, since $`n=\binom{3u}2=\Theta(m)`$. For increasing $d$ the sufficient condition from this proof is $`K(1+C_d)=o(n)`$. All choices are nonuniform and fixed before the data.

## Why a width hypothesis enters this check

Order $`\lfloor u/w\rfloor`$ disjoint matching terms of $`w=\lceil32\log_2 u\rceil`$ edges each in the pool. Under independent erasure with probability $`3/4`$ a given trace is empty with probability $`(15/16)^w`$. The erasure count is at least $u$ with probability at least half, by Markov on the retained count. By monotonicity the probability at exactly $u$ erasures is at most $`2(15/16)^w`$. With probability tending to one **all** the disjoint traces are nonempty, by a union bound. Then every entry can occur first. Thus even polynomial length and logarithmic width can lose the constant useful-count bound. This test concerns the random pool restriction. It does not exclude a specially chosen split or a cheaper circuit for reporting the first index.

## Verification

[Ordered.lean](Ordered.lean) proves the useful-index characterization, retention of every prefix, the earlier-candidate implication and uniqueness at a stopping node. [ordered.py](ordered.py) checks first-index preservation by evaluating all retained assignments and visits the reached nodes to verify coverage and uniqueness. It tests every ordered triple of terms of at most two edges on four vertices, including repetitions, for all six choices of the retained pair. Across 10,648 lists this gives 383,328 prefix comparisons and 80,016 useful entries counted with multiplicity across restrictions. Another 250 seeded lists of length twelve on six vertices, with at most four endpoints per term, give 480,000 comparisons and 8,740 useful entries. The general tree construction, reach probabilities and circuit prices are hand arguments.
