# Making signed observations nonnegative by copying rows

Here is a finite lemma for the [sole-isolate model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data). It uses the freedom to vary the locations of all the vertices other than the isolate. The corrections themselves are ordinary graphs that can lose many votes. The final probabilities are required to be nonnegative at every allowed joint observation.

## Inputs

Use the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test) at side $s$, with $`n=2cs^2`$, and the [fixed slot convention](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#pushing-the-laws-forward). For every value $x$ in a finite space with probability $`\pi(x)`$, take the usual modular square of cells with the **true** flags for column and row zero. The letters may violate the computation rule. Use the usual joins and the isolate, with one corner shortened. Order roots by row. Each queried name returns its full induced ball of radius $R$, including boundary edges. Include all comparisons between the queried checked roots. Fix the isolated name as one and uniformly permute all other names.

Weight this experiment by a real $`w(x)`$, possibly negative, with

```math
 \sum_x \pi(x) w(x)=1,\qquad w(x)\ge -G,\qquad G\gt0 .
```

Write $`\mu`$ for the resulting signed family on at most $k$ centres. It has exact restriction consistency. Write $B$ for the sum of votes and $`Q=4L[(B-n/2)^2]`$ for the linear functional of the empty, one- and two-centre tables. Suppose $`2\le k`$ and $`Q(\mu)=0`$.

The slot set is **independent** of $x$. Only leaf attachment positions vary with the letters. For a prescribed observation, a placement is an injection of all the nonisolated names mentioned in it into slots. Its queried centres are thereby fixed. If name one occurs, require the correct isolated answer. Ignore the isolate in the geometry below. For each centre take the modular square patch of radius $R$ in each coordinate around its cell. All paths used by its graph ball stay there. Join centres when their patches intersect, and call each connected component of this intersection graph a group. Each group's projections on either coordinate circle lie in intervals of at most $`(2R+1)`$ times its number of centres.

Let $I$ be an interval of rows. Call a group active when one of its patches meets those rows. Take a larger interval $U$ of $u$ rows containing the entire $`(2R+1)k`$ neighbourhood of $I$. Every active group fits in the band $U$ including **all** its patches. Assume that for some integer $`p\ge1`$,

> For any fixed placement with fewer than $p$ active groups the signed total over $x$ realizing the observation at that placement is nonnegative.

Here and below the test of realization includes the named vertex sets, edges, centres and comparisons. The condition holds if each such test depends only on coordinates having a genuine probability marginal of the signed measure. It allows signs to cancel **before** we count placements of the remaining kind.

## Lemma

Choose a positive integer $T$, put $`l=Tu+1`$ and assume

```math
 s-l-1\ge 2k(l+2R). \qquad (1)
```

Then there are ordinary nonnegative joint laws with all required equalities other than the scalar, satisfying

```math
 0\le Q\le \frac{2G n^2}{T^p}.
```

On a rejected schedule the constructed scalar is strictly positive. No weight in the output is negative, even at observations of order $k$. For rational input weights the answer is rational.

## A probability family for the correction

Sample $x$ from $`\pi`$ without the signed weight. Make a main copy of the graph but delete $l$ consecutive whole rows chosen uniformly among intervals in rows one through $s-2$, using row numbering starting at zero. Add $T$ separate copies of the band $U$ with the very same $x$. In each part keep all internal vertices and edges of the selected cells, including precisely those joins with both cells present. Keep just the original isolate. The deletion frees $`2csl`$ vertices and the copies cost at most $`2csTu`$. Fill the remaining $`\ge2cs`$ vertices with one path. The resulting graph has order $n$, is simple and subcubic and has one isolate. Uniformly permute its nonisolated names. Order all checked roots by their original row number, **tying across copies**. Call this family $`\nu`$.

When a join is cut, each surviving tip has degree one. The only vertices with degree three and no adjacent leaf are still the three original hubs per cell. Each side branch has its leaf. With arm length $a$ the new terminal is at depth $a$ from its hub, beyond the tests through $a-1$. Thus the [hub signatures](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#naming-positions-in-two-variables) are unchanged. A checked root can only be an original root with its original letter, and a checked step uses a surviving original join. A missing join may prevent a check. The filler has no hub. All horizontal steps therefore preserve the row, vertical steps have the original increment or wrap, and the tests of ties, strict order, immediacy and their inverses hold on every observation. The order compares **queried checked roots**, with no requirement that different copies globally assemble into a legal computation. All observed balls actually coexist in this graph. The general vote bound gives $`Q(\nu)\le n^2`$. On rejection every such graph has $`Q\ge4`$ since $n$ is even.

## Named multiplicity

Fix an observation and $x$. With $z$ distinct nonisolated names mentioned, each realizing placement has probability

```math
 \frac{1}{(n-1)(n-2)\cdots(n-z)}
```

under uniform naming. This same factor applies in both experiments. Two different injections prescribe disjoint events, even when the underlying unlabelled balls admit automorphisms. Given the observation, all its mentioned names have unique positions in a fully labelled outcome.

Consider any realizing placement in the original graph with at least $p$ active groups. With probability at least one half the main deletion misses all its patches. For each centre at most $`l+2R`$ starting rows hit its row interval, even with cyclic patches, so use (1) and a union bound. For each surviving placement choose the first $p$ active groups in order of least centre name. Independently move each of these groups to one of the $T$ band copies. Leave the rest in the main copy. Move all named vertices in a group's balls together.

* A centre's original paths and induced boundary edges are reproduced. Cutting the exterior cannot create shorter paths. Intersecting patches stay together and different groups have disjoint patches, so no shared name is split and no new identification is made. Queried root status is determined within radius $R$. Comparisons survive because row numbers are unchanged.
* Project each resulting injection back to original slots, forgetting the copy numbers. This recovers the entire placement, including the positions of all centre names. From that placement we recover exactly which groups were selected, and their centres recover all $p$ copy choices. There are $`T^p`$ **different** injections per survivor, with repetitions of copy number allowed.

Let $`h_x`$ denote the original probability of the observation contributed by placements with at least $p$ active groups at fixed $x$. Let $`v_x`$ be its total probability in the correction given $x$. Counting the injections before averaging the deletion gives

```math
 2v_x\ge T^p h_x. \qquad (2)
```

This is an inequality of small probabilities. It holds simultaneously for every observation using the **same** correction experiment. The construction never tailors the deletion or the copied rows to a request.

## Combining the laws

For each observation the signed contribution of the other placements is nonnegative by hypothesis. The remainder is at least $`-G\sum_x\pi(x) h_x`$. By (2),

```math
 \rho=\frac{T^p\mu+2G\nu}{T^p+2G}
```

is nonnegative entry by entry. Normalization and every restriction equality follow by linearity. Any positive entry was supported by a graph in one of the experiments and satisfies the hard tests. Finally $`Q(\rho)=2GQ(\nu)/(T^p+2G)`$, proving the lemma. This calculation makes no joint probability claim beyond $k$. On rejection a genuine probability distribution of full graphs could never have this score when the upper bound is below four.

[Copies.lean](Copies.lean) checks the count given the injection and survival hypotheses, the weighted inequality and the final scalar estimate.
