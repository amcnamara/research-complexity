# Verification and attribution for induced triple counts

## Replay

From the repository root, without Python optimization, run

```sh
set -e
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples
python3 -B "$d/replay.py"
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[The Lean replay](replay.py) checks the local [Colors.lean](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/Colors.lean) bytes against the linked Git revision and compiles in a temporary directory using the repository toolchain in `lean/`. It uses `--trust=0 -t0 -DwarningAsError=true`. On Lean 4.19.0 the ten new `#print axioms` reports and three imported reports contained only subsets of `propext`, `Classical.choice` and `Quot.sound`.

## What the formal proof covers

* [Link.lean](Link.lean) proves `CoreCounts.link_size`, `link_count`, `link_degree` and `diffuse`. Removing the core from every edge through it gives the correct size and background count. The degree at an outside point is the number of edges through the extended core. Thus (5) and failure of that inequality on every one-point extension imply the degree bound before (6). At core size $`r-1`$ the premise on extensions follows by hand from simplicity and $`M_i\gt L_0\ge D^r`$.
* [Cores.lean](Cores.lean) prints `pay`, `missed`, `level`, `follow` and `keep` in the same namespace. List each edge once. `Trace` records removals, the count inequalities in (7), and (9) at the singletons. A group step uses the link count from `link_count`. For local slots set `tested` to `True` and impose (12). The terminal alternative allows either count domination or zero witness count when the hole is active. A retained core pays its link count. A missed core leaves all witness edges in the residual. The induction uses these implications at the first applicable step.
* For the `test` premise of `follow`, read the singleton list until a level is below the quota or a retained earlier singleton hits the background. A later singleton hole is preceded by such a hit under the local test. If the first singleton is the hole and the quota is at most its level, use the direct force alternative in `good` by (8) or the fixed edges. For a reserved slot set `tested` to `False`. Use (10) and exclude the original off-vertex pass by (21). Then `level` and `keep` need no pair or terminal exclusions for this slot.
* [Join.lean](Join.lean) proves `CoreCounts.compare`. On the successful sample, use the retained rows, the common background, one hole per row and observer, and the loser for each assignment. Use the full list of Boolean answer vectors as colors, and pad with empty families at quotas zero and one for constant slots. The `good` hypothesis comes from the alternatives above. Invoking `WitnessColor.simultaneous` gives a common winner and loser and equal controls. Here the controls are zero on the whole selected interval and its subsets by (19).

This is partial formal coverage. The load and incidence estimates, sampling and concentration, positive transfer, existence of the private rows with their hits, and passage to the physical seed are hand arguments. The [existing score induction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Extract.lean) addresses the low-leaf erasure. No formal claim here assumes that an independent review of another ticket covers these steps.

## Testing the core rules

[The audit](audit.py) counts exact finite outcomes. The small examples test implications and model distinctions. They make no assertion about a particular length on the asymptotic schedule.

For eight triples and a retained center, enumerate product backgrounds of density one half on the remaining vertices. The zero count frequencies for a shared second point, disjoint pairs, and a retained shared pair are respectively

```math
257/512,\qquad 6561/65536,\qquad 1/256.
```

`dependencies` compares all three histograms to the laws in [the shared-pair calculation](links.md).

For a test of the order of removals, take 32 triples through $`\{0,1\}`$ with third points from 2 to 33, and another 32 through $p$ with disjoint pairs on positions 35 through 98. Use $`D=2`$ and a miniature stopping cutoff of eight edges. Take the pair first and then $p$. Put $`E=\{0,1,2,3\}`$, $`R'=\{2,3,35,36,37,38\}`$, delete zero and test quota two. Both steps have two completed link edges and meet the deterministic count comparisons.

* For $`p=1`$ all edges contain $p$. Retaining $p$ pays the full quota even after the pair is lost.
* For $`p=34`$ the residual at the singleton still has no edges off $p$, but the **original** family has 32 of them and the witness contains two. The new count is zero. With $`T\ge2`$ the original family gives no protection in (10), and the pair collision violates (12). Using the residual alone in (10) and (11) would incorrectly certify this deletion.

