# Few common translations require redundancy even without literal coordinates

**GROUP · Author argument for [slack](../../../../../../OBLIGATIONS.md).** The [first bound](group.md) required a copy of every data bit among the labels. Here the encoding can scramble **every bit**. The only information needed about an anchor row is the number of different words on its single hits. All logs below are binary.

Use the same addition $`MH`$, arbitrary base $Q$, grouping, mixtures, positive scales and per-column translations as [in (1)](group.md#the-test-and-its-cost). Drop the literal-coordinate and helper requirements. Count only the varying bits of the displayed labels and modes $`s,1-t`$. Ignored bits cannot distinguish words for this count.

**Claim.** Suppose that in each group the words encoding the $`2^m`$ columns are distinct on at most $`m+d`$ varying bits, with $`0\le d=O(m)`$. Then as $`m\to\infty`$,

```math
\log L+\frac94d \ \ge\ \left(H_2(1/10)-\frac{13}{40}\right)m-o(m) \ \gt\ 0.143\,m, \qquad (4)
```

where $`H_2`$ is binary entropy. The little-oh is uniform for bounded $`d/m`$. The same bound allows collisions if the loss in the log of the number of distinct single-hit words, plus the excess bit count, is at most $d$ on the rows tested below. A single encoding common to all groups automatically separates the words by the singleton rows. No such automatic injectivity is assumed for group-specific maps.

Thus even a different length $`m+o(m)`$ injective encoding in each group exhausts the reviewed $`2^{m/(8\rho)}`$ bound for **all** $`\rho\ge1`$. The claim is about the raw common-translation route. There are more than $m$ physical bits available, and [complementary copies](group.md#an-exact-escape-with-one-copy-per-bit) really escape. It gives no lower bound on the minimum over all bodies.

## A combinatorial lemma about tight masks

Let $X$ be a nonempty subset of $`\{0,1\}^v`$. Each mask $T$ is a subset of these positions with its own nonnegative integer pin count $`c_T`$. Assume

```math
c_T+\sum_{i\in T} x_i\in\{1,2\} \quad(x\in X,\ \text{all masks }T). \qquad (5)
```

Make a graph on the positions, joining two if **some** mask contains both. For each fixed $`0<\epsilon<1/8`$, for all sufficiently large $v$, there is a set $U$ with

```math
|U|\le \frac94\big(v-\log |X|\big)+\epsilon v,\qquad \text{every clique off }U\text{ has size less than }\epsilon v . \qquad (6)
```

In fact the remaining graph can be made to have fewer than $`\epsilon^2v^2/4`$ edges. The graph can have an edge from a different mask for each pair of a clique. Bounding only the sizes of the original masks would miss this distinction.

### Fixing variables

At each step fix some coordinates to a single string, keep a nonempty fiber of the current family, remove those coordinates and update all pin counts. The graph on the remaining positions is exactly the induced graph. Pay for a step by the drop in log family size. For $z$ positions a most frequent string costs at most $z$. Call a step discounted if it costs at most $`5z/9`$. The quantity “remaining positions minus log family size” is nonnegative and decreases by at least $`4z/9`$ in a discounted step, and never increases. Hence the **total** number of positions fixed at a discount is at most the first term in (6).

First fix the remaining positions of a mask whenever their number $z$ is at least $`R=32`$. Its projection has at most $`1+z+\binom z2\le(1+z)^2\le2^{z/2}`$ strings by (5), so this is discounted. The last inequality holds at 32 and persists by successive ratios. All residual masks now have size at most $R$.

Here is another discounted step. Suppose there are two lists of $`t_0=90`$ nonempty blocks of positions, all $`2t_0`$ blocks disjoint. Each union of a left and a right block is a residual mask with the **same** pin count. In each word, the counts on the left blocks or those on the right blocks must all agree. Otherwise the range of the pair sums has length at least two. If the common count on one side is two, the opposite side has count zero. Thus some side is constant with count **zero or one**. One of these four events contains at least a quarter of the family. On that side the number of possible strings on $z$ positions is at most the product of its block sizes. Each size $j$ satisfies $`j\le3^{j/3}`$ (check up to three, then use successive ratios). Some fixed string therefore costs at most

```math
2+\frac{\log 3}{3}z \le 2+\frac{8}{15}z\le\frac59z,
```

since $`3^5<2^8`$ and $`z\ge90`$. The pins and all events can depend on the current family.

### From many edges to many discounted positions

Repeat the following round as long as at least $`\epsilon^2v^2/4`$ graph edges remain. At termination even a clique of size $`\epsilon v`$ would have too many edges for large $v$. The symbol $v$ always denotes the **initial** length. Fix constants

```math
\kappa=\epsilon^2/(4R),\qquad \delta=\epsilon\kappa/4096,\qquad 0<\eta\quad\text{with}\quad \sqrt{R\eta}\le\kappa\delta^R/128 .
```

In a round we will fix at most $`3\delta v`$ ordinary positions and at least $`\kappa v/8`$ discounted ones. In particular this uses at most $`8/\kappa`$ rounds and at most $`24\delta v/\kappa\le\epsilon v`$ ordinary positions, proving (6).

Choose one witnessing residual mask $`T_{ij}`$ for each remaining edge. For each remaining vertex $i$, let $`V_i`$ contain $i$ and every coordinate appearing in at least $`\eta v`$ masks of its incident edges. Thus $`|V_i|\le B=1+R/\eta`$. Split each witness into the part in $`V_i\cup V_j`$ and the remaining set $`P_{ij}`$. At a fixed endpoint any one coordinate occurs in fewer than $`\eta v`$ of the remaining sets. Keep a class of at least $`\kappa v^2`$ edges having the same $`p=|P_{ij}|`$. This is possible since there are at most $R$ sizes and at least $`\epsilon^2v^2/4`$ edges.

Fix by most frequent assignment all coordinates belonging to more than $`B/\delta`$ of the sets $`V_i`$. This costs at most $`\delta v`$ ordinary positions by summing the sizes. Keep the lists and edges from before this fixing for the following sampling calculation.

Sample each position present at the start of the round independently with probability $`\delta`$. Mark an edge of the class if **all** of $`P_{ij}`$ were sampled, without testing its endpoints. Write $`d_i`$ for the class degrees and $`D_i`$ for the marked degrees. Then

```math
\mathbb E D_i=\delta^p d_i,\qquad \mathrm{Var}(D_i)\le R\eta v^2,\qquad \mathbb E\sum_i |D_i-\delta^p d_i| \le v^2\sqrt{R\eta}.
```

Indeed disjoint sets give independent indicators. For a nonempty set there are at most $`R\eta v`$ incident sets meeting it, counting itself, and each covariance is at most one. Empty sets give deterministic indicators. The last bound follows by Cauchy–Schwarz. By Markov there is a sample of size at most $`2\delta v`$ with total absolute degree deviation at most $`\kappa\delta^p v^2/16`$. Fix all newly sampled coordinates by a most frequent string, paying at most that sample size in ordinary positions.

The marked graph still has at least $`\kappa\delta^p v^2/2`$ edges after **any** deletion of at most $`\kappa v/4`$ vertices from the graph at the start of the round. In fact the marked edge count before deletion is at least $`(1-1/32)\kappa\delta^p v^2`$ by summing degrees. The degrees deleted sum to at most $`(1/4+1/16)\kappa\delta^p v^2`$. This argument does not require independent degrees or a union bound over deletions.

### Why the second discount repeats

Until at least $`\kappa v/8`$ discounted positions have been fixed in this round, the total removals in the round are fewer than $`\kappa v/4`$. Use the dense surviving marked graph. At each surviving endpoint restrict its original $`V_i`$ to the positions still present. The lists still contain their endpoints and now each position belongs to at most $`B/\delta`$ lists. Each surviving marked witness lies in the union of its two lists because its remaining set was sampled.

The graph of conflicts between intersecting lists has maximum degree at most the constant $`C=\lceil B^2/\delta\rceil`$. Remove its $`O(v)`$ edges from the marked graph. There is a subset of vertices with pairwise disjoint lists retaining a positive constant times $`v^2`$ marked edges. For instance flip an independent fair coin per vertex and keep the heads whose conflict neighbors are all tails. Each nonconflicting edge survives with probability at least $`2^{-2-2C}`$.

Split these vertices into two parts retaining at least half the edges across the split by assigning sides by independent fair bits. Order each list. Color an edge by the positions selected by its current mask in each of the two ordered lists, and by the current pin count. Both selected subsets contain their respective endpoints. There are only constantly many colors, since pin counts are at most two. Some color still has at least $`c v^2`$ edges for a constant $`c\gt0`$ independent of $v$ and of all previous choices.

For large enough $v$ this color contains a complete bipartite graph with $`t_0`$ vertices on both sides. To see this directly, pad each side to $v$ by isolated vertices. Draw $`t_0`$ left vertices uniformly with replacement. By convexity the expected number of common right neighbors is at least $`v c^{t_0}`$. Repeats contribute at most $`\binom{t_0}2`$ to the expectation. A distinct choice therefore has at least $`t_0`$ common neighbors. In this subgraph each endpoint contributes a fixed nonempty block independent of the opposite endpoint, all blocks are disjoint and the pins agree. Apply the second discount. Every density constant above was fixed before $v$ grew, so the same argument applies after every fixing up to the round target. This proves (6).

## Using the lemma on one order

Set $`h=\lfloor m/10\rfloor`$. Keep only rows $`A=\{1\}\cup B`$ with $`|B|=h`$, where $`1\notin B`$. Use one group. The proof of [one order](group.md#one-order-for-a-group) uses only the point for the column $`\{1\}`$. It applies without any literal coordinates. Choose its row $`A_0`$ with the latest significant physical pair. Use $X$ equal to the different displayed words on single hits of this row, dropping the pins. All its positive-weight masks, augmented by the positions for $s$ and $`1-t`$, satisfy (5). With $v$ varying positions,

```math
|X|=(h+1)2^{m-h-1},\qquad v-\log|X|\le h+1+d .
```

The equality uses injectivity. Only the inequality is needed for the collision variant, since $`\log |X|\le m`$ then gives $`v=O(m)`$. If $v$ stays below the fixed threshold for (6), simply take all positions in $U$, an additive constant. Otherwise use (6), adding both varying mode positions to $U$ if necessary.

In every retained row discard masks containing an insignificant **physical pair**, losing at most $`\alpha_A/2`$ target loss at any column by the same union bound as before. The varying physical labels of every retained mask now form a clique in the anchor graph, since each significant pair occurs there. Thus outside $U$ it uses at most $`\epsilon v`$ positions. The remaining target table on **all** columns is positive at misses and zero at hits. It has nonnegative width at most

```math
2^{|U|}\sum_{j\le\epsilon v}\binom vj2^j \ \le\ 2^{|U|+(H_2(\epsilon)+\epsilon)v}.
```

Use one column indicator for each output string on $U$ and each subset and string of the remaining mask positions. Each mask charges its nonnegative value on that assignment to its own subset. The estimate follows by weighting the binomial expansion of one with parameter $`\epsilon`$. Thus for any fixed small $`\epsilon`$ the log width is bounded by $`(9/4)(h+1+d)+(H_2(\epsilon)+2\epsilon)v+O_\epsilon(1)`$. Letting $`\epsilon`$ tend to zero after the asymptotic comparison gives $`(9/4)(h+d)+o(m)`$.

Each row has $`2^{m-h-1}`$ misses, and each positive rectangle avoiding single hits covers at most $`2^m`$ misses by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Thus the log of the number of these rows in one group is at most $`h+1+(9/4)(h+d)+o(m)`$. The total is $`\binom{m-1}{h}=2^{H_2(1/10)m-o(m)}`$ by the elementary factorial estimate. This proves (4), also for fractional covers. No independence between rows or additivity of physical costs across groups is assumed.

## The sharp asymptotic coefficient

In (6), replace $`9/4`$ by

```math
                         \beta=\frac{1}{1-(\log 3)/3}.
```

Indeed one may use any fixed charge fraction $`(\log 3)/3<\theta<5/9`$ instead of $`5/9`$ by choosing $`t_0\ge2/(\theta-(\log 3)/3)`$ in place of 90. The first discount still works since $`\theta>1/2`$, and the sampling constants may be arbitrarily small but fixed. This gives $`1/(1-\theta)`$ in place of $`9/4`$. Choose the slack in that coefficient below $`\epsilon/2`$ and first use the argument with $`\epsilon/2`$. This absorbs the increase since deficiency is at most $v$. In particular a **complete** graph forces $`|X|\le3^{v/3}2^{o(v)}`$, and the number $`9/4`$ can also be replaced by $`\beta`$ in the width argument, with the corresponding improvement $`(9/4-\beta)m/10`$ on the right of (4) before the little-oh.

For equality in the exponential rate, split $`v=3l`$ positions into triples, $`l\ge2`$. Use every union of two triples as a mask with pin count zero. The graph is complete and each of the $`3^l`$ words selecting one position per triple has two hits everywhere. Reducing all cliques to sublinear size requires deleting $`3l-o(l)`$ positions. This tests (6) separately from the question of encoding logical subsets. The [complementary escape](group.md#an-exact-escape-with-one-copy-per-bit) uses blocks of two in the mixture family.

[SWITCH, section 3](../om-switch/orders.md) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` also gives a strict pair order using $`r-1`$ complementary pairs, additionally preserving the label marginals. The [first comparison](../../reports/2027-01-01-first-review.md) at `e877e1d5e25ad29c76ca6ca3a7b60c911d35519b` records a separate direct order count for the smaller table. Neither the order count nor that escape is an input to (4). The point here is how much room a successful encoding must use, even if none of its coordinates are prescribed.

## Comparison and verification

With zero pins, (5) asks for $`\{1,2\}`$-transversals in the terminology of Barát, Gerbner and Halfpap, [v2, 29 August 2023, introduction and Theorem 1.3](https://arxiv.org/pdf/2211.14101v2#page=3), [journal version](https://doi.org/10.1007/s10998-024-00586-1). Their counts for fixed uniformity, maximality or no isolated vertices do not by themselves give (6) under the pair-coverage requirement. The same integer product calculation appears in [Moon and Moser, Theorem 1](https://niplav.site/doc/math/on_cliques_in_graphs_moon_moser_1965.pdf#page=1), which counts maximal graph cliques. Our graph records pairs in masks. The family $X$ need not consist of maximal cliques. The extraction of a constant-size complete bipartite subgraph from positive density is classical and proved above. The [earlier index coverage](model.md#sources-and-checks) was supplemented with searches for transversals, shadows and pair coverage. The academic graph found the Barát et al. preprint with sparse links but missed its journal identifier. Edition comparison is incomplete and priority open.

[Blocks.lean](Blocks.lean) checks the forced constant side, the product and $`5/9`$ estimates, degree-deletion arithmetic and total discounted accounting. All six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The sampling, extraction, limiting coefficient, width and geometry are hand proofs. [Exact tests](test_cliques.py) check 357 tight block-count tuples, 59,868 cells of the sharp examples, degree variances on 256 samples with overlapping private labels, and the numerical estimates. No independent review.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_cliques.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean")
```
