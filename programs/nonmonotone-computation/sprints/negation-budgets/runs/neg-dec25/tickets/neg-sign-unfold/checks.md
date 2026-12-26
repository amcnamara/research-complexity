# Replay, formal coverage and comparison

The [results](proof.md) are candidate hand arguments pending independent review. The hardest examples use established monotone **formula** lower bounds. No hardness assumption about ordinary circuits or sparse matching is used.

## Reproduce

Run from the repository root with Python 3.10 or later and the pinned Lean toolchain.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold
python3 -B "$d/check.py"
python3 -B "$d/interpolate.py"
for name in Order Lift Condition
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Both Python scripts passed. They evaluate finite examples by exact counting.

* [Branch checks](check.py) verify the inconsistent-port drop and the separate failed recovery in the four-bit example. For the overlapping pairs on three raw bits the checks use two inner gates, all nonconstant increasing two-port tops with an added raw term, all ordered increasing branch pairs giving an increasing output, single masks and lists. On 137,600 independent port words both the middle and full outputs are increasing. The live tests agree with direct recovery in all 4,300 cases, with 2,854 successes and 1,446 failures. A four-vertex connectivity control checks 2,048 words including the extra raw branch term.
* For two addresses, a four-bit cell and threshold two, all ordered samples and pairs of sign strings give 1,679,616 comparable-query comparisons. There are 10,584 drops on the first reply and 3,132 on the second. Each has a forward witness even when the query changes addresses.
* [Interpolation checks](interpolate.py) count the 12,100 seeds on two cells of eleven letters, with 100 equiprobable completions per seed at each of the four outer inputs. A port requiring both lower letters to be zero extends to all upper words omitting neither zero. The worst error for width one is $`81/12100`$, dropping to zero for width two. Removing the upper answer for the two omissions $`(1,1)`$ plants order error $`1/12100`$. With $`\lambda=1/512`$ and width one, the worst interpolation error becomes $`419/60500`$, within (2). Both directions of error occur.
* The same script checks 1,024 density partitions on sets made from three letter classes per cell, including 264 retained pieces with fixed coordinates. It tests 2,496 fixed-query cases for the hidden-cell estimates. On all 8,192 pairs of events and common-part choices for one three-letter cell, the squared bound of (17) holds. In 2,080 of these cases dropping the square would fail.

These checks test the local estimates. They cannot establish the asymptotic lower bounds or existence of the nonuniform choices.

## Lean 4.19.0

All three files import only `Std` and passed with trust zero and warnings fatal. The table groups the full `#print axioms` output.

| File | Results | Axioms |
|---|---|---|
| [Order](Order.lean) | `armADrop`, `armBDrop`, `adaptive`, `witness` | `propext`, `Classical.choice`, `Quot.sound` |
| Order | `endpoints` | None |
| [Lift](Lift.lean) | `middleUp`, `agreement` | `propext`, `Classical.choice`, `Quot.sound` |
| Lift | `resultUp` | None |
| [Condition](Condition.lean) | `transfer` | `propext`, `Quot.sound` |

The first file checks the endpoint comparison at an intermediate port, the first reply reversal from ordered-prefix hypotheses, both local reply implications and existence of a discriminating outer variable. The second proves monotonicity and the exact live tests given the ordered maps and guard inequalities. The third counts the conditional second moment for a list of equal-size fibers given upper bounds on each intersection. Extraction of the ordered-prefix hypotheses from circuits, construction of the maps, resampling laws, density decomposition, selection argument, amplification and resource inequalities are hand steps. No external lower bound was built in Lean.

## Relation to prior results

* [The projection argument](../neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered) at `c113d262ec3b2848ba59da2e69b7088e9d5d231a` establishes the full one-decoder test. The supplier proof here requires less recovery, and the two-sided lift can dispense with input recovery entirely. [The earlier split construction](../neg-sign-pairs/saving.md#one-split) at `77c773cf3b3473c8a9b6161e58d933cd1cc54521` already shows why different low witnesses and a raised upper word can be useful. It supplies neither a common compilation nor a requirement that every guard have such a lift.
* [BAND's projection destination](../neg-band-readonce/balanced.md) at `3b4f6568519e8c4dbeac6cf641c254ea595445f4` handles a formula already in hand. [BAND's ordered-query test](../neg-band-readonce/rows.md) at `8b007a3842b43fd23188efc6a5016936b519a133` uses the two endpoint laws for an entirely positive simulator. [The menu argument](../neg-band-readonce/menus.md#a-general-bound) at `a21397785651eaa9907c38ac3f40d869965dd6b7` already uses the same plus and minus tests with shared hidden pairs. I found that overlap when comparing the completed selection argument. The earlier [central-width menus](../neg-band-advice/result.md) at `5888e8c6d51177bf7457a840a38a8c72f14f206c` also separate selection from online access. Here a remaining formula can be negated on new ports. A first drop does not by itself prevent such a conversion. Interpolation plus resampling is the added step.
* [Göös, Pitassi and Watson, Query-to-Communication Lifting for BPP, v1, 22 March 2017, §3.3 and Lemma 5](https://arxiv.org/pdf/1703.07666v1#page=6) partition into parts restoring density on unfixed blocks. The present proof only requires one-coordinate bounds. Its output is a pointwise distribution of short positive terms interpolating two almost ordered port maps. It does not invoke their communication theorem.
* [Karchmer and Wigderson, STOC 1988](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW88/KW88.pdf#page=1) give the undirected connectivity depth and formula lower bounds. [Raz and McKenzie, FOCS 1997, §3.1 and Corollary 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/RazMcKenzie_1999_focs.pdf#page=5) supply the generation depth lower bound measured in **elements**. I checked the three-index input in the conference PDF, SHA-256 `a7213410d1fd82a15200282d2376eb839066c59b6e692b27cd661c52f5d94ed7`. [Valiant, 1984](https://doi.org/10.1016/0196-6774(84)90016-6) gives polynomial monotone majority formulas. The short argument in [the comparison](barrier.md#the-shared-guard-and-a-control) suffices without his numerical exponent. These are published results.

I searched the shared program index by projection, independent ports, decoding and guard operations, including semantic search, and the historical index by monotone depth and connectivity. I used the academic title index and sampled both citation directions for the two depth results, the monotone majority construction and the randomized lifting paper. The local S2AG computer science snapshot is dated 10 November 2026, with citation coverage from 2020. The arXiv window ends on 25 December 2026 and Crossref links are partial. The connectivity journal DOI did not resolve in the local citation index and none of these queries gave a full reference trail. The direct primary comparisons above support the mathematical dependencies. Literature priority for the new claims is open.
