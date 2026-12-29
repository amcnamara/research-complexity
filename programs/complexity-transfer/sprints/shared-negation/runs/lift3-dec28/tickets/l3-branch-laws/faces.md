# A simultaneous obstruction on a descending sequence of core permissions

**GUARD · reuse · candidate.** Fix the [ordered comparison](../../../../SPRINT.md#remaining-work-in-lift3-dec28) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep both full closures, the fixed ordered split graph, matching, requests and singleton charge on the first core vertex. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. All AND and OR gates are binary, NOT gates unary and counted even at raw inputs. Count all shared gates once. Wires, constants, inputs, depth and fan-out are free. Use deterministic nonuniform circuits. Retain induced packing at every specified scale, full Index lifting at $`q=2^{32784}`$ and connected odd Tseitin degree with the [Lift2 conventions](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

We use the [regional score construction](../l3-routed-vetoes/regions.md) at `30fcce9a9be368500eb3a589eab2aa85ac28a11a`. One random restriction works for **every choice** below, separately, after the laws are known. The estimate is uniform over choices and involves no enumeration of circuits.

## The data and the class

The cubic core of the host has order $`n=\Theta(P)`$ and edge expansion at least a fixed $`0\lt\lambda\le 1`$ by [cycle rounding and the core construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). Set aside $`o(n)`$ exceptional core vertices in advance. Use as free edges all core edges disjoint from them. All other incidences at nonexceptional core vertices have fixed addresses. At each such vertex enable exactly the Cartesian product of the currently permitted edge bits. A free edge initially permits both bits. In a uniformly random order fix successive free edges to independent fair bits, using the same bit at both ends. These are deletions of actual physical ports. Choose

```math
       M=\lfloor\lambda n/1000\rfloor,\qquad
       J\ \text{uniform on}\ \{M,\ldots,2M\}. \qquad (1)
```

Use the word after $J$ fixes. The remaining input may have any law independent of this process. We can fix it first, and the distribution can differ on the two signs. We will install these faces on both required sides of the actual disagreement.

An alternative consists of the following operations.

1. Choose any increasing map $`f(x)\le x`$ in the raw coordinate order, including the identity. It can read **every** raw position. In the obstruction even its size is unrestricted. For physical use its producer is charged.
2. Choose one partition of the vertices in advance into connected blocks of size at most $`h=\lfloor\ell/512\rfloor`$. Take the affine hull of each filtered star list over the binary field. At each block project compatible assignments to the crossing bits and run the positive support rounds of [the regional guard](../l3-routed-vetoes/regions.md#positive-deletion-on-a-changing-graph). This includes consistency along every crossing edge and simultaneous support within every connected union of blocks of order at most $h$. Let $Q$ mean all stabilized tables are nonempty. One may add further positive pruning or guards preserving the required witnesses, with the same projection properties. We need only increasing surviving tables, common unary projections and preservation of the input's fixed bits.
3. A crossing edge is ambiguous if both bits survive at both ends. From this graph peel eligible regions with at most one live ambiguous edge leaving. Write $D$ for the total degree of vertices of degree at least three in the remainder. Each such incidence is a terminal. The live flags and terminal flags are positive. The [score](../l3-routed-vetoes/regions.md#price-depends-on-the-surviving-incidences) $T$ counts all terminals as well as branch, mark and rank flags. It suffices that along any deletion, equality of $T$ forces all previously present terminal flags to stay true. For instance positive integer reweighting and arbitrary extra positive counts work. Rounding away changes of terminals is a different condition.

The partition can depend on the laws, and it may be entirely different for each alternative. It is fixed for that alternative throughout the draw. Filter choices, active paths, viable assignments, table overlaps and the actual peeled regions can all change on each word. A subword may have no solution even at a positive. Only nonempty surviving tables are used in the proof.

**Claim.** For any one alternative and any set $S$ of $t$ integers,

```math
               \Pr[Q,\ T\in S]\le C\,t/P. \qquad (2)
```

Here and below $C$ can depend on the fixed family. Neither the law nor $C$ depends on the alternative. The assertion holds also at a negative where no compatible assignment exists. In particular a filter that empties some table cannot use that empty score as evidence for a positive hit.

## Why contraction cannot hide all the crossings

At a word satisfying $Q$, let $F$ count currently free core edges crossing two blocks but with a singleton surviving projection. Let $D_0$ count terminal incidences on currently free core edges. We show

```math
                    F+D_0\ \ge\ \lambda n/5. \qquad (3)
```

Work in the graph on blocks with **only currently free ambiguous core crossings**, retaining parallel edges. Count a block's weight by its number of core vertices, bounded by $h$. Internal core edges are allowed to vary freely and never need to be counted as crossings.

Partition all deleted blocks into the parts of a sequential deletion, as in [the serial argument](../l3-routed-vetoes/regions.md#positive-deletion-on-a-changing-graph). Within one round an eligible set's current boundary only decreases. Each removed part weighs at most $h$ and has at most one edge to later parts or the final graph. Contract each such part to one node and retain the individual surviving blocks. The same parts are valid since dropping edges only reduces the boundary. Delete the at most $D_0$ surviving edges incident to the original final branches. The rest consists of paths and cycles with trees attached, and trees. Indeed reverse the removals and each new node attaches by at most one edge. All node weights are at most $h$.

Here is a direct balanced cut. If every component weighs at most $`2n/3`$, take one of weight at least $`n/3`$ if available, or accumulate smaller ones until reaching $`n/3`$. Otherwise break one cycle if needed in the heavy component and take a weighted centroid of the resulting tree. To find it move into any component heavier than half the tree until none exists. The previous side is then lighter than half, so no edge is retraced. After deleting the centroid, every remaining component weighs at most $`2n/3`$, and the same accumulation works since the lost weight is at most $h$. Put the centroid on the other side. Restore the broken edge and the at most $`4h`$ edges meeting the centroid. We have a union of entire blocks with between $`n/3`$ and $`2n/3`$ core vertices, crossing at most $`D_0+4h+1`$ ambiguous edges. This applies even if some blocks contain no core vertices.

By expansion at least $`\lambda n/3`$ core edges cross the cut. At most $`o(n)+2M`$ were exceptional or fixed during the draw. Every other such edge either contributes to $F$ or is ambiguous. Hence (3) holds for large orders. The argument works for any block and deletion sizes $`o(n)`$ subject to the same rules. The logarithmic bound is what pays for the physical implementation.

## Uniform loss along the random sequence

Expose an arbitrary prefix in the range (1) with $Q$ and score $s$. At least $`\lambda n/10`$ distinct free edges obstruct return to a later viable word of score $s$.

* For each of the $F$ edges, fixing the opposite bit to its surviving singleton precludes any later $Q$, since tables only shrink and a retained crossing bit respects that raw fixing.
* On a terminal edge counted in $`D_0`$, fixing **either** bit kills that terminal, so no later viable word can have score $s$. An edge can account for at most two incidences. These edges and the preceding ones are disjoint.

At each later step up to the end of the observed range, at most $M$ of the indicated edges have been used. There are at most $`3n/2`$ possible remaining choices. Even allowing only one forbidden bit per remaining edge, the conditional probability of hitting a forbidden choice is at least $`c=\lambda/100`$. Thus, for every such observed history, the probability of a viable return at distance $u$ is at most $`(1-c)^u`$. This holds also for the event that a viable return occurs **at any distance at least** $u$, since it requires survival of the first $u$ choices.

Stop at the first viable visit to $s$ in the observed range. Conditional on its history, future edges still have uniform remaining order and independent bits. The expected total number of visits to $s$ is at most $`\sum_{u\ge0}(1-c)^u=1/c`$ including the first, with zero visits when no such history occurs. Sum over $S$ and divide by $`M+1`$. This proves (2). It allows an arbitrary signed decision procedure inside a selected score. It is the positive subword and the actual terminal persistence that constrain how much mass can arrive there.

A fixed coherent row can occur with probability at most $`2^{-M}`$, since it must specify all the randomly fixed bits. Even a list of $`2^{o(P)}`$ rows cannot cover constant mass. This alone would not exclude a shared positive witness circuit with many implicit choices. The separate hard law is needed for those.

## Sharing at a level

This part also applies to banks of alternatives with very different scales. Take arbitrary positive pairs $`B_i\le A_i`$ with hits $`D_i=A_i-B_i`$ (the subscript distinguishes this flag from a degree sum). Assign to each pair a fixed alternative and score such that on the support of the observations

```math
                 D_i=1\ \Longrightarrow\ Q_i=1,\ T_i=s_i. \qquad (4)
```

There is no condition on the acceptance or veto separately beyond positivity, or on how many other gates read their signals. In particular they may use other raw evidence. They need not accept every viable word at the specified score. Count distinct **alternative and score** labels among the hits at a word, with multiplicity one for a label shared by several hits. Call this number $R$. For $`G=\sum_iB_i`$, any set $S$ of $`b\ge1`$ count levels and any $`r\ge1`$,

```math
              \Pr[G\in S,\ 1\le R\le r]
                   \le C'\frac{b(1+\log_2 r)}{P}. \qquad (5)
```

Extra positive vetoes in $G$ are allowed. Repetitions, asymmetric thresholds, vetoes close to saturation and grouping into shared producers cost no loss in (5).

For each level stop at its first visit with $`1\le R\le r`$. At every later visit to that level all vetoes are unchanged, since every one is nonincreasing. Any later hit has its acceptance already on at the stopping point. It therefore reuses one of those at most $r$ labels. A hit at distance $u$ has conditional probability at most $`\min(1,r(1-c)^u)`$ by the same forbidden choices for each initial label. No conditional independence between labels is required. Take $`k=\lceil\ln(r)/c\rceil`$. The first $k$ positions contribute at most $k$ visits and the remainder at most $`1/c`$ in expectation. This proves (5), including the case where no such visit ever occurs. We can replace the uniform prefix law by any law of density at most a fixed constant times the uniform law, by applying this estimate to the event.

Write $`\alpha=\Pr[G\in S,\ R\ge1]`$. If $`g=P\alpha/b`$ grows, at least half of that successful mass requires $`2^{\Omega(g)}`$ simultaneous labels, by taking $`\log_2 r\le g/(4C')`$ in (5). One filter and partition, even with pairs for every score, have $`R\le1`$. A polynomial list with unrestricted overlap could still meet $`g=\Theta(\ell)`$. Even for midpoint gain it needs exponentially many in $`\sqrt\ell`$ on a substantial fraction of the hits. These conclusions use no error bound.

The proof only needs that later hits at the same level inherit one of the initial labels. For example an exact comparison cell in a signed circuit has this property if on a chain segment with the same NOT word its accepting points are covered by labels with the same inheritance. Mere existence of a different favorable partition at every word would not imply it.

[Faces.lean](Faces.lean) checks the numerical hazard, the finite bound on visits with a geometric majorant and inheritance for an arbitrary finite veto count. The graph cut and the conditional probability argument are mathematical proofs above.

[faces.py](faces.py) checks 26,352 viable single-step transitions including 4,200 forbidden fixes, 8,330 comparable pairs with equal veto counts and 250 prism cut instances. The finite examples include nonlocal and global positive filters on Cartesian permissions. The cut controls allow additional disconnected small deletions. These small instances check the implications, without a claim of asymptotic expansion from the tests.
