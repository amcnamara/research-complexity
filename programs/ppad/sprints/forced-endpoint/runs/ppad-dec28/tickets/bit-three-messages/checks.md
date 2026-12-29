# Verification, exposure and prior work

## Starting point

This COMM investigation started from [the assigned sprint brief](https://github.com/amcnamara/research-complexity/blob/ff306f978c022f1e65fe49d45e64eeb0fb2772e1/programs/ppad/sprints/forced-endpoint/SPRINT.md) and the [sharing obligation](https://github.com/amcnamara/research-complexity/blob/ff306f978c022f1e65fe49d45e64eeb0fb2772e1/programs/ppad/OBLIGATIONS.md). I wrote the earlier COMM results through the [two-message handback](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/decision.md). I already knew its three-message bypass on the tagged union, the interactive prefix dictionary and the local gate and positioning limits. This is follow-up research with **no independent verification credit**.

The opening prediction recorded before new comparisons was linear cost in either direction. The proposed test was to retain variable queries in a large first class, condition again on the second message and use differently coloured promised pairs to distinguish last messages. I explicitly allowed advance disclosure of the probes. The prediction failed for the successor holder. Reconsidering [the test triples](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md#the-transcript) showed that a wider interval allows all triples to fit into one sublinear message. The [old tagged family](batch.md#first-adverse-test) was already easy in both directions.

A second prediction was that an unknown comparison index and tests against a prefix could force high cost in the reverse direction. An ordinary public order would still allow sparse exit samples. The surviving family uses a private order on one side, a reused matching on the other and a guard permitting disagreement across *all* later positions. The crossing and message-budget predictions were recorded separately. The proof of [the feedback tradeoff](sharing.md#the-short-middle-message-is-necessary) uses both a response table and a lower bound for eliminating a whole message.

## Comparisons and coverage

* [Grigni and Sipser, journal proof, sections 4–6](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=6) give the diagonal restriction method. [Loff and Mukhopadhyay, STACS 2019, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) credit their deterministic lower bound for locating a switch among equalities. The [earlier local adaptation](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) already observed that the proof retains a prefix promise and allows parity. Here [the restriction per message](rounds.md) trims every boundary on the sender side before taking a possibly very long message, and varies the number of blocks with the realized message length. It yields a product bound involving each field. The [private matching lower bound](lower.md) uses a different family and counting argument.
* [Nisan and Wigderson, section 2.2, Theorems 2.3 and 2.4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf#page=4) already separate starting directions for pointer chasing including a Boolean version. [Viola, Theorem 1](https://arxiv.org/pdf/2507.08919#page=1) restricts sets of input pointers and prices fixed entries. [Fischer, Oshman, Rosen and Roth, Theorems 1 and 3](https://arxiv.org/pdf/2508.19158#page=5) compare unrestricted interaction with following an alternating sequence of pointers. These are useful comparisons for the order of speaking. Our two private maps must agree on a directed edge, there is one genuine endpoint besides zero, and the answer of interest is one bit of that endpoint. The horizon is not the number of messages.
* [Göös and Rubinstein, FOCS 2018, EOL template and Theorem 2](https://ieee-focs.org/FOCS-2018-Papers/pdfs/59f397.pdf#page=3) use mutual edges too. The two holders there jointly describe the local proposals by protocols and must find a vertex. Their size parameter counts vertices. Here the holders each have one **entire** explicit map, the answer may merge many endpoints across different inputs, and $N$ counts both prints.
* The [earlier one-sided circuit cut](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/gates.md#every-cut-has-large-cost) allowed adaptive reconstruction and integral path packing. The new cut joins paths from opposite pin sets using the actual time order of crossings. The [earlier position claim](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/cover.md) is only used for the stated converse about the **literal** bracket interface. The two communication directions require no class assumption. The polynomial full-horizon gate upper bound has its own stated sufficient premise.

**Priority remains open.** Local semantic and lexical searches included the program evidence and cumulative history for three messages, private order, feedback, Switch, ordered prefix and pointer jumping. The history shard reported staleness and some vector collections were stale. The academic graph reported S2AG CS v2 dated 10 November 2026, citing years from 2020, abstracts from 2018, arXiv release 316 with changes through 25 December 2026 and Crossref matches through July 2026. I checked reference and citation records under the [conference](https://doi.org/10.1109/SCT.1991.160272) and [journal](https://doi.org/10.1006/jcss.1995.1033) identifiers for Grigni and Sipser, the [conference](https://doi.org/10.1145/103418.103463) and [journal](https://doi.org/10.1137/0222016) records for Nisan and Wigderson, the [STACS record](https://doi.org/10.4230/LIPIcs.STACS.2019.50), the [conference](https://doi.org/10.1145/301250.301413) and [journal](https://doi.org/10.1006/jcss.2000.1731) records on pointer chasing, the [Nash preprint](https://arxiv.org/abs/1805.06387) and [FOCS record](https://doi.org/10.1109/FOCS.2018.00045), the [fixed-set preprint](https://arxiv.org/abs/2507.08919), and [preprint](https://arxiv.org/abs/2508.19158) and [proceedings](https://doi.org/10.1007/978-3-031-91736-3_17) for unlimited interaction. These were targeted checks of available links. Some identifiers including the Nisan–Wigderson journal DOI had no local match, several reference lists were empty, and the [ECCC revision](https://eccc.weizmann.ac.il/report/2018/175/revision/2/) was unavailable. The full pointer-chasing journal text could not be compared to its conference version. Web checks and the primary statements above supplement those searches. No priority or external verification is inferred.

## Replay from the repository root

The sibling Mathlib and Lean toolchain below are the ones used here. The imported [tuple and packing definitions](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/Order.lean), [graph proof](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/Restarts.lean) and [address proof](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/Interval.lean) were checked at the linked revisions. The Python tests also use [printed records](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/printed.py) and [clock and slot definitions](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/check.py) with [their local import](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.py).

```sh
set -e -o pipefail
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages"
export PATH="$HOME/.elan/bin:$PATH"
tmp=$(mktemp -d)
trap 'if test -f "$tmp/Order.olean"; then unlink "$tmp/Order.olean"; fi; rmdir "$tmp"' EXIT
(
  cd lean
  lean --version
  for name in Batch Causality; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
  done
  lean -j 2 -t 0 -DwarningAsError=true --root="$work/../bit-shared-crossings" "$work/../bit-shared-crossings/Interval.lean"
)
(
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$tmp:$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  prev="$work/../bit-two-message-cut"
  lean -j 2 -t 0 -DwarningAsError=true --root="$prev" -o "$tmp/Order.olean" "$prev/Order.lean"
  for name in Branch Columns Trim; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
  done
  prev="$work/../bit-interaction-gap"
  lean -j 2 -t 0 -DwarningAsError=true --root="$prev" "$prev/Restarts.lean"
)
for name in batch product fibres controls; do python3 -B "$work/$name.py"; done
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal boundary

All 15 new axiom reports in Lean 4.19.0 use at most `propext`, `Classical.choice` and `Quot.sound`. The 17 reports in the three earlier files rechecked above also passed.

| File | Checked | Outside the check |
|---|---|---|
| [Batch.lean](Batch.lean) | Packing of the list and recovery of a heavy bracket from one reply count | The list is supplied with the drop and gap inequalities. The test must characterize a positive prefix. |
| [Branch.lean](Branch.lean) | Variable-threshold projection count, containment of lifts and a new lift avoiding every later prescribed marker | Conversion to bit budgets and pigeonholing across permutations are hand arguments. |
| [Columns.lean](Columns.lean) | A transcript collision forces vector agreement given the two colour cases. A family with these agreements is bounded by representative columns and recorded inverses. | The graph proof supplies the two colour cases, with one chosen input for each permutation. |
| [Trim.lean](Trim.lean) | Loss of words lacking a suffix mate at any boundary, including the bound for their union | The block rule, separating records, repeated restriction and asymptotics are hand arguments. |
| [Causality.lean](Causality.lean) | The two stages of recovery under the paired cut by comparing runs with equal views | Cut summaries must give equal gate values on equal earlier incoming arguments. Agreeing on all opposite ancestors implies that hypothesis. The capacity prices, flow and distinct-gate argument are by hand. |

Neither the full reduction nor an unrestricted lower bound for ordinary circuits was mechanically verified.

## Finite controls

* [batch.py](batch.py) checks 32,832 budgets on all unique four-vertex map pairs, as [detailed here](batch.md#checks).
* [product.py](product.py) exhausts the clock, forces controls by their dependencies and enumerates the four tail possibilities per two-bit slot in dependency order. It compares all resulting edges, incidences and colours with the proposed pattern, and evaluates the two actual printed maps on each predicted edge. It uses a separate guard width for testing. With data width, letter count and guard width respectively $`(1,2,1),(2,1,1),(2,2,0)`$, the 11,072 inputs give 1,632 red unique, 7,296 blue unique, 1,664 mixed and 480 other nonunique inputs. Mixed cases get no answer requirement.
* [fibres.py](fibres.py) tests every nonempty class of two letters over a four-letter alphabet, with 581,028 tail checks. It verifies 65,535 sets of four-bit data and 20,556 indistinguishable permutation pairs across them, 195,924 co-promised disagreements and 9,216 orders with boundary choices. These tests exercise the ingredients separately, outside the asymptotic size regime.
* [controls.py](controls.py) checks 684,160 cross pairs after trimming and grouping by a message and a separating bit, and 16,195 interval choices for the bounded-round upper bound. In the two gate networks all 4,000 runs on valid cuts obey the view comparison using full local tables. Limiting the added arcs to paths staying local after crossing produced 48 and 192 failing cuts respectively.

**Why paths through returns matter.** Let $P$ have $x$ and $S$ have $`y,z`$. Send $x$ to $S$, send back $`x\oplus y`$, relay that bit to $S$, then return $`x\oplus y\oplus z`$. If the arcs only tracked local paths from a crossing, cutting $y$ alone on $S$ would appear sufficient. The relay has no local path from $x$ on $P$. The second return would appear unmarked even though $S$ cannot compute it from $`y,z`$ alone. In the [actual network](sharing.md#a-cut-involving-both-holders) the path starting at the first crossing reaches both return gates and cutting $y$ misses the path to $z$. This is a failure of the abbreviated simulation, independent of any gate lower bound.
