# Evidence, comparisons and reproducibility

## Exposure

I authored the previous COMM investigations through [the wide-feedback result](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/decision.md). I knew the earlier batch and the risk of disclosing a marker in the third message. At [the starting revision](https://github.com/amcnamara/research-complexity/blob/770e175eee96b3d1590a328d79aeab4c86b5594f/programs/ppad/sprints/forced-endpoint/SPRINT.md), before comparisons, I predicted that the square-root lower bound would persist and proposed retaining a private two-message problem after the first reply. This is follow-up research with no independent verification credit.

## Comparisons

The [previous permutation argument](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/lower.md) starts with the predecessor holder. Here the successor first fixes a class that could bias all subsequent permutations. Balance and the new extension count preserve enough permutations to combine that argument with [simultaneous marker targets](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/array.md). That lemma uses the correlation rounding principle of [Manurangsi and Raghavendra, Lemma 26](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.78/LIPIcs.ICALP.2017.78.pdf#page=11) and [Jain, Koehler and Mossel, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1808.07226v2#page=7).

[Grigni and Sipser, Lemma 5.3](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=8) and [Loff and Mukhopadhyay, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) concern diagonal restrictions and switches among equality tests. [Miltersen, Nisan, Safra and Wigderson, section 1.3 and Lemmas 13–14](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=4) remove a short message on an indexed problem with error. Here the first message may exceed the number of indices and the proof must force a bit with zero error.

[Nisan and Wigderson, Theorems 2.3–2.4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf#page=4), [Viola, Theorem 1](https://arxiv.org/pdf/2507.08919#page=1) and [Fischer, Oshman, Rosen and Roth, Theorem 3](https://arxiv.org/pdf/2508.19158#page=9) give comparisons for pointer chasing. The [Göös–Rubinstein EOL template and Theorem 2](https://ieee-focs.org/FOCS-2018-Papers/pdfs/59f397.pdf#page=3) use local protocols and require a vertex. Here the holders have separate complete maps, the edges must be mutual, and only the unique endpoint colour is required. The disjoint routing comparison is with [Ardila, section 1](https://fardila.com/Articles/cotransversal.pdf#page=2). The three-copy capacity argument is proved directly by residual reachability.

Shared semantic and lexical searches covered four messages, round elimination, private permutations, crossing cuts, correlation rounding and disjoint routing. The history index and some vectors reported staleness. I checked bounded citation and reference samples under the preprint and available published identifiers, including the [fixed-set result](https://arxiv.org/abs/2507.08919), [unlimited interaction](https://doi.org/10.1007/978-3-031-91736-3_17), [round elimination](https://doi.org/10.1145/225058.225093), [switches](https://doi.org/10.1006/jcss.1995.1033), [correlation rounding](https://doi.org/10.1145/3313276.3316299) and [routing-related greedy bounds](https://doi.org/10.1007/11841036_48). Local coverage was S2AG CS v2 of 10 November 2026, citing papers from 2020 and abstracts from 2018, arXiv 316 through 25 December and Crossref matches through July 2026. Journal identifiers for Nisan–Wigderson, round elimination and gammoids and the FOCS identifier for the EOL comparison did not resolve locally. Some reference lists were empty. No priority claim follows.

## Checks completed

The six Lean files passed individually with the pinned toolchain, trust zero and warnings as errors. Printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. [Edges](Edges.lean) checks bank substitutions and local rejection. [Extensions](Extensions.lean) proves the histogram, permutation and incidence estimates. [Guards](Guards.lean) verifies the loss and grouping at a fixed reply. [Record](Record.lean) handles the arbitrary private decoder and multiplicity. [Returns](Returns.lean) checks the four recovery steps. [Skip](Skip.lean) verifies two-stage rank selection. The clock composition, simultaneous target application, interpretation of the record, asymptotics, circuit sizes and packing argument are hand proofs. The complete theorem was not formalized.

* [Print checks](prints.py) found 1,020 unique and four mixed out of 1,024 small cases by slot enumeration. Of 128 larger tests 80 were unique. The script preserves the opposite-colour witness and its mixed variant.
* [Restriction checks](restrictions.py) covered 262,140 first-class threshold choices, 65,535 reply classes, 196,608 mate choices changing message three, and 32,767 row sets with 752,796 excluded permutations.
* [Circuit checks](ports.py) passed 19,840 runs on valid cuts. Following only local paths after a crossing failed on 16 and 32 cuts respectively. The routing test covers 4,096 small systems with two pins per copy.
* [Order checks](order.py) passed 122,671 digit tests, all 16 equality patterns including five prefix promises on actual prints, and 5,460 flag lists.

The Lean imports are [Guard](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/Guard.lean), [Cut](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/Cut.lean), [Causality](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Causality.lean), [Trim](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Trim.lean) and [Columns](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Columns.lean). Python uses the [print utilities](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/printed.py), [clock](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/check.py) and [its import](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.py). The combined replay below collects the individual commands. A separate clean combined run and the repository-wide Markdown suite were left unrun at early close. The ticket-specific Markdown preflight was used.

```sh
set -e -o pipefail
w="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-four-messages"
export PATH="$HOME/.elan/bin:$PATH"
tmp=$(mktemp -d)
trap 'for f in "$tmp"/*.olean; do if test -f "$f"; then unlink "$f"; fi; done; rmdir "$tmp"' EXIT
(
  cd lean
  export LEAN_PATH="$tmp"
  for entry in bit-wide-feedback/Guard bit-three-messages/Causality bit-wide-feedback/Cut; do
    src="$w/../$entry"
    lean -j 2 -t 0 -DwarningAsError=true --root="$(dirname "$src")" -o "$tmp/$(basename "$src").olean" "$src.lean"
  done
  for name in Edges Returns Skip; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$w" "$w/$name.lean"
  done
)
(
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$tmp:$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  prev="$w/../bit-three-messages"
  for name in Trim Columns; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$prev" -o "$tmp/$name.olean" "$prev/$name.lean"
  done
  for name in Extensions Guards Record; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$w" "$w/$name.lean"
  done
)
for name in prints restrictions ports order; do python3 -B "$w/$name.py"; done
node graph/github_math.cjs "$w"/*.md
```
