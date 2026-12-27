# Independent checks of the explicit regular family

These tests concern the [fixed eight-port host](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#L111-L129) and the [cell construction](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md). The smaller alphabets exercise the construction. Only the integer endpoint test uses the actual lifting alphabet.

## Physical ports

[ports.cpp](ports.cpp) independently builds the address trees for $`M=2`$, including the split edge and the three-way charge center. It puts each of the three attachments of a guest vertex at a distinct height on its column or its single extension. Two internal attachments use distinct edge rows. An external one lies higher. The median attachment is the branch point. Discard the two unused tails. For each guest edge the test walks from median to median, along the columns, turns and connecting wires.

The test expands **every unit step** into its two shear edges, including the reverse steps. It checks the defining permutation at every visited outgoing or incoming port. At each interior fine point the two ports must differ. At each branch point the three ports must differ. Sorting the combined list of interior points and one copy of every branch point detects repeated vertices, including self-intersections. This check is global across the cells and both directions of travel.

Inside each port cycle, delete the edge from port seven to port zero. The path between two used ports then has length their absolute difference. For three used ports put the guest vertex at the middle port. Its two nonempty arms use the intervals to the extreme ports and the third uses no cycle edge. Thus the matching and cycle counts below are actual subdivision edge counts. The construction does not allocate the rest of the host.

| Coarse side | Host side | Guest vertices | Guest edges | Distinct fine points | Matching edges used | Cycle edges used |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 800000 | 218 | 327 | 7124499 | 7124608 | 7129816 |
| 2 | 1600001 | 842 | 1263 | 28492275 | 28492696 | 28512808 |

All external moves return to their own coarse cell in the first test. The second has nonintegral cell spacing, repeated coarse neighbors and fixed points. Both use all eight matching ports and include coordinate jumps longer than half the modulus. The proof for general parameters still needs the geometric argument.

## Clauses and thresholds

[clauses.py](clauses.py) enumerates the 128 assignments to the two endpoints and five private bits. Keeping all seven clauses forces the directed implication. Deliberately setting the endpoints to one then zero while leaving the private bits one exposes a false auxiliary clause. This is why the positive test copies the same address and table on the whole cycle.

The test also covers all 2,520 labelled partitions of eight uses into four pairs and every row and column input for one copied bit. Independently building the incident stars by inverse moves, it shuffles the occurrences of each edge and the triples of private variables with fixed seeds. At $`q=1,2,3,5`$ it tests both pad sizes $`\ell=2`$ and $`\ell=192q+97`$. It checks arity, distinctness, every occurrence count and the pullback of every label symbolically. Only the $`32q^2`$ star labels survive the copy and pad map.

At $`M=2^{32784}`$ the script uses integer square roots and exact products at 24 endpoint cases. For $`k=1,2,3,101`$ it takes $`q=kL`$, $`q=kL+1`$ and $`q=(k+1)L-1`$, at both extreme admissible lengths for that $q$. It also checks the excluded multiple of three just below the threshold. It does not materialize any such graph.

## Formal coverage

[Costs.lean](Costs.lean) checks the following steps.

* `middle` derives the middle cut estimate from the spectral cut bound in integer form and the cycle rounding inequalities. With $`h=k^2`$ and $a$ eight times the number of retained cycles, the base inequality is $`a(8h-a)\le72h(c+r)`$ for $c$ matching crossings and $r$ changed ports.
* `ceiling` gives both sides of the rounding for $`d=\lceil4k^2/135\rceil`$. `exponent` uses the upper endpoints of the two floors, $`q\ge3`$, $`k\ge1`$, and $`4k^2\le135d`$, $`d\le256z`$ to obtain $`N\lt576\cdot4\cdot8640L^2z`$. The interpretation of $z$ as $`\lceil\log_2(2s)\rceil`$ and the final logarithmic inequality are by hand.
* `private_bits` and `consistent` check the seven clauses, including the all-one extension at equal endpoints.

The first three declarations use at most `propext`, `Classical.choice` and `Quot.sound`. Both Boolean declarations use no axioms. The geometric placement, choice of constants from the external results and full composition remain hand arguments.

## Replay

From the repository root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The larger port test reserves space for 32 million 64-bit point identifiers.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-regular
python3 -B "$d/clauses.py"
python3 - <<'PY'
import subprocess as sp, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'ports'
 sp.run(['clang++','-std=c++17','-Wall','-Wextra','-Werror','-O2','programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-regular/ports.cpp','-o',exe],check=True)
 sp.run([exe],check=True)
PY
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Costs.lean")
```
