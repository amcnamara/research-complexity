# What survives the change of labels?

**Candidate for the lift obligation.** The first bit can cost linear communication in vertex length even on paths of at most two edges with one legal answer. The partition matters. With every successor record on Alice's side and every predecessor record on Bob's, the full unary promise has deterministic cost $`\Theta(N/\log N)`$ for a common bit. If only Bob may send and Alice outputs, the cost rises to $`\Theta(N)`$. Mixed inputs remain free throughout.

| Evidence | Decision |
|---|---|
| [Cyclic product](partition.md), first published at `135468ef792083e013aca77b1e9478cd22faf3a1` | Local encoding of disjointness forces exactly $`n+1`$ bits on $`3n+1`$ vertex coordinates. Both colours have exponential matrix rank. |
| [Wire names and directions](wires.md) | A permutation block and the cyclic block coexist on a full promised product. The two one-way costs and common-bit cost are exact there. Affine closure gives the matching order for unary interaction, and a three-bit example breaks that inference at locality two. |
| [Legal supports and mass](rectangles.md) | On one unary product, vertex mass $`2^{n+1}`$ drops to two after merging. On the full promise at every fixed $K$, even merged real mass is $`2^{\Theta(m)}`$. At $`K\ge2`$ one varying truth-table entry per private bit suffices for an $`m-1`$ communication lower bound. |

**What to retain.** Keep the explicit lower bounds and the label counterexample. The first prediction about the fixed cut and colour rank survived, with disjointness as the witness. The reverse direction test was then recorded separately before checking the permutation product. No bound here requires reading every bit locally or spending superpolynomial time. No ordinary separator is required to preserve the partition. A separate test worth making is whether interactive cost can exceed linear in $m$ at fixed locality two with private wiring. It would have to beat the affine upper argument and the linear logarithm of the minimum signed mass. A large number of distinguishable predecessor columns alone cannot do this, by the joined example.

## Comparisons and priority

* The common-first-bit question already occurs in [Babichenko and Rubinstein, v2, 13 September 2016, Definition 4.3](https://arxiv.org/pdf/1608.06580v2#page=12). [Definition 4.5 and Corollaries 4.6 and 4.7](https://arxiv.org/pdf/1608.06580v2#page=14) give deterministic and randomized lower bounds in a model where each vertex has three indexed bits. The two players jointly encode every entry. That dependence on both inputs prevents simply regarding each party as the owner of one short unary map. Locators refer to v2. The [conference](https://doi.org/10.1145/3055399.3055407) and [journal](https://doi.org/10.1016/j.geb.2020.07.005) editions were tracked separately, without assuming identical proofs or numbering.
* [Göös, Kamath, Robere and Sokolov, ITCS 2019, Remark 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=12) and the [checked repository comparison](https://github.com/amcnamara/research-complexity/blob/0907c77504439d80291de3e4d25020154f0e0651/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven/review.md) motivate the signed transcript expansion. Their original label requirements are distinguished in [the support argument](rectangles.md). The elementary disjointness bound is standard, for example in [the communication notes, disjointness example](https://www.comp.nus.edu.sg/~scarlett/CS5275_notes/11-CommComplex.pdf#page=13). All costs used here are derived directly.
* [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) distinguish permissive from exact search. [Lee, 16 December 2026 manuscript, Theorem 4.1](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a unary central upper bound using 2-SAT and a locality-two search reduction. I read the latter statement in the local PDF index. Neither central bound supplies a message bound at this cut. No reliance on either preprint or on the validity of the cited lifting proofs is needed.
* The program and history searches included labelled rectangles, communication, End-of-Line and Sim-EoaL. I checked the public semantic results, the academic graph, and source statements. The history shard and some vectors reported staleness. The local S2AG CS slice is dated 10 November 2026, Crossref links July 2026 and arXiv changes through 25 December 2026. One broad abstract scan exhausted its temporary-storage limit. Narrower title and citation searches ran. For the 2016 preprint the slice found six incoming S2AG records and no outgoing ones, with four incoming and seven outgoing Crossref matches under linked identifiers. The journal DOI and Lee's version DOI had no matched primary record in that citation lookup. These gaps and later editions leave priority open. No independent replication is claimed.

## Replay and verification boundary

From the repository root run the following commands.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition
python3 -B "$d/check.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit 1
  for f in Cycle Wires Affine Binary
  do
    "$HOME/.elan/bin/lean" -t 0 -j 2 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

[The finite check](check.py) serializes and decodes both halves before testing mutuality. In both orientations it checks 168 unary pairs through $n=3$ on 135,296 vertices in aggregate, and 2,728 binary-table pairs through $n=5$ on 299,584 vertices. It checks both ranks modulo two, 372 three-column pairs and the nonlinear boundary. The three joined products test 238, 1,280 and 8,664 pairs respectively using all possible tails after validating the constant output coordinates. On the three-column example it exhausts the nonempty rectangles for the two smallest widths.

| Rows | Only free cells | Common vertex on promised cells | Common colour only | Both colours required |
|---|---|---|---|---|
| 4 | 6 | 46 | 8 | 45 |
| 8 | 30 | 542 | 88 | 1,125 |

Lean 4.19.0 checked 14 printed declarations in [Cycle](Cycle.lean), [Wires](Wires.lean), [Affine](Affine.lean) and [Binary](Binary.lean). They use only `propext` and `Quot.sound` or a subset, with `Classical.choice` also used by `BitPartition.others`. The files cover the original unary graph, complementary transcript injection under explicit hypotheses, the permutation tail equations, the affine extra source, and both compact orientations. The flipped unary case, mixing the two blocks, matrix and mass arguments, bit accounting and the step from the printed format to the abstract maps are hand proofs. The replay is evidence about these synthetic families alone.
