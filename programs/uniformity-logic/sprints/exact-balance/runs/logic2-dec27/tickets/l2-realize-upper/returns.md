# Short returns without a supplied grid

Use the [named induced balls](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates) and [conditional integer inventory](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md#exact-claim). There is no supplied cell, corner, order, or coordinate. The only fixed names with prescribed roles are the winning set and the sole isolate among them. The argument first proves a short relation for the two unknown permutations at **every** supported root. It then excludes unmarked returns, including those with a horizontal shift.

## Model and cost convention

Fix the [one-isolate square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Use $c$ positions off the tail per cell, fixed rule walk bound $W$ including the one-step walks, and the specified ball radius $`R=10c(W+5)`$. Keep every edge of the induced ball including edges within its boundary, and its actual vertex names. At even $`n\ge6`$ assume consistent joint laws on every set of at most $k$ names. Positive outcomes must be simultaneously extendible to simple subcubic graphs as balls. The extensions need not realize unobserved ballots or counts. Name one is the only isolate, and the first $`n/2`$ names are exactly the successful starts. Use the ballot tests of the model. There are fixed nonnegative integers $`h_T`$ for all unlabelled ball types such that for every positive outcome $A$ on at most $`k-1`$ names, including the empty observation,

```math
\sum_{x=1}^n \Pr[T_x=T\mid A]=h_T .
```

We will use large constant slack. After the local accounting below let $m$ count root hubs and $`t=\lfloor\sqrt m\rfloor`$. Assume we can use $`100(t+1)`$ names for the walk arguments. If the level is all $n$ names, take a positive full outcome. Its extension is an actual balanced graph, and the last unobserved type after revealing $`n-1`$ balls is also fixed in count by the inventory. Thus below we may work with budgets strictly below $n$.

**Adaptive observations.** A deterministic exploration with at most $k$ requests has a law. Read a new name by its conditional distribution given the previous transcript, using a repeated name only once. A branch probability is precisely the probability of its named tuple. This follows by the chain rule since the previous answers determine each request. For two or more such explorations whose total lengths fit the budget we can run them together. The probability of compatible specified branches is the probability of their union tuple in any order, and zero for inconsistent answers. Each projection therefore has its original law, including when we start from a fixed positive transcript charged to the budget. Any deterministic assertion on a bounded transcript can be proved by extending it to a few more answers and ruling out violations. We never assume common randomness for all possible queries. Forgetting answers is used for support arguments only, or after justifying agreement of the smaller laws.

## Local accounting by names

Use the geometric [cell with checked neighbours](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#exact-neighborhood-checks) with the [corner tail modification](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test), irrespective of whether its own letter rule holds. Call its root a root for this proof. Membership of a position in a checked cell, its owner, its role and eligibility can all be read in its own ball. Indeed a root of a possible owner lies within $c$ steps. From there the cell, its four neighbours and all incidences and terminal layers for those tests fit within the stated radius, using hub connections shorter than $c$. The successful tail test itself also fits by the named-ball radius bound. This includes checking a leaf by seeing all its neighbours. No outside degree at a boundary vertex is used.

On any joint observation use a graph extension for these local facts. The [disjointness argument](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#disjointness-before-assuming-balance) identifies any two intersecting checked cells, since a shared position identifies a unique nearest hub, its arm signature determines its role, and the root and every slot then agree. Thus the root lists a name in a given position exactly when that name sees this owner and position. For a fixed position sum this equality over ordered pairs of names using the two-name laws. Consequently total expected membership equals total expected incidence from the roots. All aggregate counts used here are sums over unlabelled types, so they are **integers** by the inventory. In particular a missed eligible vote is measurable by the type because the one-isolate model fixes the global guards.

Let $A$ in the next display count corner roots, $u$ uncovered nonisolates, and $f$ eligible positions failing to vote. Nonisolated winners must be eligible tail positions, and the isolate wins. The preceding double count gives

```math
 n=1+2cm-A+u,\qquad
 n/2=1+cm-A-f,\qquad A+u+2f=1 .
```

Thus $`f=0`$, and $`m\gt0`$ since there are nonisolated winners. In particular every checked cell has a successful position. For a given positive root observation simply query the first tail position. Its eligibility is forced and a failure has zero mass. The test from there certifies the letter rule and **checked** cells at all four destinations, with inverse joins. Consequently no edge can leave covered positions for an uncovered one. For this assertion on a particular edge, adjoin the owner and its first tail name when needed, and use the common graph extension. If $`u=1`$, condition on a positive uncovered nonisolated name. A named neighbour must be another uncovered nonisolated vertex, whereas the conditional sum for uncovered names is one already exhausted by the first. Hence

```math
 A=1,\qquad u=0,\qquad n=2cm .
```

Any positive corner observation excludes any different corner in a joint observation, by the same conditional identity. At the prescribed size $`n=2cs^2`$ this gives $`m=s^2`$. We allow general $m$ in the walk argument to make the square test explicit.

## The walks that can be used

One request at a root gives its letter and the names of its four neighbouring roots. Denote the horizontal and vertical moves by $h,v$. On positive paths they have the indicated inverses, commute, and obey the [full rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used), even across cuts for the permutation identities. These assertions on a path or a diamond follow by adjoining the relevant first tail to witness the rule in a common extension. In particular the horizontal mark $X$ is unchanged by $v$ and the vertical mark $Y$ by $h$.

In any positive bounded observation we may compare endpoints of paths with the same start and signed step totals. To justify this, swap consecutive perpendicular steps using a commuting diamond, and cancel consecutive inverses. A diamond with a negative direction follows from the forward diamond at the corresponding preceding root and the inverse joins. One can adjoin the changed intermediate vertex and a bounded number of witnesses. Starting with the two paths being compared, keep the other path and the endpoints fixed. After a swap discard the superseded vertex if unused. The new transcript still has positive mass by restriction. Continue to the common normal form, retaining both fixed endpoint names throughout. This costs path lengths plus constant slack, regardless of the number of swaps. Identical words starting at the same name agree step by step. The argument works for repeated names and requires no assumption that a rectangle embeds. We write $`h^a x`$ and $`v^b x`$ for actual named path endpoints in such observations.

For a bounded rooted observable $F$ write
```math
 \langle F\rangle=\sum_x \mathbb E[{\bf1}_{x\text{ root}}F(x)] .
```
Then $`\langle F\circ h\rangle=\langle F\rangle`$, and likewise for either inverse and for $v$. Expand the left side over pairs $`x,y`$ with $`hx=y`$. On those branches the reverse answer at $y$ names $x$. Conversely that reverse answer forces the forward answer. Run the observation of $`F(y)`$ in the joint experiment and sum over $x$, using the adaptive rule. This is finite double counting even for observations depending on a path. It is the local version of the [mass-transport principle of Aldous and Lyons, Definition 2.1](https://arxiv.org/pdf/math/0603062#page=10). There is no assumed law on complete networks.

## A short relation at every root

Fix any positive reading of a root $x$ and its horizontal and vertical axes through distance $t$ in both directions. There must be a relation
```math
 h^a x=v^b x,\qquad |a|,|b|\le t,\quad (a,b)\ne(0,0).
```

If not, stay conditioned on this reading. For each target name $y$ query whether it is a root and, if so, follow its backward vertical path for $t$ steps. Count pairs $`0\le i,j\le t`$ with $`h^i x=v^{-j}y`$. Two distinct pairs would give a forbidden relation on the axes by inverse steps and commutation. Thus the conditional expected number of pairs over all targets is at most the conditional root count $m$.

For each fixed $`(i,j)`$ the sum of these conditional incidence probabilities over $y$ is exactly one. Compare, **one target at a time**, with the forward path of length $j$ from $`h^i x`$. Its endpoint equals $y$ exactly on that same reverse incidence in the combined experiment. The forward experiment always gives one endpoint. Summing now gives $`(t+1)^2\gt m`$, impossible. This joint test of all pairs at a fixed target avoids adding probabilities of events only known to be pairwise incompatible in different laws.

## Why every such relation encounters a mark

Fix $`a,b`$ as in the relation. If $`a\ne0`$, consider the event $E$ that the relation holds and none of $`x,hx,\ldots,h^{|a|-1}x`$ has $X$. Alternatively if $`b\ne0`$ use the corresponding event of missing $Y$ among the first $`|b|`$ vertical positions. Each such event is invariant under both moves on the local laws. Indeed the relation translates in either direction by commutation, and implies $X$ repeats after $`|a|`$ horizontal steps when that coordinate is nonzero, since $v$ preserves $X$. The analogous statement holds for $Y$. These are bounded comparisons even if a signed exponent is negative.

Write $Z$ for a zero sign and use indicator notation for the signs and flags. The horizontal and vertical sign tables give
```math
 {\bf1}_+(hx)-{\bf1}_+(x)=Z(x)-X(hx),\qquad
 {\bf1}_-(vx)-{\bf1}_-(x)=Z(x)-Y(vx).
```
At a horizontal cut, for example, the source cannot be negative and the target cannot be positive. Summing either identity on $E$ by transport gives
```math
 \langle {\bf1}_E X\rangle
 =\langle {\bf1}_E Z\rangle
 =\langle {\bf1}_E Y\rangle=0 .
```
One of the two mark counts is zero by the choice of $E$. Thus **both** marks are absent in every supported $E$ observation, including at all translated positions used below. This is a statement on the unconditioned rooted sum, and excludes these positive transcripts even after conditioning.

The [compiler's multiplier rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) uses the rational multipliers of [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4). The next argument has to work without an actual periodic tiling or an infinite-volume limit.

Suppose first $`b\ne0`$. Invert the relation if necessary to use $`v^j x=h^i x`$ with $`j=|b|\gt0`$ and $`i=\pm a`$. On a positive part of $E$ freeze the word of $j$ multiplier pairs at $`x,vx,\ldots,v^{j-1}x`$. Denote this subevent by $F$. It is invariant **horizontally** because there are no cuts there, and corresponding positions at the two columns are neighbours by commutation. Put $`S_l=\langle{\bf1}_F D(v^l x)\rangle`$ for the digit $D$ of the square rule. Each $`S_l`$ is positive. For the fixed pairs $`(p_l,q_l)`$, the digit equations give
```math
 p_l S_l=q_l S_{l+1}\quad(0\le l\lt j),\qquad S_j=S_0 .
```
Indeed the right carry at each position is the next column's left carry, so their rooted sums cancel by horizontal transport on $F$. The last equality uses the relation and the same transport by $`h^i`$. If the word uses $u$ doublings and $w$ divisions, then $`2^u=3^w`$ with $`u+w=j\gt0`$, impossible. This deals also with a **skew** return without assuming a finite row cycle.

It remains to treat $`b=0`$, with a pure horizontal return of positive length $`p=|a|`$. Sum the digits over its $p$ positions, with repetitions if any. With no cuts, carries telescope, the multiplier is constant along the row, and the next row has sum twice the current one or a third of it. The rows are paired by $v$ at corresponding positions. Every sum in the support on $E$ therefore has a successor in the same support. Indeed the observation of the two rows fits the budget and $E$ is invariant. A nonempty subset of the integers from $p$ to $6p$ with this property would contain a directed cycle, again impossible by the product argument. Thus every missing-mark event above has zero mass.

## Reaching the other mark

If both coordinates in the short relation are nonzero, both marks have now been found in the first $t$ positions of the respective forward axes, including the start. If the return is purely horizontal of length $`p\le t`$, suppose there were no $Y$ at vertical offsets $`0,\ldots,p-1`$. Hold that vertical segment, including its predecessor at offset $-1$. At each of these $`p+1`$ heights read the horizontal path of length $p$. It closes by commutation and sees $X$ by the preceding argument. Every row has at least one zero, by summing the horizontal sign identity around the path. There are no vertical cuts on the $p$ intervening steps, since $Y$ is unchanged along each row.

Count negative signs in one such row with multiplicity. Across each of the $p$ steps this count increases by the number of zeros in the earlier row, hence by at least one. The last row would have at least $p$ negatives even though it has a zero. This uses only the retained vertical segment and two successive horizontal rows. More formally, the expected counts in the individual rows conditional on the retained segment satisfy these inequalities by the consistent two-row experiments. The pure vertical case interchanges the axes and counts positive signs. Including the predecessor proves the bound of $t$ positions even at the endpoint $`p=t`$.

**Conclusion.** Every root has, with probability one, distances
```math
 0\le i,j\lt t
```
to the next $X$ along $h$ and the next $Y$ along $v$, counting the present position as distance zero. A short path then reaches a joint corner by taking both sets of steps. Neither a remaining cornerless orbit nor a long region with no observed mark can carry positive root mass.

## Request budget

The signed axes take at most $`4t+1`$ names. A target test adds at most $`2t+2`$ for the two vertical paths. In the transport tests an event uses the axes and at most one multiplier or row path. Comparing two neighbours, or translating by at most $t$ positions, requires at most two event readings and the joining path. The strip uses the retained axis and two paths of length at most $t$ besides the original reading. Each endpoint comparison can be made with two additional paths of length at most $`6(t+1)`$ and at most ten temporary root and tail names per elementary diamond. Each swap keeps only the current paths, as proved above. Even allowing four axis readings, four more paths of length $`6(t+1)`$ and twenty temporary names is below $`100(t+1)`$. No summation above asks for all roots in a single law.
