# Saturation without global end tests

Use [the parent layouts](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/palette.md#two-fixed-layouts-with-varying-pins), [its placement arithmetic](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/weight.md#original-and-nested-placements) and [the interpolation lemma](cones.md). This is a conditional result for the **actual** signed keys of a redesign at polynomial size. No hypotheses on the order of the supplied ranks will be used.

## Statement and scales

Take the fixed K3 of [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$ with the [specified choices](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.md#fixed-model). Use binary logs, $`L=\log n`$, $`\ell=\log L`$, $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$, $`B=\lceil v/2\rceil`$. Two endpoint-preserving branches $X,Y$ and a graph on $v$ vertices vote by majority. The graph vote requires a clique of size $B$. Total active length is at most $`3Q\le 3n/16`$. Assume a signed DAG, size $s$ and $M$ runs each polynomial in $n$, exact for K3 on all inputs of total weights

```math
[P,U]\subseteq[\lceil n/3\rceil,\lfloor2n/3\rfloor],\qquad
d=U-P+1,\qquad 1\le h\le d .
```

Use either or both of the following layouts. Write $u$ for the number of data vertices, $`b=\lceil u/2\rceil`$, $`N=\binom u2`$, $`W=\binom b2`$ and $T$ for the maximum weight of a no data graph. These have both labels at every weight in $`[W,T]`$.

* Direct takes $`u=v`$ and all $Q$ edge wires.
* Plain nested takes $`u=\Theta(v)`$, $`u\le\lfloor v/128\rfloor`$. The data vertices are joined to a fixed clique of size $`B-b`$. Outsiders are independent, with any subset of a fixed list of at most $`B-2`$ core neighbors for each. The lists may be different and are fixed before the redesign. Lists of size $`B-2`$ give the parent's full placement capacity.

All placements use fixed data wires and opposite branch outcomes. The ignored and permitted exterior edges may use **any** fillings meeting the weight requirement. Assume full mixed placements exist in the indicated layouts. The following two choices of branch words work for all sufficiently large $n$.

1. Use the all-zero and all-one words in either orientation. Allow $`h\le\lfloor L^2\rfloor`$. More generally any family with the stability property below arising from one lower and one upper branch bound works at the same price.
2. For any fixed pair of opposite words allow $`h=O(L/\ell)`$. Polynomial lists of such pairs cost a polynomial factor. An arbitrary exponential list of unstable words is outside this second statement.

**Claim.** One signed DAG on the original K3 promise, with exactly $`p=\lceil\log M\rceil`$ NOTs, still has $M$ runs. Every mixed block of width $x$ placed inside that promise with $`d-x\lt h`$ attains [the entire list (4)](cones.md#realization-and-a-test-for-extraction), for every such placement at once. For the first choice its size is

```math
O\big(M(s+n^2+1)\big). \qquad (5)
```

For the second add $`O(M n m^{O(h)})`$ per fixed pair for seed length $`m=\Theta(L^2\ell^3)`$ and charge each pair's masks. The exponent is fixed when the constants in $`O(L/\ell)`$ and both input polynomial bounds are fixed. No old gate cap is promised. If $`h=d`$ this covers every nonempty mixed block down to a **singleton**, even though the [earlier sufficient condition](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/trim.md) was only posed for $`h\le d/2`$. In particular one may take $`d=2\lfloor L^2/2\rfloor`$ in the first choice and use the stronger conclusion to answer the test at trim $`d/2`$.

## Graphs giving both labels with local positive answers

Choose $p$ disjoint designated edges inside the smaller data set, shared by the layouts. This is possible since $`p=O(L)`$. Their binary value capped at $`M-1`$ is the common code. In each layout, for each of the $`2^p\lt2M`$ bit strings, use a group of four vertices per bit. If the designated pair is $`x,y`$ and the other two are $`z,w`$, form parts

```math
\{x,y\},\{z,w\}\quad\text{for zero},\qquad
\{x,z\},\{y,w\}\quad\text{for one}.
```

The parts can be extended to the required balanced sizes below. Every complete multipartite graph so obtained has the specified bits. By [Turán's theorem](https://homepages.inf.ed.ac.uk/hguo/files/16.fall-adv.comb/Lecture_3_10.10.2016.pdf) $T$ is the size of the balanced complete $`(b-1)`$-partite graph.

### Yes graphs and deletions

Use a balanced complete $b$-partite graph $C$ with part sizes one or two. Keep one vertex in each part, choosing $`x,z`$ for zero and $`x,y`$ for one. The resulting clique $J$ has exactly the desired bits and $W$ edges. There is a graph of every mixed weight between $J$ and $C$ since $`|C|\ge T`$ by the multipartite counts. No designated bit changes.

On every subgraph of $C$ the existence of a data clique of order $b$ has a positive circuit of size $`O(u^3)`$. A clique must choose one vertex per part. Record allowed choices in diagonal bits $`R_{ii}(a,a)`$ and all pair compatibilities $`R_{ij}(a,b')`$ as edge bits for distinct parts. In the nested case the diagonal requires every edge from that vertex to the fixed padding clique. Require every padding clique edge separately. A clique of order $B$ needs all the padding and one vertex per data part. Exterior vertices have too few possible neighbors under deletions. With no padding the diagonal starts at one.

Eliminate a part $t$ by updating all remaining entries, including the diagonal, from the preceding bank,

```math
R'_{ij}(a,b')=R_{ij}(a,b')\land
\bigvee_{z\in t}\big(R_{tt}(z,z)\land R_{it}(a,z)\land R_{jt}(b',z)\big). \qquad (6)
```

For a fixed tuple on the remaining parts, each choice restricts the allowed $z$ to a subset of a common set of size at most two. Pairwise intersection, including self-pairs, implies global intersection. If the first option fails somewhere then every pair with that position needs the second. This proves exact projection at each step even when a diagonal has become false. End by OR of the last diagonal. There are $`O(u)`$ stages and $`O(u^2)`$ constant-cost updates per stage, plus the padding edges. This two-option argument is also related to the binary constraints in [Aspvall, Plass and Tarjan](https://doi.org/10.1016/0020-0190(79)90002-4). Only (6) and its direct proof are needed.

### No graphs and additions

Use two different complete multipartite graphs per string, both with the switches above. The nested case imposes some additional pairings, justified below.

* **Dense.** Take $`D_*`$ balanced on $`b-1`$ parts. Choose one representative per part. Require in the lower edge set $E$ every cross edge incident to a representative, plus the designated ones. For any data graph containing $E$, the answer is exactly the OR of the internal edges of the parts. Any such edge can be joined to the representatives of all other parts. With none there is no $b$-clique. Since every part has at least two vertices, there is at least one unchosen vertex per part, giving

```math
|E|\le T-\binom{b-1}2+p .
```

* **Sparse.** Take $`S_*`$ balanced on $`b-h`$ parts. Require only the designated ones. With fewer than $h$ edges outside $`S_*`$ there is no $b$-clique. Among $b$ vertices each occupied part of size $a$ in the selection needs $`\binom a2\ge a-1`$ internal edges, giving at least $h$ in total.

The parts in both graphs have sizes two or three for large $n$. Thus $`|S_*|=N-O(u)\ge |E|`$, and the number of designated ones is at most $`p\le W`$. Fill from the designated ones up to $`S_*`$ or from $E$ up to $`D_*`$. The two intervals cover **every** mixed weight with the specified bits. On upper extensions in the nested layout all original padding and join edges will be required present.

### Keeping outsiders out of the data clique

This step treats all allowed lists in a fixed plain nested layout. In both no graphs arrange that every outsider list containing at least $`b-2h`$ data vertices contains $`3h`$ disjoint internal pairs of data vertices. Reserve pairs globally disjoint and away from the $`4p`$ switch vertices. Repeat the following cover $`3h`$ times with fresh vertices. For the current uncovered lists each still has at least $`u/3`$ unused data vertices. A uniform pair of unused vertices belongs to at least a constant fraction of those lists in expectation, so choose such a pair and remove all lists hit in this round. This needs $`O(\log v)`$ pairs per round since there are at most $v$ lists. The total $`O(h\log v)+4p=o(u)`$ verifies the unused-vertex bound throughout. Put the reserved pairs into distinct parts and fill to the indicated balanced sizes.

Suppose fewer than $h$ originally forbidden edges may be present, including outsider pairs, incidences outside the lists and internal edges of the no graph. A clique of order $B$ with $`k\ge1`$ outsiders requires $`\binom k2\lt h`$, hence $`k\le h`$. It uses at least $`b-k`$ data vertices. A participating outsider must therefore have at least $`b-2h`$ data vertices on its list. At least $`B-2h`$ of its listed neighbors occur in the clique, since at most $`h-1`$ new incidences can be used. The whole list has at most $`B-2`$ members, so at most $`2h`$ of them are omitted. Of the $`3h`$ disjoint pairs on the list at least $h$ would have to be edges, a contradiction. This argument also excludes a clique using only outsiders, padding and the data side in the panel layout with the same padding size.

## The branch conditions

Name the low branch first. For the stable version bound its word above by $`x_0`$ and the high branch word below by $`y_1`$. Require that adding fewer than $h$ ones to $`x_0`$ still gives low and deleting fewer than $h$ ones from $`y_1`$ still gives high. This allows every word below and above the respective bounds, with no enumeration.

The extreme words meet this test. In [Kardeş v1, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6) the seed accepts on containing an image of at least $`k/2`$ field elements among evaluations at $`1,\ldots,k`$, with $`k=\Theta(\sqrt m)`$. The degree cutoff eventually exceeds one, so all translates $`t\mapsto t+a`$ supply valid images of size $k$. Each coordinate belongs to exactly $k$ of these $m$ translates. A zero set destroying all of them has size at least $`\lceil m/k\rceil`$. Thus from either uniform endpoint changing a seed outcome requires at least

```math
\delta=\min(\lceil k/2\rceil,\lceil m/k\rceil)
```

edits. Each branch is $`T_{j-1}`$ for $`j=\lfloor\log(Q/m)\rfloor`$, with $`T_0`$ a seed and each next step a majority of two disjoint preceding copies and a fresh seed. To change a uniform endpoint requires at least one preceding copy and another child to change. Inductively each branch needs at least $`j\delta=\Theta(L^2\ell^{3/2})`$ edits. This suffices for the first choice without a hardness assumption.

For a fixed pair of arbitrary opposite words, fix both words exactly on the placements. A positive local answer exists for each seed on inputs obtained by deleting fewer than $h$ ones of its pinned word. For each resulting no word take the OR over coordinates outside that support and AND all these clauses. Dually on additions OR the ANDs of the supports of resulting yes words. These tests are exact on the stated domains by monotonicity, and use at most $`m^{O(h)}`$ gates per seed. Use positive majorities on these wires. This handles arbitrary fixed words at the second scale, since $`\log m=O(\ell)`$.

## Turning the graphs into masks

For each layout and branch choice let $I$ be the mandatory one positions and $Z$ the mandatory zero positions. These include fixed graph pins and exclude the data, exterior adjustable edges and ignored positions. In the stable version include just the ones of $`y_1`$ and zeros outside $`x_0`$ for the branches. In the fixed-word version include all their pins. In both versions a word respecting the pins has the low and high branches as required. Denote the full input by $w$ and its data graph by $G$. Use $`|w_H|`$ for the number of ones on a coordinate set $H$.

For each yes template in this layout use

```math
\begin{aligned}
A_i &=[I\subseteq\mathrm{supp}(w)]\land[J\subseteq G],\\[0pt]
D_i &=[|w_Z|=0]\land[G\subseteq C]\land
       [|w_{\overline I}|\le P+h-1-|I|].
\end{aligned} \qquad (7)
```

Here $`A_i`$ is sufficient for K3 yes since the high branch and the graph are high. Even if some mandatory zeros are violated the graph still contains the clique. The complement of $`D_i`$ is positive, by three violation tests. At total weight at least $P$, membership in $`D_i`$ allows fewer than $h$ mandatory ones to be missing. The graph answer is given by (6) with the padding tests. On this domain the branch answers are either stable or given by the deletion circuits. Use majority to obtain $`F_{D_i}`$.

For each no template let $R$ be $Z$ together with the data edges outside its no graph $`D_*`$ or $`S_*`$. Write $`E_i`$ for the required lower edge set in the corresponding construction. Use

```math
\begin{aligned}
B_i &=[|w_R|\ge1],\\[0pt]
V_i &=[I\subseteq\mathrm{supp}(w)]\land[E_i\subseteq G]\land
       [|w_{\overline R}|\ge U-h+1].
\end{aligned} \qquad (8)
```

When $`B_i=0`$ the low branch and the graph are low, even if mandatory ones are missing. Thus $`B_i`$ is necessary for yes. Both wires are positive. At total weight at most $U$, $`V_i`$ permits fewer than $h$ ones in $R$. The graph answer there is the dense internal-edge OR or the sparse constant zero, by the outsider argument and presence of the fixed joins. The branches are stable or given by the addition circuits. Their majority with this graph answer gives $`F_{V_i}`$.

Use the unions and intersections in [the interpolation lemma](cones.md#sufficient-local-hypotheses-for-prescribing-ranks). A threshold on any fixed coordinate set costs $`O(n^2)`$ by the recursion for all prefix counts, adding the current bit AND the preceding next-lower threshold by OR. Out-of-range thresholds are constants. There are $`O(M)`$ templates for the two layouts and two stable orientations, and $`u^3=O(n^{3/2})`$. This proves the mask price used in (5) and its fixed-word variant.

## Simultaneity and the actual number of falls

Each first graph weight of a placed block of width $x$ maps to a total weight at most $`P+d-x\le P+h-1`$. Its last graph weight maps to at least $`U-h+1`$. This uses one wire per data edge and constant pins. The same two inequalities follow by extending each endpoint graph along a full chain through the block if the permitted fillings vary but total weight strictly increases under each addition.

At the first weight, for **each** code the corresponding yes graph passes both tests in (7), whatever the allowed filling. At the last weight a no graph for that code fails $`B_i`$ and passes $`V_i`$ in (8). All these words get the prescribed ranks by (2). Overlaps, including comparable pin sets from different block starts, cause no conflict because the same code is used. Every considered block attains (4) in the **same** DAG. The two labels at each rank force a fall at every join. A tiling by $a$ such signed blocks therefore has actual count $`K=aM`$, with no extra fall at either constant tail. Replacing a singleton by its clipped answer is a different decoder. No saving for an optimally chosen source follows from this example.

## Checks

[graphs.py](graphs.py) tested (6) against all transversals in 540,672 small cases with varying allowed vertices, and the representative test against all clique subsets on 2,176 extensions. At six larger vertex counts it checked 288 patterns covering 629,856 mixed weights by interval containment, including switches and reserved pairs. One finite list test used 18 disjoint pairs on 35 lists. [Cones.lean](Cones.lean) checks the two-choice identity and interpolation. The graph geometry, branch estimates and circuit counts are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse
python3 -B "$dir/graphs.py"
node graph/github_math.cjs "$dir/graphs.md"
```
