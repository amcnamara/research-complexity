# The first winning layer already needs many incomparable tree positions

**Claim.** At every large K3 length, every Boolean function matching all the named pins has a set of at least
```math
n\exp(-O(\sqrt{\ln n}))
```
tree positions at a common seed depth, any two of which can be exchanged **in both directions** on the minimum winning layer. More precisely, for each pair $`i,j`$ there is a context on the other bits where the swap from $`(1,0)`$ to $`(0,1)`$ loses and another where it wins. Both contexts have the same weight and have the graph and padding empty. These tests involve no assumption on circuit size, monotonicity or cutoffs.

Thus a partition into groups in each of which every pair has a fixed direction of preference, even restricted to that layer, needs $`n^{1-o(1)}`$ groups. A function of disjoint block counts has such a partition. For an increasing function of disjoint weighted sums, with arbitrary weights and arbitrary further processing increasing in each sum, the same test applies. In the latter case swapping toward the larger weight can never lose within that block. For overlapping counts, the incidence columns on the displayed set have to be pairwise incomparable under containment if the subsequent processing is increasing. These consequences are about a proposed input representation and do not charge a large circuit for an incomparable pair.

## Counting the minimum winners

Use the [original tree and seed parameters](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Here count ones and acceptances. Let $d$ be the minimum winning weight of one seed and $S$ the number of its winners there. If $l$ is the number of evaluation points and $c$ the degree parameter, then
```math
\lceil l/2\rceil\le d\le l,\qquad S\le m^c,\qquad
\ln S=O(d).
```
Use the identity witness for the upper weight. At the minimum every winner is precisely one polynomial image. The last estimate uses $`l=\Theta(\sqrt m)`$ and $`c=O(\sqrt m/\ln m)`$.

A minimum winner of $`T_1`$ chooses two of its three seeds. For $`T_i`$ with $`i\ge2`$ it must choose the fresh seed and one of the two children. Inductively the latter costs $`(i+1)d`$, strictly less than $`2id`$. This gives $`3\cdot 2^{j-2} S^j`$ minimum winners of each branch. The graph needs $`\Theta(w^2)`$ edges to win, so the minimum winning layer and number of winners of K3 are
```math
t=2jd,\qquad M=(3\cdot 2^{j-2} S^j)^2,\qquad \ln M=O(jd). \qquad (13)
```
Both branches win and every other bit outside them is zero. Total counts and each named incidence agree at this layer by the pin requirement. In particular all matched winners there use only tree bits.

For each depth $`0\le a\le j-3`$ counting from the tops of the two branches let $`D_a`$ be the set of all $`N_a=2^{a+1}m`$ fresh seed positions at that depth. Every K3 minimum winner uses $`2d`$ positions there. Branch and child exchanges and translation of polynomial values are transitive on those positions. Consequently, under the uniform measure on the $M$ matched winners, every position of $`D_a`$ has probability $`2d/N_a`$ of inclusion. This does not presume that each matched winner still uses $`2d`$ positions there.

## Orbit costs

Within each $`D_a`$, call two positions equivalent if their transposition preserves the matched winning family at rank $t$. This is an equivalence relation since conjugating one transposition by another supplies the third. If either swap direction can never lose there, equality of the two position counts forces equivalence by pairing contexts. Compare the desirability relation of [Freixas and Kurz, Definition 2](https://arxiv.org/pdf/1411.0944#page=3) on the whole cube. We use only a fixed rank.

Write $`g_i`$ for the size of the class of a position $i$ in its own depth. Every minimum winning set $X$ generates other winning sets by permuting within **all** these classes independently. A class of size $g$ in which $X$ has $k$ entries contributes an orbit factor $`\binom gk\ge (g/t)^k`$, including $`k=0`$. We can replace this lower bound by one when smaller. With $`\ln^+ x=\max(0,\ln x)`$,
```math
\ln M\ge\sum_a\sum_{i\in X\cap D_a}\ln^+(g_i/t).
```
Take expectations using just the named incidences and (13).
```math
\sum_{a=0}^{j-3}\frac{1}{N_a}\sum_{i\in D_a}\ln^+(g_i/t)
\le\frac{\ln M}{2d}=O(j).
```
Among the last $`\lfloor\sqrt j\rfloor`$ included depths at least one has average $`O(\sqrt j)`$. At least half its positions have class size at most $`t\exp(O(\sqrt j))`$. Taking one representative per such class gives at least $`N_a/(2t\exp(O(\sqrt j)))`$ positions with the two adverse swap tests on each pair. Since $`m2^j=\Theta(n)`$, $`j=\Theta(\ln n)`$ and $t$ is polylogarithmic, this proves the claim.

K3 itself passes this test. It says that even the extreme tree ranks cannot all be described with a small number of ordered groups. It neither prevents a single rule with many distinct input roles nor forces those roles to occur on the same inputs as the [central rank tests](ranks.md).
