# Exact half with the lateral and saturation bits together

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [finite pieces and replay](pairs.py) · [local formal checks](Pair.lean) · candidate

**Theorem.** On finite simple uncoloured subcubic graphs with no leaves and girth at least six, allowing isolates, every fixed Boolean combination of the following votes has an effectively ultimately periodic exact-half spectrum.

* Ordinary two-variable first-order sentences through quantifier rank four with equality, adjacency and a varying singleton $r$.
* The two [extra bits](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences). Write $`A,B,C,D`$ for layers at distances one through four from $r$. The lateral bit $`\phi_7`$ means that an edge lies in $C$. The saturation bit $`\phi_{8s}`$ means that some member of $D$ has its entire neighbourhood in $C$.

In fact at every accepted order there is one balanced graph **in this class** with effectively bounded component orders. Every evaluation takes place at a vertex of this one graph. The theorem does not require reconstructing all the inputs' votes. Here is why treating the two totals separately would leave a gap.

## A family with equal separate counts

Let $`T(a,b,c)`$ join two poles by three internally disjoint paths of the indicated lengths. The order is $`a+b+c-1`$. In $`T(3,4,4)`$ two seven-cycles share the short path and an eight-cycle uses the two long paths. All ten sites have the lateral bit. The six internal sites of the long paths have both bits, by taking the opposite internal site on the eight-cycle. The shorter pole-to-pole path cannot shorten these opposite distances. The poles are just three apart and the internal short-path sites have no suitable endpoint. Compare the joint table below.

For $`k\ge21`$ and $`i\in\{0,1,2,3\}`$ take exactly $i$ isolates in each graph. Use the following live components, where $`C_m`$ denotes a cycle of order $m$.

```math
\begin{aligned}
 G &: kT(3,4,4)+C_{2k-i},\\[0pt]
 G' &: (k-4)T(3,4,4)+3T(2,5,5)+T(3,4,6)+3C_8+C_{2k-29-i}.
\end{aligned}
```

Both orders are $`12k`$. The last cycles have lengths at least ten. All live sites have the same ordinary theory $H$ specified below. There are $`2k`$ cubic vertices in each graph, all with just the lateral bit. The respective totals in bit order $`00,01,10,11`$, with the lateral bit first, on the live vertices are

```math
 (2k-i,0,4k,6k),\qquad
 (2k-24-i,24,4k+24,6k-24).
```

Indeed $`T(2,5,5)`$ has just the lateral bit at all eleven sites and $`T(3,4,6)`$ just at the seven sites of its seven-cycle, including both poles. The eight-cycle has just saturation everywhere. The separate bit counts agree even after grouping by degree and complete ordinary theory. Yet $`\phi_7\land\phi_{8s}`$ gives exact half only on $G$ in this comparison. This is a control for the information used by a proof. It does not separate the existential decisions at a common size.

## Two ordinary theories and an exact table

