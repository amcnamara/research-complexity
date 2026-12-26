# Bounded loss on a pair of degree-two graphs

**Confirmed.** I checked the [assigned site cover and bound through (14)](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/loss.md#what-must-be-certified-at-a-comparison) by `git show` at `934548d010ba43b48457859966305c9cad52d0c5`. The same two templates work for all allowed budgets. For sufficiently large $m$, put $`n=7m`$, $`N=\binom n2`$, $`d=\lfloor\log_2 N\rfloor`$ and $`g=d+1`$. For integers $`b\ge1`$, $`c\ge0`$, $`b+c\lt g`$, I get the explicit estimate

```math
r=\left\lceil\frac{g-b-c}{2}\right\rceil,\qquad
q\ge\frac12\left(\frac{n}{112(\log_2 n)^2}\right)^r .
```

The price $q$ is the number of ordered sites. Positive binary AND and OR gates, constants, wires, depth, fan-out and sharing are unrestricted. At site $j$ the proposal $`P_j(z,h)`$ is increasing in the graph and earlier reply bits. At each fixed history, deleting one present input edge removes at most $b$ proposed edges. Arbitrary vector replies give one trace per input, independently of the opposing input. For every pair of relabellings the cover supplies some site with

```math
h_x\le h_y,\qquad x\subseteq u=P_j(x,h_x),\qquad
v=P_j(y,h_y)\subseteq y,\qquad |v|\le |u|+c .
```

No graph-recognition or circuit-hardness premise is needed.

## A symmetric set of labelled pairs

Use $m$ blocks of four distinct vertices, each with disjoint edges $`\{1,2\},\{3,4\}`$ in local numbering. The optional edge $`\{2,3\}`$ joins them into a path. On the remaining $`3m`$ vertices take a cycle with a distinguished edge $f$. Write $C$ for the two fixed edges of each block together with the cycle edges other than $f$. Let $U$ be the set of optional edges in the first $M$ blocks, where $`M\in\{m-1,m\}`$ has the parity of $g$. Eventually $`g\le M`$. Define $`a=(M-g)/2`$. For disjoint $`S,H\subseteq U`$ of size $a$ take

```math
x_S=C\cup\{f\}\cup S,\qquad y_H=C\cup(U\setminus H).
```

Here $S$ specifies present bridges on the lower side and $H$ **absent** bridges on the upper side. Permuting the active four-vertex blocks sends any lower representative to any other lower one, and likewise on the upper side. Fix one of each as $A,B$. Their edge counts are $`5m+a`$ and $`5m-1+a+g`$. Both have maximum degree two. A copy of the lower cycle cannot occur in the upper forest.

These representatives are distinct labelled inputs within each orbit since their bridge flags recover the defining subset. A cover for all relabellings must cover every displayed ordered pair. We can count those pairs with no weights for automorphisms. The two edge differences are

```math
x_S\setminus y_H=\{f\},\qquad
W=y_H\setminus x_S=U\setminus(S\cup H),\qquad |W|=g .
```

## Full input information in earlier replies

Fix any site that covers this pair. Write $`x=x_S`$, $`y=y_H`$ and $`u=P_j(x,h_x)`$, $`v=P_j(y,h_y)`$. First delete $f$ in the lower input **while keeping** $`h_x`$. Since $`h_x\le h_y`$ at this site, monotonicity implies

```math
P_j(x-f,h_x)\subseteq v,\qquad
|u\setminus v|\le b,\qquad
|v\setminus u|=|v|-|u|+|u\setminus v|\le c+b .
```

There is no invocation of the actual trace on $`x-f`$. Use $`x\subseteq u`$ and $`v\subseteq y`$ to form two lists, $`L=u\setminus x`$ and $`R=y\setminus v`$. They satisfy

```math
\begin{aligned}
|L|+|R|&=d+|u|-|v|\le d+b,\\[0pt]
W\setminus(L\cup R)&=v\setminus u,\\[0pt]
|W\cap L|+|W\cap R|&\ge g-b-c .
\end{aligned}
```

Even when the lists overlap, at least one intersection has size at least $r$. At **every** site define the two lists from the respective inputs and their traces. Replace each list longer than $`D=d+b`$ by the empty set, independently. This keeps every successful comparison. Now the left list is a function of $S$ and the right list a function of $H$ at that site. Both functions can depend on the templates. Neither gets to adapt to the other endpoint.

## Counting without conditioning on success

Fix $S$. There are $`\binom{p}{a}`$ partners $H$, where $`p=a+g`$ in this count. For the left list of a fixed site to hit at least $r$ bridges of $W$, $H$ must avoid at least $r$ of the marked bridges outside $S$. At most $`\binom{D}{r}`$ choices of marks contribute, and each leaves $`\binom{p-r}{a}`$ partners. Exchanging $S$ and $H$ proves the same estimate for the right list. Thus

```math
\binom{M}{a}\binom{p}{a}
\le 2q\binom{M}{a}\binom{D}{r}\binom{p-r}{a}.
```

The right side can count incidences on which a site has incomparable histories or unusable proposals. This overcount is harmless. Conditioning the counts on a site having succeeded would require a separate argument. Since $`1\le r\le g`$,

```math
\frac{\binom{p-r}{a}}{\binom{p}{a}}
=\prod_{i=0}^{r-1}\frac{g-i}{p-i}
\le (g/p)^r,\qquad
q\ge\frac{1}{2\binom{d+b}{r}}\left(\frac{a+g}{g}\right)^r .
\qquad (14)
```

Finally $`p=(M+g)/2\ge n/14`$, $`D\le2d\le2g`$, and $`g\le 2\log_2 n`$ since $`2^g\le2N\lt n^2`$. Using $`\binom{D}{r}\le D^r`$ gives the displayed estimate at the start. Its logarithm is at least

```math
r\left(\log_2 n-2\log_2\log_2 n-\log_2 112\right)-1 .
```

The constants are absolute, including when $`b+c=d`$ and $`r=1`$.

## Adverse checks

The frozen test allowed complete input information in the trace and asymmetric proposals. It targeted possible concentration on sites that already guessed the inserted edges, dependence on graph automorphisms, changes in history after deletion, and rounding when the deficit is odd.

[The finite checks](stress.py) give the following results.

* For $`13\le m\le19`$ the checks exhibit actual vertex permutations, count cyclic components and verify degree and weight for every representative. Across 47,342 ordered incidences the two endpoint counts of **distinct** difference sets agree with the formula, including the unused-block parity case.
* At $`m\in\{15,18,19,257\}`$ the checks use a lossless encoding of each input in an earlier reply. A designated pair has strictly ordered histories, and the trace on the lower input after deleting $f$ disables the proposal. Recomputing that trace would lose more than $b$ outputs. Freezing it gives loss exactly $b$.
* In each of the 457 local tests fix a split of $`g-b-c`$ target bridges into $r$ insertions and the rest omissions. Gate $`b-1`$ common edges by the input bit for $f$. An enable bit gates all outputs and an upper-mode bit gates one remaining bridge. Both history gates are positive. With history fixed, $f$ can affect only itself and the guarded outputs, and every other raw input can affect at most one output. The targeted pair has $`|v|=|u|+c`$ and maximum list intersection exactly $r$. This tests the local inference, with no claim of a one-site cover.
* The last check compares the exact hypergeometric tail with both counting inequalities across 6,202 parameter choices. The right hand side of (14) exceeds one in 5,201 of them.

## Verification and limits

[Counting.lean](Counting.lean) proves the incidence inequality and (14) with denominators cleared, allowing completely arbitrary lists within the two endpoint budgets. [Sites.lean](Sites.lean) imports [the pinned Lean file](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/Loss.lean) and uses only `OrbitLoss.frozen` and `OrbitLoss.cover` from it. The theorem `site_bound` connects ordered histories and fixed-history losses to (14), including list truncation and integer rounding. The theorem `bridge_shape` supplies its set identities from disjoint common and optional edge sets and a separate $f$. The theorem `uniform` verifies the scaling to $`(7m)^r\le2q(28g^2)^r`$. The realization by graphs, eventual size conditions, passage to logs and interpretation of the traces are hand arguments.

Run [the replay](replay.sh) from the repository root. It reads the imported file at the review pin and builds in a temporary directory. The checkout uses Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The seven new printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound` with trust zero and warnings as errors.

```sh
sh programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-loss/replay.sh
```

**Prior exposure.** I returned from earlier CHECK work on K3, matching, native projections and ranks, orbits, graph restrictions, covers, movement, common rank and subset thresholds. I knew related relabelling counts, shared traces and monotone comparisons. I froze this exposure and the adverse test before reading new evidence for this assignment.

**Comparisons.** [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) prices a positive implementation on a weight interval. [Montecalvo v2, section 1](https://arxiv.org/pdf/1205.4994v2#page=1) defines general covering designs by prescribing the intersection of a block with a tested subset. Its intersection condition is the test used on a single endpoint here. In the present cover, either endpoint may supply the hit. The [earlier protocol count](https://github.com/amcnamara/research-complexity/blob/813a379a3a78f8b108fee66846d766d7027e371d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/trade.md) uses a common reconstructed word. Here the two proposals can differ and the single-deletion assumption controls that difference. The [earlier hard-deletion argument](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md) also allows other positive separators. None of these results is a premise of the bound.

**Priority remains open.** I checked the shared program, historical and public indexes for graph orbits, deletion loss, incidence counts and reconstruction, and compared the primary statements above. Historical vectors were stale. Coverage includes S2AG CS dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref links through July 2026, arXiv metadata through December 25 and a December 26 OpenAlex update for Kardeş. Reference and citation checks were incomplete. The CS graph lacked the two preprint matches, and the [journal record for Montecalvo](https://doi.org/10.37236/2606) returned citations but no references. I used the indicated preprint versions.

**Scope.** This verifies only the assigned fixed-pair site lower bound. It assumes the required cover. It gives no lower bound on unrestricted positive gate count, methods bypassing that cover or a separate recognition problem. Later claims in the parent are outside the verdict.