`miniature` enumerates all 1,024 simple families of triples on five points and checks the load bound and charging inequality on all subsets. To exercise the deterministic proof at this size, while more than one edge remains take a maximum-codegree pair at the first step and a maximum-degree singleton at every later step. Test all witnesses, backgrounds, holes in the witness outside the background and positive quotas through the witness count. Impose the weak link comparisons at every step, using the actual completed link count as each singleton level.

| Sufficient conditions or omission | Quota trials |
|---|---:|
| Local conditions including terminal check, all passed | 82,612 |
| Reserved first singleton, all passed | 37,023 |
| Drops after omitting only the pair condition from the local tests | 62,014 |
| Drops after omitting only the direct force at the first singleton | 8,972 |
| Drops after omitting only the previous hit at later singletons | 4 |

The first two sets of trials can overlap. At a local terminal the code permits count domination by the background or an inactive hole. A reserved test requires an undeleted first singleton, a sufficient level and a count below quota on original edges avoiding it. The small choices of steps and levels test `Trace` independently of how frequently the sampling estimates supply it.

## Actual high words on the full cube

`cube` evaluates the image seed with $`m=13,k=4,c=2`$ on all 8,192 words. There are 78 minimal winners and 247 maximal losers. Take two children and one fresh leaf with disjoint pairs of fixed ones. Each leaf always scores one, giving constant root score two.

