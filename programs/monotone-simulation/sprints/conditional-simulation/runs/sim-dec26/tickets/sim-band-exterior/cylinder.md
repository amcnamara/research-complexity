# What one-sided validity forces on the exterior

## Fixed inputs and cuts

Use [Kardeş v1, pp. 6–7, (5)–(6)](https://arxiv.org/pdf/2612.00464v1#page=7), Theorem 3.2 at $`\varepsilon=1`$. On the full $n$ inputs write

```math
f(x,y,G,z)=\mathrm{Maj}(X(x),Y(y),\mathrm{HC}_v(G)),\quad
v=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom v2,\quad B=\lceil v/2\rceil.
```

The graph bit asks for a clique of order $B$. The two disjoint majority branches use nonconstant increasing seed bits of length $`m_0`$, the least prime at least $`L^2(\log L)^3`$, $`L=\log_2 n`$. Each is $`T_{j-1}`$ at $`j=\lfloor\log_2(Q/m_0)\rfloor`$, starting with one seed and forming each next majority of two disjoint preceding copies and a fresh seed. The active length $`a\le 3Q\le3n/16`$ leaves $`D=n-a`$ ignored inputs $z$. A central weight is between $`\lceil n/3\rceil`$ and $`\lfloor2n/3\rfloor`$ inclusive. Call an interval of such weights a window.

Use nonuniform binary AND and OR and unary NOT, one gate apiece even on an input. Constants, wires and fan-out are free. Positive means zero NOTs. On a specified promise sort the distinct attained keys of a signed circuit lexicographically. A key consists of its NOT inputs in topological order followed by its answer. Rank $r$ counts strict drops of the answer up through that key, with maximum $`m=M-1`$. The [first and last cuts](https://github.com/amcnamara/research-complexity/blob/b4934a433432cde99c8dd5f58a340c9c13df6227/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones/cuts.md#compatibility-and-price) are

```math
H=[2r+f\ge1],\qquad J=[2r+f\ge2m+1],\qquad J\le f\le H. \qquad (1)
```

The first rejects a no exactly at rank zero. The last accepts a yes exactly at rank $m$. Both are positive for the price of the signed circuit. Indeed each score threshold is a suffix of the attained keys. Freeze the NOT outputs to the complements of the address at the start of that suffix. The first differing NOT input, if any, is unchanged. Fold back the bit comparisons with AND for a required one and OR for a required zero, starting from the answer if required and constant one otherwise. The comparisons replace the removed gates. This is [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) with the boundary chosen on the promise and ranks counting falls.

Allow a list of tests, even from different circuits, with positive substitutions and guards. A rank assertion presupposes the image belongs to the counted list with the correct label. For the necessary implications only the resulting bit inequalities on the indicated inputs matter. If each test uses signed size $`s_i`$ and extra positive size $`p_i`$, combining $t$ tests by AND or OR costs at most

```math
\sum_i(s_i+p_i)+t-1 \qquad (t\ge1). \qquad (2)
```

Positive guards needed to extend validity are included. A choice of a good index separately for each word is used only through the common list. Ranks may be counted over a promise or over the full cube. Those operations can produce different cuts.

## A full graph cube outside the cones

Use the [mixed direct and plain nested placements](https://github.com/amcnamara/research-complexity/blob/b4934a433432cde99c8dd5f58a340c9c13df6227/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones/result.md#whole-k3-layers). Assume polynomially many pairs of branch bounds. One branch at a center is below a fixed low word and the other above a fixed high word. Allow either orientation, arbitrary graph and ignored fillings, arbitrary graph relabelings and branch symmetries whose pulled-back bounds still satisfy this count. The exterior excludes all the first-yes down-sets and last-no up-sets from these placements. It suffices to be incomparable with **every** such center, regardless of rank or weight.

There exist fixed words $`\alpha,\beta`$ such that

```math
X(\alpha)=0,\quad Y(\beta)=1,\qquad
(\alpha,\beta,G,z)\text{ is exterior for every }G,z. \qquad (3)
```

Indeed the parent counts at least $`3^{2^{j-2}}`$ maximal low and as many minimal high words in each branch. In $`T_1`$ combine two maximal low children with one full child, in any order. At higher levels use the two recursive children independently and the fresh full seed. Any added bit changes the vote. Dualize for minimal high words. This count beats any polynomial since $`2^j=\Theta(n/m_0)`$.

Use a maximal low $`\alpha`$ missing from the first branch's low bounds and a minimal high $`\beta`$ missing from the second branch's high bounds. In the aligned orientation, being below a center would force equality of $`\alpha`$ with its low bound, and being above would force equality of $`\beta`$ with its high bound. In reverse orientation one of the branch votes forbids each comparison. This **opposed** choice leaves the entire graph bit undecided on one fixed pair. It works even for fewer than the displayed count of bounds on each relevant side. We make no such assertion for arbitrary unbounded lists of branch pins or arbitrary changes of coordinates mixing the blocks.

## Distance to the validity boundary

Write $`c=|\alpha|+|\beta|`$ and $`z_t=1^t0^{D-t}`$. On (3) the label is $`\mathrm{HC}_v(G)`$. For every graph $G$ and every central weight $w$, the index $`t=w-c-|G|`$ lies in $`[0,D]`$. The corresponding inputs increase with $w$.

Suppose each first test accepts all exterior yes inputs at a central weight $P$. If every exterior no at weight $`A\ge P`$ is rejected by at least one first test, their AND is **one positive circuit** exact on (3) at **every** total weight $`[P,A]`$. A yes at an intermediate weight can delete ignored ones down to $P$. A no can add ignored ones up to $A$. Positivity gives the assertion even for arbitrary ignored words. Dually, given last tests rejecting the exterior no inputs at $U$, coverage of exterior yes at $`Z\le U`$ forces their OR exact on (3) throughout $`[Z,U]`$. Here all four endpoints are central. For these conclusions it is enough to have the stated hypotheses on (3) alone, or just on its prefixes if only the prefix conclusion is needed.

Thus the two widths charged are

```math
A-P+1,\qquad U-Z+1. \qquad (4)
```

Only the appropriate extreme layer of a scattered set of successes matters. Even an isolated interior success can be costly. One cannot count only the selected layers and ignore where one-sided validity starts or stops.

There is also a necessity test for a **joint decoder**. At a weight with both inequalities (1), any no missed by all first tests and any yes missed by all last tests have the identical vector $`(\mathbf 1,\mathbf 0)`$. If the decoder of these bits and the weight is exact, at least one direction covers its entire required class on (3) there. It may be a different direction at different weights. On a whole window $`[P,U]`$ the middle weight alone forces at least $`\lceil(U-P+1)/2\rceil`$ consecutive weights by (4). If a single decoder uses only the vector with no weight, one direction must cover throughout. A **positive** decoder with extra raw bits still has the direct implication to a positive answer on every layer on which it is exact. An arbitrary signed selector reading the inputs lies outside this argument.

## Full validity already fails for one layer

Require first validity on all exterior yes words, or just on (3) with $`z=0^D`$. If the first list covers even one whole central layer of exterior no words, take the AND with these ignored inputs fixed low. It accepts every yes graph. Each no graph has a no extension to the covered weight, so the AND rejects it. This gives a positive circuit for **all** of native HALF-CLIQUE. For a last list use OR and $`z=1^D`$. In fact the weight reached by each graph may be different. By [Kardeş (5)](https://arxiv.org/pdf/2612.00464v1#page=7) the cost must be at least $`2^{\Omega((\log v)^2)}`$. Equivalently, restrict to the logarithmic clique size of [Razborov as stated by Alon and Boppana, p. 1](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=1) on half the vertices by adjoining a joined clique and isolating the rest. This argument needs neither a matching lower bound nor an ordinary upper bound. In particular even arbitrary combinations of the two endpoint lists and total weight fail under both full validity hypotheses.

### A decoder that also sees almost all edges

In the full-validity case fix any $`0\lt\delta\lt2`$. Give the decoder the branch inputs, every ignored input, the **graph weight**, and any fixed set of raw graph edges leaving at least $`v^\delta`$ edges unread. The cuts themselves may inspect every input. At polynomial total cut price, every central total weight and every middle-third graph weight have two exterior inputs of opposite labels identical on all these observations, including both cut lists. The extra observation restriction concerns the decoder, even if unbounded and signed.

Here are details of the restriction. Set $`r=\lfloor v^{\delta/8}\rfloor`$, $`b=\lceil r/2\rceil`$, $`l=\binom r2`$. Among the unread pairs there is a star or a matching of size $`2l`$. If every degree is below $`2l`$, a maximal matching with fewer than $`2l`$ members would cover all unread edges by fewer than $`4l`$ endpoints of such degree, whereas $`8l^2=o(v^\delta)`$.

Use the following multipartite graph. Its $p$ parts use $`p+e=O(r^2)=o(v)`$ vertices. Unlisted cross edges are present and edges inside a part absent.

* Take $b$ parts of $r$ names. Across these parts require distinct names.
* For each pair of names take one four-choice part, indexed by the subsets of that pair. Connect a choice to a name vertex exactly when the name is outside the pair or belongs to the chosen subset.
* Use the $`2l`$ unread pairs for flags. The full choice in part $i$ has a flag edge carrying graph bit $`g_i`$. The empty choice has a spare flag $`d_i`$. Their other ends are mandatory singleton parts. In the star use one shared singleton. In the matching use one singleton for each flag. Assign graph vertices to these roles first, then place all remaining roles injectively.

A transversal requires every pair of chosen names to take the full choice, hence to have its graph bit high. Conversely given a clique of $b$ names, use full choices on those pairs and a suitable singleton choice everywhere else. This never uses a spare. The transversal bit is exactly $`\mathrm{HC}_r(g)`$, independently of all spare flags. The compatibility construction is related to [the one-edge placement](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit). The paired flags here impose both the prescribed physical support and fixed exposed observations.

Join $`B-p`$ new singleton parts completely. Give each of the $`v-B-e`$ remaining independent vertices optional edges to one representative of each of $`B-2`$ parts. Its degree is below $`B-1`$, so no such vertex can participate. Write $C$ for the fixed ones and $F$ for the optional count. Then

```math
\binom{B-p}2\le C\le\binom{B+e}2,\qquad F=(v-B-e)(B-2).
```

Thus $`C/Q\to1/4`$, $`F/Q\to1/2`$, and for every target graph weight $`Q/3\le q\le 2Q/3`$ we can fix $`q-C-l`$ optional ones.

At the all-low spare, optional and ignored setting the first AND must miss some no $`g^-`$, or it would compute $`\mathrm{HC}_r`$ exactly. At the all-high setting the last OR must miss some yes $`g^+`$. Indeed the same classical bound is superpolynomial in $n$ since $`\log r=\Theta_\delta(\log n)`$. Move each to the chosen common optional setting and the same ignored word of weight $`w-c-q`$. Use exactly $`l-|g^\pm|`$ spare ones in the respective images. The no has only increased, so every first test stays high. The yes has only decreased, so every last test stays low. The other inequalities hold by validity on (3). All differing graph bits lie on unread pairs. This proves the collision without assuming that a signed decoder is monotone. Exposing an input-dependent choice of raw coordinates would require a further argument.

## Checks

[Cylinder.lean](Cylinder.lean) verifies incomparability given the extrema, the interval implication, the decoder dichotomy, midpoint and filling arithmetic. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [cylinder.py](cylinder.py) checked 225 branch comparisons, the 49 colliding cases among 256 small endpoint tables, 728 chain implications and 61,440 choice tests for the two flag layouts. These are logical and finite checks. The witness counts, graph realization, sizes and asymptotic lower-bound applications use the hand proof.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Cylinder.lean")
python3 -B "$dir/cylinder.py"
node graph/github_math.cjs "$dir/cylinder.md"
```
