# Decision, checks and comparisons

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md).** The old dimension is $`m=M+1=\Theta(n)`$, with $M$ old edges. The enlarged dimension is $`d=m+h`$. Count $R$ as the sum of the number of reads beyond the first at each physical coordinate. A name read ten times costs nine. All deterministic schedules and maps may be chosen per instance. The scan sees one vertex, and must decide its membership among the encoded nonzero endpoints exactly, including on every inconsistent word.

## What changes when reads are charged?

| Assumptions at polynomial width | Reread result | Evidence |
|---|---|---|
| Fixed sequence, any polynomial padding, fixed forward and inverse caps $a,b$ | $`\Omega_{a,b}(m)`$ distinct coordinates must repeat. The minimum over encodings has order $m$. | [Repeated patterns and width](rereads.md#a-quantitative-transfer) |
| Prescribed encoding, memory $`s=\lfloor\log_2 w\rfloor`$ above a constant | $`\Theta_{a,b}(sG_s)`$ total repeats. $`G_s`$ covers essential supports on both layers by sets of at most $s$ labels. | [Two-sided characterization](supports.md) |
| Plain coordinates, permutations or literal copies, polynomial-time graph construction | At least $`M-2n-O(n\log\log n/\log n)`$. A constant-width schedule uses $`M-2n=\lceil n/2\rceil`$. | [Incidences](plain.md) and [copies](aliases.md) |
| Same names on the refined existence sequence | Best possible saving below $`M-2n`$ has order $`n/\log n`$ over polynomial-width families. | [Choice of graphs](plain.md#consequences-for-the-two-graph-constructions) and [schedule](plain.md#saving-repeats-by-keeping-short-cycles) |
| Quadratic padding even with common cap four and width $`n^c`$ for fixed $`c\gt0`$ | Examples have optimal costs of orders $n$, $`n^2/\log n`$ and $`n^2`$ respectively. The last is by existence. | [Helper examples](padding.md) |
| Repeating the same order on the existence graphs | $`\Omega_{a,b}(n/\log n)`$ full passes. Identity attains this order. | [Pass count](rereads.md#repeating-one-order) |
| Value-dependent next coordinate at identity | Zero repeats at width $`O(m)`$, even on the same graph. | [First disagreement](plain.md#changing-the-next-query-using-the-values) |

Costs are in the old vertex dimension unless indicated. Plain zero padding lets $d$ grow much faster than $m$ while retaining a scan with $`O(m)`$ repeats, excluding a uniform lower bound linear in $d$. Worst-case order $d$ is possible at each polynomial padding scale if the constant locality bound may depend on the polynomial degree. At fixed caps the two rewritten proposals cost $`O_{a,b}(d\log d)`$ bits including wiring. Source, colour and all components are preserved. There is no time lower bound here for computing a promised colour from a description. In this family it is always blue.

## Exposure and logical dependencies

I authored the earlier [conjugation](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/conjugacy.md), [overlap](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md), [padding](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md) and [relative-error](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors/errors.md) records. This is a continuation. I had seen the two-order suggestion and copying challenge in the assignment. Before new comparisons I recorded a prediction of linear rereads, seeking to pin the arguments of all repeated rows once globally, with a separate charge of order $`n\log(w+1)/B_0`$ for the decoder cuts. The competing possibility was that one flag repeated at many cuts could act as a separator everywhere.

On rechecking the exact product lemma, recording the joint values of all cross-block names once gave the shorter argument (1). It uses the exact [marked product bound](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads). No step imports the relative-error conclusion for an oblivious sequence with repeats. The direct plain-coordinate incidence argument is independent of that product bound. The general cover characterization uses (1) to pay for the original dimension in (8).

I separately predicted the chord count, then the high-multiplicity deletion, the short-cycle saving and the random matching refinement before their respective arguments. The critical replacement for a prefix test was to colour whole blocks and require physical consistency in each colour swap. I next recorded the prediction for arbitrary copy multiplicities before testing the revised link count. The projection approach began with an all-pairs parity example. I predicted an essential-support cover for every encoding before testing pivotal variables and proving the converse by loading candidate labels. The exposure history and these comparisons give no independent review credit.

## Replay

Run from the repository root.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads
python3 -B "$p/checks.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Replay Interval
  do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$p/$name.lean" || exit 1
  done
)
for f in rereads plain supports padding aliases checks
do
  node graph/github_math.cjs "$p/$f.md" || exit 1
done
node --test graph/test_markdown_math.cjs
```

[checks.py](checks.py) needs only the Python standard library. It uses zero-based vertices and the low bit for colour. Edges alternate diagonal and shifted pairs on the cycle. The small chords have shift two, chosen to test the logic. Bounds on girth or expansion for large graphs are proved separately.

### Plain-label checks

The exact set is generated by symmetric difference of the two whole layers followed by deletion of zero. For every word in each cube, compare the cycle schedule and the adaptive scan against that set. Check the query list of every adaptive path. Counts of states refer to the actual cycle implementation with the closing comparison folded into its last read.

| Labels per shore | Bits | Answers | Repeats in cycle scan | Peak states | Different adaptive orders | Largest spurious count dropping shared values |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 11 | 2 | 48 | 6 | 4 |
| 4 | 11 | 27 | 2 | 48 | 7 | 14 |
| 5 | 14 | 59 | 3 | 58 | 9 | 60 |
| 6 | 16 | 123 | 3 | 58 | 11 | 120 |

For every uniform time-block size from one to the full schedule length, with a possible shorter final block, the code constructs every tagged product and checks its union exactly. The last column gives the maximum number of distinct false positives for the same grouping when only boundary states are kept. It shows why forgetting the shared names is unsafe. The incidence check also inserts an additional read of one particular chord after **every** query. It checks (3) and exhausts the local block colourings at each vertex counted by $X$, testing the separation probability.

On a separate 18-bit cube with six labels per shore and two literal copies of one chord, the program retains two disjoint four-cycles connected by a tree after contraction. This particular order has at most two retained edges live between vertices. All $`2^{18}`$ words give the predicted decision with 123 answers and just two rereads, one fewer than the number of chords.

### Helper checks

All four tests use four labels per shore and six helpers. Compute essential supports directly by flips on each layer. For these eight labels enumerate bags of capacity six to obtain a smallest cover. Use diagonal representatives for both shores, loading the prescribed bag even when its last positions are unused. This tests the construction at small bag capacity, without using the asymptotic estimates to certify finite optima.

| Helper type | Bags | Rereads in this schedule | Accepted | Inconsistent completions of valid old words rejected | Contiguous intervals checked |
|---|---:|---:|---:|---:|---:|
| Six copies of one raw bit | 2 | 12 | 27 | 1701 | 435 |
| Every pair of diagonal bits | 3 | 18 | 27 | 1701 | 630 |
| Diagonal triples with two repetitions | 4 | 24 | 27 | 1701 | 861 |
| XORs and controlled XORs | 3 | 18 | 27 | 1701 | 630 |

For each case check the involution, colour, and exact decision on every one of $`2^{17}`$ inputs. The count $`1701=27(2^6-1)`$ concerns only corrupt helpers above correct original answers. For every nonempty contiguous time interval verify (7) by comparing records on all accepted words, including the original colour among determining coordinates. The mixed case tests a row where two named edges cancel on exactly one shore.

[Replay.lean](Replay.lean) and [Interval.lean](Interval.lean) prove the block transition and interval replacement implications, with finite cardinality bounds. Their hypotheses and axiom reports are in the [first proof](rereads.md#formal-coverage) and [cover proof](supports.md#formal-scope). The graph counting, local range estimate, upper schedules and asymptotics are hand arguments. The finite tests check instances and do not certify the limits.

## Comparisons and priority

* **Repeated tests.** [Sieling, TR95-002, 3 January 1995, introductory definition of branching programs with repeated tests](https://eccc.weizmann.ac.il/report/1995/002/download/#page=5) bounds the number of distinct variables retested on a path, allowing different choices on different paths. See the [journal record](https://doi.org/10.1006/jcss.1996.0050) and [Sofronova and Sokolov, CCC 2021, Definition 5 and Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.17/LIPIcs.CCC.2021.17.pdf#page=5) for the syntactic and semantic distinction and an unsatisfied-clause search bound. [Jukna, TCS 2008, abstract](https://doi.org/10.1016/j.tcs.2008.09.012) already gets a linear replication threshold for functions of expanders. The author's [book draft, Section 16.6, Theorem 16.28 and Corollary 16.29](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=473) gives an exponential size bound at small linear replication and near-one-pass time for a parity-restricted quadratic graph function. Linear replication thresholds in general are established precedent. Here the replicated objects are bits of a vertex, all paths use one schedule, and $R$ charges every repeated slot. Our own adaptive control rules out the analogous replication lower bound on this function with path-dependent queries at identity.
* **Segmentation.** [Krause, RAIRO 1992, Lemma 4.3 and proof](https://www.numdam.org/item/ITA_1992__26_6_507_0.pdf#page=15) covers by rectangles using states at segment boundaries in an oblivious program. The same cut-and-paste principle underlies (1). We include a code for the joint values shared across parts, then apply an earlier lower bound for products on parts with restricted numbers of decoder names. [Razgon, 10 October 2015, v1, Section 2](https://arxiv.org/pdf/1510.02951v1#page=4) explicitly distinguishes repetitions of one permutation from arbitrary common orders in the bounded-read setting. See the [published version](https://doi.org/10.1007/s00224-016-9714-0). Our two full orders may differ, and (2) also allows a very long sequence concentrated on a few coordinates.
* **Charging local groups.** [Hong and Kung, STOC 1981, Theorem 3.1 and Lemma 3.1](https://perso.ens-lyon.fr/loris.marchal/docs-data-aware/hong_kung_red_blue_pebble_game_STOC81.pdf#page=3) extract a bounded partition of a prescribed computation graph by splitting at memory transfers. [Ullman and Ullman, Some Pairs Problems, Section 1 and Corollary 3.9](https://arxiv.org/pdf/1602.01443v1#page=1) study capacity-limited groups that must bring together all the inputs for each assigned output. [Afrati et al., v1, 16 July 2015, pages 3 and 8](https://arxiv.org/pdf/1507.04461v1#page=3) discuss the all-pairs grouping requirement and communication costs. These give precedents for chunking and replication. Here no scan is required to evaluate a specified computation graph or individually produce outputs. It returns one membership bit. The step needing proof is that **every** exact scan induces bounded groups of essential labels at the stated cost. Equations (6) and (7), followed by absorption of the original length via (1), do this. The all-pairs example uses elementary counts and the same grouping idea.
* **Graphs.** [Alon, Hoory and Linial, 2002, Theorem 1 and proof](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2) give the irregular Moore argument. [Krivelevich, v2, 3 May 2017, Proposition 1](https://arxiv.org/pdf/1704.00465v2#page=2) uses small-set counting in a random graph. The [earlier graph construction](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) already specialized these methods to our degrees and cycle plus matching. The changes here are the variable loss estimate, the incidence bound with time blocks, and a schedule retaining many short cycles. The [single-copy comparison](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-single-copy/lower.md) in this program concerns multiplicities of source bits in a printed description. A printed occurrence does not specify the number of times an execution will read a vertex coordinate.

I checked scoped results, Git history and index matches for rereads, repeated reads, oblivious branching programs, replication number, partitions and essential inputs. The public search used lexical and semantic retrieval, with stale vectors on some collections. Historical text coverage was stale. I searched the academic graph for branching programs, repeated tests, ordered diagrams, graph widths and related titles. The local snapshot reported S2AG CS v2 dated 10 November 2026, arXiv 316 with changes through 25 December 2026 and Crossref to arXiv links through July 2026. The old CS reference lists in particular were often empty.

I checked both reference directions where indexed under the DOI records above, including the [Moore bound](https://doi.org/10.1007/s003730200002), [local sparsity](https://doi.org/10.1137/17M1128721), [pebble game](https://doi.org/10.1145/800076.802486), [Some Pairs](https://doi.org/10.1145/2926534.2926543), [assignment problem](https://doi.org/10.1145/2987376), [bounded repetitions](https://doi.org/10.4230/LIPIcs.CCC.2021.17) and [Savický and Žák](https://doi.org/10.1016/S0304-3975(96)00183-1). I also checked the associated arXiv records 1510.02951, 1602.01443, 1507.04461 and 1704.00465, the follow-up 2201.02173, and Krause's [conference identifier](https://doi.org/10.1007/BFb0029633) and title match. I used the indicated report or preprint locators, without claiming that all numbering or content agrees across editions. For Some Pairs the arXiv listing gives 3 February 2016 and the displayed PDF carries a later date. For Jukna the numbered locator refers to the draft. The published records and the preprint leads are comparisons. The proofs use no unverified external hardness or separation assumption. Priority remains open.

**Next decision.** At fixed small locality, can a nonlinear bijection with linear padding improve the leading repeat coefficient below the plain value? The copy result (9) rules this out with visible edges and only sublinearly many reread noncopy auxiliaries. The general cover characterization determines order, leaving that coefficient open. A separate review could challenge the conversion to interval projections and the cost of links at vertices adjacent to discarded edges. The unrestricted separator obligation stays open.
