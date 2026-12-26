# Distance between two repeated choices

**Confirmed.** I checked [equation (3)](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) with [these definitions](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/distance.md) at `98ac821476a2e1ad3c602bb1266d63fc5047cba1` of `lb-copy-rate`. All eleven digests matched the pinned Git objects. For the finite statement, one explicit choice is

```math
D\le 131072\,u\log_2^2(2+u),\qquad u=h/m .
```

The graph is simple bipartite with $h$ vertices per shore, maximum degree at most three and $`m\ge1`$ pairs of labels. Each edge is always present or has exactly one label. A word retains the edges whose labels are true and all constant edges. On the entire cube existence of a perfect matching equals $`\bigwedge_i(x_i\lor y_i)`$. For each pair, distance is the shortest undirected distance in the original graph between the sets of **both** endpoints of its two names. It can initially be infinite. The claim concerns any positive integer $D$ below or equal to all these distances. The proof charges physical vertices and distinct edges. The number of matchings available for any word incurs no cost.

**Prior exposure.** I returned from earlier CHECK work including [the fixed-cap bundle review](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md), its cycle example, singleton Hall cuts and the related pinning, geometry and matching arguments recorded at freeze. The cycle challenge overlaps that earlier work. I froze it and the other tests from the statement before opening new evidence for this assignment. My review uses the new parent’s layer argument. I give a different proof of survival of a live block and a counting argument following just one sequence of answers.

## Frozen challenge

