# The last restriction can lose the corner

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate · [finite control](trade.py)

Use any sufficiently large balanced square of the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md), with its true order. Take $`3\le k=o(s)`$ as the side $s$ grows. For **each** of the [three tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) there exist two invariant families through level $k$ with the following properties.

* Through $`k-1`$ their entire laws are those of the uniformly relabelled square.
* Every positive answer even at level $k$ is the restriction of a relabelling of this very square, with its true order.
* On the **same** positive observation $E$ at level $`k-1`$, the conditional sum of the corner probabilities is zero in one family and two in the other. With fixed winners the conditional vote total stays $`n/2`$. In the two scalar tests it becomes $`n/2+1`$ and $`n/2-1`$, respectively.

In particular the first family has no positive extension of $E$ by **any** requested corner. In the second family there are never two observed corners together. The sum of conditional probabilities uses different one-name extensions and cannot be treated as the probability of a union inside a global law. Neither family is a mixture of genuine balanced witnesses, since each such witness has one corner. This failure survives averaging over names.

## Sites readable in the balls

Use sites for actual graph vertices before relabelling. Denote the sole corner root by $o$. We need a set $P$ of ordinary checked roots recognizable from the individual answers, of size at most $s$, each at distance greater than $R$ from $o$, and with $`k-1`$ mutually disjoint radius-$`R`$ balls available in $P$.

Here are details giving the required margin even near the rim. Use [the specified ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph), with arm length $p$, connection length $`D=2p+1`$, off-tail count $`c=4D+7`$, and $`R=10c(W+5)`$. Write $`H,V`$ for the directed cell successors, with flags $`X,Y`$ respectively for first column and first row. Put $`a=\lfloor R/(2D)\rfloor+1`$. Select roots whose $`H^{-a}`$ cell has $X$ and with no $Y$ among their $`V^i`$ cells for $`-a\le i\le a`$.

These tests are on genuine squares only. Along one axis stay on the line of the corresponding hubs. Reaching a root $i$ cells away costs at most $`(|i|+2)D`$ by passing to the axis hub and back. An additional $`2c`$ reads arm signatures, the letter and the necessary directions, and $`(a+2)D+2c\lt R`$. Thus the predicate on a queried checked root is intrinsic to its ball. For $`s\gt 2a+2`$ this gives $`s-2a-1`$ possible roots, in column $a$ counted from zero. Every path to $o$ needs at least $a$ horizontal and $`a+1`$ vertical external connections, each costing $D$ between hubs. The two directions have their usual cyclic coordinates in a genuine square. Thus the distance exceeds $R$. Greedily avoiding distance at most $`2R`$ from previously selected roots leaves room for $`k-1`$ choices since $R$ is fixed.

For every $`v\in P\cup\{o\}`$ choose a distinct substitute $`f(v)`$ outside that set. Require distance greater than $R$ from all originals and from other substitutes. In the fixed-winner version choose losing nonroots, for example horizontal hubs. In the scalar versions choose winning tails. Such sites number at least $`s^2`$ before exclusions and only $`O_R(s)`$ are excluded at any stage. All originals lose.

## A change invisible on deletion

Use the uniform law on legal labellings of this square. Fix the isolated winner at name one. In the prescribed version send the winning sites exactly to the first half of the names. In the scalar versions use all permutations of the remaining names. The following change is made to the law of a **separate** labelling experiment for each query set $I$ of size $k$, before reading its answer. Smaller laws stay unchanged. Write $`\epsilon\in\{-1,1\}`$.

Use every injection $`t:I\to P\cup\{o\}`$ hitting $o$ and with mutually disjoint balls at its $`k-1`$ ordinary roots. Use only compatible name classes, so in the fixed case every query must be a loser and in the scalar case none can be the isolate. For every subset $`J\subseteq I`$, replace $`t(i)`$ by $`f(t(i))`$ just for $`i\in J`$. On labellings assigning the queried names to these resulting sites, multiply the original density by
```math
 1+\epsilon(-1)^{|J|}.
 \qquad (1)
```
Leave it one elsewhere. The disjoint ranges of originals and substitutes and injectivity of $f$ let us recover $`t,J`$ from the assigned sites. Hence even with all choices of $t$ there is no double charge, and the new density is zero, one or two. This operation commutes with simultaneous renaming of queries and answers.

To delete $i$, pair terms for $J$ and $`J\mathbin{\triangle}\{i\}`$ by swapping the labels on $`t(i)`$ and $`f(t(i))`$. This preserves the underlying mass and the name convention. Both sites lie **outside every remaining ball**, since original centres in the tuple are pairwise farther than $R$ apart and substitutes were chosen with that margin too. The remaining balls can overlap one another and can even overlap the deleted ball. Their named vertices, induced edges and joint order remain identical. The two signed changes sum to zero separately over every remaining named answer. Thus (1) is normalized and every one-name deletion gives the original law. All smaller restrictions follow. In particular the scalar equations use only unchanged singletons and pairs. All three tests pass in their respective versions.

## Counting the missing extensions

Choose a positive named observation $E$ on $`k-1`$ eligible queries consisting of disjoint ordinary balls from $P$. The property defining $P$ ensures that **every** realization of $E$ in this experiment has those centres in $P$. Fix an extra name $y$. In a changed tuple extending $E$, no old centre can have been replaced, and only $y$ can have original site $o$. The two possible changes therefore have $`J=\varnothing`$ and $`J=\{y\}`$. Swapping the labels of $`o,f(o)`$ pairs them while preserving $E$. Conversely every original realization of $E$ with $y$ at $o$ is included in the first change.

Writing $`p_0`$ for the original law, the increase in the joint mass of $E$ and $y$ being the corner is $`\epsilon p_0(E,y\text{ at }o)`$. The change in the joint winning mass for $y$ is zero with fixed winners and $`-\epsilon p_0(E,y\text{ at }o)`$ with scalar tests. This includes impossible choices of $y$ with both changes zero. In the **original** law the sum of these corner masses over all remaining names is exactly $`p_0(E)`$. Divide by this unchanged parent mass. This proves the two assertions and rules out pruning by demanding a corner extension on every parent of size $`k-1`$.

For fixed winners the corner sum is one through $`k-2`$ by [the two-name incidence count](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#recovering-the-two-counts-that-come-first). Thus in this case that reserve is sharp. The example with scalar votes also rules out requiring the conditional half-total through $`k-1`$ or extending all such laws by mixing assignments of fixed winners.

## Prior and check

The alternating change is the familiar product of differences of disjoint pairs from trade theory, see [Ghorbani, Kamali, Khosrovshahi and Krotov, v2, Lemma 4](https://arxiv.org/pdf/1810.02296v2#page=6). The extra issues here are invisibility to the **whole named ball** on deletion, simultaneous changes covering every realization of one parent across all missing names, and positivity after the changes. No classification theorem is needed.

[trade.py](trade.py) checks the cancellation with overlapping radius-one balls on small subcubic graphs with assigned roles and ranks. It enumerates 86,400 labellings with fixed classes and 362,880 with the scalar convention. In each case 34,560 labellings change for a representative triple. All 615 and 900 affected deletion records cancel, and the two conditional sums agree on all 40 and 84 tested parents. An initial check multiplying one arbitrary extra-name count by the number of remaining names failed in the scalar fixture. A particular extra name can already be visible in the parent. The replay sums each possible extra name individually. This tests the probability argument on a small fixture, leaving the compiler geometry to the proof above.
