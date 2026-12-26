# Replay and scope for mixed quadratic thresholds

## Replay

Use the repository root and run without Python optimization.

```sh
set -e
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic
python3 -B "$d/replay.py"
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[The replay](replay.py) uses the repository toolchain in `lean/` and the built dependencies of the neighboring `../math` project, checking mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It obtains [Colors.lean](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/Colors.lean) directly from its pinned Git object and builds all units in a temporary directory. Lean 4.19.0, with `--trust=0 -t0 -DwarningAsError=true`, reported only `propext`, `Classical.choice` and `Quot.sound` on all eleven new and three imported `#print axioms` statements.

## Formal coverage

* [Cap.lean](Cap.lean) proves `WeightedCap.path`, `size_bound` and `split_weight` over the reals. Greedy filling depends continuously on the common request parameter. An edge served below its request has a saturated vertex even after subsequent allocations. Summing degrees bounds the number of saturated vertices. The intermediate value theorem gives [the split (2)](split.md#a-split-at-any-prescribed-scale), including the alternative with zero allocated weight. Use only indices with positive coefficients and nonempty supports. Take the final parameter at least the reciprocal of every included weight, or zero if the index set is empty.
* [Levels.lean](Levels.lean) uses `ScoreTree.Trace` for the tree in [the growing-scale argument](deletion.md#growing-scales-for-an-exact-decomposition). Include the node constant in its base score and level. The trace records the decomposition, nonnegativity, the upper and lower bounds on this sample, and subtree label containment. In particular the label set below a vertex does not contain that vertex. The lemmas `base`, `pay`, `bare`, `one` and `outside` give (12), (13) and comparison of the whole score if the hole is outside the label set. In `ScoreTree.Chain` the residual is evaluated with the whole cover set to one. The lemma `chain_level` proves the two deterministic implications of (14) under the appropriate bounds on the portions, with cover presence required only on the forcing side.
* In `ScoreTree.Good`, for the reserved alternative use $`P(E\setminus\{p\})\lt b`$ and (16). For the local alternative use (17). At a root hole, either (14) supplies the quota on the background, its combined level is too low to pass, or a prior hit has at least that child level. The lemma `keep` proves (18) on every permitted superset. For nonnegative coefficients the monotonicity premise is immediate term by term.
* [Common.lean](Common.lean) proves `ScoreTree.compare` from these hypotheses, increasing Boolean readouts, private hits, the row and loser assignments, and zero controls. It invokes `WitnessColor.simultaneous` with target predicate $`h=1`$ and $`g=0`$ together. Equality of the controls makes the resulting negative word a loser for $h$. Use all Boolean answer vectors as colors and pad differing slot counts with constants, represented by zero scores with quotas zero and one.

The formalization stops short of constructing the traces from (2) and random sets. The identities obtained by assigning each residual term once, the probability estimates, the embedding and positive transfer, and the physical instantiation are hand arguments. The [earlier score induction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Extract.lean) covers erasure of low answers. No independent verdict on the new comparison is assumed.

## Two heavy pairs and a long tail

[The finite audit](audit.py) uses integer arithmetic, including exact threshold ties. The examples test implications independently of the asymptotic length schedule.

`long_tail` uses [the two-pair example](result.md#a-threshold-outside-both-earlier-classes) on 196 vertices with $`M=2^{400}`$, $`d=128`$ and $`L=2^{128}-1`$. The smaller terms alternate between 64 singletons and 64 disjoint pairs. Normalizing by the quota makes the smallest coefficient less than $`2^{-400}`$. The two choices of one pair with the entire tail pass at equality. Dropping any present position or exchanging one heavy point for a point of the unused pair makes them fail. The code also tests the extra singleton at the full quota.

In original units, give every vertex capacity $L$. Equivalently run the path in (2) at parameter $`1/L`$ and rescale its allocations by $L$. Each heavy pair gives $L$ to the portion, while every tail term contributes its whole weight. The portion has mass $`3L`$ and maximum degree $L$, and all residual weight lies on the two heavy pairs. This directly verifies the split at scale three without rounding any coefficient.

## Local and reserved comparisons

`miniature` tests all 1,024 choices of support among the four singleton and six pair terms on four points. The two profiles are unit coefficients and successive powers of 16 in the fixed pair-then-singleton order. The audit verifies the degree and cover conditions in (2) at root scale two and child scale four. At each node it uses the unit-capacity greedy matching if its mass reaches the scale. In this small universe it always has at most four saturated vertices, so the size and degree conclusions of (2) hold even when it exceeds that scale. Otherwise use the zero portion and the saturated cover.

Assign each residual edge to its first covered vertex and check the decomposition on all inputs. For all witnesses, backgrounds and holes in the witness outside the background, keep (11) at every node with $`\tau=1/16`$. Test every distinct positive attainable threshold up through the witness score. A reserved test uses an undeleted first vertex, a sufficient combined level and a score below the quota on deleting it from the original witness. For the local test use (17), direct activation by the background in the first case when needed, and a previous hit for later vertices.

| Condition tested | Quota trials |
|---|---:|
| Reserved, all passed | 33,258 |
| Local, all passed | 32,055 |
| Local with the first root vertex deleted | 7,595 |
| Local with a later root vertex deleted | 6,076 |
| Falls omitting only (17) locally | 46,273 |
| Falls omitting only the force test at the first vertex | 6,867 |
| Falls omitting only the preceding hit at later vertices | 796 |

The two sufficient routes can overlap. Removing a condition tests the deterministic implication, without any inference about how often a configuration is sampled.

## Three actual words

`cube` takes $`m=13,k=4,c=2`$. It evaluates the actual seed on all 8,192 inputs. The 78 progression supports are the minimal winners and there are 247 maximal losers. Use two child leaves and one fresh leaf with disjoint pairs of fixed ones. Each scores one, giving constant root score two.

As a control, take one image $`\{1,2,3,4\}`$. Give its singleton terms unit weight and its six pairs weight seven. Repeating the quota-46 bit in every free position makes each leaf compute containment of this one image. A single three-gate conjunction supplies all occurrences. All 512 inputs containing the image pass, missing 5,794 other winners. For general lengths the same idea works for the identity image on $`1,\ldots,k`$ at quota equal to the sum of all positive coefficients on that image. Pin any losing $s$-set to one in each word as in [the one-image control](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/result.md#two-controls-on-the-same-seed-leaves). A single conjunction costs $`k-1`$ gates and the score stays constant. The full target in (20) matters.

For the first tree in the table, each free slot at position $i$ of leaf $`j=0,1,2`$ uses cyclic offsets $`i+(j+1)v`$. The pairs of offsets $`(0,1),(2,3)`$ have weight $`2^{32}`$. The pairs $`(4,5),(6,7),(8,9)`$ and singletons $`10,11,12`$ have weights $`1,2,4,8,16,32`$ respectively. The quota is $`2^{32}+33`$. In the second tree each child instead uses the slot

```math
[x_i+\sum_{v\ne i}x_ix_v\ge4].
```

| Children | Extreme pairs ordering answers | Extreme pairs ordering words | Root false positives | Root false negatives |
|---|---:|---:|---:|---:|
| Two heavy pairs and a tail | 19,033 | 10,032 | 6 | 3,169 |
| Mixed stars | 12,246 | 0 | 679 | 0 |

In both trees every free slot and each leaf answer depends on all 13 raw positions. Every one of the 11 free slots per leaf changes its answer on an input edge where no other slot of the same leaf changes. Each mixed star is its center bit on winners and at most that bit on all words. Every position is unpinned in some child, so simultaneous domination of the child words would force a loser to contain a winner. At large lengths the same impossibility holds with quota $s$ and disjoint sets of $s$ pins. The common comparison concerns only the **answers**.

## Different deletions with one loser

`private` takes the five disjoint quadratic images and twelve background points of [the triple audit](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/audit.py) at $`m=65537,k=6,c=3`$. Enumerating the $`27^3`$ initial triples and extending by constant second differences shows that the only qualifying images in this union are the five designated triples. All tested raw and supplied words stay inside it.

Both observers pin three background points and repeat one test on the three positions of each row, with other positions zero. Write the row as $`(a,b,c)`$ using bit values. On the nine unpinned background points let $Y$ be a sum on three singletons and three disjoint pairs with successive weights $`1,2,4,8,16,32`$. Use $`M=2^{200}`$ and quota $`M+63`$ on the respective scores

```math
Mbc+63a+Y,\qquad Ma+63bc+Y .
```

Without background, both require the complete row. Both leaf answers are exact on all $`2^{15}`$ row subsets. Adjoining the twelve background positions preserves the seed there and changes the tests to $`bc`$ and $a$. The first observer then errs on 9,031 losses, the second on 15,783, with 8,250 joint errors by $`7^5-6^5-4^5+3^5`$.

For every assignment of observers to rows, delete $a$ in a row assigned to the first observer and $b$ in one assigned to the second. On comparing individual sparse rows with the common padded loser, all 160 designated word comparisons pass and all 160 opposite ones fail. Both answers accept the common loser in exactly the 30 assignments using both labels. This illustrates the common color step of (26).

## Reviews and primary sources

[CHECK on unweighted subsets](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-subsets/review.md) concerned only [the subset comparison](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md). [CHECK on independent orders](https://github.com/amcnamara/research-complexity/blob/413d196b21ff4d87d8f7d2c21715276d865a8b6b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-weighted/review.md) concerned [the separate prefix orders (9)–(11)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/comparison.md). [CHECK on induced graph counts](https://github.com/amcnamara/research-complexity/blob/ceff3e9797550b5f92041b549f4bcc5592a10ce5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-induced/review.md) covered [the simple graph comparison (18)–(19)](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/comparison.md). None of those verdicts covers (20), the new split or the physical application. The [previous triple argument](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/comparison.md) treated simple counts of sets of size at least two. Its obstruction for substituting total weight in the count bound motivates (2).

* [Kardeş v1, 30 November 2026, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7) specify the predicate and scale. [Cavalar, Kumar and Rossman v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6), also [Algorithmica](https://doi.org/10.1007/s00453-022-01000-3), compare polynomial images and a fair product mask. We use the earlier [positive transfer](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) for a fixed union and smaller constant density, [private rows](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background), [embedding](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) and [witness coloring](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md).
* [Stevens and de Zeeuw v4, 18 July 2017, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3), also [Bulletin of the London Mathematical Society](https://doi.org/10.1112/blms.12077), supplies the Cartesian incidence bound in (4). The two numerical hypotheses are verified [at (5)](split.md#controlling-the-bounded-degrees-on-an-adaptive-witness).
* [Suomela, Bulletin of the EATCS 115, 2015, §5.1](https://jukkasuomela.fi/doc/lbla.pdf#page=11) recalls the saturated endpoint cover for maximal fractional matchings in graphs. Here each request is capped by a common parameter times its original weight. The parameter fixes the total allocated mass when possible, and only the residual needs a cover. The proof works for arbitrary fixed edge size bounds and uses no algorithmic runtime claim.
* [Diakonikolas, Servedio, Tan and Wan, Theory of Computing 2014, Theorem 1.1](https://theoryofcomputing.org/articles/v010a002/v010a002.pdf#page=3), also [the preprint](https://arxiv.org/abs/0909.4727), give a decision tree whose typical restrictions are regular or close to constant. We require an exact one-sided comparison on a common pair for many slots, even at ties. [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7), also [Information Processing Letters](https://doi.org/10.1016/j.ipl.2005.09.008), enters only for implementability of (27) on the feature bits.

On 26 December 2026 the shared program, history, semantic and academic searches included nonnegative quadratic thresholds, polynomial threshold regularity, weighted induced counts, fractional matching, saturated covers, monotone weighted circuits and the polynomial seed. Local and DOI vectors were stale. The academic sources included S2AG CS v2 dated 10 November 2026, citing years from 2020 and abstracts from 2018, Crossref links from July 2026 and arXiv release 316 with updates through 25 December.

We checked references and samples of citations under the preprint and publication identifiers available. The regularity result exposed three CS citations, the weighted threshold journal record twelve and its conference counterpart one. The survey had no CS citations. None of these exposed CS references. The sunflower record showed 24 CS references and 24 CS citations. The incidence result had two mined Crossref citations, the seed five locally refreshed OpenAlex citations, neither with a CS match. Citation and edition coverage are incomplete. Priority and independent review remain open.
