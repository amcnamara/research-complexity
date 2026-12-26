# Evidence and comparison for disjoint rows

[Result and unresolved DAG step](proof.md) · [One-rectangle lemma and failed extension](fibers.md)

## Replay

Run from the checkout root.

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes
python3 -B "$d/check.py"
for name in Mixed Selectors Boundary Projection Join
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

**Formal scope.** All five files use `Std` only in the pinned Lean 4.19.0 toolchain. The displayed flags passed. The table groups the `#print axioms` output. Here “all three” means `propext`, `Classical.choice` and `Quot.sound`.

| File | None | All three | Other |
|---|---|---|---|
| [Mixed](Mixed.lean) | `cleared` | `forcePass`, `forceSound`, `mixed` | — |
| [Selectors](Selectors.lean) | `branches`, `portOrder` | `total`, `accepts` | `rejects` uses `Quot.sound` |
| [Boundary](Boundary.lean) | `positive`, `portOrder` | `total`, `accepts`, `witness` | `rejects` uses `Quot.sound` |
| [Projection](Projection.lean) | `copyInc`, `increasing` | `necessary`, `preserves` | `recovers` uses `propext` and `Quot.sound` |
| [Join](Join.lean) | — | `identifies`, `rises`, `left`, `right` | — |

The mask theorem assumes the covering family and total monotonicity. The two selector files prove full-cube semantics and witness properties from a color collision hypothesis or the always-hit condition in `Model.hits`. Pigeonhole counting and the odd charge sum give the respective hypotheses. A supported exact orientation in a full row without a double is unique. A full row with a double accepts outright. Thus the semantic existential tests agree with the stated positive computations even away from the test inputs. The projection lemma treats arbitrary monotone encoders and decoders. Its converse assumes the projection, both endpoint values of the old guard and a copy of each old variable for input recovery. Join checks the truth conditions given ordered branches and the restriction witnesses.

**Hand proof scope.** The equations on ordered gates, counts and depth, existence and cost of covers, adaptive two-target lower bound, graph existence and coloring, signed and Fourier estimates, linear maps, amplification, threshold counts, the changed sparse-seed budget, essentiality, rectangle arguments and [address variant](fibers.md) are hand arguments. No end-to-end lower bound is formalized here. The external sparse matching input is used only for the power separation in [the transfer](transfer.md) and its combination with the depth bound. The earlier [pair review](../neg-check-pairs/review.md) at `9d546129ebf3c11539b34d0194ca490a6ce52d2f` assessed the paired source at its pin. It does not review any new claim here.

## Finite controls

[check.py](check.py) uses standard-library integer arithmetic and exact fractions. All assertions passed.

* It tests 1,907,968 word, target and cutoff combinations. The row lists are $`(2,2),(1,3),(1,1,2)`$. The 257 simultaneous target bits represent all principal upsets on eight bits and the zero function. For $f$ it uses $`A=f\land G`$ and $`B=f\lor G`$. Every partial deletion is checked separately for soundness. It tests the skipped-row conditions, covering, and equality for the complete family. It does not enumerate all monotone functions or test optimal family sizes.
* For widths $`(1,2,3)`$ and $`d=1,2`$ it enumerates 216 incident pairs. At fixed lower input it checks each used row's largest probability of an oriented completion. At fixed upper input it checks every simultaneous choice of an erased column per used row.
* On two rows of widths two, three and four it exhausts 69,888 words for repeated labels, checking the guard, the diagonal, every upward edge of the decoder and realization of every original coordinate edge by each port carrying that label.
* A one-edge parity test with opposite endpoint charges uses four data bits and one row with two two-column groups. Its table uses only the XOR of the extra strings. On 4,096 words it checks monotonicity and essentiality. It checks every compatible orientation and selector and the all-zero tag coupling in the two-address toy case. The special case tests the logic of the coupling only.
* The color test computes every one-coordinate deletion marginal for three, four and five positions. The shifted linear rank check uses all nonzero characters at table lengths one through six with $`h=6L`$.
* On a six-cycle it checks the violation-weighted character expansion against direct evaluation at each vertex and all strings, and the second moment identity for every overlap set. This cycle lacks the large-cut hypothesis. A version with twelve parallel copies per edge has all proper nonempty boundaries of size at least 24. It checks the Fourier support and squared coefficient bound there without enumerating the entire input cube.

