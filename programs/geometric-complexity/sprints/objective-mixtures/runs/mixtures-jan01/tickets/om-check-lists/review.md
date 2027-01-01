# How the winner lists force two separate costs

I checked [GLUE, blocks (1) and (2)](https://github.com/amcnamara/research-complexity/blob/e5a7767f2013fd6cd7f2c99b5b5cee77ec3edaee/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue/blocks.md) at `e5a7767f2013fd6cd7f2c99b5b5cee77ec3edaee` for the [slack obligation](../../../../../../OBLIGATIONS.md). All 26 pinned file hashes matched. My verdicts concern the two statements requested, including all ties and losing columns.

1. **Confirmed for small local width.** For all sufficiently large $`r=\lfloor n/12\rfloor`$, if $`b_*\lt(3/2)^{\lceil(\log_2 r)^2\rceil}`$, the full sets of maximizing vertices contain an antichain of size $N$ with $`\log_2 N=(2+o(1))r^2\log_2 r`$. The least nonnegative width $a$ of the deficit matrix satisfies $`\min\{b,\mathrm{xc}(Q)\}\ge a\ge\log_2 N`$.
2. **Confirmed uniformly.** Without restricting $`b_*`$, every admissible pair has $`\mathrm{xc}(Q)+b\ge(4-o(1))r^2\log_2 r`$. The error can be bounded in terms of $r$ alone. The large local width case pays through $b$ alone. In that case the first verdict gives no lower bound on the number of lists.

Use only the [fixed common-zero family](../../../../MODEL.md) with $`k=3r`$, all probability mixtures of masks of size $r$, and all binary words. For each mixture $`\lambda`$, $`E_\lambda`$ is the full set of maximizing vertices of the nonempty polytope $Q$. Each deficit $`T_\lambda(q)=h_Q(u_\lambda)-u_\lambda(q)`$ is nonnegative. The one nonnegative dictionary satisfies

```math
 G_\lambda(x)+T_\lambda(q)=\sum_{i=1}^b c_{\lambda i} F_i(x,q),\qquad
 b_*=\max_q\left|\{i:F_i(0,q)=0,\ \exists x,\ F_i(x,q)\gt0\}\right|.
```

The all-zero word has zero loss. A word in mode $`(s,t)=(0,1)`$ with active label set $V$ has pure loss $`g(|A\cap V|)`$ on mask $A$, where $`g(j)=(j-1)(j-2)/2`$. For nonnegative integer hits this vanishes exactly at one and two. All logarithms below are binary unless the exponential function is written explicitly.

## First challenge and prior exposure

I froze a test based on collisions of the pair frequencies. I had previously reviewed mixed cuts, prices, signed rank, bounded patterns, binary arrays, simultaneous ranks, conditional regional redesign, local rank, shifted coefficients and full-region inheritance. I knew the mixture and exposed-face arguments, support counting and rectangle bounds, and had seen related filenames and search snippets. I froze before inspecting this revision.

Different lists of positive masks can have identical readings. Choose one label from each of three disjoint pairs, with the same $`r-3`$ fillers. The four even choices and four odd choices have equal averages on all singles and pairs. Each such monomial ignores at least one choice, and flipping that choice interchanges parities. Reordering, repeating or mixing these lists preserves the collision. Every physical $Q$ sees the same price and hence the same winner list.

Even distinct prices can give nested lists. Take four vertices with scores $`0,0,-w_{02},-1`$, where $`w_{02}`$ is the frequency of the label pair $`\{0,2\}`$. These use the available pair and constant slots. Distinct invisible singleton tags make the points vertices. There are two lists, one contained in the other. Each deficit is already affine in the mixture. The pure joint rows therefore form a valid dictionary with mixture weights as row factors. At either always-winning vertex all $`\binom{3r}r`$ indices are active in the local count. This example fails the small-width hypothesis and clarifies why the uniform conclusion needs a separate argument.

## Counting the retained arrays

I use the pin's sizes with $d$ denoting the dimension of the local Boolean cube,

```math
 \begin{aligned}
 d&=\lceil(\log r)^2\rceil,\qquad L=2+d+\binom d2,\qquad w=\lceil(\log r)^6\rceil,\\[0pt]
 h&=\lfloor r/(w+1)\rfloor,\qquad m=hw,\qquad
 f=\lceil r^{2/3}\rceil,\qquad t=2(r-2)-2f .
 \end{aligned}
```

Here $t$ counts selectors. The $m$ items, $`h-1`$ gaps, $t$ selectors and $`2f`$ fillers use at most $`3r`$ labels because $`h(w+1)\le r`$. For large $r$ we have $`d\le r`$, $`L\le w`$, $`h\ge2`$ and $`t-1\ge r+2`$.

Each selector $i$ has a map $`\pi_i:[m]\to[h]`$ with exactly $w$ items per block. For item $j$ and gap $`l\in[h-1]`$, the defining mask contains that item and gap. It includes each ordinary selector $i$ when $`\pi_i(j)\gt l`$ and each reversed selector under the complementary condition. Use the first available fillers to reach size $r$.

**Feasibility check by random orientations.** Fix the maps arbitrarily and give each selector an independent fair orientation. At a fixed pair the selector count $S$ is binomial with mean $`t/2=r-2-f`$. Feasibility is exactly $`|S-t/2|\le f`$. For a fair bit the centered exponential moment is $`\cosh(\theta/2)\le\exp(\theta^2/8)`$ by the series. Markov's inequality at $`\theta=4f/t`$ on both tails gives failure probability at most $`2\exp(-2f^2/t)`$. Conditioning on exactly half the orientations being reversed costs at most a factor $`t+1`$ since the middle binomial mass is maximal. A union bound gives

```math
 2(t+1)m(h-1)\exp(-2f^2/t)=o(1).
```

Averaging over maps gives a balanced orientation valid for a $`1-o(1)`$ fraction of all arrays. Relabeling the selectors puts it in the pin's prescribed order. The pinned proof's alternative calculation with fixed orientations also works, since the two halves have complementary inclusion probabilities and the centered variables are independent across selectors. No independence across item-gap pairs or randomness in the final test is required.

Take a maximal family of feasible arrays in which any pair has a selector and a block with at least $L$ items moving out of that block. At the same selector and block the reverse count is equal, since the two block sizes agree. An excluded neighbor changes at most $`h(L-1)`$ items per selector. Counting the sites and then their possible new values bounds each neighborhood, including its center, by $`(2^m h^{hL})^t`$. By maximality these neighborhoods cover all feasible arrays. The initial count is $`(1-o(1))(m!/(w!)^h)^t`$. Its logarithm is $`tm\log h+O(tm)`$. The logarithm lost in thinning is at most $`tm+thL\log h=O(r^2)`$, since $`L/w=O(1/(\log r)^2)`$. As $`r-m=O(r/w+w)`$ and $`2r-t=O(r^{2/3})`$, the retained count satisfies

```math
 \log N=2r^2\log r-12r^2\log\log r+O(r^2).
```

This count is independent of the body. In particular, treating the $w$ items within each block as unordered is already accounted for. For any positive mixture on the defining masks, the item-gap frequencies recover every individual weight, since there is exactly one mask per pair. At each item the frequency with an ordinary selector is a strictly increasing partial sum in the block index. For a reversed selector it is strictly decreasing. Thus the equal-frequency collision from the first challenge cannot identify two arrays. Distinct prices alone still do not give incomparable winner sets.

## Why a containment forces a table at one vertex

### Choosing the mixtures

For each array $`\pi`$ choose a positive mixture on its defining masks with as few maximizing vertices as possible. Call its list $`E_\pi`$. There is a minimum since cardinalities are finite. Moving a small positive distance toward any defining mask preserves the strict gaps to outsiders. Among the current winners, exactly the best ones at the endpoint remain. A strict reduction contradicts minimality. Hence **every pair** of vertices in $`E_\pi`$ has equal reading separately on every defining mask. This gives the agreement used in the pin's generic choice, even for duplicate vertex readings.

Fix these lists for all arrays before testing any pair. Suppose $`E_\pi\subseteq E_\rho`$ for distinct arrays. Choose a selector $i$ and block $s$ of $`\pi_i`$ with at least $L$ items moving under $`\rho_i`$. On the test words turn on selector $i$ alone, called the pin. In the ordinary orientation set gap $l$ to $`\mathbf1_{s\le l}`$, set earlier items to one and later items to zero, and leave block $s$ free. Complement items and gaps for a reversed selector. Other labels are zero. The ordinary hit count at item $j$ and gap $l$ is

```math
 \mathbf1_{\pi_i(j)\gt l}+\mathbf1_{s\le l}+X_j ,
```

where $`X_j`$ is the ordinary item bit. In the free block the first two terms sum to one. Before it the sum is at most one and the item is on. After it the sum is at least one and the item is off. Reversal takes the count to three minus itself, so every defining mask of $`\pi`$ is tight, meaning one or two hits on every selected word.

For a moved item take the rival mask of $`\rho`$ at gap $s$ for a move later or $`s-1`$ for a move earlier. The destination ensures the gap exists. The number of hits other than the item is two or zero respectively, interchanged by reversal. Assign the following **actual** bits to $L$ moved items.

* The dummy is zero for zero other hits and one for two other hits.
* Use $d$ independent bits $`x_a`$, one opposite bit $`1-x_1`$ and the $`\binom d2`$ bits $`z_{ab}=(1-x_a)(1-x_b)`$.

These give $`2^d`$ words. Set the remaining free bits to zero. There are at least $`r+2`$ constant-zero labels from the other selectors alone.

Now refine only the mixture of $`\pi`$. In an open neighborhood where its previous losers still lose, take a positive mixture of **all** masks tight on the chosen words. Such mixtures exist by moving a little toward their uniform average. Again minimize the number of winners there. Small positive steps toward every tight mask are allowed since the neighborhood is open. Its winner list $E$ is nonempty and $`E\subseteq E_\pi\subseteq E_\rho`$. For two of its vertices, the difference $`\phi(A)`$ of their pure readings vanishes on every tight mask by the second minimization and on the rival masks by the original choice for $`\rho`$. This refinement may depend on the pair. It leaves the original family selected simultaneously.

### Testing equality by exchanges and third differences

By the price formula $`\phi`$ has degree at most two in mask membership. Write $Z$ for the constant-zero labels. For $`z,z'\in Z`$ distinct consider the difference

```math
 D(R)=\phi(R\cup\{z\})-\phi(R\cup\{z'\})
```

on sets of size $`r-1`$ avoiding both. It is affine in the remaining indicators. Write $p$ for the pin. For any two available labels $u,v$ other than $p$, take $`r-3`$ zeros avoiding $`z,z',u,v`$. Adjoin $p$ and either $u$ or $v$. Both differences vanish because all four masks are tight. Thus the two affine coefficients agree. Finally $D$ vanishes on the complementary pair $`x_1,1-x_1`$ padded with zeros, as well as on the pin padded with zeros. These give the two possible pin memberships, so $D$ vanishes everywhere. It follows by successive exchanges that padding choices cannot change a reading.

Let $`H(S)`$ be $`\phi`$ on the nonzero-role labels $S$ padded arbitrarily with zeros to size $r$. In the following identity subscripts denote adjoining distinct roles $u,v,w$ to any fixed base of at most $`r-3`$ other roles. The unsubscripted term denotes the base alone.

```math
 H_{uvw}=H_{uv}+H_{uw}+H_{vw}-H_u-H_v-H_w+H .
```

To verify this, reserve three disjoint pairs of a role and a zero, keep the other labels fixed and take the eight selections of one label per pair. Each term of degree at most two ignores at least one selection bit. The two parity sums agree, exactly the collision used in the adverse test. Padding invariance allows the identity with any paddings.

First take the empty base. The dummy rival has zero or three constant hits. In the former case $`H(\varnothing)=0`$ directly. In the latter the triple reading vanishes on the rival and every nonempty proper subset is tight, giving the same conclusion. For each variable role $u$, including every product, its rival either gives $`H_u=0`$ or has two additional constant ones. In the latter case all pairs and both constant singletons are tight and the triple reading is zero. The identity gives $`H_u=0`$ again.

For $`a\lt b`$, the pin with $`x_a,z_{ab}`$ is tight since these bits cannot both be one. The identity gives $`H_{x_a z_{ab}}=0`$. The same holds for $`x_b,z_{ab}`$. The three bits $`x_a,x_b,z_{ab}`$ always sum to one or two. Their tight triple now gives $`H_{x_a x_b}=0`$. Thus all subsets of up to two independent labels have zero reading. For each larger subset use its last three labels with the rest as base and induct. This is permitted because $`d\le r`$. Consequently all vertices of $E$ agree at **every** padded subset of the independent labels.

### Local width at a common vertex

For each $`J\subseteq[d]`$ move from the refined mixture a sufficiently small positive fraction $`\epsilon_J`$ toward its padded mask. The whole list $E$ persists by equality at that mask and the strict gaps to outsiders. The pinned proof uses a common fraction, available by finiteness. Even unequal fractions suffice.

Fix $`q\in E`$ once. Index selected words by the set $Y$ of true independent bits. At the new rows the joint entries for $q$ are exactly

```math
 \epsilon_J g(|J\cap Y|).
```

The zero word at $q$ still gives zero. Any factor contributing positively on this subtable must therefore have $`F_i(0,q)=0`$, since its coefficient is positive on at least one winning row. Its word column is positive somewhere. So at most $`b_*`$ indices contribute, even with redundant factors or completely unrelated choices of row coefficients.

A factor's positive support is a rectangle avoiding every single intersection. It covers at most $`2^d`$ disjoint pairs. Here is the induction. Among the disjoint entries of a rectangle remove the last bits and write $`A,B,C`$ for the three projected sets from $`00,10,01`$ respectively. The sets $B$ and $C$ cannot overlap, since the corresponding cross entry would have just one hit. Each of $`A\cup B`$ and $`A\cup C`$ still avoids single-hit crosses in the shorter length, since one side has last bit zero throughout. Their sizes sum to at least $`|A|+|B|+|C|`$. Induct from one empty pair. This uses the [Kaibel–Weltge count, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). All $`3^d`$ disjoint entries are positive, so containment implies $`3^d\le b_*2^d`$. This contradicts the strict local bound. The choice of ordered pair was arbitrary, proving incomparability.

## The two charges and the uniform alternative

Take a nonnegative factorization of $T$ of width $a$. For a fixed vertex its entry is zero exactly when its column support misses the positive row support. Distinct lists require distinct row supports, so $`N\le2^a`$. Restriction to the zero word in the joint table gives $`a\le b`$. For a real lift of $Q$ choose a single lift preimage per vertex. Each support maximum is finite and attained because the image is a nonempty polytope. Linear programming duality then gives nonnegative inequality multipliers for that mixture. Their pairing with the fixed slacks at each preimage equals the corresponding deficit. Equations have zero slack and unbounded fibers do not change this identity. Hence $`a\le\mathrm{xc}(Q)`$. This finishes the first verdict.

Under the strict local bound the sum of the **two costs in the question** is at least $`2a\ge2\log N`$. In the complementary case, including equality,

```math
 b\ge b_*\ge (3/2)^d
       \ge r^{(\log_2(3/2))\log_2 r}.
```

The right side divided by $`r^2\log r`$ tends to infinity. In particular the sum in both cases is bounded below, uniformly, by $`4r^2\log r-24r^2\log\log r-O(r^2)`$. This proves the second verdict. The argument never adds a subset of factors to the width already paying for those factors.

## Independent checks

[trades.py](trades.py) checks the initial equal-moment collision at five mask sizes, including repetitions and reorderings. For $`r=3`$ the tagged simplex control checks all 2,048 visible word assignments and obtains active counts $`84,84,77,0`$. It exhibits both identical and properly nested winner lists when the local hypothesis is absent.

For the harder test take $`r=14`$, three blocks of eight items, four selectors and three independent bits. Each middle item can move to either neighboring block by swapping with the item of the same position there. Cross both orientations with all 256 choices of directions. These fixed sizes test identities only. For all 4,096 child masks the script supplies and checks a signed representation of its pair vector by tight and rival mask vectors. In an exchange it starts with the pin or a complementary pair according to the required pin membership. A nonpin replacement changes $D$ by the same amount as a replacement in a set containing the pin and otherwise zeros, by affinity. Each term therefore comes from tight masks. The three-swap identities finish the certificates. The script compares every pair coordinate over the integers and checks that the coefficients sum to one. Singles follow from incident pair counts. The signed identities are for differences of readings only. All test mixtures keep nonnegative weights.

**Deletion control.** For each pair $`a,b`$ fix the other bits to zero and take the contrast of the four word losses with signs $`+,-,-,+`$ on $`00,01,10,11`$. This is an actual quadratic reading and vanishes on every tight mask. In these examples all rival masks except the one separating the product $`z_{ab}`$ have zero contrast. The padded pair has contrast one. All 1,536 such controls passed. Thus even if all other rival equations hold, omitting this comparison can leave the desired pair equality unjustified.

[Faces.lean](Faces.lean) verifies strict-gap persistence for finite score tables, the exact list under small perturbations, simultaneous equality for a minimum-cardinality list and retention along equal-reading directions. [Lists.lean](Lists.lean) proves the disjoint-pair count by induction on the number of bits, the local width inequality from the zero-word, positive disjoint and zero single-hit entries, and the support code for incomparable deficit rows. Its grid adds one bit per step, with a single intersection when both new bits are one and the remaining pair is disjoint, or when at least one is zero and the remaining pair has a single intersection.

I replayed the pinned [block test](https://github.com/amcnamara/research-complexity/blob/e5a7767f2013fd6cd7f2c99b5b5cee77ec3edaee/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue/blocks.py) and [nine Lean declarations](https://github.com/amcnamara/research-complexity/blob/e5a7767f2013fd6cd7f2c99b5b5cee77ec3edaee/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue/Blocks.lean). The test counted 972 block choices, 373,248 tight-mask checks, 62,208 rival checks, 69,984 triples, 62,208 children and three size bounds. The nine pinned and thirteen independent declarations passed at trust zero with warnings as errors and no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. The asymptotic packing, general exchange and moment identities, realization by the prescribed masks and lift duality are hand proofs.

Run from the checkout root with the project Lean dependencies built.

```sh
set -eo pipefail
rev=e5a7767f2013fd6cd7f2c99b5b5cee77ec3edaee
dir=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
git show "$rev:$dir/blocks.py" | python3 -B -
git show "$rev:$dir/Blocks.lean" | (
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/trades.py
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/Lists.lean"
)
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/Faces.lean"
)
```

## Comparisons and scope

The [DUAL tag argument](https://github.com/amcnamara/research-complexity/blob/a2360fe3b34c1729d0c461fdbe937a8e82c5ae6a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/tags.md) supplies the local count and a distinct-face alternative with leading constant one in its stated polynomial-width regime. The [DENSE slice argument](https://github.com/amcnamara/research-complexity/blob/a4924be07c4d0befe6fe2b622407ff9c2311602f/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/slices.md#putting-the-cube-inside-one-negative-face) uses filler exchange. Here the paired orientations allow almost twice as many selectors, and the extra product labels force the pair equalities after a putative containment. The [binary-array support test](https://github.com/amcnamara/research-complexity/blob/0602f85fa20d052e5924c2fafa15d25c39c21949/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-pivots.md) uses a dimension parameter unnecessary for these two claims.

[Kaibel and Weltge, v6](https://arxiv.org/abs/1307.3543v6) flag a correction to the [journal edition](https://doi.org/10.1007/s00454-014-9655-9) concerning the definition in Lemma 2. The count here uses their valid-set induction directly on factor supports. [Fiorini, Kaibel, Pashkovich and Theis, Lemma 2.11 and Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=10) relate rectangle covers and Boolean inclusion codes. Here only the selected deficit rows are needed. [Gouveia, Parrilo and Thomas, Theorem 3.3](https://arxiv.org/pdf/1111.3164v2#page=9) compare proper lifts and cone factorizations of polytope slack matrices. Our direct duality check uses the given supporting readings, also for lower-dimensional images.

I compared local program and historical matches and academic semantic and title results on winner lists, support codes, unique disjointness and rectangle covers. The historical index warned of staleness. Academic coverage included S2AG CS of November 10, 2026 with citing years from 2020, arXiv 316 through December 29, 2026, July 2026 Crossref links and selected updates. I sampled outgoing and incoming links for the three preprints above and their publication identifiers `10.1007/s00454-014-9655-9`, [`10.1016/j.disc.2012.09.015`](https://doi.org/10.1016/j.disc.2012.09.015) and [`10.1287/moor.1120.0575`](https://doi.org/10.1287/moor.1120.0575). Several reference lists were empty and editions were not exhaustively collated. Priority remains open.

This review covers the two counting statements only. It gives no verdict on the other claims in the pinned directory. The result permits extensive reuse across the selected mixtures and leaves the cost of such reuse above the counting scale open.