Use the isolate count capped at three, and work with at least 23 live vertices. Evaluate a small live component by padding it with enough external disjoint cycles and the specified isolates. The [reviewed rank-four calculation](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#what-a-fourth-quantifier-can-observe) makes this independent of the padding. All isolates vote alike. With fewer live vertices, an exactly balanced graph has order at most 44, since all isolates agree even there.

Use [the two ordinary theories of the saturation proof](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/boundary.md#two-ordinary-theories). For a live root the two-ball is a tree, every vertex in layer one has a child in layer two and every vertex in layer two has a child in layer three. Suppose every point of $C$ misses a member of $B$, and at least one has an edge outside $B$. If all have such an edge the ordinary theory is $H$. If some point of $C$ has all its neighbours in $B$ the theory is $J$. Indeed, at each step retain a point's old type and the sets of types at neighbours and at distinct non-neighbours, starting with the mark bit. Through step two the mark, $A$, $B$ and remaining live sites give four classes. At step three, $A$ and $B$ are independent with mutual contacts and misses, and the only variation in the exterior support is the presence of a partial contact without a spare edge. A live point beyond the three-ball exists. These supports decide the ordinary theory and the presence of a third-layer saturated point distinguishes the two. Isolate observations depend only on the stratum.

Append the two bit values to $H$ or $J$, in that order. The following are actual **joint counts** at the sites, under each of the four isolate choices. In the table $`M_m`$ is an even cycle on the residues modulo $m$ with a matching from each even site $x$ to $`x+5`$ modulo $m$. Write $`S_m`$ for a single subdivision of edge $`(0,1)`$ in $`M_m`$. For $`R(a,e)`$ take an inner six-cycle and an outer cycle of order $`a+11+e`$. Join inner sites $`0,1,2,4,5`$ to outer sites $`0,a,a+4,a+7,a+11`$, respectively. Thus the outer arc lengths between spokes are $`a,4,3,4,e`$.

| Component | Order | $H00$ | $H01$ | $H10$ | $H11$ | $J00$ | $J01$ | $J10$ | $J11$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $`C_7`$ | 7 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | 0 |
| $`C_8`$ | 8 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| $`C_9`$ | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $`T(4,4,4)`$ | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| $`T(2,5,5)`$ | 11 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| $`T(3,4,4)`$ | 10 | 0 | 0 | 4 | 6 | 0 | 0 | 0 | 0 |
| $`T(1,6,7)`$ | 13 | 2 | 4 | 5 | 2 | 0 | 0 | 0 | 0 |
| $`T(2,5,6)`$ | 12 | 2 | 3 | 4 | 3 | 0 | 0 | 0 | 0 |
| $`T(3,4,6)`$ | 12 | 5 | 0 | 7 | 0 | 0 | 0 | 0 | 0 |
| $`M_{24}`$ | 24 | 0 | 0 | 0 | 0 | 24 | 0 | 0 | 0 |
| $`M_{16}`$ | 16 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 |
| $`S_{14}`$ | 15 | 0 | 0 | 3 | 0 | 0 | 0 | 12 | 0 |
| $`S_{16}`$ | 17 | 0 | 0 | 1 | 2 | 2 | 0 | 0 | 12 |
| $`R(6,6)`$ | 29 | 10 | 1 | 17 | 0 | 1 | 0 | 0 | 0 |
| $`R(5,6)`$ | 28 | 9 | 1 | 15 | 2 | 0 | 1 | 0 | 0 |
| $`R(4,6)`$ | 27 | 5 | 0 | 20 | 1 | 0 | 0 | 1 | 0 |
| $`R(4,5)`$ | 26 | 4 | 0 | 18 | 3 | 0 | 0 | 0 | 1 |

These small computations can be checked by starting with the singleton, taking the neighbourhood of the current layer minus all reached sites four times, testing containment of neighbourhoods and the edge test directly. [The script](pairs.py) also checks simplicity, minimum degree and girth and compares full three-round supports with those on a long cycle and on $`M_{16}`$. It detects any site outside both ordinary theories. All calculations in this table are finite, with at most 29 sites per component.

The corners of the table matter. [WIDTH's subdivided incidence example](https://github.com/amcnamara/research-complexity/blob/79eb22a2e6aa195ffd6b645be1d4db25aff0d9ae/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-lateral/balance.md#why-two-examples-suffice-at-girth-at-least-six-without-leaves) supplies the $J10$ majority, here represented by $`S_{14}`$. A majority for the lateral bit alone would give no $J11$ count. Subdividing instead in $`M_{16}`$ yields twelve **simultaneous** occurrences. In each ring the only $J$ site is zero, with third-layer endpoint three. Its two bits can be changed independently by the two adjacent outer arc lengths.

## One graph of every sufficiently large even order

Fix a stratum with a nonconstant answer across the eight columns, if there is one. Reserve exactly $i$ isolates, using three for the last stratum. Call the answer at $H00$ positive and the opposite answer negative, regardless of which means truth. Take the **first** column with a negative answer. Every preceding column scores positive. Use the following main piece and corrections. The main piece has $b$ negative sites at order $m$. The correction counts are choices of multiplicities starting at zero.

| First negative | Main | $b$ | Corrections |
|---|---|---:|---|
| $H01$ | $`C_8`$ | 8 | Up to seven $`T(4,4,4)`$ |
| $H10$ | $`C_7`$ | 7 | Up to six $`T(2,5,5)`$ |
| $H11$ | $`T(3,4,4)`$ | 6 | Up to two $`T(1,6,7)`$ and one $`T(2,5,6)`$ |
| $J00$ | $`M_{24}`$ | 24 | Up to 23 $`R(6,6)`$ |
| $J01$ | $`M_{16}`$ | 16 | Up to 15 $`R(5,6)`$ |
| $J10$ | $`S_{14}`$ | 12 | Up to 11 $`R(4,6)`$ |
| $J11$ | $`S_{16}`$ | 12 | Up to 11 $`R(4,5)`$ |

In each row the pieces have no later columns present. The corrections supply any residue of the negative count modulo $b$. In the first two rows eleven is coprime to the modulus. In the third, use zero, two or four and optionally add three. Each remaining row uses a single negative per correction. Throughout, $`3m\le5b`$ and the total correction cost is at most $`23\cdot29=667`$ sites.

For even $`n\ge4100`$, let $j$ be the number of negative isolates and target $`z=n/2-j`$ negative live answers. Choose corrections with $v$ negatives at cost $c$ and $`v\equiv z\pmod b`$. Use $`q=(z-v)/b`$ copies of the main piece. This is a nonnegative integer since $`z\ge2047`$. The remaining order is

```math
 n-i-c-qm\ \ge\ n-3-667-5n/6\ \ge\ 9 .
```

Fill it by cycles of lengths nine through seventeen, subtracting nines until in range. Each contributes only $H00$. The graph has exactly $`j+v+qb=n/2`$ negatives, so exactly half its marks satisfy the combination. It lies in the required class. This branch also works on any larger host class containing the pieces. It needs no projection theorem.

## When all eight answers agree

Suppose instead that the answers in the eight columns agree within each isolate stratum. They may differ between strata. **The lateral bit can then be set to zero throughout this class** once the live population reaches 23.

Indeed at any mark with a lateral edge $xy$ in $C$, both endpoints have a neighbour in $B$ and a spare edge. Choose parents $`b,b'`$ in $B$. If a point $z$ touched all of $B$, there would be a closed walk

```math
 z,b,x,y,b',z.
```

An odd closed walk of length five contains an odd cycle of length at most five, impossible here. Thus every point of $C$ misses some member of $B$. The root has theory $H$ or $J$. The two answers with the actual saturation bit and either lateral bit agree. The argument is per mark and simultaneous. It uses the [lateral observation of WIDTH](https://github.com/amcnamara/research-complexity/blob/79eb22a2e6aa195ffd6b645be1d4db25aff0d9ae/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-lateral/balance.md#why-two-examples-suffice-at-girth-at-least-six-without-leaves).

This leaves precisely the [saturation case](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/boundary.md#projecting-the-remaining-observations) with equal answers on $H$ and $J$ for both saturation values. To make explicit the extra girth requirement here, use that proof's projection on the **original** graph. No cubic twins occur since a square is forbidden. A fourth-layer success off these two theories requires a point of $C$ covering $B$. Compare the four-step paths via this point as in [the rerouting argument](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/boundary.md#moving-the-start-of-a-fourth-layer-comparison). The three-step prefixes to a covering contact are protected at rank four. The three-step suffixes collectively use all last incidences. They compare by shorter returns or by the protected saturation test at distance three. The [reviewed rank-four projection](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#which-coincidences-must-survive) and [restoration through eight](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/balance.md#the-projection-with-one-extra-test) therefore keep all required positives, introduce no new saturation, and preserve degrees and ordinary votes. This restoration forbids new returns through eight. A new simple cycle through length five would give a cyclically nonbacktracking old closed walk of that length by the identical port traces, impossible at girth at least six. The new graph consequently satisfies the same class conditions and the lateral bit can be ignored there too.

The proof yields a computable component bound, retaining all smaller inputs below the applicable threshold. Enumerate every permitted live component up to that bound in each isolate stratum, evaluating with the fixed large-live environment. Use nonnegative multiplicities, the actual number of isolates satisfying its stratum, at least 23 live vertices, the total size and the exact linear condition that twice the successes equal that size. Components may be united freely within this class. Below 23 live vertices handle the bounded balanced orders directly. Reject zero. This gives an effective unary Presburger description and hence effective ultimate periodicity.

## Verification

Run `python3 -B pairs.py`. It checks all four padded isolate contexts for every row, 7,868 arithmetic cases across 127 oriented nonconstant tables, isolate contributions and residue classes, and the matched pair at order 252 in every stratum. The inequalities above cover the infinite tails. With pinned Lean 4.19.0 run `lean --trust=0 -DwarningAsError=true -j1 --stdin` from the repository's `lean` directory with [Pair.lean](Pair.lean) as input. `PairVotes.lateral_cannot_cover` uses no axioms. `PairVotes.fill` uses propositional extensionality and quotient soundness. `PairVotes.separation` also uses classical choice. These check the five-step contradiction from no such walk, the exact fill bound given a valid correction and quotient, and the exact-half arithmetic of the control. Enumeration of component types, the graph argument and the periodicity conclusion remain outside Lean.
