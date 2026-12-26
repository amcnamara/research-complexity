# How small can one side of a two-copy placement be?

Use the [same projection model](patterns.md#model-and-quantifiers), with at most two raw positive occurrences per old edge. A **site** is a physical vertex on some data link. Let $h$ be the number of sites and let $C$ be any set of $s$ sites meeting every data link. Put $`t=h-s`$. Only the data graph matters for this cover. Constants may connect any vertices. Suppose the projection preserves HALF-CLIQUE on two adjacent central weights of the old graph, with $v$ tending to infinity. Then

```math
h=o(v^2)\quad\Longrightarrow\quad
s\ge v-O\bigl(v z\log(2/z)\bigr)=v-o(v),
\qquad z=(h/v^2)^{1/16}. \qquad (7)
```

This applies to either side of a complete bipartite eligible graph, also with arbitrary extra isolates. In particular, with subquadratic larger side, a fixed proportional reduction of the smaller side below $v$ is impossible. If the smaller side is already at least $v$ the conclusion holds trivially. Otherwise the total number of data sites is subquadratic. The leading coefficient one is attainable with exactly two occurrences and room for padding.

The [one-use bipartite test](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/bipartite.md) is more precise at finite lengths but assumes one prescribed link per label. The proof below allows a different choice of supporting links for each input. It uses all old $k$-sets, including labels outside the free set in [the distributed argument](patterns.md#pivotal-tests-varying-many-labels-at-once). This requires accounting for the extra edges used to reach the promised weights.

## Making all but a few active labels reliable

Fix $`b-1,b\in I_n`$. For each $k$-set $S$ with $`k=\lceil v/2\rceil`$ take all internal pairs. Fill to weight $b$ by choosing uniformly without replacement from the $`(v-k)(k-2)`$ links from outside vertices to a fixed $`k-2`$ members of $S$. The sampled fraction is at most $`9/10`$ eventually, since even at the largest $b$ its limit is $`5/6`$. As before every internal edge is pivotal at this input. In particular every old pair must have a data link and $`h\ge v`$.

Consider any subset of the $h$ physical sites. The data links it induces have a fixed list of labels. If at least $`8h`$ **distinct** labels fall outside the internal pairs of $S$, the probability they are all present is at most $`(9/10)^{8h}`$, including probability zero if one is outside the pool. Since $`2(9/10)^8\lt1`$, a union bound over $`2^h`$ subsets allows a choice of filler avoiding this event for every subset at once. Vertices incident only to constants cost no factor here.

Fix such a filler and one accepting physical clique for each $S$. Call a site active when in this clique and a data link active when both endpoints are active. We obtain one activity pattern for each $S$, with two properties.

1. Every internal pair of $S$ occurs on at least one active link by pivotal deletion.
2. Fewer than $`16h`$ active links have a label with an endpoint outside $S$. Call these links errors. This counts both copies when both are active.

We will count how many $k$-sets can have the same pattern on $C$ after revealing a few additional bits. The patterns may depend arbitrarily on $S$.

## A conditional count of extra site bits

Choose $S$ uniformly from all $k$-sets. First partition by the $s$ activity bits on $C$. In each cell, and after each further split, take probabilities conditional on that cell. Write $`p_i=\Pr[i\in S]`$ and use the potential $`\sum_i p_i^2\le v`$. Put

```math
\varepsilon=z^2,\qquad r=\lceil z^{-7}\rceil .
```

A vertex $i$ is uncertain in this cell if $`p_i\le1-\varepsilon`$. Each site $q$ outside $C$ has a bit $`Y_q`$ indicating activity. All its data links go into $C$. Consider only links to active members of $C$, which are already known in the cell. Split on $`Y_q`$ if

* $`u=\Pr[Y_q=1]\ge\varepsilon`$, and
* among old endpoints on those links, at least $r$ **distinct** uncertain $i$ satisfy $`\Pr[Y_q=1,\ i\notin S]\le\varepsilon^2/2`$.

Take the first possible split in a fixed order. The choice of site is determined by the cell, so only its bit needs recording. A constant bit cannot qualify. In particular a bit fixed to one would give probability at least $`\varepsilon`$ in the second test for any uncertain vertex. This is a finite partition of a fixed family of words.

Let $`a_i,b_i`$ be the new membership probabilities in the one and zero subcells. Then $`p_i=u a_i+(1-u)b_i`$ and

```math
u a_i^2+(1-u)b_i^2-p_i^2
=u(a_i-p_i)^2+(1-u)(b_i-p_i)^2.
```

For each of the $r$ endpoints, $`u(1-a_i)\le\varepsilon^2/2`$ implies $`a_i\ge1-\varepsilon/2`$. Its expected increase is at least $`\varepsilon^3/4`$. All other increases are nonnegative. Summing over splits weighted by cell probabilities telescopes the potential. The expected number of recorded extra bits is at most

```math
4v/(r\varepsilon^3)\le 4vz . \qquad (8)
```

## What remains in terminal cells

Fix such a cell with uncertain set $D$. Let $E$ be its conditional expected number of errors, so $`E\le16h`$. We claim

```math
\mathbb E\binom{|S\cap D|}{2}
\le 2n\varepsilon+\frac{2E}{\varepsilon^2}+2t\binom r2. \qquad (9)
```

Indeed every counted interior pair has an active data link with both old endpoints uncertain. It suffices to bound the expected number of such active links, allowing duplicates.

* Ignore links to inactive cover sites. Sites outside $C$ with activity probability below $`\varepsilon`$ contribute at most $`2n\varepsilon`$ in expectation, by the total number of data links.
* For each remaining candidate link with an endpoint $i$ such that $`\Pr[Y_q=1,\ i\notin S]\gt\varepsilon^2/2`$, its error probability exceeds $`\varepsilon^2/2`$. A link within the active cover with an uncertain endpoint has error probability at least $`\varepsilon`$ and belongs in this same charge. There are at most $`2E/\varepsilon^2`$ links of these types in the cell.
* For each other site $q$ outside $C$ with activity probability at least $`\varepsilon`$, fewer than $r$ distinct uncertain endpoints pass the small-error test. Otherwise the cell would split again. Among pairs of such endpoints there are at most $`2\binom r2`$ links.

This proves (9). Since $`h=v^2 z^{16}`$, $`r\le2z^{-7}`$ eventually and $`t\le h`$, the right side is $`O(v^2z^2)`$. Hence $`\mathbb E|S\cap D|=O(vz)`$ by the second moment bound, using $`vz\ge1`$. The complement of $D$ predicts $S$ with only $`O(vz)`$ expected disagreements. Indeed the expected number of its false positives is at most $`v\varepsilon`$.

By (8) and Markov, at least half of all $S$ have both extra transcript length and number of disagreements at most a common $`O(vz)`$ bound. There are at most $`2^{s+O(vz)}`$ such bit records. Each record determines its terminal cell and prediction. A binary Hamming ball of radius $`O(vz)`$ has at most $`2^{O(vz\log(2/z))}`$ members by summing binomial coefficients. Since $`\binom vk\ge2^v/(v+1)`$, comparison proves (7). The extra bits and guesses count mathematical possibilities and are never supplied to the projected circuit.

## Complete bipartite supports

Write $`U=K_{s,t}`$ plus any number of isolated sites, $`1\le s\le t`$. Either side covers all data. Unused sites on the chosen side can only increase its stated size. Equation (7) gives $`s\ge v-o(v)`$ whenever $`t=o(v^2)`$. In particular, if $`s\le(1-\eta)v`$ for fixed $`\eta\gt0`$, then $`t=\Omega_\eta(v^2)`$ on any successful sequence. Otherwise some subsequence contradicts (7).

* At $`s=t=v`$ take one site of each old color on each side. For each pair $`i\lt j`$, use the links from left $i$ to right $j$ and from left $j$ to right $i$. In both copies endpoints use the old membership bits. There are $`2v`$ sites.
* If $`2\le s`$ and $`t\ge n`$, use two always active left sites. Give each old pair a private right site with its two links to these sites. The actual right vertex requires both old memberships, with two alternatives each requiring one corresponding nonmembership. There are $`n+2`$ used sites and at most three vertices per site. For $`s=1`$, $`t\ge2n`$ is necessary by edge count for exact doubling and suffices with two private right sites per label and one always active center.

These constructions use the [same padding and selector](patterns.md#native-threshold-shift-and-selector) with $`V\ge64(37v+3h)`$ and $h$ the actual number of used sites. For the always active sites just take singleton parts. This makes the leading linear threshold and the quadratic alternative attainable in their respective regimes, with the promised width $`2d-1`$ and one fixed polynomial degree. The exact two-copy transition at general quadratic side size is not determined here. Both the count and the examples are about placement, with the same signed-source premise for any positive circuit conclusion.

## Checks and comparisons

[Energy.lean](Energy.lean) proves the one-coordinate gain and its sum over a split, starting from the finite mixture and mass inequalities. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report `propext`, `Classical.choice`, `Quot.sound`. [cover.py](cover.py) checks the conditional inequalities with exact fractions on 6,156 words across cases, including 8,160 deliberately spurious active links in total, 780 conditional splits and 3,192 terminal cells. These are abstract activity patterns, including controls with cover-internal links. The filler fraction check runs through $`v=10{,}000`$. Selection of the filler, partition, counts and circuit interpretation are hand proofs. From this directory with the built project at `mathlib_project` use

```sh
python3 -B cover.py
file="$PWD/Energy.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The potential is the elementary conditional second moment. Compare [Barak, Raghavendra and Steurer v1, Lemma 5.2](https://arxiv.org/pdf/1104.4680v1#page=13) ([FOCS](https://doi.org/10.1109/FOCS.2011.95)) for a variance decrease under conditioning. Here an extra split is justified by one site's almost reliable links to many uncertain old endpoints. The terminal bound (9) uses the actual vertex cover and multiplicity constraint. The academic index described in [the main comparison](patterns.md#verification-and-comparisons) was queried under both identifiers. The proof here is self-contained. Priority and independent review remain open.
