# Verification at the interfaces

Read [the theorem and construction](proof.md) and [the separate test of the older slices](slices.md). The budget $k$, the active sets and the source root are never parameters to the host constructor.

## Lean

The two local files passed with Lean 4.19.0, mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero and warnings treated as errors. The printed axiom lists are given below. No local rebuild of the external lifting release is asserted.

* [Skeleton.lean](Skeleton.lean) proves `tuple_bridge` for the whole ambient alphabet. With two retained coordinates $`i\ne j`$, an intermediate tuple can agree with the first tuple on $i$ and the second on $j$. Transitivity then suffices. The hypotheses are provided by the cell trees. If just one coordinate were retained and all paths had to use its cell trees, different values of that coordinate would be disconnected.
* `round_cut` proves the division-free cut inequality (3) from the split count, rounded link and volume bounds. The graph reasoning that establishes those three hypotheses is by hand. The rational statement suffices after decreasing expansion constants to positive rationals.
* `successful_step` formalizes the antitone extraction in (5). It even suffices to use the index $i$ of the current step, starting at zero, as the numerical threshold instead of jumping directly to the saved row's rank. Failure forces rank at least $`i+1`$ for the next negatives. The lemma allows a different history and different input maps at every step. Use $`2^j`$ steps for $j$ actual NOTs, padding varying private domains by surjections if necessary. Histories can record arbitrary streams of row choices. Whenever an earlier row is needed, it is an address assignment, so the pointwise nesting hypothesis holds even for hypothetical histories.
* `uniform_bound` proves the final integer scale split. Decrease $`\rho`$ to $`1/d`$ for some positive integer $d$. In this lemma $q$ is the **number of pieces**, $A$ is an integer with $`v\le An`$, $`L=\lceil\log_2 n\rceil`$, and $`B=\lfloor\log_2(2C_k+1)\rfloor`$. Every $`t\ge L`$ with $`tdq\le n`$ gives $`t\le MB`$ by (4) and (5) with one fixed $`M\ge1`$ for sufficiently large $n$. The port bound gives $`L\le B`$. The lemma derives $`v\le A(M+1)dqB`$, including when no large $t$ fits.
* [Guards.lean](Guards.lean) proves `bounded`, `lengths`, `correct` and `separates` for binary words. The last two check the AND and OR sweep on all matching words and every first mismatch with arbitrary later cut inputs. The cut output is required correct only on ties. The circuit argument that supplies the prefix condition and counts gates remains by hand.

The first three skeleton theorems use `propext`, `Classical.choice` and `Quot.sound`. The last and the three rank and comparison results other than `lengths` use `propext` and `Quot.sound`. The lengths theorem uses `propext` alone. These statements do not formalize the entire family, restrictions or DAG theorem. For the latter see also the earlier [conditional transport lemmas](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/checks.md#machine-checked-transport). Here the source is $`B_S`$, the decoded tuple names its socket, the data paths run inside cell trees, and the feed path runs inside the chosen unit tree. No minor routing is needed.

## Finite test

[replay.py](replay.py) starts with the four-cycle and a diagonal, so link degrees vary even before choosing an induced piece. Each run constructs one physical guest, then pads it by a prescribed order difference of 37 and attaches a cubic core. For the finite core the input to cycle splitting is another cycle and a diagonal. All physical edges, including the links of the requests, are tested for simplicity and all final degrees are checked. The first core vertex is the only charge.

| Alphabet | Cycle length | Guest vertices, edges | Host vertices, edges | Ports | Exhaustive rows | Additional row tests | Failures without mask |
|---|---|---|---|---|---|---|---|
| 2 | 4 | 324, 478 | 701, 1,402 | 11,216 | 5,184 | 818 | 22 of 24 |
| 3 | 4 | 1,152, 1,715 | 2,367, 4,734 | 37,872 | 197,154 | 986 | 20 of 24 |
| 2 | 5 | 356, 518 | 781, 1,562 | 12,496 | 0 | 1,904 | 20 of 24 |

Each host is tested on the partition into singletons, both crossing partitions into adjacent pairs and the full set. The first host gives union sizes 264, 288, 288 and 324 in that order. The program checks disjointness within each partition, exact induced edges and that an upper envelope for subsequent negatives is below a saved positive. It tries every connected nonempty subset and the first and last possible source cycles for its charge, coinciding for a singleton. Even a singleton has a source cycle. For $`L=4`$ all source address assignments are tested at sizes one and two. Other tests use constant, one-change and seeded random rows. Counts include repeated tests across roots.

Exterior trees first solve the actual host equations. The internal mask then moves the adjusted odd charge to the chosen anchor. For each enabled path the code evaluates the affine defect forms on the physical edges. Bit zero is a constant, and each source table entry has its own coefficient. Form equality covers **every** Bob column for each tested row. The deliberately omitted mask leaves an extra nonzero constant defect vector in 62 of 72 cases. Two or four cases per host happen to have the right charge already.

The two binary-alphabet runs check (3) on 41,618 and 592,434 nontrivial source cuts up to complementation, with $`h=1`$ verified on the induced skeleton sets. Additional tests check order differences from 32 through 9,999 and every even core order from 96 through 998. None of these small instances tests the external exponential theorem, the asymptotic expansion of the core family, or the full guard-to-circuit compilation.

## Replay

From the repository root with the sibling mathlib build available, run

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" --version
for file in Skeleton Guards
do
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
done
)
```
