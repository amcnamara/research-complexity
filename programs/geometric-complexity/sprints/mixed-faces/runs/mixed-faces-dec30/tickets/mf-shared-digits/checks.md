# Checking the shared digit obstruction

The [explicit collision](collision.md) is pinned at `72f0d113b503bdf6a54d80222ab3c0fbe28519a0`. The [width theorem](sharing.md) is at `7dea004bd238359770962210aa54e295094fad47`. The [formal checks](Sharing.lean) are at `e8c83c2cb7bb285802c42ed4052781a8e24dc780`. These are author results. Independent review and priority remain open.

## Replay

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-shared-digits
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sharing.lean")
node graph/github_math.cjs "$d/collision.md" "$d/sharing.md" "$d/checks.md"
```

The [Python replay](replay.py) uses integer units of $1/24$ in the lift. For $`k=r=2`$ and $p=m=256$, it computes the barycenter using only the block pattern masses and scaled opposite means. These suffice because each scalar is an indicator times a single and the residuals are linear. It sends the scalars to their destination columns, then verifies each equation by summing from its sources. The first two selector weights are $`1/3,2/3`$ and all others vanish.

* At zero-based position 240 the physical address uses digit zero for every pattern of the first label and digit one for every pattern of the second. Increasing the diagonal entry from $1/3$ to $5/12$ preserves both signs of the bounds and all equations of the active group. The selector loss and bank penalties stay zero. This violates the required face identity.
* Using common addresses, 57,600 of the 65,536 entries had enough slack for an independent change of either sign by $1/24$. With invertible affine permutations of the position index depending on block and orientation, 57,590 did. The script checks every margin and one simultaneous alternating choice in each case. The general lower estimate in (4) of the collision proof is 49,152 here.
* The displayed count in this case is 591,362 inequalities for masses and guard, 262,144 for tables and 167,772,160 for the arrays, including both copies in both orientations. Inactive groups use the zero assignment. The subcubic count concerns growing $r=k$.
* At $k=2$, $r=4$ and $p=m=65536$, two zero selectors belong to the very same group. The second replay checks just the four affected columns at one diagonal entry with distinct label digits. Six negative residual coordinates cancel scalar contributions to give the required zero leading entries. The change by $1/12$ remains feasible. The untouched columns are supplied by the mixture in §2 of the collision proof.
* The final arithmetic checks cover the occurrence maximum through 100 labels and the indicator example following (5) of the width proof through six bits.

## Formal and remaining coverage

Lean 4.19.0 ran at trust zero with warnings fatal. All five `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Checked statement |
|---|---|
| `perturb` | A real direction zero at all tight signed residual bounds allows a common positive step for all residuals, in both directions. |
| `interpolate` | Evaluations on any finite determining set of a real function space linearly generate each other evaluation. |
| `noSmallRectangle` | If the zero rows and columns separately determine the two spaces in (4) of the width proof, their signed sum vanishes identically. |
| `incidence` | The bound $`h(3/4)^h\le81/64`$ holds for every natural $h$. |
| `rankProduct` | The surviving affine dimensions give $`uv\ge mg/2`$ under the sum and range hypotheses of (7). |

The passage from digit activation to exposed faces, the count of unused digits, the kernel dimension in the linear measurement extension, the expected rank argument and the successive restrictions of the signal spaces remain hand proofs. The replay uses the advertised section. The width theorem requires the existence of one section of the stated kind, without assuming that every preimage has this form.

## Decision to revisit

A fresh test should specify the atom images for a scheme whose different array positions can use **different nonlinear information about both banks**. Before testing its width, check for a common pair of signal spaces on a rectangle with at least $`2^{\delta m}`$ words on each side, for fixed $`\delta\gt0`$. If these spaces have total dimension $`O(m)`$ on a positive fraction of labels, (5) of the width proof still forces cubic order at balance, even after excluding $`o(m^2)`$ dimensions of exceptional functions per such label. Escaping that test would leave the unequal-weight collision and all other prescribed mixtures to check. The unrestricted outer order remains open.
