# Verification and replay

## Lean

[Ranks.lean](Ranks.lean) verifies the finite counting step of [the rank lemma](ranks.md) using the components of a recorded spanning forest. Take the record to be the selection bits and one bit per gate marking a chosen forest edge. On an unrealized record we can use singleton components and an empty touched set. For realized records the two bits per gate recover the forest. All components are monochromatic, and the touched indices are precisely the vertices of nonsingleton components.

* `RankRecord.nontrivial` bounds the number touched plus twice the number of representatives by $`2M`$. A touched representative must be the image of a nonrepresentative.
* `fiberCount` saves just the colors on the representatives, with injectivity proved for the colorings giving one record.
* `isolated` sums those counts over the records. It establishes a coloring with more than half the indices untouched provided the number of records is less than $`K^{\lceil M/4\rceil}`$. The record can depend arbitrarily on the coloring, subject to the stated monochromatic and representative hypotheses.
* `palette` supplies the strict inequality for $`2^{2s}`$ records and $`K=2^k`$ from $`8s\lt kM`$, as in (1).

[Controls.lean](Controls.lean) proves three local implications using Std. `SiteControl.choose` checks that the minimum and maximum choices agree with the Boolean gates when the two rank comparisons preserve weak order. `restore` proves preservation on an interval from a positive certificate at its lower endpoint. `recover` proves the [redesign argument](routing.md#why-redesign-and-a-cheap-cut-do-not-restore-small-lists) for an arbitrary monotone vector of cut values and a positive output in the remaining variables and independent cut inputs. Its premises give transmission on actual inputs and unchanged cut values at the top with one bit lowered.

All seven theorems passed at trust zero with warnings fatal. The four counting declarations reported `propext`, `Classical.choice` and `Quot.sound`. `choose` and `restore` reported `propext` and `Quot.sound`, and `recover` just `propext`. The translation of the DAG to comparison records, the graph and path arguments, certificate selection, the asymptotic estimates and the network and mask constructions remain hand proofs.

## Finite controls

[Small circuits](controls.py) enumerates the two-gate circuits on three inputs with constants, ordered predecessors, repeated wires and either gate operation, each with every three-color assignment. Of 97,200 colored circuits, 14,040 had a tied comparison between distinct input indices. All 635,472 completions over all choices of threshold obeyed the selected-source rule. These use a deliberately small palette to exercise ties. They check the Boolean transfer independently of the existence bound (1).

The same script composes a three-input selector and a four-input selector with seven independent guards in total. All 128 control words give only constants or projections at every gate. On the 27 settings transmitting a site, every two-gate cut of the 35 gates was tested, allowing nested cuts. All 16,065 cases preserved the output where the cut values agreed with their top values. In 10,923 cases the top with the transmitted bit lowered also preserved the cut values. In every such case the complete output table stayed that projection after holding the cut at its top values.

[Layered routes](routes.py) retains a seeded half of the sites, assigns lists favoring reachable free sites, checks every common string of moves and evaluates a selected string and residue by forward propagation. The received indices must be distinct. The guaranteed column rounds (9) up.

| Sites | List bound | Steps | Guaranteed | Outside lists |
|---|---|---|---|---|
| 4,096 | 2 | 4 | 205 | 310 |
| 4,096 | 8 | 6 | 147 | 229 |
| 16,384 | 11 | 7 | 512 | 844 |
| 65,536 | 16 | 7 | 2,048 | 3,170 |
| 65,536 | 32 | 8 | 1,821 | 2,785 |

These are finite consistency checks, with no search for a circuit solving the full matching problem.

## Commands from the repository root

Use Python 3.12 or later, Git, curl and elan. The finite counts use Python 3.14.0. The first Lean file below uses the checkout's Lean 4.19.0. The second uses the pinned Mathlib of the [earlier replay](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) with [CSLib Frontier](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier) at Lean 4.38.0-rc2. I reused that built environment. For a clean setup the following commands put its dependencies in a new scratch directory.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear"
python3 -B "$ticket/controls.py"
python3 -B "$ticket/routes.py"
(cd lean && LEAN_PATH='' lean -t0 --trust=0 -DwarningAsError=true "$ticket/Controls.lean")
scratch=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket/Ranks.lean")
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Ranks.lean"
)
```
