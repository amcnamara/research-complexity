# Count the answers using compatible observations

The following bound applies to **all** source pairs including arbitrary internal signals in the same cone. It uses a graph on terminal addresses. The graph is formed by propagating sets of bit patterns at the original gates. There is no enumeration of subsets of consumers or of candidate terminal tables. It can give a polynomial bound even when there are exponentially many ways to change pins and many terminal addresses with undetermined labels.

## The observations on one circuit

Fix a minimum circuit, one ordered pair of distinct sources, and the forced value of each as in [the setting](one.md#setting). The two values may be different for this bound. We allow an empty group at either source. Keep the output designation fixed, since changing it gives at most the trivial supported zero table. If (4) fails, this pair contributes nothing.

For a list $Q$ of input addresses, each wire now carries a **set of strings of length** $`|Q|`$. Use the following rule on the given directed acyclic graph.

1. At a primary input use the singleton consisting of the input column on $Q$.
2. At each receiving pin take the source set. If the pin is eligible for the change, adjoin the **one constant column** with the forced value. There is one decision across **all** addresses in $Q$.
3. Apply each gate coordinatewise to all choices of its incoming columns. Send the resulting set on the output wire. For NOT take the complement of one column.

In particular if the earlier intervention changes the later source, every resulting column at that source is available on the unchanged pins. A shared intermediate gate can have its column chosen inconsistently at different consumers. Thus the rule is a relaxation. The true column from **one common pair of groups** belongs to the resulting set on every wire by induction, regardless of reconvergence.

Take one or two distinct terminal addresses $I$ and include in $Q$ also any set $J$ of at most $b$ addresses **off** $T$. Keep only output strings zero on $J$ and project to $I$. Intersect the resulting sets across the desired probes $J$, including the empty set. Call the result $`P_I`$. One may use all such probes or any prescribed subcollection for each $I$. For example, test each of the $d+1$ neighbors leaving $T$ and the matching payload positions. At most $`2^{b+2}`$ different columns and $`4^{b+2}`$ pairs of input columns per gate and probe are possible. This is a structural bound with no machine step or tape allowance for evaluating it.

If a required set is empty there is no answer. Discard every terminal address forced by its singleton set, including any independently established forced entries as in [the primary test](scratch.md). Let $m'$ be the number left. Join two remaining addresses if $`P_I`$ contains all four two-bit patterns. These conditions can only be strengthened by more probes. Each actual supported answer respects all of them.

## A bound on distinct tables

Let $`d_i`$ be the number of later neighbors in any ordering of the remaining addresses, $`D=\max_i d_i`$ or zero for an empty graph, and $`\omega`$ the largest size of a clique. For the family $`\mathcal V`$ of actual supported outputs of the pair,

```math
 |\mathcal V|\le \#\{\text{cliques including the empty set}\}
 \le \min\left\{1+\sum_{i=1}^{m'}2^{d_i},\ \sum_{j=0}^{\omega}\binom{m'}{j}\right\}.
 \qquad (8)
```

Indeed a set of coordinates is shattered by a family of bit strings when every pattern on those coordinates occurs. Every shattered set here is a clique, since any pair in it sees all four patterns under supported changes. The number of strings is bounded by the number of shattered sets by the [sandwich theorem, Moran and Rashtchian, Theorem 2.6](https://arxiv.org/pdf/1511.08245v3#page=6). To see the needed half, split at the last bit into projected families $A,B$. Every set shattered by either family is shattered without the last bit. Every set shattered by both is also shattered with that bit added. The sum of these contributions equals the sum of their two shattering counts, at least $`|A|+|B|`$ by induction from zero coordinates. Deleting fixed coordinates preserved the number of answers. Now count nonempty cliques by their earliest vertex, or by size.

There are at most $`4\cdot2^a=O(SL)`$ vertices. Thus either a common constant clique bound or an ordering with $`D=O(L)`$ suffices for a polynomial answer count, uniformly over any class of pairs meeting the bound. This allows arbitrary fan-out and uses the **outputs**, including coincidences across different choices of changed pins. In contrast, a bound on the number of uncertain single entries would need $`m'=O(L)`$.

In particular a pair giving more than $`1+m'2^h`$ distinct answers must have a nonempty induced subgraph of minimum degree greater than $h$. Otherwise iteratively remove a vertex of degree at most $h$ to get a contrary ordering. For superpolynomial growth the maximum such minimum degree divided by $L$ must tend to infinity and the clique size must diverge, even after imposing all the indicated off-slice probes. This applies even to the graph of **actual** pairwise projections if known. A dense graph alone gives no such growth guarantee. For example all strings of weight at most two on $m'$ bits shatter every pair and number only $`1+m'+\binom{m'}2`$.

### Additional probes in the last primary case

For high $y$ and high $`p_i`$ the direct $y$ pins are few by (1). One may fix their choice first, using at most $`2^\Delta`$ possibilities, or make joint observations with the following two exact endpoints.

* In the high half $`p_i=1`$ the whole changed circuit is already fixed because the second group is inert. Failure to vanish at **any** off-terminal address there excludes that $y$ choice.
* For the remaining low half test only addresses of [the possible hazards and the four exceptions](scratch.md#a-necessary-static-hazard-at-every-variable-entry). All other answers are fixed. In particular a pairwise projection must be full on two **low** entries for an edge there. Two separate hazards are insufficient for an edge.

Summing the bounds across the polynomially many fixed $y$ choices is valid even if some terminal tables are counted several times. The address graph can vary with that choice.

### Separation from the earlier rank test

[The rank of all degree-bounded products](https://github.com/amcnamara/research-complexity/blob/5b4e906bb830ada9bc929f925a77de702f2cfeea/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-guarded/rank.md) uses the actual witnesses over all allowed near-minimum presentations. Formula (8) is a one-sided upper bound from **one original graph**, even before any supported witnesses have been found. Its sufficient graph conditions are not asserted for all stipulated minima. Growth requires evading these restrictions on the same draws and for the same graph as the [reader and positive-set conditions](one.md#a-quantitative-obstruction-for-two-sources).
