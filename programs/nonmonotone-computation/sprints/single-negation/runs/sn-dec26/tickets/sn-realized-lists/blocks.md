# Surviving individual deletions inside a tag

This concerns [the promise of the previous experiment](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/tags.md#which-points-and-prices), and retains its full source charge. It strengthens the conclusion about fully covered blocks by permitting different deleted base inputs at every tag.

## Setup

Let the base be an increasing bit $f$ with extremal sets $`Y,Z`$, $`M=S_0(f)\ge1`$ and $d$ one more than its raw length. Take $`L=2^k`$ to be the least power of two at least $`2^{24}d^5(M+1)`$. Supply $k$ pairs of tag bits. Valid tags have exactly one high rail per pair. The **total** extension $H$ uses $f$ at valid tags, accepts any double high and otherwise rejects incomplete tags. Thus $`S_j(f)\le S_j(H)\le S_j(f)+4k`$ for $`j=0,1`$, and its length is $`O(d)`$. Use $`a=S_1(H)+1`$.

For a balanced partition $`U,V`$ of valid tags, take just the prescribed extremal sets

```math
Y\times U,\qquad Z\times V.
\qquad (11)
```

A block $`u,v`$ consists of all base pairs at those two tags in that order. The lists must give unit gaps throughout (11). Take $`T,R`$ as in [the price model](signals.md#inputs) on (11). We can select one partition with the following properties before the lists are chosen.

## Two simultaneous counting properties

**Local deletions.** Delete up to $`L/8`$ whole tags arbitrarily. At each remaining plus tag remove any winners that can be accepted by a positive circuit of size at most $J$ rejecting all base losers. At each remaining minus tag remove any losers that can be rejected by a positive circuit of size at most $J$ accepting all base winners. The circuits may differ at every tag and need only cover the removed points on that side. Then the remaining product has separator price at least

```math
M-2J-2.
\qquad (12)
```

In particular no gate cost is assigned to selecting a repair as a function of a tag during circuit evaluation. The lower bound considers one fixed cofactor at a time.

For a positive circuit $Q$ of size $c$ and a tag, examine the cofactor on base inputs. Call a sign possible if the errors on that sign's side admit a one-sided repair of size at most $J$. If both signs were possible, OR the positive correction into the cofactor and AND the negative correction into that result. This separates all base extrema, costing at most $`c+2J+2`$. Thus for $`c+2J+2\lt M`$ there is at most one possible sign per tag. It suffices to use the largest integer $J$ allowed for each $c$. Under independent fair signs, the probability that at least $`7L/8`$ signs are possible is at most $`\exp(-2(3/8)^2L)`$ by Hoeffding. Conditioning on balance costs a factor at most $`L+1`$. The union over $`\exp(O(d(M+1)))`$ circuit descriptions costs $`o(1)`$ for growing $d$. This is the [earlier sign count](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/tags.md#choice-of-signs-and-simultaneous-hardness) with a different possibility test. No union bound over repair descriptions is taken.

**Swapping the two tags.** Also require the [previous matching count](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/comparison.md#an-application-to-arbitrary-labels-on-paired-inputs). For every positive circuit $C$ of size $c$ on two formal inputs write $`D(w,w')=C(w,\overline{w'})`$. If $D$ vanishes on the reverse of (11), delete $`O(d(c+1))`$ tags to obtain

```math
D((z,u),(y,v))=0
\qquad\text{for every }z\in Z,\ y\in Y
\qquad (13)
```

whenever $`u\in U,v\in V`$ both remain. In fact this holds for all distinct remaining tags. As in [the previous (14)–(15)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/tags.md#choice-of-signs-and-simultaneous-hardness), draw an arc on tags if the displayed equality ever fails for the indicated base labels. No arc from $V$ to $U$ is allowed. A fixed matching of $s$ arcs before sign selection is compatible with probability at most $`(L+1)(3/4)^s`$. Counting circuits and using the endpoints of a maximal matching proves the assertion. It suffices to count $`c\le2^{O(d)}`$ up to the point where deleting all tags is allowed. This and the preceding property both hold with probability tending to one.

The argument is simultaneous over positive circuits and does not require the partitions to be known to their designers in advance. The tags discarded in (13) may be chosen after the lists. In using (13) for a collection of lists we use their single OR comparison, of size $`O(d^3T)`$ by [the prior (6)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/comparison.md#a-single-circuit-comparing-two-words). Each constituent then vanishes in (13) as well. Assume $`T\le c_* M/d^4`$ for a sufficiently small absolute constant. This leaves the deletion count below $`L/8`$ and permits the sampling construction. For larger $T$ the desired linear estimate already follows.

## Two ways to handle sparse blocks

First, if each plus tag has at most $r$ incident blocks, each containing at most $l$ distinct incident base winners, repairing via winner minterms costs $`J\le d r l`$ at any tag. By (12) an eligible product still costs at least $`M-2drl-2`$. This part uses only the graph. It works for either orientation. The same estimate holds for arbitrary local deletions with that repair budget.

Second, even if many more base points are incident, suppose that at each surviving plus tag $u$ there is a distribution over choices of a surviving minus tag $v$ and a map $w$ on base inputs, with positive output $`\overline{w(x)}`$ of expected price at most $P$. It may depend on $u$. Each $w$ sends all base losers above base winners. If $`(y,u)`$ has $e$ distinct remaining neighbors, assume

```math
\Pr[\exists z:\ ((y,u),(z,v))\text{ is an edge and }w(y)\le z]
\ \ge\ \min(1,e/K).
\qquad (14)
```

This holds with $`K=r`$ for up to $r$ blocks at each plus tag if inside each block the edges have at most one loser per winner and lie on the graph of such a map, possibly different at every block. Inequality in place of equality to the map output also suffices. A vertex without neighbors needs no correction.

At fixed $`u,v`$ the circuit $`D((x,u),(w(x),v))`$ is positive and rejects **all** base losers by (13). It accepts the winners in the hit event by (2) and monotonicity. Sample as in [the proof of (9)](sampling.md#sampling-only-until-the-residual-degree-is-affordable) inside **each** plus tag. For any $`1\le q\le K`$, all remaining winners of degree at least $q$ can thus be removed at a repair cost per tag

```math
J\le O(d^4 K(T+P)/q).
```

The residual product has price at least (12). Its winner degree is below $q$, so [the bounded-degree assembly](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#separating-with-bounded-degree-on-just-one-side) costs $`O(d^4 q(R+1))`$. Consequently

```math
M\le O(d^4)\left(T+P+R+1+\sqrt{K(T+P)(R+1)}\right).
\qquad (15)
```

The same clipping as in (9) gives (15). It yields exponent $`6/5`$ when $K$ is at most $t$ times a polynomial and $P$ at most a polynomial times $`T+R`$. Only the base cofactor argument avoids a charge proportional to the tag count. The total-bit statement of [the sampling theorem](sampling.md#a-condition-on-the-remaining-graph) demands maps on the actual raw inputs.

If one can assign the edges so that each list needs only one map and one opposite tag per winning tag, OR the corresponding comparisons separately at each plus tag instead. The per-tag cost is then $`O(d^3T)`$ plus the joint map price there. By (12) this gives a linear estimate with no residual degree term. The same conclusion applies with a polynomial number of maps per list and polynomial loss in the cost.

## The two earlier price scales

Put $`F=M/a`$ on the diverging sequence of [the prior experiment](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/graphs.md#parameters-and-a-genuine-price-for-comparison). Write $r$ of order $`F^\theta`$ for $`\theta=1/8`$ or $`1/4`$ and use $t$ of order $`kr`$. At its reference prices $`T\le\mathrm{poly}(d)\,a F^{1/2+\theta}`$. Suppose we retain the matching layout on tags and replace each complete block by a partial matching with a valid map as above costing $`P\le\mathrm{poly}(d)T`$. Then $`K\le O(r)`$ suffices. Taking $`q=1`$ gives

```math
M\le O(d^4)\left(R+1+K(T+P)\right).
\qquad (16)
```

For $`\theta=1/8`$ the last term including polynomial factors is $`o(M)`$. Thus $`R\ge M/\mathrm{poly}(d)`$ even with arbitrary fragmentation among the lists. At $`\theta=1/4`$ use (15). Here $`K(T+P)\le\mathrm{poly}(d)M`$. If the square root term has to pay for a constant fraction of $M$ after the length factor, squaring forces $`R+1\ge M/\mathrm{poly}(d)`$ again. Otherwise the linear terms already force that conclusion. In each case an expensive product survives. One cannot draw this conclusion from (16) at the second scale alone.

The [abstract matching controls](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/graphs.md#matchings-as-a-test-of-the-estimates) used complete blocks and in particular contain every such submatching. Whenever the prediction hits all winners of a hard subproblem, the composition just used forces a price even if one merely requires coverage of those few pairs. An ordering wire for each graph has no guarantee like (13) at the two swapped tags. This is the point where charging the real comparisons matters.
