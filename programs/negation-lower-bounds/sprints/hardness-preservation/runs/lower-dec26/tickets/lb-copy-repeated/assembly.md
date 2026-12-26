# Why a choice between two locations does not remove the area loss

Here is a sufficient local condition for the area argument. Use the [site tests](switches.md). Fix an integer $`l\ge 2`$ and constants $`\eta\gt0,J\ge1`$ independent of all sizes.

**Path condition.** Whenever disjoint regions in the smaller copies are given with $l$ chosen sites per region, for at least an $`\eta`$ fraction of these groups one can simultaneously join two different chosen sites in the group. A join uses any one of the at most two physical anchors at each site, by a simple physical path, possibly of length zero. At most $J$ paths visit a physical vertex. The pairs, occurrences and paths may depend on the test. There is no common selection of occurrences assumed across tests.

**Consequence.** For all sufficiently large $b$,

```math
t b\min\{\log_2 b,\,(\log_2 h)/\log_2 b\}=O(h).
\qquad (2)
```

The constant can depend on $`l,\eta,J`$ and the fixed sequence. In particular, [the clean case](clean.md) suffices with $`l=8`$, $`\eta=1/16`$, $`J=4`$. The proof counts paths across only a constant number of tests.

## Sparse partitions of a graph on split sites

For a single smaller seed start a graph $`\Gamma`$ with one vertex per occurrence of its site names. This graph has between $n$ and $`2n`$ vertices for $`n=r^2`$. A join adds an edge between the two chosen occurrences. We use no edge joining the two possible locations of a single site.

Choose a small constant $`\tau\gt0`$ and a positive integer $k$ large enough that

```math
{l\choose2}\big(2\tau+2(23/24)^k\big)\lt1/4 .
\qquad (3)
```

Take $`D=(l-1)k`$. For sufficiently small fixed $`\alpha\gt0`$ the following alternatives exhaust every current graph.

1. It has a subgraph on at least $`\tau n`$ vertices with edge expansion at least $`\alpha`$ through half its order.
2. There are at least $`c n`$ disjoint unit-graph regions, each within distance $D$ of a center and each containing $l$ distinct sites such that no two of them have any pair of occurrences joined in $`\Gamma`$. Here $c$ is a fixed positive constant.

Indeed, if the first alternative fails, recursively partition by a cut of size less than $`\alpha`$ times the size of its smaller side whenever a part has at least $`\tau n`$ vertices. Use induced subgraphs. Each vertex can be on a charged smaller side at most $`B=1+\lceil\log_2(2/\tau)\rceil`$ times by halving. The final parts have size below $`\tau n`$ and at most $`2\alpha nB`$ edges cross them. Mark all sites with any occurrence at an endpoint of such an edge. At most $`4\alpha nB`$ sites are marked. Take $`4l\alpha B\lt1/4`$.

For each final part $A$ let $`S_A`$ consist of the sites with some occurrence there. Thus $`|S_A|\le\tau n`$ and $`\sum_A |S_A|\le2n`$. Take a stationary uniform walk on the smaller torus by the eight unit moves, sampling $l$ sites at times $`0,k,\ldots,(l-1)k`$. For any two sample times, their sites both lie in a given $`S_A`$ with probability at most

```math
p_A^2+(23/24)^k p_A,\qquad p_A=|S_A|/n .
```

This follows by testing the centered indicator using [the unit-shear estimate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L363-L375). Summing over parts and pairs costs less than $`1/4`$ by (3). Hitting a marked site costs less than $`1/4`$ as well. With probability greater than half all samples are unmarked, their sets of parts pairwise disjoint. This also implies all sampled sites are distinct. They have no previously joined pair.

At least half the starting points therefore admit such a walk. Greedily choose centers distance greater than $`2D`$ apart among them. Each choice rules out at most $`1+8+\cdots+8^{2D}`$ starting points. Their balls of radius $D$ give the second alternative with a uniform $`c\gt0`$.

## Boundedly many tests

Maintain one graph per smaller copy. While fewer than half the copies have the first alternative, use the second in every copy still lacking it and pool the resulting disjoint regions into one test. The path condition adds at least $`\eta ctn/2`$ edges, all on previously unjoined site pairs. All these pairs have unit-graph distance at most $`2D`$. The total number of available distinct pairs is at most $`tn(1+8+\cdots+8^{2D})`$. Thus a bounded number of tests suffices. The degree of every resulting $`\Gamma`$ is bounded by the same ball size since no site pair is used twice. The total path congestion is bounded by $J$ times the number of tests. This argument permits joins to be very uneven across the copies.

## Physical space

Take an expanding subgraph as above in each of the successful copies. Each has order $m$ between $`\tau n`$ and $`2n`$, hence $`\Theta(b)`$. The simultaneous paths give disjoint minor models in a constant enlargement of the physical graph. More precisely replace each physical vertex by a constant-size clique with all links across adjacent cliques. Use one clone per anchored occurrence and one private clone per interior path visit. At most three occurrences were anchored at any physical vertex and the path congestion above is constant. A length-zero join uses two distinct clones in one clique. These paths are internally disjoint with their prescribed distinct endpoint vertices, hence give the models after contraction. This auxiliary graph counts space only. The projection itself still uses the original slots.

For clarity the final cost uses [the local partition lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/local.md) and [the model charge](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/lower.md#from-branch-sets-to-a-small-diameter-subgraph) as follows. The constant enlargement changes only the bounded degree and the bounded number of vertices over a torus point. Edges between clones at the same point are stays. There are still $`O(h^{5/8})`$ exceptional vertices, and the partition at parameter $d$ of a connected region of diameter at most $`\gamma\log R`$, $`R=\lfloor\sqrt{h/C}\rfloor`$, with a nonexceptional vertex has parts of size $`2^{O(d)}`$ and $`O(1/d)`$ times its order in crossing edges.

For a minor of order $m$ occupying $w$ physical clones, remove vertices owning more than $`A w/m`$ clones and then iteratively remove subsets of at most half the remaining vertices with outgoing boundary below $`\alpha/4`$ times their size. For maximum degree $`\Delta`$ take $`A\ge32\Delta/\alpha`$. The discard cannot first reach $`m/4`$, since it would be at most $`3m/4`$ with boundary at most $`\alpha m/32+3\alpha m/16\lt\alpha m/4`$. The core is expanding and has diameter $`O(\log m)`$. Thus its connected model has diameter $`O((w/m)\log m)`$.

If that diameter exceeds $`\gamma\log R`$, then $`w=\Omega(m\log h/\log m)`$. Otherwise, apart from cores wholly exceptional, partition with $d$ a sufficiently small constant times $`\log m`$ rounded down. Each part contains fewer than half as many clones as there are core vertices. Using one representative per core vertex forces $`\Omega(m)`$ logical edges across parts by expansion. The paths through the two branch sets and witnessing edge for each such edge use a given physical edge at most $`\Delta`$ times, so $`w=\Omega(m\log m)`$.

Disjoint cores wholly exceptional have total original order $`O(h^{5/8})`$. Even after multiplying by $`\log b=O(\log h)`$ from $`tn\le3h`$, their contribution is $`o(h)`$. Summing the charges over at least $`t/2`$ disjoint models of order $`\Theta(b)`$ proves (2).