First repeat the [one-image construction](result.md#two-controls-on-the-same-seed-leaves) for the image $`\{1,2,3,4\}`$. Test all four induced triples at quota four, with every free slot taking that same bit. Each leaf and the root compute the conjunction of those four raw positions. The tree accepts all 512 inputs containing the prescribed image and misses 5,794 other winners of the seed. This control changes only the target being tested.

For the next two trees, at each free position $i$ use cyclic offsets from $i$. The first child tests at quota one all triples through $`i,i+1`$. The second tests at quota one the triples through $i$ using the six pairs of offsets $`(1,2),(3,4),\ldots,(11,12)`$. The fresh leaf uses their union with the one duplicate removed, at quota two. A second tree replaces each child slot at $i$ by the family of **all** triples through $i$ at quota one.

| Children | Extreme pairs ordering answers | Extreme pairs ordering all words | Root false positives | Root false negatives |
|---|---:|---:|---:|---:|
| Shared pair and disjoint link | 16,835 | 10,242 | 192 | 1,639 |
| Two full stars | 11,518 | 0 | 805 | 0 |

The numbers of essential raw coordinates of the three actual answers in the first row are 12, 13 and 13 respectively. Each star answer has 13. For each leaf in the table, each of its 11 free slots can change the leaf answer along a raw cube edge where no other slot of that word changes.

The zero in the second row has a general proof. A full triple star at quota one returns the center bit on all words of size at least three and never exceeds that bit. Every raw position is unpinned in at least one child. If the supplied child words of a winner of size at least three were both dominated by those of a loser, the loser would contain the winner.

## Assigning different witnesses on the same sample

`private` uses the five quadratic triples and twelve background points in [the graph audit](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/audit.py) with $`m=65537,k=6,c=3`$. Regenerating all possible supports in this combined set by extending the $`27^3`$ ordered initial values with constant second differences gives exactly the five qualifying supports. Write $U$ for the union of the five disjoint triples and $R$ for the background. Both high leaves pin three points of $R$ to one. Each leaf repeats the same test at all three positions of a given row and uses constant zero elsewhere apart from the pins.

For a row $`(a,b,c)`$, the first test accepts any triple through $`b,c`$ completed by $a$ or one of the nine remaining background points. The second accepts a triple through $a$ completed by the pair $`b,c`$ or one of four disjoint pairs of those background points. Both use quota one. Every tested input and output word lies in $`U\cup R`$.

On the entire cube of $`2^{15}`$ subsets of $U$ each answer is exact. Adjoining $R$ to every input leaves the seed unchanged but reduces the first test to presence of $`b,c`$ and the second to presence of $a$. The answers make 9,031 and 15,783 errors respectively, of which 8,250 are common. Indeed each row has seven losing patterns, six avoiding the first test, four avoiding the second, and three avoiding both. Thus the simultaneous errors number $`7^5-6^5-4^5+3^5`$.

For each of the 32 assignments of one observer to each row, delete $a$ on rows assigned to the first and $b$ on rows assigned to the second. Compare the original individual row witnesses with this common padded loser. Exactly the 160 designated comparisons of supplied words pass and all 160 opposite ones fail. In the 30 assignments using both labels both answers accept the loser, as required by the common color argument. This tests the [one-observer issue](https://github.com/amcnamara/research-complexity/blob/09f0974dc32805148f897fe8172288dd7338ff2d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/one-observer.md) on explicit backgrounds.

## Earlier reviews and scope

[The subset review](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-subsets/review.md) confirmed the common **answer** comparison for [unweighted subset thresholds](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md) at `66e5a839b37631e1df797e034d21fffae1f71cb0`. It excluded the independent-order generalization and the physical application. [A separate review](https://github.com/amcnamara/research-complexity/blob/413d196b21ff4d87d8f7d2c21715276d865a8b6b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-weighted/review.md) confirmed [the separate-order comparison (9)–(11)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/comparison.md) at `82255e09f501b98cb4c4dfdb3afc3d96d7fcb624`. Neither review establishes the induced graph or triple comparison or the score application.

For example a quota of one on two disjoint triples violates the separate-order premise. In any order fill the triple containing the last of the six points. Replace that point by a point from the other triple. No prefix count decreases, yet the slot turns off. The load prefixes here enter only as an upper bound in (3).

## Sources and limits of the search

* [Kardeş v1, 30 November 2026, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7) supply the polynomial predicate and scale. [Cavalar, Kumar and Rossman v2, Definition 2.2 and Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=6), also [Algorithmica](https://doi.org/10.1007/s00453-022-01000-3), underlie the earlier [fixed union transfer](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md). We use the latter with constant density and a fixed number of images. We also use the [private row construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background), [affine embedding](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) and [color comparison](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md). The [graph argument](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/result.md) supplies the physical question and the previous incidence and peeling approach.
* [Stevens and de Zeeuw v4, 18 July 2017, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3), also [Bulletin of the London Mathematical Society](https://doi.org/10.1112/blms.12077), is the product incidence input to [estimate (2)](links.md#few-induced-edges-on-the-witness). We verify both numerical hypotheses there. The [graph source audit](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/checks.md#attribution-and-priority) records the related external formal statement. This replay does not import it.
* [Bshouty and Mazzawi v1, 3 January 2010, §1](https://arxiv.org/pdf/1001.0405v1#page=1), also [STACS 2010](https://doi.org/10.4230/LIPIcs.STACS.2010.2496), study recovery of a hidden hypergraph from the total weight it induces on queried vertex sets. [Abasi, Bshouty and Mazzawi v1, 13 February 2015, §1](https://arxiv.org/pdf/1502.04137v1#page=1), also [ALT 2015](https://doi.org/10.1007/978-3-319-24486-0_6) and [Theoretical Computer Science](https://doi.org/10.1016/j.tcs.2017.11.019), use edge detection, the quota-one case. Here all hypergraphs are fixed, the vertex set is the unknown input and only a specified Boolean function must be computed.
* [Warnke v2, 24 May 2019, Theorem 36](https://arxiv.org/pdf/1612.08561v2#page=25), also [Journal of Combinatorial Theory B](https://doi.org/10.1016/j.jctb.2019.05.003), gives an upper tail bound for induced weight under product sampling with size, degree and weight hypotheses. In (2) the witness may depend on the background before one affine relabelling, with arbitrary codegrees. The separate product estimate (6) is a lower tail after exposing heavy vertices.

On 26 December 2026 the shared program, semantic, history and academic searches included induced hyperedge counts, additive queries, edge detection, polynomial witnesses, high codegrees and product incidences. Local, artifact and DOI vectors were stale. The academic sources included S2AG CS v2 dated 10 November 2026, citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 with updates through 25 December.

We checked references and citations under preprint and publication identifiers where available. The additive query and weighted tail searches returned three and five CS citations respectively, the latter also two mined Crossref citations. The hidden hypergraph preprint returned no CS citations, the ALT record 14 and the journal DOI no CS match. These records exposed no CS references. The incidence result had two mined Crossref citations and no CS match. The seed had five locally refreshed OpenAlex citations and no CS match. Citation coverage and edition comparisons are incomplete. Priority remains open.
