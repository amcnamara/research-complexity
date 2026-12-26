# Two names per group suffice from the start

**Candidate local theorem.** In a finite bipartite graph take $`m\ge1`$ disjoint pairs of names. Each name controls one or two edges. Lists are edge-disjoint and may meet at vertices. All remaining edges are fixed pins. Suppose the existence of a perfect matching is the AND of the two-way ORs on the entire Boolean cube. In at least $`2^{-90}m`$ different groups one can simultaneously join an endpoint of one name to an endpoint of its opposite by **pairwise vertex-disjoint simple paths**. With maximum degree three one can reach the actual left anchors with congestion four.

In particular [COPY's path condition](https://github.com/amcnamara/research-complexity/blob/ee87275d6e43edf51ee59f56dbf752923962e2aa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md#why-a-choice-between-two-locations-does-not-remove-the-area-loss) holds with $`l=2`$ itself. The fraction here is tiny. The advantage is that one may specify *which two names* in every group before the test. This also permits unequal larger groups by deleting all other names. One may choose an occurrence at each end. Length zero is allowed. The statement asks for paths in the physical graph. It does not put every path in one pair of witnesses or require the path to implement a switch.

## Two stages

Drop absent pins and make high pins available. The hypotheses used throughout are as follows.

* Every perfect matching in the graph with all remaining names available meets every group. Otherwise setting just a missed group low would leave that matching intact.
* For each word specifying one name per group there is a perfect matching using only those names among marked edges. Such a witness is called pure. Either or both occurrences of each chosen name may be needed.

The second property follows by turning on exactly this word. In a restriction we may delete edges or use formerly marked edges of discarded groups as pins. The first property then persists on the retained groups. Each time we make such a change we will verify the second property anew. The restrictions are subgraphs used to find paths. They need not be legal settings of two copies of the same flag separately.

During a stage use the following integer charges. A deficit means a group in which the matching pays less than two.

| Stage | Available lists | Charges per use | Deficit |
|---|---|---|---|
| 0 | Both names have at most two edges | One on either name | A single edge of either name |
| 1 | Name zero has one fixed edge, name one has at most two | Two on zero, one on one | A single edge of name one alone |

The labels zero and one are local to each group. A mixed group never has a deficit. In a pure witness the charge is either two or one, and the number of unused edges of the chosen list is at most two minus the charge. Both statements hold even when a list allowed two edges has only one.

Write $`\epsilon=2^{-16}`$. Here are the two ways to complete a stage on $m$ groups.

1. Obtain the desired disjoint paths for at least $`2^{-45}m`$ groups.
2. Reduce to at least $`2^{-45}m`$ groups with the two hypotheses above and **one additional name per group designated to have just one available occurrence**. A name which already had only one occurrence needs no deletion. At stage zero this gives stage one after relabeling. At stage one this finishes with both names fixed.

We give the proof below. Substituting at most twice proves the theorem, since with both names fixed all groups can be joined.

## When the charges suffice

On $r$ groups suppose every matching has fewer than $`\epsilon r`$ deficits. Then more than $`r/16`$ disjoint joins follow by [the alternating-cycle price proof](exchange.md). At stage zero this is its direct application with $a=2$. Here are the details justifying the different charge at stage one.

* In [the merger](exchange.md#merging-by-exchanges-with-different-words) use the signed incidence counts on the actual lists, each edge once. Every word has a pure witness missing at most $`\epsilon r`$ listed edges by the table. Thus the same merger decreases the count of terminal components by more than $`r/64`$ until at most $`r/4`$ rows distinguish the names. The selected witnesses number at most 513.
* For a bit vector $w$, multiply the table charges in group $i$ by $`w_i`$. All matchings, including mixed ones, pay at least $`2\sum_i w_i-\epsilon r`$. Each of the selected pure witnesses pays at most $`2\sum_i w_i`$. [Integral labels](exchange.md#local-prices-from-alternating-cycles) still exist with at most $`\epsilon r`$ slack edges per selected witness.
* The [code](exchange.md#encoding-a-binary-price-vector) still decodes $`2w_i`$ modulo three from the **unweighted** sum of label differences on the reference list and a correction. Every fully used list of total charge two contributes exactly $`2w_i`$ if tight. Thus only deficit groups and groups with slack in the reference witness can need corrections, at most $`2\epsilon r`$ groups. The same bound on tree segments and the same sparse count apply. All $`2^r`$ prices pass. [The endpoint argument](exchange.md#reading-the-joins) now gives the stated paths.

## Free one group per block

Put $`B=2^{23}`$. For $`m\lt B`$ one group suffices. Compare two pure witnesses differing in their choice there. Their symmetric difference splits into alternating cycles. Some cycle contains edges of both choices. Otherwise switching all cycles containing edges of the old choice gives a perfect matching missing the group. A subpath of this cycle gives the join, which is enough since $`2^{-45}m\lt1`$.

For $`m\ge B`$ form $`r=\lfloor m/B\rfloor`$ blocks of $B$ groups, with any remaining groups outside. A placement chooses **one live group per block**, independently. Pin each nonlive group, including those outside the blocks, to one name by keeping its full list as pins and deleting its opposite. Every choice on the live groups extends with this outside word to an original pure witness.

Set $`s=\lceil\epsilon r\rceil`$. If for some placement and outside word no matching has $s$ or more live deficits, then every matching has at most $`s-1\lt\epsilon r`$ live deficits. The preceding argument gives more than $`r/16\ge m/(32B)`$ joins. This proves outcome 1.

Otherwise for **every** placement and outside word fix a matching with at least $s$ live deficits and mark exactly $s$ of them. Make these decisions as functions of the placement and outside word alone. The matching can use both names in other live groups. No claim of purity there is needed.

## Count locations where one occurrence will do

Choose independently at each group $i$ a uniform bit $`z_i`$ and a uniform bit for guessing one occurrence of name $`z_i`$. If only one occurrence exists, both guesses designate it. For each placement pin every nonlive group to $`1-z_i`$. At the marked live groups ask that both the name and the unique edge used there be guessed correctly.

For a fixed placement, condition on all guesses off its live groups. This fixes the matching and the marks, while leaving the guesses on the live groups independent. The chance of success is at least $`4^{-s}`$. This order permits arbitrary dependence on the nonlive pins. Fixing all guesses by averaging gives at least $`B^r4^{-s}`$ successful placements. Among them fix one common set of $s$ marked blocks, losing at most a factor $`\binom r s`$.

Project these placements to the live **positions within the marked blocks**, getting words of length $s$ over $B$ symbols. Each word has at most $`B^{r-s}`$ preimages. The family $`\mathcal W`$ therefore satisfies

```math
|\mathcal W|\ge\frac{B^s}{4^s\binom r s}
\ge\frac{B^s}{4^s\,2^{18s}}=8^s .
```

Indeed $`\binom r s\le(er/s)^s`$ by keeping the term of degree $s$ in $`(1+s/r)^r\le e^s`$, and $`r/s\le2^{16}`$.

Write $d$ for the largest number of marked blocks in which one can specify two positions each so that all their combinations appear after projection. The [pair count used for clean lifts](https://github.com/amcnamara/research-complexity/blob/17fc194a9f0f8399e3748485cd91ff8d2a878639/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/clean.md#extract-a-product-of-pairs) gives

```math
8^s\le|\mathcal W|
\le \sum_{j=0}^d\binom{s}{j}\binom{B}{2}^{j}
\le 2^{s+46d}.
```

To recall the count, a prefix with $a$ available final symbols contributes at most $`1+\binom a2`$. The family of all prefixes has dimension at most $d$, and those admitting a particular pair of final symbols have dimension at most $`d-1`$. Induction gives the sum. It follows that $`d\ge s/23\ge m/(2B\cdot 65536\cdot23)\ge 2^{-45}m`$.

## Convert locations back to opposite names

In each of these $d$ blocks keep the group at the **first** position of its specified pair. At this retained group $i$ keep just the guessed occurrence of name $`z_i`$ and the full current list of name $`1-z_i`$. Build this subgraph from the graph at the start of this stage. Keep all its edges of discarded groups available as pins. In particular there is no requirement to commit to a common placement in the discarded groups.

Each simultaneous choice has a witness. Ask for the first position of a block when the guessed name is wanted and for the second position when the opposite name is wanted. Take a successful placement realizing these requests. Its selected matching behaves as follows.

* When the live position is first, group $i$ is marked and the matching uses exactly the guessed occurrence there.
* When the live position is second, group $i$ is nonlive. It uses only occurrences of $`1-z_i`$ since it was pinned to that name. The matching may use both of them.

The matching survives in the new graph and is pure on the retained groups. Every retained group occurs as a marked live group in at least one successful placement. Hence at stage one its guessed name is necessarily name one by the charge table. The already fixed occurrence of name zero is preserved. At stage zero relabel each guessed name as zero. This proves outcome 2.

## Both names fixed

For completeness the exact singleton step has a local zero-slack proof. Compare [COPY's parallel edges](https://github.com/amcnamara/research-complexity/blob/17fc194a9f0f8399e3748485cd91ff8d2a878639/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/clean.md#a-disjoint-path-for-every-shattered-pair) and [CHECK's Hall labels](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md#singleton-case-via-hall-obstructions). On $d$ groups keep the pure witness for all zeros and the $d$ pure witnesses changing one choice. Consider the components of the union of the pin edges in these witnesses, including isolated vertices. The signed incidence columns of the two choices in each group are equal on these components. Indeed on every component the marked contribution equals its left minus right size in both witnesses, and only the specified group changes.

For each group $i$ charge just its two edges one each. Every matching costs at least one and all selected witnesses cost exactly one. The [alternating-cycle labels](exchange.md#local-prices-from-alternating-cycles) are tight throughout these witnesses, hence constant on each pin component. Pairing this row of labels with the common signed column of group $j$ gives one for $`j=i`$ and zero otherwise. The matrix of columns thus has a left inverse. A nonzero minor of order $d$ and a nonzero term of its determinant assign the $d$ groups to distinct pin components, each incident with both choices of the assigned group. Join the corresponding endpoints in each assigned component. This uses only $`d+1`$ pure witnesses.

Every path constructed in a restriction is present in the original physical graph. Extend any chosen right endpoint to the left anchor along the very edge that supplied it, and erase loops. The extensions are all distinct edges. A vertex belongs to at most one original path and is incident with at most three extensions. This proves the stated congestion even for shared left anchors.

## Scope and checks

The proof trades the number of options within a group for a choice of which group to leave live within a block. [COPY's narrowing](https://github.com/amcnamara/research-complexity/blob/584f547783706db2141969d698f31d7ae7752ced/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/thinning.md) uses many options at the same group. Its stronger fraction for that test remains available. [The review of fixed caps](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md) allows the number of options to depend on the cap. It gives no verdict on two options at cap two here. At larger caps a group can incur a deficit while mixing options, as in [the eight-cycle control](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md#adverse-examples). Then guessing the name at a marked position can fail with probability one. This proof makes no assertion for that case.

For the classical pair count see [Haussler and Long](https://doi.org/10.1016/0097-3165(95)90001-2) and [Hanneke, Meng, Moran and Shaeiri v1, page 3, the bound before (1) with list size one](https://arxiv.org/pdf/2604.12952v1#page=3). Here the alphabet indexes the free **group**, and the conversion back to fixed occurrences uses the pinned other positions in its block.

[Binary.lean](Binary.lean) proves the finite counting implication from the success and fiber bounds, the exponent identity, and the rounding implication for the fraction. In `rich` use $X$ for placements and $D$ for guesses together with a marked set of $s$ blocks. Take $`L=2^{20s}`$, the fiber cap $`B^{r-s}`$ and target $`8^s`$. Its three declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. Constructing the success relation, the two input bounds, shattering and the matching argument are by hand.

[binary.py](binary.py) checks the 42 local price cases, all 66,304 families on the three small grids, and 42 rounding tests. It exhausts six small experiments where the selector of deficits, names and occurrences depends on the live positions and outside pins. They give 659,456 successful guesses in total. These are tests of the counting step, without any graph realization assumption. Replay here with [the pinned setup](lanes.md#checks).

```sh
python3 -B binary.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Binary.lean")
```
