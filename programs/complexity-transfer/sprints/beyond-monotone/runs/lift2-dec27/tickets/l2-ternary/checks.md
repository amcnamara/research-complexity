# Verification record for one ternary cell

The [section and subdivision results](transport.md), [direct degree obstruction](degree.md) and [partial assignment comparisons](partial.md) are mathematical arguments. The following checks isolate their local premises and adverse cases.

## Lean declarations

Lean 4.19.0, commit `6caaee842e94`, with the sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Both files run with trust zero and errors on warnings.

* [Parity.lean](Parity.lean) treats tuples as edge-indexed functions with unused arguments ignored. `edgeLaw` checks (3) locally. `scoreNeg` sums both ends and interchanges the sums, and `noFlip` compares any two sections of the same negative word. `changeOne` interpolates two sections one vertex at a time. `obstruction` gives the parity change on a positive containing a nonempty negative section. `andSlices` proves the two-slice AND alternative with arbitrary input types. Its test requires two complete sections differing in one place. On a word with at least one tuple per vertex, this is the local test in (4) by choosing the remaining tuples freely. The premise holds on positives, and either test rejects negatives. The gate implementation, OR alternative and physical DAG counts are by hand.
* [Stars.lean](Stars.lean) represents wildcard by `none` and an actual letter by `some` over the two-element field. `sameBit` proves uniqueness on passing cells. `validAtStar` constructs both completions from a passing star with correct parity. `forced` proves uniqueness on incident edges for at most one wildcard. `subcubic` excludes two omitted endpoints of the same local comparison, using disjoint wildcard sets. `across` checks equality of a forced rail and the opposite endpoint's Bob completion, using precisely the matching-letter requirement. `witnesses` and `restricted` give the two inclusions for rail XOR, including absent rails. The whole circuits, cost bounds and minor construction are by hand.

All thirteen `#print axioms` statements were inspected. `sameBit` uses no axioms. `edgeLaw`, `validAtStar`, `witnesses` and `restricted` use `propext` and `Quot.sound`. The remainder use these two and `Classical.choice`. No polynomial calculus or external theorem was rebuilt.

## Finite tests

[verify.py](verify.py) uses exhaustive products and no randomness. It checks both maps of (10) on the generating positive and negative words. All operations in those maps are monotone, so these are the extremal tests for both closures. In particular the provisional rail test takes bits from a completed tuple but requires agreement on the original displayed letter. The implementation computes the negative image and checks existence of **some** valid enclosing partial-assignment column, without prescribing which one.

* Complete graphs of orders two, three and four use every odd charge, plus one five-vertex example with three charges and degrees from one to three. There are 6,189 row tests and as many column tests, 920 partial assignments and 2,194 negative columns where dropping the matching test on rails fails even allowing **any** new Bob witness. The orders two and three include all 610 negative sections and 1,410 unions of nonempty negative words with coherent rows. The complete graph of order five with cyclic Bob wildcards checks the degree-four counterexample separately.
* For the cycle construction use one charge on each complete graph of orders two to four and the two-vertex graph with five parallel links. Compare a monotone rail computation with the independently extended assignment at all 146 partial assignments, in both directions of the order. The cycle starts at the charged attachment, and the propagation proceeds backwards, so each varying internal label uses a suffix in this ordering. Over 10,676 ordered input pairs verify absence of vertex answers and the decoder condition for **all** 63,228 failed cells.
* For the prefix of (6) on a complete graph of order four with one charge, test every private pair. Among compatible pairs there are 20,480 hits and 26,176 no-hit pairs. Check each first hit as an actual incorrect star and the affine support bound on the distinct surviving logical words at every Alice choice. This tests the support step. The polynomial and graph degree bounds remain hand deductions.

## Replay

From the repository root with the indicated Mathlib build available, run

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ternary
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" --version
for file in Parity Stars
do
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
done
)
```
