# Realizing the complete geometric cover by positive interpolation

Use the [two native radii](radius.md) and [the pinned K3 layouts and costs](cuts.md). Here the ranks are **chosen** in a redesign. No behavior of the given ranks on the two ends is assumed.

## Claim

Take the complete central K3 promise of width $`1\le d\le L^2`$, where $`L=\log_2 n`$. Give any polynomial signed size $s$ with a polynomial number $M$ of occupied runs. Ordinary polynomial size suffices to start with $`M=d`$ by the [singleton construction](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/extract.md#starting-order). Let $`1\le h\le d`$ with $`h=O(L)`$ at one fixed implied constant. There is a single polynomial-size redesign with $`\lceil\log_2 M\rceil`$ NOTs that keeps the same $M$ and attains both labels at every address on **every mixed singleton** of the direct and plain nested layouts. Use extreme opposite branch words, fixed data positions and lists, and arbitrary legal ignored and exterior fillings.

For either native interval $`[A,Z]\subseteq[W,T]`$ of width at most $h$, a family of $`O(u^4)`$ data vertex permutations of this same source suffices for all the following tests. Each comparison uses a whole interval with constant pins.

* Place the interval within the first $h$ total layers. On every layer where all no graphs lie below yes graphs in this interval, each no lies below a rank-zero yes for some permutation.
* Place it within the last $h$ total layers. On every layer where all yes graphs lie above no graphs in this interval, each yes lies above a maximum-rank no for some permutation.

The family is fixed before the input. Thus the exact criteria (1) and (2) apply to the **actual unions** when centers are taken in the interval. At $`d=O(L)`$ use $`h=d`$ and any legal placement. Each union giving full coverage produces one positive answer by (3) and (4). The source degree may increase and depends on the fixed constants. A separate rank design [can miss both unions](cuts.md#a-source-whose-cones-miss-every-mixed-graph-layer).

The proof also gives unconditional polynomial positive size for native HALF-CLIQUE on **all** weights up to $`W+O(u\log u)`$, and separately on **all** weights from $`T-O(\log u)`$ up. In each bound any fixed coefficient is allowed with a corresponding fixed price. These are assertions about native inputs. They include the constant tails.

## Dense graphs by fixed vertex orders

First allow any clique target $k$ on $z$ vertices. Put $`t=z-k+1`$ and let $p$ be a nonnegative integer. On graphs with at most $`t+p`$ absent pairs, one positive circuit decides the existence of the clique at size

```math
2^{O(p)} z^{O(1)} . \qquad (8)
```

For each of a fixed list of orders, count the vertices joined to **all later vertices**. Accept by OR if at least one count reaches $k$. Each counted set is a clique. One order costs $`O(z^2)`$ gates by conjunctions and a threshold table.

For completeness let the graph of absent pairs have $m$ edges and $x$ nonisolated vertices. An order loses a vertex if some neighbor in this latter graph comes later. A uniform order loses a vertex of degree $j$ with probability $`j/(j+1)`$. This is the random-order proof of the [Caro–Wei inequality, Theorem 2.1 and proof](https://mc.sbm.org.br/wp-content/uploads/sites/9/sites/9/2021/12/42-10.pdf#page=2) with the order reversed. For $`j\ge1`$,

```math
\frac{j}{j+1}\le\frac{j+2}6
```

since $`(j-1)(j-2)\ge0`$. Expected loss is at most $`(x+m)/3`$.

* If $`x+m\lt3t`$ then loss is below $t$ with probability at least $`1/(3t)`$, by bounding its expectation below by $t$ times the failure probability.
* Otherwise $`2m-x\le3p`$. This is the sum of degree minus one over nonisolates. At most $`3p`$ vertices have degree at least two and their total degree is at most $`6p`$. Hence at most $`9p`$ vertices lie in components larger than an isolated pair. On a yes input choose a vertex cover of the absent pairs of size at most $`t-1`$, using exactly one endpoint per isolated pair and no isolated vertices. Among those at most $`9p`$ exceptional vertices, request the cover vertices before the others, at probability at least $`2^{-9p}`$. Then every loss there is in the cover, and each isolated pair costs exactly one loss regardless of its orientation.

A yes therefore passes with probability at least $`\pi=\min(1/(3t),2^{-9p})`$. With $`\lceil(\binom z2+1)/\pi\rceil`$ independent orders the probability of missing any promised yes is below one by a union bound. Fix such a list nonuniformly. All gates are paid and there is no randomness on inputs. For $`z=u,k=b`$, $`N-T=2u-3b+3=t+O(1)`$, proving the dense native assertion.

## Sparse graphs with a positive eligibility test

Here is the sparse ingredient with variable membership, needed also for exterior vertices. Given positive indicators for a set $U$ of vertices, assume $`|U|\le k+p`$. Existence of a clique of size $k$ inside $U$ costs $`2^{O(p)}z^{O(1)}`$ additional positive gates. Use [the local score (14)–(15)](https://github.com/amcnamara/research-complexity/blob/d7759f4f6136efab2cde06cad027bd78fe6e4df6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/control.md#a-local-score-on-colors) and [its small-excess proof](https://github.com/amcnamara/research-complexity/blob/d7759f4f6136efab2cde06cad027bd78fe6e4df6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/control.md#two-lists-of-necessary-tests). We detail the dependence on $p$.

Color all vertices with $`2(p+1)`$ colors. For each palette subset $Q'$ take its active vertices and form a graph on these colors with a possibly looped edge for every absent pair of active vertices in the subset. Use the score $F$ equal to the active count minus the minimum vertex cover number of this color graph. It upper bounds the size of any active clique because the vertices omitted by the clique cover all missing pairs and mapping to colors cannot increase their number.

Every score threshold is positive. For each vertex $x$ of color $a$ in $Q'$ let $`T_x`$ count the other active vertices of color $a$ plus the score on $`Q'\setminus\{a\}`$. Compute the threshold $`F\ge j`$ by requiring an active count at least $j$ and for each raw pair in the palette the clause

```math
[\text{edge }xy]\ \lor\ [T_x\ge j]\ \lor\ [T_y\ge j].
```

An inactive endpoint contributes at least $F$ because dropping a color cannot increase the cover number. At an absent active pair some endpoint color is needed in a minimum cover, and removing either color then restoring it gives a cover. Hence $`\max(T_x,T_y)=F`$ on that pair, including a loop. Start at the empty palette, share all smaller subsets, and threshold sums by OR over splits. This costs $`2^{O(p)}z^{O(1)}`$.

If $`|U|=k+a`$ with $`0\le a\le p`$ but no clique exists, the graph of absent pairs on $U$ needs a cover larger than $a$. Choose a vertex-minimal induced subgraph with this property. It needs exactly $`a+1`$, and deleting any vertex preserves its independence number. Thus its maximum independent sets have empty intersection. By [Hajnal's inequality, Levit and Mandrescu, Corollary 2.3](https://arxiv.org/pdf/1101.4564v5#page=4), their union has size at least twice that independence number. The subgraph has at most $`2(a+1)`$ vertices. A coloring injective there forces failure of the full-palette test. For smaller $U$ the count fails directly.

A list of $`2^{O(p)}z^{O(1)}`$ colorings separates every such small vertex set, since a random coloring succeeds on a given one with probability at least $`e^{-2(p+1)}`$. AND the full-palette tests for the list. The critical obstruction and coloring method goes back to [Andreev and Jukna, preliminary Theorem 2.2](https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol06111/DagSemProc.06111.22/DagSemProc.06111.22.pdf#page=3). The local score handles input-dependent active sets without negating their membership bits.

For ordinary sparse native data take $U$ to be the vertices of degree at least $`b-1`$. At $`a\le W+O(u\log u)`$ edges this gives

```math
|U|\le 2a/(b-1)\le b+O(\log u).
```

Every target clique lies inside $U$. This proves the sparse assertion.

## Positive answers on ambient domains

The interpolation must answer on comparable K3 words that can leave the placement. In the direct case set $`u=v`$, $`b=B=\lceil v/2\rceil`$, with all vertices in the core. In the nested case take $`u=\Theta(v)`$, $`u\le\lfloor v/128\rfloor`$, $`b=\lceil u/2\rceil`$, and the same global $B$. The core consists of the data vertices and $`B-b`$ padding vertices. Each outsider can be joined to any subset of its specified at most $`B-2`$ core neighbors and there are no outsider pairs on the placements. Write

```math
z=B-b+u,\qquad C=\binom z2-N,\qquad C+W=\binom B2 .
```

All $C$ padding and join edges are high on the placements. Let $H$ be the set of all core edge positions, $O$ all outsider pairs. For a coordinate set $S$ let $`w(S)`$ denote the number of ones there in the K3 word. Bars denote complements among all input positions. Call the low and high branch blocks $X,Y$ on this orientation. Use both orientations separately. The following two domains have, respectively, positive complement and positive membership. All thresholds in the masks cost $`O(n^2)`$ per set.

### Down-set for dense data

Require all forbidden graph zeros of the placement to stay zero. Require $X$ zero and $`w(\overline Y)\le P+d-1-|Y|`$, so on the promise fewer than $d$ ones of the high branch can be missing. Also require

```math
w(\overline H)\le P+h-1-(C+T-3h). \qquad (9)
```

This includes the first $h$ layers of placements with data weight at least $`T-3h`$. At total weight at least $P$ the core has at least $`C+T-4h+1`$ ones. The number of missing core pairs is at most $`N-T+4h-1=z-B+1+O(h+1)`$. No outsider can participate under the zero restrictions. Apply (8) to the **whole core**, allowing even missing padding and join edges. The branch values stay opposite by [the stability calculation](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#the-branch-conditions), so this is the full K3 answer on this down-set.

### Up-set for sparse data

Require $Y$ all one and $`w(\overline X)\ge P`$, so $X$ has at most $`d-1`$ ones. With $`U_0=P+d-1`$, also require

```math
w(\overline H)\ge U_0-h+1-\left(C+\binom{b+h}2\right),\qquad
w(\overline O)\ge U_0-h+1 . \qquad (10)
```

This includes the last $h$ layers of placements with data weight at most $`\binom{b+h}2`$. On the promise the branches again stay opposite. Fewer than $h$ outsider pairs are present, and

```math
w(H)\le C+\binom{b+h}2+h-1\le\binom B2+O(Bh).
```

There is no restriction needed on outsider to core incidences here. Count the possible number $j$ of outsiders in a clique. We need only $`\binom j2\lt h`$, giving $`j\le1+\sqrt{2h}`$. The core must contribute $`k=B-j`$ vertices. At most $`2w(H)/(k-1)\le k+O(h)`$ core vertices have core degree at least $`k-1`$. This positive degree filter contains every core contribution. For $`j=0`$ apply the sparse score directly. For $`j=1`$ try each outsider, further requiring adjacency to it in the eligibility wires.

For $`j\ge2`$ mark each outsider incident with some present outsider pair. All participating outsiders are marked. There are at most $`2h`$ marked vertices. Fix a list of $`O(n)`$ colorings of outsiders with $`8h^2`$ colors, so every set of size at most $`2h`$ is separated by some coloring. Each independent coloring succeeds with probability at least $`3/4`$ by the pair bound, so a union bound over $`2^n`$ sets suffices. For each coloring try ordered tuples of $j$ colors including repetitions.

* Each slot needs a marked outsider of its color. Each pair of slots needs an actual edge between some two marked members of the respective colors.
* Among the core vertices meeting the degree filter require, for each slot, adjacency to a marked member of that color. On this set use the sparse positive test for a clique of order $k$.

Use OR over tuples, AND over colorings, then OR over the counts $j$. A clique passes for every coloring, including collisions. In a coloring injective on the marked set, all used slots are singletons and absence of loops ensures distinct vertices. Every surviving core member sees those same outsiders. Hence a passing term in that coloring gives a real clique. This adapts [the panel slot argument](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/panels.md#why-all-colorings-may-be-required) to a sparse **clique test** on the common neighbors.

There are at most $`(8h^2)^{1+\sqrt{2h}}=2^{O(h)}`$ tuples per count. Thus the up-set circuit costs $`2^{O(h)}n^{O(1)}`$ including all membership and coloring gates. The direct case needs only the zero-outsider term.

## Giving the centers the required ranks

Use [the parent masks](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#turning-the-graphs-into-masks) at trim $d$, with the **additional** down-sets (9) and up-sets (10) in [the clipping rule](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#sufficient-local-hypotheses-for-prescribing-ranks). Intersections cause no conflict because all constraints use the same increasing code and all local answers are correct on their own domains. No new sufficient yes guard or necessary guard is needed. At a point in (9) the rank is bounded above by the code, and in (10) it is bounded below by it.

Write $`m=M-1`$. Besides the original binary code $`c_0`$ on $`\lceil\log_2 M\rceil`$ disjoint designated edges, use two more disjoint designated edges $x,y$ in the smaller data vertices, common to the layouts. Set

```math
c=\begin{cases}
0 & x=0,\\[0pt]
m & x=y=1,\\[0pt]
\min(m,c_0) & x=1,\ y=0 .
\end{cases}
```

For $`1\le t\le m`$ its comparison is $`x\land(y\lor[c_0\ge t])`$. The [parent switches](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#graphs-giving-both-labels-with-local-positive-answers) supply every bit pattern on both labels. There are fewer than $`8M`$ patterns. The binary readout with $`x=1,y=0`$ realizes every address. Thus the original masks still force both labels at every code and every placed mixed singleton, giving exactly the desired number of actual runs. For $`M=1`$ take the code constant zero. The source price including the readout is

```math
O\big(M(s+n^2+1)\big)+2^{O(h)}n^{O(1)} . \qquad (11)
```

For a no at weight $a$ extending to a yes within the interval, add up to weight $Z$. Its own distance may be smaller than the worst-case distance in (1). If the interval satisfies the **all-no** criterion there, then $`Z\ge a\gt T-3h`$, and so this yes lies in (9) on the first $h$ layers. It lacks at least one edge since $`Z\le T`$. Use one of a fixed list of $`N`$ vertex permutations moving any such absent edge to $x$. Its rank becomes zero. The whole comparison is preserved by relabeling both graphs with identical pins.

Dually when the **all-yes** criterion holds, delete to a no of weight $A$. We have $`A\le a\lt\binom{b+h}2`$, so (10) applies at the upper end. The no has at least $W$ edges and therefore two disjoint ones for large $u$, since all edges meeting a given edge number at most $`2u-3`$. Include one permutation sending each possible ordered pair of disjoint edges to $x,y$. One such permutation gives this no rank $m$. The list size is at most $`N^2`$. By (4), scale (11) by at most $`O(u^4)`$ to obtain the respective common positive answers on all layers passing the coverage criteria. The construction uses only the two order tests and all their paid relabelings. Individual witnesses never need to be given as advice.

## Checks

[Ends.lean](Ends.lean) verifies the random-order charge, conversion of the mean to a success count, exceptional vertex bound, core count implications and code tests. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [ends.py](ends.py) verifies 663,552 score states with variable active sets, 7,461 dense cases with all six-vertex permutations, and 900 exterior cases. Of the latter 420 were positive. A collapsed coloring alone gave 479 false positives. The corrected family agreed in all cases. The finite controls use a direct clique check inside the projected exterior sets. The circuit composition, probability estimates and realization of all required ranks are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones
python3 -B "$dir/ends.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Ends.lean")
node graph/github_math.cjs "$dir/ends.md"
```
