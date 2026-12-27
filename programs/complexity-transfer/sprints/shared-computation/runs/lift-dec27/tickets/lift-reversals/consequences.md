# Fixed outputs, monotone gates and the number of feasible pairs

Use the same [explicit ports](threshold.md), [complete pair list](pairs.md) and [physical sizes](sizes.md). All statements about finite minima below hold for every matched length $`N\ge2598`$, $`3\mid N`$. Only the asymptotic exponential alternative invokes the lifting hypothesis.

## A fixed answer first becomes possible at three

In every feasible pair **outside the three easy rows**, the local completions in the classification can place the sole failed star at **any** vertex other than at most two marked vertices. Mark just the vertices of reversed original clauses. Fix their incident products to pass the marked stars, and fix the other promised link products as in the classification. The complement after these choices is connected. With no marked vertex at most two edges were deleted. With one marked vertex at most one further edge was deleted. With two marked vertices there is no further deletion. The [connectivity arguments](pairs.md#two-copied-originals) apply also at the smallest matched side $q=3$.

Keep all promised private settings and all the passing helper choices. For each desired defect location in that complement, use a spanning tree rooted there to satisfy every other vertex with the fixed boundary values. The root necessarily fails by odd total parity. Give the remaining copies both bits equal to the chosen edge products. There is just one wrong word at the defective vertex and all added clauses pass. Thus different choices of the root force different output labels. This also works with zero or one reversal, by the same completions.

Consequently **without any lifting input** every such graph has at least $h-2$ distinct sinks, hence at least $2h-5$ nodes. The three exceptional rows have exact costs $5,13,43$, all greater than one and all below $2h-5$ since $`h\ge72`$. In particular the minimum cost over feasible pairs is five unconditionally. No two reversals force a common output. Three do, by the `PAA,QAA,RAA` example of [the threshold proof](threshold.md#a-sharp-pair). Thus the constant-answer question has a different threshold from the polynomial-size question under the product premise.

## Promised monotone gate counts

Restrict the positive image to all left strings satisfying their named misses, and the negative image to all right strings satisfying theirs. Retain **all** original port coordinates, including ports whose reverse is impossible. Use positive test bits and the complements of negative tests, as in [SYNTH's separator](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/receivers.md#a-smaller-product-separator). The images are disjoint since a violated clause always gives a forward coordinate. The pair domain is the Cartesian product of the two promised sets.

The exact minima for binary AND and OR gates with free input wires, constants, fan-out and redesign are as follows. The table also gives the minimum internal count in binary rectangle DAGs.

| Reversal type | Internal nodes or gates | All nodes | All nodes in a tree |
|---|---:|---:|---:|
| $P,Q$ forcing $b=c=0$ | 2 | 5 | 5 |
| $P,U$ forcing $a=b=0$ | 6 | 13 | 13 |
| Original and implication forcing $t=0$ | 22 | 43 | 53 |

The first two internal minima follow from the forced sinks. In the mixed case the construction uses $43-21=22$ internal nodes. If a competitor has at most 21 internal nodes, it has at most 22 sinks. With 21 or fewer sinks this contradicts the 43-node lower bound. With 22 sinks it has no excess edge, so it is a tree of at most 43 nodes, contradicting the tree bound. Thus optimizing internal gates separately gives the stated minima. Every other feasible pair needs at least $h-3$ gates, and exponentially many under the [linear bound with the component test](components.md) for large $q$.

Here are both cost conversions for the restricted images.

* From a gate take all pairs of original strings on which its image values are one for the positive and zero for the negative. This is a rectangle and the two children cover it. A nonempty input sink yields a forward coordinate and hence a failed clause. The output covers every promised pair.
* Conversely, label a nonempty clause sink by its one common forward coordinate as in [the port argument](threshold.md#promise-and-labels). This separates its sides. At any nonempty parent suppose the two child signals both equal one throughout the positive side. Their AND then vanishes on the whole negative side by coverage. Otherwise one child fails on a positive input. The other must be zero everywhere on the negative side. Use that other child directly if it accepts all positives. If it too misses some positive, both vanish on all negatives, and OR works by coverage. Ignore empty rectangles. Induction in DAG order takes at most one gate per internal node, even with enlargement and reuse.

On these same images any **nonempty feasible list** makes unrestricted separation cost at most one gate if NOT is also allowed. Negate any named port. Zero gates would require a single forward coordinate everywhere, which is excluded for lists of size one or two. For longer lists having such a coordinate the minimum is zero. The exact general rule for nonempty lists is therefore one gate in the absence of a common answer and zero otherwise. This comparison uses only the support of each image. No probability mass, sampler, or additional information from a protocol is required.

## How frequent are the three rows?

Count distinct labelled ports. In the full image the star contribution is $13h+1$, the links contribute $28\cdot6h$ and the grouped and padding triples $8(2h+4r)$. Thus the separator has $197h+32r+1$ coordinates. For individual reversibility omit the two unsplit ports of each all-positive clause. The $h-1$ uncharged stars contribute 13 apiece and the charged star 12 individually reversible ports. Each of $6h$ links contributes two implication and 24 private ones. The $2h$ grouped triples and $4r$ padding triples contribute six apiece. Thus the number of individually reversible ports is

```math
K=13h-1+26\cdot6h+6(2h+4r)=181h+24r-1 .
```

Let $j$ count the incident edges of the charged star for which its $000$ occurrence shares a physical copy with the neighboring star's word having a one only on that edge. Thus $`0\le j\le3`$, with $j=0$ when both occurrences on each copy come from the same endpoint. Exactly $6+2$ pairs per enforcer are infeasible in the two [private tests](pairs.md#private-tests), and exactly two per such sharing edge are infeasible in the [adjacent-star test](pairs.md#two-copied-originals). These exhaust the empty cases among individually reversible ports. Hence there are

```math
\binom{K}{2}-48h-2j
```

jointly feasible unordered pairs.

One independent way to audit the subtractions is to write each party's miss as a nonempty disjunction. Two such disjunctions are incompatible only when both are opposite units on the same bit. Otherwise choose one literal from each that can hold together. At a fixed party the unit-zero requirements of $P,Q,R,U$ act on $b,c,d,a$ respectively. The opposite units are contributed by $S$ on $b,c,d$ and by the grouping clause on $c$. This gives four conflicts per party per enforcer. Outside these variables only a singleton of the charged $000$ word can meet an opposite unit, exactly on the $j$ copies already counted. Neither $I$ nor $T$ supplies a unit. The two parties count distinct conflicting pairs since the singleton of an all-positive triple is assigned to only one party.

Exactly $72h+6$ feasible pairs have size below $2h-5$. Uniform choice from the feasible pairs therefore gives probability $`\Theta(1/N)`$ for a pair from the three rows. This is a count of **names** under the specified choice rule. It makes no assertion about the names seen on an input distribution or returned by a protocol.