## Comparisons and status

* The prior [pure mask construction](../neg-share-eliminate/masks.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` and the [paired calculation](../neg-sign-pairs/proof.md) at `77c773cf3b3473c8a9b6161e58d933cd1cc54521` use a single direction at a time. Here the threshold for grouping varies by row and the lower test permits unrestricted positive adaptive calls to both branches. The [pair first-drop comparison](../neg-sign-pairs/calls.md) at `544c9f0d8f6b05f3f2542536c04be9aace81605b` is a direct antecedent of that argument.
* [Raz and McKenzie](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/RazMcKenzie_1999_focs.pdf#page=1) study monotone depth hierarchy. Large positive depth can coexist with polynomial positive size. The new restriction tested here is one NOT directly over disjoint two-port clauses, on a total increasing output with a linear, logarithmic-depth source. [Jukna, §9.9](https://web.vu.lt/mif/s.jukna/boolean/Chapter9.pdf#page=29) discusses hard partial pairs separable using one complemented threshold. A separator on just the test inputs would leave total correctness unproved.
* [Garg, Göös, Kamath and Sokolov, `2, 4 and 5](https://www.theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3) give the DAG perspective. [De Rezende and Vinyals, Theorem 11 and Lemma 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.html) use product Index inputs. The [tag example](fibers.md#a-sparse-set-of-edges-that-cannot-be-discarded-by-small-vertex-sets) shows why a change of the error sets would require an additional argument here.
* The [signed Index comparison](https://github.com/amcnamara/research-complexity/blob/8e2513b64b65d22aed04953c89eda27f1da1fde1/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/mass.md) studies the real absolute coefficient sum of valid rectangle indicators on independent inputs. Here the second-moment argument must allow Alice to see some of the bits Bob uses to encode the table. The [grid parity moments](https://github.com/amcnamara/research-complexity/blob/f5353d93951fae1d9d315486e8a8756229db4ab5/branches/pinned-apex-moments.md) also use small sides of boundaries. The expander and the signed violation density here are used for a communication partition.
* The graph bound for thresholds and the existence of efficient binary encoders are known ingredients. See [threshold control](transfer.md#threshold-control) and [linear maps](linear.md#a-linear-map-with-inexpensive-transpose) for precise sources and elementary arguments. The present work does not claim either as a discovery.

**Priority is open.** Searches covered the program and local history, scholarly title index, citations and web sources on monotone simulation, depth, one negation, signed rectangle measures, Index lifting, clique and coloring, monotone two-CNF covers and binary linear encoders. Program semantic results were available. Some local vectors were stale, and an unrestricted scholar query exhausted resources, so the title pass and direct source checks are incomplete. The S2AG CS snapshot of 10 November 2026 covers citing years from 2020 and abstracts from 2018. Crossref-to-arXiv runs through July 2026 and arXiv metadata through 25 December 2026. For the STOC version of Garg et al. (`10.1145/3188745.3188838`) the lookup showed 65 citing records and no S2AG references. The journal DOI (`10.4086/toc.2020.v016a013`) lacked a resolved S2AG neighborhood in that lookup. These limitations preclude a claim of priority.

**Decision.** Independent review should first test the two-view bound, signed mass after multiplying by a violation, and the linear transpose construction at the parameters in [sharp.md](sharp.md) and [linear.md](linear.md). The unrestricted question would reopen with a way to preserve small query sets for all extensions at an Alice word while controlling the cumulative exceptional inputs at merged gates, or a different method for building the separator itself.
