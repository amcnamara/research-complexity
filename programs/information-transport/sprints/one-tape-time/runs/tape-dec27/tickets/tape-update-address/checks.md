# Verification of the common set

The [hand proof](address.md) was published at `f1b0a3af4682064e260f0f14a2bd432e212d336d`. These are author checks. There is no independent verdict for this result.

## Replay

From this ticket directory use Python with assertions enabled and the repository's pinned Lean 4.19.0. The dependency [Growth.lean](../tape-update-edits/Growth.lean) is the file published at `010b88793b983d4a61493ce59a82f215ef4b1d8c`. Put only the compiled object in a fresh temporary directory.

```sh
objects=$(mktemp -d)
(cd ../tape-update-edits && lean +leanprover/lean4:v4.19.0 -DwarningAsError=true -o "$objects/Growth.olean" Growth.lean)
LEAN_PATH="$objects" lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Address.lean
python3 -B replay.py
```

## What is formal

[Address.lean](Address.lean) uses a frozen walk whose labels are state and input letter encoded as integers. For a fixed preparation and work position, its transition on each label is determined. Give it $`3Q`$ labels. On a change, bit consumption or terminal action return the **scanned** position and `none`. On any other step return the new position and the new label under the same input symbol. Thus the unit and valid-label premises of `Frozen` hold. The file does not require that steps arise from a particular finite tape alphabet.

`augment` constructs the graph with unit edges and the same cut cap $`2(3Q)+2`$. The degree allowance $`3Q+3`$ includes one spare edge so the formal polynomial agrees with (3). The prior `growth` lemma works directly on the directed graph.

Translate actual step prefixes into `Trace` by the following cases, in order.

1. A scan of an already changed cell uses `old`. The next label can be anything valid. No frozen transition at the current cell is assumed. The list of changed cells is permanent.
2. A first change uses `edit`, including changes made on a bit advance. The original symbol is still present. Hence the frozen walk would stop here. The actual next position and label obey the unit and validity conditions.
3. An advance on a fresh cell without change, or an answer there, uses `read`. It also has a frozen stop. Give a terminal action a dummy valid label and stationary successor. The number charged this way is at most the input length plus one.
4. All remaining steps use `quiet`. They see an original symbol and do exactly the frozen step.

`invariant` bounds the distance to every recorded position by twice the sum of the two charges. In addition, any frozen endpoint from the current position with the current label lies within two more edges. A quiet step inherits this second assertion by prepending one frozen step. An old scan can restart the assertion from the position of its first edit. `common` quantifies one polynomial-length covering list **before** all traces of the allowed budgets. The extent and event locations may vary with the trace.

With warnings treated as errors the three `#print axioms` outputs are

```text
'Address.augment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Address.invariant' depends on axioms: [propext, Quot.sound]
'Address.common' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The model translation above, the finite gap descriptions, faithful truncated simulation, counting, probabilities and constructions remain hand arguments.

## Direct versus compressed runs

[replay.py](replay.py) generates 320 four-state transition tables and finite tapes with permanent stalling walls. There are mutable symbols and fixed corridors of up to 83 cells. The initial head, tape and control stay common across all suffixes for each test. The simulator computes directed distances on the original tape first. The decoder gets only the ordered symbols, starting slot and control, side and state tables, transition rules, budget and input. It has no distances or event log. A separate direct run uses the actual tape and unit steps.

For each instance exhaust binary inputs of its chosen length from zero through six. Use budgets $`0,1,2,4,8,12`$. Check every cut for the destination cap. Check event positions up to and including a possible first change over budget. Compare the decoder with exactly the direct accepting runs within each budget. On the published seed the results were

| Check | Count |
|---|---:|
| Direct runs, including 2,137 divergent | 5,746 |
| Event or old-site membership checks | 99,186 |
| Budget comparisons, all agreeing | 34,476 |
| Listed positives | 8,830 |
| Positive runs excluded by the budget | 1,574 |
| Marker advance attempts | 395 |
| Changes simultaneous with bit advances | 2,250 |
| Rewrites on already changed sites | 1,918 |
| Restorations of original symbols | 1,422 |
| Same-side returns in tables | 78,763 |

A deliberate failure test repeats the simulation keeping only the starting site and allowing an edit budget as large as the whole finite tape. It misses 1,165 true positives and invents none. This tests the different roles of gap soundness and coverage. The finite tests cannot establish the theorem for arbitrary infinite tapes.
