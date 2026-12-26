# What was checked

These are author checks. They verify parts of the argument, with the graph construction, hypotheses and asymptotic applications still requiring mathematical review.

## Proof checks

* [Trace.lean](Trace.lean) proves `Inactive.extremes` on the whole site cube, including coordinates outside the image of the endpoint map. `fixed` and `noMatch` rule out an allowed injection at a verified low start by induction backward along the records. `remainingPair` excludes both constants and both wires after restoring a frozen vector. The proofs take the local transition rules, monotonicity, or the restoration and freezing hypotheses as appropriate. They do not assume a sparse setting of the nonendpoints.
* [Exchange.lean](Exchange.lean) proves `maxReject` for finite flags and `oneGap` for a perfect permutation with one possible new edge. `exchange` proves exactness on tuples from the lower and upper test witnesses in [the dummy exchange](repair.md#exchanging-a-dummy-path-for-the-failed-copy). Existence of the actual wiring, the two trees and the test witnesses is argued there.
* [Closure.lean](Closure.lean) uses **all** valid binary covers in [the trace simulation](traces.md#a-positive-simulation-from-traces). `Inactive.Closure.below` proves descent below the initial bits, `preserve` protects memberships and `stable` proves stabilization in at most the number of indices. `cover` gives the two-child implication from the distributed constraints. `safe` proves the comparison on any input by induction on signal derivations. A shared DAG supplies one derivation per gate. This induction has no cost interpretation. The count uses distinct triples in the constructed circuit, together with the minimal observed output terms.
* [Walk.lean](Walk.lean) imports the [relative inequality](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/RelativeShearTranslation.lean#L172-L176) at the pinned revision and prints its axioms. `Inactive.fewExpensive` proves the small-set second-moment estimate for the price bound (6). Use $`T`$ for the starts reaching the threshold with probability at least $`\epsilon`$ and $`\rho^{2i}|A|`$ for the budget. The joint spectral estimate, use of the price bounds to obtain fractional simultaneous loads, rounding and circuit assembly are paper arguments in [walk.md](walk.md), [load.md](load.md) and [network.md](network.md).

All four files passed with trust zero and fatal warnings. `fixed`, `noMatch`, `remainingPair`, `below` and `preserve` report no axioms. The other eight new declarations and the imported relative inequality report only `propext`, `Classical.choice` and `Quot.sound`.

**Additional checks after (18).** [Boundaries.lean](Boundaries.lean) proves `Inactive.Boundaries.clauses` for (20). If two different choices of a failed block and one high bit per pair falsified the same clause, their coordinatewise union would falsify it too. That union accepts. `terms` gives the dual count for a product of pair disjunctions. Pin the other row of each two-by-two component high in [the DNF comparison](limits.md#counting-the-two-boundaries) to obtain this version. Closure of a clause's false set under union and of a term's true set under intersection still holds after repeating or fixing wires. `safe` is the monotonicity implication for (21). These three declarations passed under the same options and report `propext`, `Classical.choice` and `Quot.sound`. The size of a reply alphabet, number of permitted local path systems and their installations on the actual matching graph are mathematical arguments.

## Finite checks

[checks.py](checks.py) has no dependencies outside the standard library. The numbers below describe finite test inputs only.

| Control | Observations |
|---|---|
| Two disjoint pairs on six sites | Across 2,880 words the checked starts agree on every site assignment. Letting the unchosen pair feed the first disjunction produces 405 errors. Removing its start check gives 540. |
| Local obstruction | None of 89,280 combinations of six-label permutations and low records of lengths one through five works, including repeated visits. |
| Bridge and exchange | With two original labels, two roots and four site labels, all 64 edge and site words agree with the repair condition. Four maximal negatives become disjunctions. For two variable factors and two dummies, the order comparisons cover 49 accepting and 207 rejecting tuples. |
| Donors and headers | In 7,168 eight-donor cases with two selected, every other subset is inert under its worst allowed extra flags. The 64 binary four-hop headers with two-bit payloads preserve ordinary delivery and the all-zero contamination test. |
| Rounding | 22,344 modular moves at three small moduli check both changed digits. A further 34,992 combinations of observed error vectors and three-step words test the error recurrence. |
| Accepting traces | 128 seeded DAGs on four inputs use a fixed outer conjunction of two disjunctions. With all true words and with just the minimal ones, all 4,096 evaluations satisfy the gate inequalities and give the exact output. There were 61 repeated proper union traces. The longest strict iteration took two rounds. |

The small controls abstract away the split ports, scale of the graph, asymptotic widths, spectral gap and global routing. In particular the bridge test enumerates permutation terms on fixed labels with the two trees contracted to roots. It does not test the spatial placement theorem. None of the checks establishes the unrestricted identity or an improved negation budget.

[tests.py](tests.py) checks the stronger comparisons on small fixed truth tables.

* Twelve assignments to two sites and a common or increased ordinary graph give the required conjunction, disjunction and bypass. The long outward and return tracks are contracted to single arcs. The original short cycles are left present throughout.
* With four single-path dummies for the four maximal negatives of the two-by-two graph and two variable copies, all eight negative systems have distinct endpoint sets. The test checks 49 lower and 512 upper comparisons, including all choices of the failed copy and its maximal extension. Replacing the missing dummy by a raised bypass loop inside the same retained set gives 49 lower and 288 upper comparisons with one maximal extension per failing copy.
* Up to four pair positions, the DNF test counts all minimal positives of a product of disjunctions. The CNF test counts maximal negatives in the two-factor product of ORs of paired conjunctions by checking the **whole product** after adding each missing bit. At four positions the two counts are 16 and 32. All 2,048 combinations of local words and subsets of the four possible controls check (21) in the small repair instance.

## Replay

Run from the repository root. I used Python 3.14.0, Lean 4.38.0-rc2 and a cached build in the [pinned environment](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier). The commands include a clean setup with [the earlier host script](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py). The setup needs Git, curl and elan.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-inactive"
python3 -B "$ticket/checks.py"
python3 -B "$ticket/tests.py"
scratch=$(mktemp -d)
export PATH="$HOME/.elan/bin:$PATH"
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket"/*.lean | sort -u)
  for file in Trace Exchange Closure Walk Boundaries
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file.lean"
  done
)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
