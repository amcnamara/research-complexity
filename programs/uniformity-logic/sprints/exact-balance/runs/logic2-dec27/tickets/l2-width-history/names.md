# Measuring time with a column and a tie

WIDTH · [Coordinate projection](projection.md) · Candidate transfer

There is a way to obtain the coordinate interface with **one public axis** and a joint equivalence relation. It also works as a symmetry restriction on the ordered test. It changes the local laws that are allowed to pass. Recovering this interface as cheaply from arbitrary original preorder laws is open here.

## Observations

Use $`n=2cs^2`$, radius $`R=10c(W+5)`$ and the [named model](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#scope-and-exposure) of the one-isolate compiler. In detail, on each set of at most $K$ names in $`[n]`$ observe jointly the named induced closed balls, including all boundary edges. Each positive tuple has a common simple subcubic graph extension on those names and all the others, with sole isolate one, and precisely the queried names in the first half winning among queried centres. It need not realize unqueried votes. Require restriction consistency. Under **every** positive full transcript $D$ on at most $`K-1`$ names, including comparisons and allowing the empty condition, require

```math
 \sum_{u=1}^n\Pr(T_u=T\mid D)=h_T,\qquad
 h_T\in\mathbb N,\qquad \sum_T h_T=n .
```

The counted types are the original unlabelled balls without annotations. Already queried centres count. The integer vector is common to all these equations. The argument uses the following extra information on queried checked roots.

* **Column.** Use a public map $`C:[n]\to\{0,\ldots,s-1\}`$. Partition the losing half of names into $s$ consecutive groups of $cs$ names in increasing column order. Values on the other half are immaterial. Require $X$ exactly at column zero, a horizontal step $h$ to add one modulo $s$ and a vertical step $v$ to preserve the column, on observed endpoints only.
* **Tie.** Observe an equivalence relation on the queried checked roots. Horizontal neighbours tie. Distinct first-column roots may never tie. Include these observations in the same restrictions and conditionings. No global equivalence relation on the hidden names is assumed.

The [original preorder](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines) supplies this tie condition at constant cost. Indeed, for retained $a$ at the first column, weight its cut identity by $X$ and sum over roots $x$. Transport the left side by $v$ to cancel the strict prefix, leaving tied first-column mass $`[XY]=1`$. The root $a$ already consumes this unit. Only the prefix identity and the corner count are needed here. Forgetting extra comparisons preserves all the equations by averaging. The public column requirement is additional.

**Claim.** With $`A=1000(r+W+5)`$, $`K\ge 2k+A`$ suffices for all coordinate laws of level $k$. More economically, any collection of coordinates of weight at most $`K-A`$ has the required law if diagonal coordinates cost one and others cost two. Consequently in [the scheduled theorem](projection.md#statement) one can take

```math
 K=\min\{n,\ h_0+2(r+12)+A\},\qquad h_0=\max(2,w+1)
 \qquad (2)
```

for **existence**. If the minimum uses $n$, one full positive tuple itself suffices for existence. Conversely any true balanced graph supplies laws at every level after relabelling. The [off-tail slots](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test) give exactly $c$ losers per cell, including its root. Put these losers in the group for their column, label the sole isolate one and distribute the remaining winners arbitrarily in the first half. Restrict the true row order or its equality part. No auxiliary information is provided to the sentence.

## Mass in one tie class

Use the [checked slot accounting](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines). Briefly, ownership of a queried slot by a checked root agrees in their joint observation, by the common extension and cell disjointness. With expected root, corner, uncovered nonisolated and missed eligible counts $M,B,u,f$, summing memberships in both directions gives

```math
 1+2cM-B+u=n,\qquad 1+cM-B-f=n/2,\qquad B+u+2f=1 .
```

The counts are integral by the type totals, eligibility and half vote count. If $B=0$ then $`f=0,u=1`$, forcing $`2c\mid 2`$, impossible. Thus $`B=1,u=f=0,M=s^2`$. A positive checked root extends to its first eligible tail, whose vote certifies that root's tests, including its walk constraints, checked neighbours, inverse moves, commuting diamond and [sign rules](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used). These facts hold also under further conditioning. No global completion of those tests was used.

Fix a positive external transcript. Brackets sum conditional probabilities over names with the indicated checked-root predicates. Reindexing by $h$ or $v$ preserves such sums when testing a predicate at the image. Expand into pairs of names with the forward incidence indicator and sum instead with the inverse indicator. A needed neighbour or tail is read by its determined name. Every branch is an ordinary joint event on the names it used. Consistency allows comparing two tests on their union, including coincident names.

* Two tied distinct roots in the same column are impossible. Otherwise choose the smallest such column with positive support. At zero this violates the tie test. At a positive column their two horizontal predecessors are distinct by the inverse rule, tied by transitivity and in the preceding column. Restrict to them for a smaller counterexample.
* Retain a representative $a$. The tied mass in its own column is one, exhausted by $a$. The tied mass is the same in consecutive columns by horizontal transport and the tie test. Thus it is one in each column. Without a retained representative, the total checked mass in each column is $s$ by the same transport and $`M=s^2`$.
* Vertically moving two tied roots preserves the tie. Fix $a,va$ and suppose a tied $x$ with $vx$ untied to $va$ occurs. Passing from $x$ to $hx$ preserves this disagreement by commutation and horizontal ties. Minimize the forward distance modulo $s$ from the column of a supported disagreement to the column of $a$. Distance zero is impossible by the first bullet. A horizontal step reduces positive distance, retaining $a,va$ and then discarding the old pair. This proves the assertion even across a cut. It uses no vertical comparison axiom.

A conditional unit mass may be inserted into a sum by taking all possible representative names with their indicator. Removing it restores the previous sum, since the unit identity holds after conditioning on each remaining summand. Retaining one particular positive representative exhausts that unit. These two operations will apply repeatedly to the **same** external observations.

## Reading the row

Write $P$ and $Z$ for positive and zero sign indicators. Sum $`P(hx)-P(x)=Z(x)-X(hx)`$ in the tied class of $a$. The tied zero mass is one. Denote the column of its representative by $`\tau(a)`$. This is a reading by a summed additional name. Retain that name for a fixed value. All readings at tied roots agree on joint tests by the unit identity. Within this measured class every observed root strictly left of the zero has negative sign and every one strictly right has positive sign. Indeed at the zero's column uniqueness applies. Choose a supported error at minimum distance to it on either side, and query the neighbour one step closer. The uncut sign rule contradicts the choice. This argument also forces any measured row tag to agree throughout the class, using the uncut tag equality.

At a nonwrap edge $`a\to va`$ the zero's vertical image is tied to $va$ and has negative sign, at the old column. Thus $`\tau(va)\gt\tau(a)`$. Here the $Y$ flag is common to the tied class by the same horizontal propagation. At a wrap the new row has $Y$, hence has zero at the first column by the endpoint signs. Consider on **first-column** sources the quantity

```math
 \delta(a)=\tau(va)-\tau(a)+sY(va)-1 .
```

Every joint reading has $`\delta(a)\ge0`$, even on a wrap. Its summed mass-weighted value is zero. Indeed the two time terms cancel by vertical transport using unit zero readings on each side, $`[XY]=1`$, and $`[X]=s`$. Thus every supported reading increments by exactly one modulo $s$, with wrap precisely from the last index. For an arbitrary source, insert its tied first-column name and use vertical preservation of ties. This proves the same increment everywhere. The column of a tied zero is therefore a measured numerical row for **every** tested step.

## Coordinate laws

For fixed column, sum over roots with a tied zero reading of time $t$. These masses are equal for successive $t$ by vertical transport. More explicitly, insert both zero readings at a vertical edge. The indicators at the source for $t$ and at the target for $`t+1\bmod s`$ agree. Remove the unused reading in each sum. Summing over times gives $s$, so each mass is one. At column $t$ the time-$t$ event reduces to the root itself being a zero, by uniqueness in its tied column. The $Y$ flag is equivalent to time zero by the increment with its wrap test.

For each requested coordinate $`(i,t)`$ sum over a checked root of column $i$ and its tied zero of column $t$, observing its full letter. At $i=t$ use just the one zero name. Use a **single joint summand** for each tuple of such representatives. Include all name coincidences permitted by the tests. Iterated removal by conditional unit mass proves normalization and all restrictions. Under any retained reading, that root accounts for the whole conditional mass of its coordinate. Thus if one asks also for its physical neighbour in a tested direction, the answer at the shifted coordinate must be that neighbour. The move has the right column and measured time and is determined from the name. Repeating this for the bounded walks in a rule certifies the coordinate law on that rule. An offending larger tuple would restrict to an offending rule tuple.

For the reserve, each transport or minimization uses a retained representative, its image, at most two disputed pairs, their neighbours, a first-column pair and the zero readings for the roots under test. Fewer than forty roots suffice for any one such comparison. Testing a local step, inverse or diamond needs its witness tails and the endpoints, and the two paths of the diamond can be read with fewer than twenty further names. A walk of length $W$ can be checked by retaining its successive roots and testing individual steps separately. For a rule retain its at most $r$ sites with readings, and one disputed walk at a time. These costs including another name for an inventory identity fit $A$. No large vertical strip or simultaneous horizontal traversal is involved.

In (2), use the diagonal to retain End and every record or idle event. All exterior record events used in (1) of [the projection](projection.md#normalization-and-validation-of-one-scan) then have weight at most $`h_0`$ in total. Give every other cell in the proof, including End, weight two. The remaining $`2(r+12)`$ pays for them. This proves (2) even though a full law on arbitrary sets of $`r+h_0+12`$ off-diagonal coordinates could require more names.

## What the assumptions buy

There is another implementation with no column information in the **names**. Supply the single column residue as an annotation of each queried checked root instead. Include it in restrictions and all conditionings but leave the counted types unchanged. The same proof works. A true graph can use any vote-respecting labelling in this version. In either formulation no numerical time is supplied. With an arbitrary original preorder law, one sufficient missing step would be a joint lift to such residues, preserving the tests and the conditional masses at the needed level. Relabelling an actual graph is immediate. Relabelling the separate local extensions independently need not commute with restriction.

Two controls locate the scope.

* A root's column is not in general a deterministic function of its single original answer. On a sufficiently large accepting square take two equal unlabelled rooted neighbourhoods in different columns, with vote classes preserved. For example colour the centres of checked cells by their balls of radius $R$ with every vertex marked by its actual vote. There are only constantly many types. A row of $s$ centres contains two of the same type in different columns. Relabel two copies by a vote-preserving bijection matching the balls pointwise under the isomorphism, fixing isolate one, and complete arbitrarily within each vote class. Mix the two genuine laws. The unannotated inventory agrees after every refinement and the preorder on one root is trivial. Its whole named answer is identical in both copies. This example **does** lift by keeping the latent copy. It excludes only deterministic decoding from that answer.
* Conversely the [fixed pools of the split and whole construction](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/laws.md#fixed-pools-of-names) already put $cs$ losing names in each column and only randomize packets **within** columns. Use a single permutation of the losing names to match the public groups. Horizontal and vertical steps obey the column tests on every answer. Thus, conditional on the [reviewed obstruction](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/review.md), **dropping the tie entirely** fails even here through a positive constant times $s$ names. Take the rejecting two-state table with no records, one tape, three letters, empty input and arbitrarily long suffix of ones. Its common continuation can stay at zero, with width one for $`H\ge2`$. The schedule is recognizable by the square and binary frame arithmetic and rejection is immediate. The extra tie in the proof does substantive work even at this easy family. This obstruction makes no claim against the unmodified ordered test.

The [checked ordered bound](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#reverse-direction-and-effective-constant) for the original observations remains $`\min(n,C_0(j+1))`$ for some effective $`C_0`$. Its measured timer uses a length proportional to the guess and its tape proof compares with a fixed computation prefix. A bounded number of projected record readings alone does not pay for either of these operations. The argument above gives a sufficient interface at changed observations and leaves optimal levels for that original preorder open.
