# Verification and replay

## Lean coverage

[Selection.lean](Selection.lean) verifies four facts about (3) and the distinction between tag outputs.

* `Distributed.select` proves that the guarded AND returns the selected entry when exactly its selector is low. `bypass` treats the all-high selectors.
* `Distributed.simultaneous` handles any injective choice of retained sources. One assignment to their shared array of payloads realizes all desired field words, while every unselected copy keeps its prescribed payload. Selectors at discarded copies are high. In the application the data copy's ordinary controls are given, so use `select` on them without choosing their values.
* `Distributed.distinctOutputs` formalizes the implication from unequal answers at an actual vector to unequal functions of the independent inputs.

[Columns.lean](Columns.lean) proves `Distributed.countRows` using [the pinned parent count](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/Cells.lean). In its notation $d$ is the number of **used** columns. Use the $k$-set coverage of the larger array on these columns. Give a singleton label to a row taking only ones there. In the proof such a row is replaced by constant one solely inside the finite counting argument. The other labels identify the chosen output sections at the common probes. The parent count then gives (13), with spare control positions repeated for padding. This also tests the signature of the common probe lemma on the enlarged control vector.

All five new declarations passed with trust zero and fatal warnings. `distinctOutputs` uses no axioms. The other four report `propext`, `Classical.choice` and `Quot.sound`. The parent declarations `CellProbe.transfer` and `CellProbe.count` also replayed. These checks assume the supplied word map, coverage and probe hypotheses of the counting statement. They do not formalize the graph construction, realization of the hypotheses by the full DAG, asymptotic estimates or the additional predicate construction.

## Finite controls

[checks.py](checks.py) exhausts all retained sets of at least 13 out of 16 copies, cycling the assignment of the 13 distinct selected sources through every start in each set. Across 9,216 layouts it represents each possible contributing source by a different missing bit. The output of each selected field identifies just its intended contributor.

The second test splits 72 copies into two groups of 36. It uses all 37 ways of distributing 36 surviving copies across the groups, with a fixed scatter permutation within each group. It selects each sufficiently populated group in turn for the data and helpers. Other cells are bypassed. The unit moves are the [four generators and their inverses](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L92-L108) on a $`53\times53`$ grid. Each of two cells uses one of two prescribed paths. The code propagates sets of OR inputs through all five positive layers to verify the four endpoints of each cell. It then checks all 16 endpoint assignments for every choice of paths. The probe test tries all three satisfying orientations of the other pair at both controls. The extra helper check varies the sites of each helper's unit edge and checks that the move payload is unchanged.

| Discarded sites and selectors | Working layouts | Endpoint assignments | False positives from raising one unused endpoint | Probe checks | Disabled layouts |
|---|---:|---:|---:|---:|---:|
| High, 12 helpers | 48 | 3,072 | 192 | 2,304 | 0 |
| Low, 16 helpers without (15) | 2 | 128 | 8 | 96 | 38 |
| Low, 16 helpers with (15) | 40 | 2,560 | 160 | 1,920 | 0 |

Every claimed false positive was observed. The middle row is an adverse comparison. A group containing a discarded copy loses its guard payload without (15). In two layouts all discarded copies are in the other group.

This control uses two-bit local words, a supplied predicate flag and the conjunction of the used cells with available tags low and helper factors satisfied. It checks the selector, transmission, endpoint and mismatch steps. It does not construct all matching graphs at these huge asymptotic parameters or certify a disperser. Arbitrary cut vectors enter via the finite Lean count and [the previous independent and nested cut tests](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/verification.md). All checks are by the author.

## Commands

Run from the repository root with Git, Python 3.12 or later, curl and elan. I used Python 3.14.0 and the existing build of the [pinned environment](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier) with Lean 4.38.0-rc2. The following includes the fresh setup using [the earlier replay script](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py).

```sh
set -e
tickets="programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets"
ticket="$PWD/$tickets/lb-copy-distributed"
python3 -B "$ticket/checks.py"
scratch=$(mktemp -d)
build=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
git show "4e4a2f6b42367488ee1443b35d454acc5f42b394:$tickets/lb-copy-cuts/Cells.lean" > "$build/Cells.lean"
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import Mathlib/ {print $2}' "$build/Cells.lean" "$ticket/Selection.lean")
  export LEAN_PATH="$build"
  lake env lean -R "$build" -o "$build/Cells.olean" --trust=0 -DwarningAsError=true "$build/Cells.lean"
  for file in Selection Columns
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file.lean"
  done
)
```
