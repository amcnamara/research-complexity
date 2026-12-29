# Checks and comparison for endpoint selection

## Scope of the finding

* [Full search](colour.md) has a one-call embedding on either fixed-colour side, with explicit locality and all-output decoding. The [first delivery](https://github.com/amcnamara/research-complexity/commit/2c3eedcd89ee6bc1d1bbae1a66b8715fe150a39f) contains that proof.
* [Coordinate reconstruction](selection.md) fails for every nonsingleton promised answer set in the sense that some deterministic completion defeats it. The three-bit example uses a single existential completion on all calls.
* [Adaptive observations](observations.md) identify the exact cost on a two-local family even when the decoder may test guesses. Asking for two jointly witnessed bits per digit removes that obstruction on this family. The lower bounds assume the question concerns an unchanged answer set and charge separate access to the hidden input. Both lower bounds have matching upper bounds without the questions, so the free observations have zero worst-case value in these models.

Each result is a candidate pending independent review. The proof obligation is [alternative](../../../../../../OBLIGATIONS.md). The predicted coordinate product and the competing deterministic-consistency explanation were recorded before comparisons. The product family was predicted after the three-bit test. The exact cover refinement followed recognition of the covering literature.

## Verification and replay

From the ticket directory run

```sh
python3 -B check.py --lean
```

[check.py](check.py) checks both embeddings over all 3,072 valid pairs of two-bit maps, including each possible separating coordinate. It verifies all three permuted tables of the three-bit control. For $`r=1,2,3,4`$ it inspects every vertex of all $3,9,27,81$ product instances. It checks the exact answer set, semantic support at most two per output, pairwise intersections, and maximum label frequencies $2,4,8,16$. The one-block tests also cover every Boolean function on the union of answers, all two-coordinate tables and all four patterns for a two-bit marker. These test the marker update independently of encoding the question. Direct finite covers give $`(C_0,C_1,C_2,C_3)=(1,2,3,5)`$. The script also checks all 81 omissions against the pinned eight-centre example below. These checks exercise the formulas on small inputs. They supply no asymptotic lower bound.

The same command loads the checkout's pinned Lean 4.19.0 from `lean/` with `--trust=0` and warnings as errors, using a temporary directory for the compiled [Colour.lean](Colour.lean). Its axiom report is in the [first proof](colour.md#verification). [Observations.lean](Observations.lean) imports those definitions. The following are its `#print axioms` results.

| Theorem | Coverage | Axioms |
|---|---|---|
| `common_iff` | Pairwise intersection iff a common deterministic Boolean rule exists | `propext`, `Classical.choice`, `Quot.sound` |
| `graph_source`, `digit_rule` | Source and fixed digits | `propext` |
| `graph_answers`, `graph_rule` | Exact graph answers and one simultaneous rule at every dimension | `propext`, `Classical.choice`, `Quot.sound` |
| `common_list` | Adaptive tree with side questions yields a hitting list of size at most $`(v+\ell)2^b`$ under a common rule | `propext`, `Quot.sound` |
| `cover_required` | A correct tree for this graph family yields an actual ternary cube cover of that size | `propext`, `Classical.choice`, `Quot.sound` |

The tree treats a positive check as immediate success and uses finite branching with path budgets. This loses nothing for $`\ell\ge1`$. Its correctness premise quantifies over deterministic replies for every function and input. The conversion to a cover is formal. The numerical volume bound, the sharper restriction to single printed bits, upper bounds, costs and locality, the printed observation construction and the coordinate-swap proof are by hand. No external theorem is imported into Lean.

## Covering cost

Kuang and Wang, [v1, 13 August 2026, Theorem 1.2](https://arxiv.org/pdf/2608.13252v1#page=2), report $`C_j\le 2(3/2)^j-1`$ and convergence of $`C_j/(3/2)^j`$ to a constant in $`(1.62227,2]`$. They identify the same covering quantity with total domination in a direct product of complete graphs. This EXTERNAL-PREPRINT supplies the optional quantitative upper estimate. The exact cost equivalences in terms of $`C_j`$ and the exponential lower estimate are independent of it.

The [earlier box formulation](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-array/square.md#costs-and-the-box-formulation) and [four-coordinate cover](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-residues/eight.md#cover-and-report) price hidden supplier labels and a common array decoder. Applied to the present endpoint family, their displayed eight omitted words are eight $B$ candidates hitting every index at $r=4$. The slicing bound $`C_{j+1}\ge\lceil3C_j/2\rceil`$ follows because each box meets two of three slices, so $`C_4=8`$. This reproduces the small covering threshold. The new comparison is with endpoint observations, negative membership checks and adaptive probes to a two-local printed layout.

## Prior scope and attribution

* Coordinate mixtures of words are classical. [Hollmann, van Lint, Linnartz and Tolhuizen, JCTA 1998, abstract](https://doi.org/10.1006/jcta.1997.2851) ask whether one possible parent can always be identified from a descendant. Here the family of possible parent sets consists of endpoint sets, the decoder may also see part of the input, and the product criterion concerns direct concatenation. No priority claim for the coordinate product or elementary intersection argument.
* In addition to [Liao, Sotiraki and Zampetakis](colour.md#what-follows-for-ppad), Lee [v1.0.0, 16 December 2026, Definition 2.2 and Theorem 4.1(1b), p. 10](https://zenodo.org/records/25293698/files/Main.pdf#page=10) reports a Karp reduction from arbitrary fan-in-two Exact-EOL to syntactic locality two with a solution bijection and a locality-one decoder. Taking this EXTERNAL-PREPRINT as a premise, the blue embedding gives PPAD-hardness for full selection even at locality two on that side. With the red embedding the bound here is eight. These locality bounds suffice. No optimality or preservation of the original first bit is needed. The reported formal verification in the external work was not rerun.
* The [concurrent labelled trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) addresses a Boolean circuit label on all exact answers. It preserves agreement for one question. This says nothing about using the same underlying answer across different questions. The [opening control](https://github.com/amcnamara/research-complexity/blob/04f901cd7ec5efd0e910b3712a7be1addae3f548/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-023248-startup.md) tests loss of colour by a search reduction. Our embeddings deliberately prescribe the colour, keeping the full suffix. Neither comparison is a premise of the observation bound.

Search on 29 December 2026 UTC included program and cumulative semantic searches for endpoint selectors, witness consistency, multivalued refinement and ternary cubes, academic title and identifier searches, citation checks and current primary sources. The local cumulative shard reported stale data. A broad End-of-Line bulk query ran out of DuckDB temporary space after partial hits. Targeted lookups and primary texts supplied the comparisons above. The local snapshots were S2AG CS v2 of 10 November 2026 with citing years since 2020, arXiv release 316 updated through 25 December, and July 2026 Crossref-to-arXiv links. The two arXiv IDs and their arXiv DOIs had no resolved S2AG links. The Zenodo DOI also gave no resolved references. The 1998 DOI had 25 local forward links and no local references. These searches leave editions and priority open.

**First missing implication.** A general separator can use all printed bits and can be queried on graphs other than relabellings. The next test is whether the allowed outputs of a uniform polynomial-time transformation can be confined to extensions of a supplied feasible prefix, even when paths outside the prefix cross its boundary. A construction must account for *all* new endpoints and the cost of producing the description. Without such an additional argument, a full-selector lower bound cannot be moved to the decision by the tested reductions.
