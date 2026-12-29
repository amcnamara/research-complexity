# Scope and replay of the checks

These are author checks of a candidate proof. There is no independent review claim.

## Lean coverage

[replay.py](replay.py) uses the repository toolchain and the sibling mathlib build. A fresh temporary directory holds the compiled modules. All eight compiled under Lean 4.19.0 with `--trust=0` and `-DwarningAsError=true`. The `#print axioms` reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| Module | What it proves |
|---|---|
| [Cube.lean](Cube.lean) | `exceptional` confines failure of the iterated predecessor equation on tails to the first $d+1$ words under the sole-source assumption. `supportBad` bounds a fixed failed comparison by $`2^{d+2}+2^d`$ positions. `cube` gives $`2^{f-(2^{d+2}+2^d)}\le d+1`$ for disjoint nonempty blocks with all flips valid, using truncated subtraction. |
| [Basin.lean](Basin.lean) | `interior` proves agreement under the dynamically restricted deletion. `preserves` and `basinLimit` turn compatible labels at a mutual pair into the disjoint-flip bound. |
| [Walk.lean](Walk.lean) | `extend` and `alternate` track the time window and sign of the walks. `signedPeriod` proves the positive-delay recurrence of a certified coincidence. `returnTime` gives a bounded return from an even-phase repetition. |
| [Recurrence.lean](Recurrence.lean) | `predicts` inducts over the three continuation rules. `firstFailure` identifies the true path word at the first failed equation and proves the remaining distance bound. |
| [Verify.lean](Verify.lean) | `parityXor` and `noFalse` check the linear test. `halves` gives a bijection between detecting and missing masks for any fixed nonzero discrepancy. `rankBound` bounds the number of strictly earlier equations when the sample hits an initial segment. |
| [Hits.lean](Hits.lean) | `missCount` counts all masks missing a fixed set under independent discrete sampling. `noChoice` proves distinctness of the $`B^2`$ destinations under the indicated assumptions when there is no choice. `sameLabel` counts label matches for two distinct positions. |
| [Control.lean](Control.lean) | `allEdges` eliminates the private zeros in the paired-change family. `intact` and `broken` give the allowed tail assignments in the cycle and break cases. |
| [Cut.lean](Cut.lean) | `constantLink` and `zeroLink` prove that a changed copy forces the entire circular link to zero. `prefixCut` checks the time cutoff and `changesInside` the movement of an interior level. |

To use `basinLimit`, label a tail or head node by its free cycle if it lies in that cycle's basin. Give every other node label `none`. Each regular arrow has the same label at both ends, so the second clause of `compatible` applies. All other equations have output label `none` and cannot depend on a labelled node on the face, by the definition of blocking. This gives its first clause. Every free cycle has a tail representative. That translation, the cycle count by reversing arrows, supply of legal mask queries, implementation of the candidate sequence, sampling estimates, union bounds, costs, and assembly of the full physical examples are hand arguments. The Lean modules do not certify the complete asymptotic theorem end to end.

## Synthetic checks

[clock.py](clock.py) reads only the published `instances.py` at [the earlier construction](../bit-binary-uses/instances.py) revision `cf15e77f64cc51babab082a306d1ecd6664875d9` by `git show`. It extracts the clock records, assigns the aligned positions, serializes and decodes the nonpadding rows and checks all joint use counts. It reconstructs circular link assignments from both initial seeds and both settings of the preceding gate, with each possible selected copy forced to zero in turn. Each eligible change of one digit is checked separately against a zero position and the distinguishing word. This factors the edge test by link and the edit test by address.

| $k$ | $m$ | Eligible rows | Distinct single-digit changes |
|---:|---:|---:|---:|
| 8 | 8,191 | 695 | 8,340 |
| 16 | 65,535 | 4,623 | 69,345 |

[dense.py](dense.py) checks the second family at six powers of two from 2 through 64, with and without eleven padding positions. It checks all 1,494 descriptions including 1,482 changes, the full serialized differences, containment of essential inputs in the surviving set, the gate restrictions and the changed predecessor answer. It enumerates 15,192 remaining tail assignments after the zero and dead coordinates are eliminated at sizes up to eight, and checks every live orbit at the larger sizes.

[small.py](small.py) uses known clock segments, not arbitrary hidden instances. It checks the restricted tables, existence and signs of chosen walks, membership masks propagated in parallel, agreement of the sequence in the middle, parity replies against direct discrepancies and the failure window. The values of $B$ and the sampling density are deliberately small fixture parameters outside the asymptotic prescription. The cut is at link 8 in the shorter case.

| Path length | $B$ | Free positions at $d=2$ | Selected walks | First failure time |
|---:|---:|---:|---:|---:|
| 17 | 2 | 1,742 | 949 | 15 |
| 17 | 3 | 1,742 | 1,365 | 15 |
| 8 | 2 | 1,741 | 950 | 8 |
| 8 | 3 | 1,741 | 1,368 | 8 |

The long case realizes the full two-step margin before the sink. The shorter case fails at the sink itself. A separate signed sequence check measures 83,472 equalities at unequal delays. Exhausting all masks against the 1,013 nonzero discrepancy patterns of lengths one through nine gives exactly half detecting in every case. These checks do not estimate asymptotic savings or replace the proofs.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-surviving-uses
python3 -B "$d/replay.py"
python3 -B "$d/clock.py"
python3 -B "$d/dense.py"
python3 -B "$d/small.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
