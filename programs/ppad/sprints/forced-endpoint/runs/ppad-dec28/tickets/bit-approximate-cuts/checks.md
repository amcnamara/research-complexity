# Evidence for the two-cut approximation bound

[Proof](proof.md) · [Matrix estimate](overlap.md) · [Finite checks](check.py)

## Exposure and prediction

I wrote the earlier [selector construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md), [capped cancellation estimate](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md) and [exact restriction](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md). I knew the permutation-block approach of Blaschke and the unbalancing work discussed in the [exact comparison](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/checks.md#comparisons-and-dependencies), including Alon, Kumar and Volk and Ball. This is a further derivation with full exposure to those candidates.

Before the new comparison I recorded a prediction that the total rank would stay exponential in centre treewidth for two balanced cuts at total variation error $`1/10`$. The proposed test was to choose common pairs in typical phase and selector strata, marginalize all other free coordinates, and estimate diagonal overlap of the final sum. The main risks were the tiny probability of an exact path witness, incompatible selector successes across cuts and very large signed entries on illegal words. I then recorded the opposite-mask observation and a determinant argument before comparing the latter with earlier proofs.

The [tests in the proof](proof.md#attempts-to-evade-the-test) show why the old exact restriction or the old cap alone can be ineffective. The new comparison averages the full stratum masses. Its rank cost has a separate discount for each fixed physical cut. The proof also obtains a tradeoff between the ranks by allowing an asymmetric choice of orientations. These are candidate contributions. This work has no independent review verdict.

## Primary comparisons

* [Fan and Hoffman, National Bureau of Standards Report 2246, Theorem 1.3, equation (1.5)](https://doi.org/10.6028/NBS.RPT.2246) gives the normalized diagonal bound used in (2), up to transpose. The [1954 Bureau publication list](https://www.govinfo.gov/content/pkg/GOVPUB-C13-05e17711bdfd867ce743bd03acc52e4c/pdf/GOVPUB-C13-05e17711bdfd867ce743bd03acc52e4c.pdf#page=10) also places the work in Applied Mathematics Series 39, pages 117–130. I used the report for the statement. [Awerbuch and Kleinberg, STOC 2004, Proposition 2.2](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4) give the maximum determinant argument for a spanning compact set. The formal proof specializes the exchange to a finite list in coordinates of its span.
* [Blaschke, working manuscript v2, 4 November 2026](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/README.md), Section 10, [one block and approximation on permutation blocks](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/paper/sec-signed.tex#L91-L155), already compares the diagonal overlap with rank and absolute mass and then sums by Cauchy–Schwarz. It even handles negative entries in a normalized output. Its blocks are disjoint sets of cells with equal target atom size. Here we sum fibres first, obtaining different atom sizes in different strata. The main task is to give the same comparison matrix low enough rank **from both unrelated cuts** if their total cost is small. The [several-tree support bound](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/paper/sec-signed.tex#L380-L414) in that manuscript assumes exact spanning-tree support and access to the underlying variable trees. We use only the two given splits on selector labels.
* [Alon, Kumar and Volk, v3, Proposition 2.4](https://arxiv.org/pdf/1708.02037v3#page=9) ([Combinatorica](https://doi.org/10.1007/s00493-019-4009-0)) give relative rank rules for disjoint products and sums. The [parent factorization](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/routing.md#the-competing-terms) counts the dimensions for each cut explicitly. Here the retained variables and matrix dimensions can change with the selector and phase pattern. Only the input ranks are fixed. The present two-cut proof is elementary and requires no plank theorem.
* [Marosi, December 2026 working manuscript, different variable trees](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) uses marked cuts in a model with bounded log interactions. Its signed comparison carries a sum of norms. There are hard zeros in the selector law and no bound on any such sum here. See also the [earlier comparisons](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/checks.md#baseline-prediction-and-prior-work). For the circuit upper bound only, the [priced construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#a-priced-representation) uses [Korhonen, v3, Theorem 1.1](https://arxiv.org/pdf/2104.07463v3#page=3) ([published](https://doi.org/10.1137/22M147551X)) for finding bags. Neither the lower bound nor the existence of a balanced one-cut upper bound needs an algorithm to find a decomposition.

I searched the program records, historical and public indexes with literal and semantic queries including signed approximate partition rank, permutation blocks, affinity, vtrees and diagonal rank. I used the offline academic graph and external web search, checked primary statements, and traced both reference and citation directions for `arxiv:1708.02037` and its journal DOI, the Fan–Hoffman report DOI and the [repository preprint DOI](https://doi.org/10.5281/zenodo.23934515). The published unbalancing identifier resolved to different coverage from the preprint. The latter two DOI probes had no local corpus matches. The local history warned of staleness. The academic collections include S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with dated updates through 25 December and July 2026 Crossref to arXiv links. Older citations, publication versions and recent manuscript revisions may be missing. I did not verify the reprinted edition of the Bureau report separately. **Priority remains open.**

## Replay

From the repository root with Python 3, pinned Lean 4.19.0 and the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts
python3 -B "$base/check.py"
(
  cd lean || exit 1
  dir="../$base"
  build=$(mktemp -d) || exit 1
  trap 'if test -f "$build/Overlap.olean"; then unlink "$build/Overlap.olean"; fi; rmdir "$build"' EXIT
  export LEAN_PATH="$build:$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --root="$dir" --trust=0 -j2 -DwarningAsError=true \
    -o "$build/Overlap.olean" "$dir/Overlap.lean" &&
  ~/.elan/bin/lean --root="$dir" --trust=0 -j2 -DwarningAsError=true "$dir/TwoCuts.lean"
)
node graph/github_math.cjs "$base"/*.md
node --test graph/test_markdown_math.cjs
```

[Overlap.lean](Overlap.lean) checks the [five matrix and aggregation results](overlap.md#formal-coverage). [TwoCuts.lean](TwoCuts.lean) adds the following checks.

| Declaration in `TwoCuts` | Conclusion | Axioms listed |
|---|---|---|
| `common` | Three masks witnessing both splits contain an opposite pair | None |
| `majority` | Both rounded half-count inequalities in (5) | `propext`, `Classical.choice`, `Quot.sound` |
| `allocate` | Simultaneous feasibility of the two integer budgets, including the cost of opposing pairs | `propext`, `Quot.sound` |
| `moment` | Exact sum of rounded powers over all Boolean functions on the matching | `propext`, `Classical.choice`, `Quot.sound` |
| `aggregate` | Overlap estimate from per-stratum rank inequalities, total absolute mass one and two bounds on summed coefficients | `propext`, `Classical.choice`, `Quot.sound` |

For `aggregate` take the exceptional bin to be a one-by-one matrix with target mass $`\eta`$, constant bound $`b_y=\eta`$ and both coefficients zero. In enabled strata set $`b_y=0`$ and $`w_{jy}=p_y2^{-\lceil H_j(y)/2\rceil}`$. Then (4)–(6) give its price hypothesis and `moment` yields the common coefficient bound $`\alpha\psi_s`$. The output of `aggregate` bounds the projected overlap squared by $`\eta+\alpha\psi_s R`$, as needed for (9). For (8) with its minimum, use `Overlap.combine` with the stronger hand bound (7).

These are component checks. The printed label characterization, graph and cut choices, passage to matrices, input rank decompositions, mass and coefficient hypotheses, probability estimates, final inequalities and gate interpretation still have hand steps. The [earlier formal factorization](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/Routing.lean) is relevant to (6). It was not imported into the new modules.

## Finite tests

The [Python replay](check.py) uses exact integers and rationals. Its word tables implement the [parent endpoint description](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps). The [parent tests](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/checks.md#replay) separately exercise the map tables. The small rank calculation uses rational column elimination as in the [earlier path tests](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/check.py).

| Test | Observed result |
|---|---|
| Three by three matrices with entries from $`\{-1,0,1\}`$ | All 19,683 passed (2) and (1) with two choices of credit cap, including zero columns. |
| Three-centre path, all phases and selectors | All 9,792 ordered cut pairs up to side reversal on nonconstant bits passed the crossing counts and majority test. All 33,282 budget pairs gave the requested physical imbalances. |
| Four-cycle, both colours and source conventions | The exact law, removal of the old witness, deletion of the all-zero selector and $`1/10`$ illegal noise gave 16 laws. With cancelling terms of magnitude $`2^{120}`$ the ranks, projected overlap and summed estimates passed. Eight bins were empty and four had positive off-diagonal mass. |
| Four-cycle, opposite constant offsets | Direct recombination counted 1,024 and 2,384 illegal hybrids on the two cuts. Every one attained the old cap even though the final error vanished. |
| Fair selectors on matchings | From size two through 256, the exact averages satisfy $`\psi_s=\psi_{s-1}-\psi_{s-2}/8`$ with initial values $`1,3/4`$. The quantile bound passes with complementary hits, including 18 of 256 patterns with a count at most one at size eight. |

**Next decision.** The two-mask proof breaks for three coordinates. For instance masks $`000,110,101`$ vary in every coordinate and contain no opposite pair. Test whether representative pairs from distinct groups can still give simultaneous imbalance proportional to the smallest split count for more cuts under approximation. Any extension needs to pay for all partitions allowed to the representation. A further, separate implication would be needed to turn the label bound into a forced-colour bound.
