# Verification and replay

## Formal scope

[Loss.lean](Loss.lean) verifies the finite bound (1) and the summation in (6) using natural numbers. No probability library or independence premise is used. The label type $X$ has $`N=2^{4L}`$ elements. In `TraceLoss.Step` the set `event v` lists labels whose witnesses drop signal $v$. Each physical pin $e$ has a source signal and a destination gate. The raw inputs allowed to change form `input`.

The following translation of a positive acyclic circuit is a mathematical step. Pick the distinct target gates and one allowed word per target. Take topological rank for `rank`. Since every signal only decreases from a fixed starting value, identical child fall bits determine identical final values. This gives `localRule` at each gate and at fixed sources. Each falling target has a falling pin, giving `paid`. The assumption `hit` concerns the label's own target. `paid` also covers falls of that target at other labels. These hypotheses do not bound how many pins share a source.

* `shortCount` bounds the number of small subsets by adding at most one symbol at a time. `Step.hitBound` charges falling selected gates to different pins.
* `Step.recover` proves the induction from the rare boundary to all rare signals. `Step.atScale` proves (4) multiplied through by $`8rN`$ with threshold count $`H=N/2^r`$.
* `Step.reverseCharge` sums the upper bound using the same labels and events at every scale. `Step.bands` sums the lower bound over dyadic intervals. `Step.oneStep` gives $`dL\le32(m+W)`$ for $`L=2^{d+d}`$ under the bound $W$ on the number of falling pins for each label.
* `chain` sums the inequality for any finite set of steps whose falling pin sets are disjoint. Applying this to the large steps uses a maximizing choice at each visit. Disjointness follows from monotonicity along the chain.

All seven printed declarations pass with trust zero and fatal warnings. Each reports only `propext`, `Classical.choice` and `Quot.sound`. Selection of witnesses, the circuit interpretation of these premises, the stopping rule, the asymptotics, the graph constructions and the application of the previous matching and simulation results are paper arguments. This is author verification.

[Cover.lean](Cover.lean) checks parts of [the component consequence](components.md). The two shores are given as disjoint unions indexed by the same components. `positive` preserves a chosen local cover on a positive word under exact slot simulation. `assemble` combines the chosen bijections on an arbitrary word using the pointwise inequality on slots. `flatten` combines their meet requirements, and `active` bounds the number of components given a varying slot in each. The component decomposition, existence of the covers, implication from a nontrivial cover number to a varying position, and the asymptotic comparison are mathematical steps. Under the same options `positive` reports only `Quot.sound`, `flatten` uses no axioms, and `assemble` and `active` report the three standard axioms listed above.

## Finite controls

[checks.py](checks.py) uses exact truth tables without external dependencies. These tests use the pair representation from [the controls](controls.md), abstracting away the large fixed graph constants.

* For widths two through nine, all words have the asserted gate and pin losses of the prefix construction. Width nine gives eight gate losses and 526 pin losses.
* For four blocks of three pairs, the common circuit has 96 gates after pair preparation. The table counts every physical OR with incomparable child high sets, retaining distinct proper unions. For each choice of free block the other three range over all 27 nonempty-pair patterns each. Partial means at least one fixed block has both single-high and double-high pairs.

| Other blocks | Sections | Range of $u$ | Sections with $`u=0`$ |
|---|---:|---:|---:|
| All high | 4 | 12–12 | 0 |
| All minimal | 2,048 | 12–14 | 0 |
| Mixtures of high and minimal | 864 | 0–4 | 384 |
| Partial | 75,816 | 0–10 | 27,408 |

* After contracting the split paths the two-label physical test gives the pair disjunction on all four inputs. Three independent choices give eight incomparable slot vectors.
* On 256 seeded shared DAGs with 40 gates each, the test chooses one dropping word per possible target gate. It compares records with the full rare losses for each frequency cutoff, checks the multiplicity bound on rare targets per record and sums the weighted boundary sizes. There were 7,634 labels, 1,390 circuit and scale combinations and 4,402 witnesses beyond the first occurrence of each loss pattern. These small examples test the accounting. The asymptotic estimate comes from the proof.

## Replay

Run at the repository root. The proof used Lean 4.38.0-rc2 and [mathlib at the checked revision](https://github.com/leanprover-community/mathlib4/tree/3b556f815b813d7d43e156c4ffc2c07abb413ce0) in a cached [Frontier environment](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76). Its Lake manifest digest matches the [setup script](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py). For a clean replay use Git, curl, elan, Python 3.12 or newer and Node. The finite checks used Python 3.14.0.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-traces"
python3 -B "$ticket/checks.py"
scratch=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket"/*.lean | sort -u)
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Cover.lean"
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Loss.lean"
)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
