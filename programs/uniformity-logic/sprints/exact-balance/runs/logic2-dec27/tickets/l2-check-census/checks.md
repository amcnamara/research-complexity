# Evidence for the census review

The [review](review.md) gives the implication verdicts. The [signed error bound](limits.md) closes the uniformity step. This file describes the independent checks, the pinned replay and their limits.

## Independent finite checks

[controls.py](controls.py) uses standard Python integer arithmetic, symbolic input letters and prescribed event times. It imports no parent files and executes no input table. Reproduce from the checkout root.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census
python3 -B "$here/controls.py"
```

* I traced preparation and restoration on every binary string of widths zero through six for five delay factors and five slowdowns, including one slowdown outside the dyadic family to stress the residue rule. In 3,175 preparations and 44,058 row boundaries the last visible tick advanced exactly at the specified opportunity. This models the two relevant head positions and the contents of the first tape during preparation.
* I derived the last visible original tick from the remaining budget. A cutoff of minus one is distinct from a cutoff of zero. Starting at the last active width and multiplying the budget by four toward shorter widths gave 1,377 bins, 718 with even normalized index and 659 with odd index. All 63,762 width comparisons agreed on the complete initial segments of visible times. The samples cover target widths from zero through 80 and exponents from zero through 16, including parameters outside the eventual input guards.
* With illustrative table lengths 101 and 102, charging the same total bin length to both tables changed the difference for the immediate-acceptance population in 1,241 bins. An extra terminal tick lost the target boundary in all 1,377 bins. Ignoring the saved residue at the first long row lost it in 408 bins.
* I checked 180 finite populations of words carrying bags of event times, including empty bags, duplicates, time zero, the deadline and one tick late. Some bags are more general than the times of a legal machine with a single halt. The word difference agreed in every case. Counting repeated times changed 160 answers.
* With maximal clipped errors all of the same sign, 1,095 nonempty residual bins obeyed the squared envelope and ten more had no residual terms. I also checked 360 ratio comparisons at five offsets for lengths one below, at and one above powers of two of the form $`2^{2^n}`$ with $`4\le n\le15`$. The description lengths were nine and $`9+n`$. This tests slow growth independently of any estimate's convergence rate. The degree of branching is charged by the worst-case row bound in the hand argument.

The tests are arithmetic controls. They do not compile literal tables, search histories or prove universal convergence. In particular the sample code lengths test framing arithmetic only.

## Lean coverage

My files and the parent's files used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with zero trust and warnings as errors.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in Bands Uniform; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$f.lean"
  done
)
```

[Bands.lean](Bands.lean) uses natural subtraction and the base-two upper logarithm. `nextPower` and `scale` give the normalized budget. `fits` verifies the exact inequalities needed by the parent's isolation lemma. `finiteBox` bounds both dyadic parameters by constants depending only on an enclosing interval. `clockBox` gives bounds after the unary scan. [Uniform.lean](Uniform.lean) proves the cleared weight estimate and the pointwise and uniform limit lemmas using [Mathlib's Tannery theorem](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Analysis/Normed/Group/Tannery.lean#L23-L42). The eight printed axiom lists use only `propext`, `Quot.sound` and, except for `scale`, `Classical.choice`.

The link between a literal unary table and the scheduled ticks, polynomial description size, the common time exponents, arithmetic on actual binary outputs and the interpretation of the signed rows are hand arguments. The new files stand alone. I checked the interface to the parent's statements by hand.

## Replay at the designated revision

```sh
set -eo pipefail
rev=89f9e1de27be716996a0f8f5e3fec8776de91c21
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census
python3 -B - "$rev" "$src" <<'PY'
import subprocess,sys,tempfile
from pathlib import Path
rev,src=sys.argv[1:]
with tempfile.TemporaryDirectory() as d:
    for f in ('bounds.py','delay.py'):
        Path(d,f).write_bytes(subprocess.check_output(['git','show',rev+':'+src+'/'+f]))
    for f in ('delay.py','bounds.py'):
        subprocess.run([sys.executable,'-B',f],cwd=d,check=True)
PY
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in Delay Isolation Tail; do
    git show "$rev:$src/$f.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  done
)
```

The two timing results, four isolation results and three tail results passed. Their axiom reports match the [parent's record](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/checks.md#reproducible-checks). The scripts reproduced 14,440 delay cases, 242,319 comparisons, 63 synthetic pairs with 49 misalignment errors, the one-tick control, 1,770 residual bins, 41,308 finite bounds and 149 moving-index arithmetic checks. The last tests use representative lengths. Replaying them gives no separate verdict outside the three statements.

## Comparisons and priority

* [Goldsmith, Ogihara and Rothe, preprint v1, Theorems 3.4 and 3.5](https://arxiv.org/pdf/cs/9809002v1#page=9) study exact length censuses via unary counting classes. [Theorem 4.2](https://arxiv.org/pdf/cs/9809002v1#page=15) concerns enumerating short lists containing the exact count. Here the allowed additive error can cover many integers and the mixed observation varies the deadline with the width. [Journal identifier](https://doi.org/10.1006/inco.1999.2810).
* [Hartmanis and Stearns, Theorem 2, page 290](https://www3.risc.jku.at/people/schreine/courses/compcomp/HartmanisStearns1965.pdf#page=7) compare sequence-generation classes under constant changes of clock. The present identity needs the precise last visible row on each input, including when the origin is blank. A time bound up to a constant does not give that identity.
* [Chen, Müller and Yokoyama, preprint v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) record a parameterized equivalence for exact-time blank-input decision. This is different from approximate populations of data words under inclusive deadlines. [Journal identifier](https://doi.org/10.1017/jsl.2024.44).

I searched the program and history indexes and the academic index using census functions, length estimates, tally sets and related timing terms, including semantic search. I checked primary statements and sampled references and citing records for the preprints and available journal identifiers, including the [1965 paper](https://doi.org/10.1090/S0002-9947-1965-0170805-7). The local snapshots included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026, July 2026 Crossref links and selected OpenAlex updates. The history index and some vectors were stale. Citation coverage differed across editions and some reference lists were empty. These comparisons are for attribution only. Priority remains open.