A single alternating cycle may carry many differences. The earlier cycle with only two perfect matchings fails the mixed settings. To keep all settings, I varied [the published two-lane example](https://github.com/amcnamara/research-complexity/blob/e943af2ca6c07ad03144c3f62a8c663ca797d3dc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-exchanges/lanes.md) after disclosure. Write each directed arc as a physical edge from the left copy of its tail to the right copy of its head. The word “loop” in this description denotes an edge between two distinct copies.

Use a root with no loop. In stage $i$ put two parallel chains, each with $`t_i\ge1`$ arcs all carrying its own name. Every chain vertex has a high loop. Use high arcs from the root to the two first starts, from both ends of each stage to both starts of the next, and from the final ends to the root. Give each stage a separate four-cycle with one edge carrying $`x_i`$ and three high edges. It can always be matched and permits context-dependent use of an extra occurrence.

Every permutation of the copies in a perfect matching must take a cycle through the root, using one full chain per stage. Every such choice extends using loops and the separate cycles. This proves exactness, including the missing-pair settings. The high transitions have at most two incoming or outgoing arcs in addition to a loop. The side is $`1+2\sum_i(t_i+1)+2m`$.

For odd $m$, put $`t_i=m`$ at the center and one elsewhere. The all-first and all-second matchings can agree on the separate cycles. On the main part their union is one alternating cycle, with the two chains of a stage on opposite routes between the root copies. To go between the names there requires passing a root copy. For the middle stage each earlier two-vertex chain adds four steps along each route to the first root copy, and each later one does the same at the other end. Thus the middle distance in that union is $`4m`$ while $`h=8m-1`$. In the full graph the two first source vertices of the chains are four steps apart via their loops and a common predecessor. The only way out of a chain is through its start or end contact, one step beyond its nearest marked endpoint, so the distance is exactly four. The extra occurrence lives in another component.

The challenge therefore rules out measuring distance using only the two extreme witnesses. Even an arbitrary choice of extensions depending on the other bits is allowed in the following proof.

## Controlling repetitions and initial splits

Every one-choice word has a matching using at least one marked edge per group. Otherwise disabling the unused group would preserve this matching. Thus $`u\ge1`$. At most $`3h`$ physical edges bear names. Keep all groups with combined occurrence count at most $`6u`$ and pin all other names high. This keeps $`k\ge m/2`$ groups, preserves their Boolean test and leaves the entire distance graph unchanged. Write

```math
v=h/k,\quad a=\lfloor6u\rfloor,\quad X=16(1+3v),\quad
g=\log_2 X,\quad s=\lceil64a\,v\,g\rceil,\quad L=\log_2 s .
```

Here $a$ caps either remaining name. Choose one arbitrary witness per one-choice word on the retained groups. For each $i$ delete both names with every other label true. By Hall choose a left set $U$ with smaller remaining right neighborhood $N$. Across $`U\cup N`$ every left-to-right exit bears one of the two names. A chosen witness has at most $a$ exits. Its entrances are fewer, since exits minus entrances equal $`|U|-|N|`$.

Split blocks along these cuts whenever both resulting sides have at least $s$ vertices. If there was a split, the final blocks all have size at least $s$, so at most $`2h/s`$ splits occur. Without a split the cost is zero. Inspect the matching on edges between final blocks. For each word the number of positive answers is bounded by

```math
4ah/s\le k/(16g).
```

If $`D\lt8L`$ the claimed estimate follows already from the final parameter bounds below. Henceforth take $`D\ge8L`$.

## Why a free bit always has a live block

At a fixed history take all words with the prescribed answers to the queries so far. Maintain blocks such that every surviving matching stays inside blocks. Whenever a refinement exposes crossings, take the endpoints of **each** used crossing together as a separate inactive block. Remove those endpoints from the other pieces. This works simultaneously because the whole answer to that query is common to the surviving words. Unused crossing edges impose no difficulty. Other inactive blocks are retired pieces of diameter less than $D$ in the original metric. Initially all residual blocks are live.

If two remaining words disagree at group $i$, choose any two of their witnesses, one for each name. Summing over all blocks gives total excess $`|U|-|N|\gt0`$, hence some block $B$ contains more of $U$ than of $N$. Each matching must send a row of $`B\cap U`$ to a column outside $N$ in $B$. The two resulting row endpoints are at distance at least $D$. A retired piece cannot contain them. A previously recorded pair contains only one row and so cannot contain them either. Thus $B$ is live. Equivalently, in a small retired piece we could splice in the witness avoiding whichever name can occur there, ruling out positive excess inside that piece.

This argument uses no agreement on the other bits. Each block has equally many left and right vertices by either matching. The complementary side in $B$ therefore has right excess exactly equal to the left excess on the Hall side. [Splice.lean](Splice.lean) proves the live-block conclusion and both inequalities from two block-preserving bijections, global deficiency, separation of exit rows and the small left diameter of inactive blocks.

Choose the smaller side $S$ of this split of $B$. It has size less than $s$ by the initial stopping rule and refinement. Orient from left to right if $S$ is the Hall side. Otherwise orient from right to left. In the second case each exit from $S$ is the reverse of an original exit from $`U\cup N`$. Both endpoints enter the definition of distance, so separation holds in this orientation too.

## Charging all entrances, including those that vary by word

Use levels given by distance to the ends of $`x_i`$, capped at $D$ including infinite values. Adjacent vertices differ by at most one level. In $S$ write $`T_j`$ for the prefix through $`j\lt D`$, $`Q_j=S\setminus T_j`$ and $`E_j`$ for the number of available edges joining the two. Write $d$ for source count minus target count in the chosen orientation and $`\delta=d(S)\gt0`$.

For a witness $M$ let $`r_M(P)`$ count entrances from $`B\setminus S`$ into $`P\subseteq S`$. Let $`p_M`$ count matched arcs from $`T_j`$ to $`Q_j`$ minus those going back. Compare any two witnesses for opposite choices $x,y$. All exits from $S$ start at level zero for $x$ and level $D$ for $y$. Hence one may compute the excess on the two **different** sides on which there are no exits for the chosen word,

```math
d(T_j)=p_y-r_y(T_j),\qquad
d(Q_j)=-p_x-r_x(Q_j).
```

Adding gives $`\delta+r_y(T_j)+r_x(Q_j)=p_y-p_x\le2E_j`$, precisely [the layer charge](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md#two-words-bound-all-used-entrances-to-a-middle-band). No witness must work for both choices. Every $`E_j`$ is positive, so all levels occur even if the original graph is disconnected.

For $`A=T_l\setminus T_j`$, $`0\le j\lt l\lt D`$, no exit from $S$ starts in $A$. The $x$ entrances into $A$ are bounded by $`2E_j`$ and the $y$ entrances by $`2E_l`$. Each witness can be compared with any opposite one at the current node. The two internal level boundaries add at most $`E_j+E_l`$, for a uniform total at most $`3(E_j+E_l)`$ matched crossings from the band to its complement in $B$.

## Choosing the pieces

Let $`R=\lfloor D/4\rfloor\ge D/8`$ and $`\lambda=16L/D`$. In $R$ steps of nested growth from a nonempty set within $s$ vertices, one step has ratio at most $`2^{L/R}\le1+\lambda`$. Multiply the ratios and use $`2^z\le1+z`$ on $`0\le z\le1`$.

Grow from level $`\lfloor D/2\rfloor`$ symmetrically one level each way. Just before the chosen step the band avoids both extreme levels. The new levels contain at most $`\lambda|A|`$ vertices. All edges counted by $`E_j+E_l`$ touch these levels, so their total is at most $`3\lambda|A|`$. Thus separating the band costs at most $`9\lambda|A|`$ matched edges.

Within the band repeatedly grow a ball in the remaining induced graph and remove it just before a slow step of the same kind. Its diameter is at most $`2R\lt D`$ and its outgoing boundary to the remaining vertices costs at most three times the new shell size. Counting at first removal gives at most $`3\lambda|A|`$ additional edges. Inspect all newly separated edges together, put positive pairs aside as above, retire the remaining ball pieces and keep the rest live. The diameter bound still holds for subsets in the original metric.

The band is nonempty and leaves the live set permanently. Total band volume along any history is at most $`2h`$. Thus the process terminates with one word, since two different words would allow another step. The number of further positive answers on any history is at most $`24h\lambda=384hL/D`$.

## A single branch suffices for counting

The parent [replays an unordered record](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md#why-adaptivity-costs-no-order-information). I checked that replay. At each node, intersecting the final positive set with the current query gives exactly the original answer, since each queried edge has a fixed truth value for that witness. Induction gives the same remaining family and next query. In particular no adaptive order needs to be encoded.

For an independent count, reveal each fixed batch one edge at a time. Start with all $`2^k`$ words. Whenever at least the fraction $`X/(1+X)`$ survives on a negative answer, take it. Otherwise take the positive answer, keeping at least the fraction $`1/(1+X)`$. Finish the batch before choosing a new band. The family never becomes empty. All cost estimates hold for the final surviving witness on this branch.

No edge is queried twice. After inspection it is across pieces or incident with a recorded pair, and future queries are internal to residual live blocks. With $q$ inspections and $b$ positive answers we therefore have

```math
1\ge 2^k(1+1/X)^{-q}X^{-b},\qquad
q\le3h,\qquad b\le k/(16g)+384hL/D .
```

Taking binary logarithms, $`3h\log_2(1+1/X)\le6h/X\le k/8`$. Thus

```math
k\le k/8+k/16+384hLg/D,\qquad
D\le512v g L.
```

The second inequality also holds in the case $`D\lt8L`$ since $`v\ge1`$ and $`g\ge6`$. Put $`z=\log_2(2+u)\gt1`$. We have $`v\le2u`$, $`X\le112u`$, $`g\le8z`$, $`s\le1+6144u^2z\le8192u^2z`$ and $`L\le13+2\log_2 u+\log_2 z\le16z`$. Substitution gives the displayed absolute constant, including when $`h/m`$ stays bounded. No estimate involves the logarithm of the number of groups separately.

## Verification coverage

From the checkout root, with the Lean 4.19.0 toolchain and sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-distance/controls.py
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-distance/Splice.lean)
src=98ac821476a2e1ad3c602bb1266d63fc5047cba1:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate
git show "$src/audit.py" | python3 -B -
for file in Layers.lean Record.lean; do
  git show "$src/$file" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
done
```

* [Independent controls](controls.py) checked 64 words with unequal repetitions, 6,144 unordered word-pair and differing-bit cases, 206,848 shared-edge block checks and 1,536 positive blocks with smaller complement. They also checked 537,178 possible family splits for the branch inequality. With 255 groups the maximum distance over pairs of names in the two extreme witnesses was 1,020, against four in the full graph.
* [The pinned audit](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/audit.py) passed 11,198 paired zone tables, including 5,027 positive corrections and 468 tight upper bounds. It replayed all 32 words at each of two sample thresholds. These thresholds exercise the refinement mechanism, independent of the asymptotic parameter choice.
* The new live-block lemma and all eight printed declarations in [Layers.lean](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/Layers.lean) and [Record.lean](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/Record.lean) passed at trust zero with warnings fatal. Printed axioms were contained in `propext`, `Classical.choice` and `Quot.sound`. Lean covers the block implication, the local arc table calculation and abstract record replay. The construction of the refinement, growth estimates, global counting and conversion of the parameters are hand proofs.

## Scope and comparison

The [earlier verified bundle claim](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md) takes sufficiently many alternatives for a fixed cap. Here the number of alternatives is two and multiplicities are unrestricted. The cut existence uses [Hall’s theorem](https://doi.org/10.1112/jlms/s1-10.37.26). [Kazda, Kolmogorov and Rolínek, v6, Definition 18 and Lemma 59](https://arxiv.org/pdf/1602.03124v6#page=29) give a pairing for changed deletion coordinates. That pairing does not enforce whole Boolean names across occurrences. [Grochow, Lemma 3.1](https://arxiv.org/pdf/1510.08417#page=5) treats projections of formal polynomials. Boolean agreement on the cube alone does not give that polynomial identity.

On December 26, 2026 I searched program, historical and public indexes for Hall cuts, terminal choices and matching-realizable relations, then compared primary statements. Some history and vectors were stale. I sampled citations and references by preprint and DOI in the November 10 CS graph (citing years from 2020, abstracts from 2018), with July Crossref links and arXiv metadata through December 25. Both recent papers resolved under both identifiers. The Hall DOI did not resolve in the CS graph. Priority remains open.

**Decision for copies.** The finite distance estimate is usable without a repetition cap. It controls a minimum over the groups in the full available graph. It supplies no simultaneous routing certificate. No later geometric or circuit application is reviewed here.
