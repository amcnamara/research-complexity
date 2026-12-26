# Author checks and coverage

## Lean

The following five declarations passed at trust zero with warnings treated as errors.

| File | Declaration | What was checked | Reported axioms |
|---|---|---|---|
| [Probes.lean](Probes.lean) | `MaskProbe.probe` | An unchanged cut vector gives the input control at the one-site probe | `propext`, `Quot.sound` |
| | `MaskProbe.separate` | Lowering an unprotected tag distinguishes the two sections at the same top vector | `propext`, `Quot.sound` |
| | `MaskProbe.count` | Inequality (4) from equality on actual inputs and cut stability outside one joint padded set for each word | `propext`, `Classical.choice`, `Quot.sound` |
| [Cells.lean](Cells.lean) | `CellProbe.transfer` | The two inequalities in (12) give equality when the actual slot has the same value on two comparable words | `propext` |
| | `CellProbe.count` | Inequality (13') with a separate free set per word, a common probe per column and a list of spare positions for each set | `propext`, `Classical.choice`, `Quot.sound` |

The first count takes a finite type of labels per row distinguishing its chosen slot sections. Take the labels to be the realized sections themselves. For the second count use $`d=m-1`$ nonreserved columns, $`n=N'`$ positions and $`t=\lceil m/4\rceil`$ extra positions in the file's local notation, repeating a position to fill a short list. Even labels distinguishing just the values on the common probes suffice for that count. Neither lemma bounds the number of cut signals.

Translation from a DAG to its actual vector and remaining increasing map, choice of certificates and compatible words, the logical graph and identity tests, the random wiring bound, the asymptotics and the geometric implication (8) remain hand arguments. The formal results give no independent review of those steps.

## Exhaustive finite controls

[checks.py](checks.py) uses truth tables and topological evaluation. It compares actual substitution to replacement by independent bits, allowing simultaneous cuts at a gate and a descendant. It tests the finite implications. The large-scale graph parameters and asymptotic lower bounds are outside the enumeration.

* **One-site probes.** Two data sites and two tags per row, two rows and four controls. All 1,024 subsets of ten gates and 16 control words obeyed (3) and (4) with one joint top certificate per word. Across all cuts and control words there were 944,784 independent vector choices. On 1,023 cuts these enlarged the set of sections at some output relative to using only the actual vectors at the top. In 142,608 instances of a site word preserving the top vector, all outputs were restored.
* **Whole pairs.** Two cells with both possible edges each, tags set low, a reserved column and a column naming both control bits. All four edge choices and all four control words were crossed, without assuming a convenient relation between them. All 256 assignments tested on the active cubes agreed with the product. All 16 cases admitted the predicted false positive from raising a single unused site. For the probe at the second cell we kept its pair free and tried leaving the first free or pinning it to each satisfying orientation. Among 131,072 cases over all subsets of the eleven gates, 4,944 cut vectors were stable on the required cube. In **2,472** of these the actual vector changed upon raising sites to the common probe. Equation (12) held at both outputs in every stable case. Thus requiring the vector itself to survive that move would lose valid tests.

## Reproduction

From the repository root use Python 3.12 or later and the pinned environment of the [earlier replay](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py). I used Python 3.14.0 and its already built [CSLib Frontier environment](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier) with Lean 4.38.0-rc2. The files import only the pinned Mathlib. The commands below include the fresh setup using Git, curl and elan.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts"
python3 -B "$ticket/checks.py"
scratch=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket/Probes.lean")
  for file in Probes Cells
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file.lean"
  done
)
```
