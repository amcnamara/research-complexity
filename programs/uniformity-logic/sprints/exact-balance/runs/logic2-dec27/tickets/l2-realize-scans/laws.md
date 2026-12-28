# Joint laws for named induced balls

Use the [two layouts](layouts.md) at size $`n=2cs^2`$, with the [original graph balls](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates) of radius $R$, including every boundary edge. Put
```math
 k=\left\lfloor\frac{b}{2R+1}\right\rfloor .
```
For sufficiently large $j$ this is at least two and is $`\Theta(s)`$. The aim is to answer any $k$ centre names with compatible laws although the two vertical orders differ globally.

## A counting fact for several simultaneous readings

Let a permutation on $s$ rows carry a colour at each row. The two permutations in this application are Whole and Split. Assume all their cycles are longer than $`2b+1`$ and that the multiset of coloured words of offsets $`-b,\ldots,b`$ is identical. For $`l\le k`$ and a tuple of starting rows $`y_1,\ldots,y_l`$, allowing repetitions, record

* the colours at every offset in $`[-R,R]`$ from each start under its permutation,
* the entire equality relation among these indexed positions, including positions of different readings.

Every prescribed record has the same number of tuples in the two layouts.

Indeed keep the required colour constraints and use inclusion-exclusion on the forbidden equalities. In any term there are now just required equalities, each between an offset at one start and an offset at another, possibly itself. View them as edges between starts. Each edge gives a signed shift by at most $`2R`$ in absolute value. In a connected component with $u$ starts choose one base start and a spanning tree. Every start is forced by a tree path from the base of absolute displacement at most $`2R(u-1)`$. A nontree edge tests a signed sum around a cycle of at most $u$ edges. Any nonzero sum fails for either permutation, since its absolute value is at most $`2Ru\le b`$, less than every period. This includes loops and parallel edges.

