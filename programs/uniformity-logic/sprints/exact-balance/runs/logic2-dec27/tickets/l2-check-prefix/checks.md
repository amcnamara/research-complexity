# Testing the two windows and the delayed cutoffs

The CHECK target is [the unary table argument](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#two-long-intervals-of-prefix-arguments). The tests here cover arithmetic consequences. The graph image is a premise.

## Independent tests

Run from the checkout root.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix
python3 -B "$here/audit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/Delay.lean")
```

[The Python controls](audit.py) produced

```text
layouts, endpoint pairs, dyadic exponents (792, 9504, 3696)
error patterns, wrong, smallest bad counts (1171875, 103777, {0: 2, 1: 3})
capped boundary cases 102900
```

* I generated legal suffixes directly from lengths. Two zero-row headers represent immediate acceptance and permanent rejection. Two artificial fields exercise binary carries. For each field the current bin has either no hits, only the specified progression, or every legal suffix. The neighbor gets every syntactically legal suffix regardless of its table. Hits just outside both bins shift the baseline. I crossed the **different** extreme offsets of the two windows, checked all dyadic residues for three choices of $`(c,d)`$ including $`(1,1)`$, and tested the exact exponent losses. An empty word can first occur at offset $`D/2-1`$. Extending the second window to include that position produced one spurious count in every synthetic worst case.
* For $`Q=4`$ pairs and $`W=8`$ copies I crossed all eight signed errors from $`\{-5,-2,0,2,4\}`$ with true gaps $`0,8,9`$. Each wrong vote over the four pairs cost at least $`QW/4`$ total absolute error. With true gap zero, two right spikes of four can force a tie. Alternatively, two pairs of errors $`(-2,2)`$ can force the same mistake with **no** error strictly above two. Strictly increasing the error cutoff would invalidate the count. The initial trial grid confined to magnitudes at most three missed the single-spike witness. The recorded grid includes both threshold-sized spikes and the strict overshoot. A separate shift test checks algebraic cancellation of equal offsets, independent of their cost.
* The boundary controls compare the exact maximum against the truncated decision for synthetic times and horizons including values just below, at and just above the query. There is no simulation of a universal language or a claim of exhaustive machine coverage.

[The Lean file](Delay.lean) passed Lean 4.19.0 with warnings as errors. The seven checks of axioms reported only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| Lemma | Established | Supplied premise or limit |
| --- | --- | --- |
| `spacing`, `insideWindows` | Raw endpoints lie before the first quarter ends, even for different offsets. | Gap for each adjacent index. The local parameter $d$ denotes quarter width. |
| `pairCost` | One wrong pair costs at least $`2d`$ in absolute error and has an endpoint costing at least $d$. | The two cases of a wrong comparison with $`d=W/4`$. |
| `cutoff`, `contained` | A jump is returned exactly when the full boundary fits. The horizon term contains all selected sizes above the lower cut. | The report after $n$ steps agrees with the true finite time and horizon. The tower term is the parameter $a$. |
| `located` | Iterating correct jumps returns an interval containing the query. | Starting lower bound and enough stages. |
| `density` | A finite endpoint inequality for the lower bound on the upper density. | At least half the interval is bad and $`v\ge ku`$. |

These lemmas do not formalize the table construction, the search termination argument, its simulation cost, the limiting argument or the exact spectrum.

## Replay of the pinned parent

All eleven files in the pin matched their SHA-256 digests using `git show`. I replayed the CLOCK tests and separately kernel-checked the parent Lean file. A replay with the checkout's local mathlib dependencies is

```sh
set -eo pipefail
rev=9b415c08615df37e88165c6129bac9bae40ccdfd
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide
python3 -B - "$rev" "$src" <<'PY'
import subprocess, sys, tempfile
from pathlib import Path
rev, src = sys.argv[1:]
with tempfile.TemporaryDirectory() as tmp:
    for f in ["controls.py", "panels.py", "fields.py", "addresses.py"]:
        data = subprocess.check_output(["git", "show", rev + ":" + src + "/" + f])
        Path(tmp, f).write_bytes(data)
    subprocess.run([sys.executable, "-B", "addresses.py"], cwd=tmp, check=True)
PY
git show "$rev:$src/Pairs.lean" | (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
)
```

The pinned tests reported 9,696 head probes with both choices and 261,888 numerals, 553 layouts and 3,318 offset pairs. The ten printed axiom reports in `Pairs.lean` used only the same three standard axioms. The head lemmas assume the unique zero position for a probe. The windows argument assumes the count gaps, disjointness, range and wrong majority. Its threshold argument $`2d`$ is compared with twice the absolute error. For $`d=W/4`$ the reported large entries therefore include equality at $`W/4`$.