When all sums vanish, every colour test in the component is at an offset of absolute value at most $`2R(u-1)+R\le b`$ from the base. The number of choices of the base is given by the common word counts, including zero if colours conflict. Multiply over components, which need not be disjoint in their row images in this inclusion-exclusion term. This proves the assertion. The counting method is related to [partition inversion for injective maps, Curticapean, Dell and Marx, equation (2)](https://arxiv.org/pdf/1705.01595#page=6). Here the constraints are signed shifts on coloured cycles.

## Fixed pools of names

For each column set aside $s$ packets of names, one for each cell, with every graph slot distinguished inside the packet. A packet has $c$ names on the tail and $c$ names off it. In column zero designate the corner packet, removing its last tail slot for the isolated name one. Allocate all tail names and the isolate precisely the first $`n/2`$ names, and all off-tail names the rest. This uses the exact [shortened corner accounting](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Column membership of a name is fixed, and the packets never change. They are a device of the construction. No additional predicates are used by the sentence.

In each of the two intersections of allowed column ranges, independently for each column, assign its packets to the rows by a uniform bijection. Elsewhere fix a bijection, with the corner packet at row zero. These choices are independent of the vertical orders. The complete named ball at the corner is therefore fixed once $b$ is large enough.

Given any choice of Whole or Split for each column, build the [ordinary port graph](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph) with these letters, horizontal joins at equal rows and vertical joins by the chosen column permutations. This always gives a **single simple subcubic graph** on the $n$ names. Even where commutation fails, the two maps are still permutations with reciprocal port joins and all intended cells are geometrically checked. The actual radius-$`R`$ ball at a slot uses only columns within $R$ cyclic steps of its column, since each edge changes the column by at most one. All edges between reached vertices are determined there as well. The isolate is separate.

## Choosing orders for the requested tuple

For any set of up to $k$ requested names, take the union of the radius-$`R`$ column intervals of their nonisolated centres. This uses at most $`k(2R+1)\le b`$ columns. Each connected component on the cyclic column line lies within one allowed range of the two layouts. Indeed the region where only Split is permitted and the region where only Whole is permitted are separated on **both** sides by intersections of width $`4b`$.

Choose a single permissible order on each component. Complete unobserved columns arbitrarily with permissible orders. Return the joint named balls in the graph just described. Every positive outcome consequently has a simultaneous graph extension. Every observed vote has its prescribed value. Around a queried cell the walks, the geometric checks at neighbours and the computation and multiplier tests at that cell lie inside the common-order region. More explicitly the rule walks have length at most $`W\lt R`$ and are evaluated at the **starting** cell with their destination geometry checked. There is no requirement of a successful ballot at every destination. The geometry outside is valid regardless. Thus every observed tail succeeds, no off-tail point can succeed by checked-cell disjointness, and the one isolate succeeds. No claim is made about all unobserved ballots in this extension.

## Why the laws agree

Suppose a component admits either order. It lies entirely in one intersection. Give each row the colour consisting of its full letter vector on that component. The [equal-word property](layouts.md#equality-of-words-on-an-intersection) applies. All its columns use independent random packet bijections. For its $l$ requests, give answers even more detailed than the required balls. At offsets $`[-R,R]`$ from every requested row, read the packets and letters **in every column of this component**, with the equality pattern of the row positions. These rows are indexed by offsets, without external row numbers.

For fixed prospective starting rows of the requests, the probability of any specified packet entries is zero if inconsistent with those centre packets or with the recorded equality pattern. Otherwise, in each column, distinct recorded row positions must have distinct packets. For $u$ distinct positions the probability of those assignments is
```math
 \frac{1}{s(s-1)\cdots(s-u+1)} .
```
Multiply over columns. This is the probability of the specified packet assignments **including** the centre constraints, before conditioning on their locations. It depends on the record and packet data alone. Sum it over all tuples of prospective starting rows consistent with the colours and equalities. Each assignment of column bijections determines exactly one tuple of starting rows. The counting fact proves equality of the probabilities in the two orders. In particular, several requests to the same packet or overlapping parts of different packets introduce no independence assumption.

Within each read rectangle all horizontal incidences use equal rows and vertical incidences use successive offsets. Since the cycles are longer than $`2R+1`$, the two extreme offsets of one rectangle are not adjacent through a wrap. Each queried ball can be read from its own rectangle. Every path of length at most $R$ remains inside, and every edge between vertices reached there can be determined from the internal graph slots and these incidences. This suffices even if one ball exposes names that are centres in another. Thus the required observations have the same law.

Different components use disjoint column pools and independent randomness. On restricting the set of requests, the old orders are still constant and permissible on each smaller component. Wherever a new choice could differ, the two laws there agree by the preceding proof. This proves consistency for arbitrary restrictions, including when previously separate components were connected by an additional request.

## The conditional integer inventory

Fix a column $x$. In either permissible common order throughout its radius-$`R`$ interval, the multiset of unlabelled ball types over **all slots of the central column** is deterministic. Relabelling has no effect on this multiset. If both choices are possible, the counts are the same by equality of the short coloured words, using each row once for each fixed slot. If only one is possible, use that one. Write $`h_{x,T}`$ for these nonnegative integer counts. They include the shortened corner where applicable.

Let $A$ be any positive tuple on up to $`k-1`$ centres. For a fixed target column $x$, add its single column interval to the observed union. One choice of orders now works for $A$ and **every possible single new query in this column**. Indeed the union has used no more columns than the budget for $k$ names. This gives a common probability space just for this calculation. By consistency and independence of the permissible choices it gives the correct marginal with each single additional query, whether already observed or not. Thus
```math
 \sum_{w\text{ in column }x}\Pr[T_w=T\mid A]
 =\mathbb E\left[\sum_{w\text{ in column }x}{\bf1}_{T_w=T}\ \middle|\ A\right]
 = h_{x,T}.
```
Different target columns can use different completions. Summing and including the isolated name gives the same integer inventory
```math
 h_T={\bf1}_{T=\text{isolated type}}+\sum_x h_{x,T},
 \qquad \sum_T h_T=n
```
for all allowed conditionings, including the empty one. This is the full [conditional count requirement](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md#exact-claim). It does not rely on a single choice of orders for every target column at once.
