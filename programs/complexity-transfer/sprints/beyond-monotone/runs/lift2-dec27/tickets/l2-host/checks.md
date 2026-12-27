# What the host reduction checks

The [hand proof](proof.md) uses a fixed label for each host edge even though its enabled paths change with the row. The checks here target the interfaces where a mislabeled wire or one extra legal output would invalidate the reduction.

## Machine-checked transport

[Routes.lean](Routes.lean) imports the [historical incidence and cover lemmas](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/Transport.lean) at `b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3`. The imported transport lemma treats a fixed incidence matrix and a single owner per wire. Here the owners and endpoint injection can vary with the row. The new hypotheses require one decoder that is a left inverse on every selected image and one Bob datum per wire compatible with **all** enabled uses. Feeds of the unit bit are disjoint from enabled data paths.

`HostRoutes.Walk` records the incidence column and parity of edge usage at each step. Opposite signs agree over $`\mathbb F_2`$. The following declarations are checked with Lean 4.19.0 and the pinned Mathlib.

* `ends` derives the endpoint identity from the steps of a walk. Simple paths in the subdivision supply walks whose edge parities are their indicators.
* `Routes.vector` derives the whole defect identity from the walks, the private tables and the odd host charge. Its public correction adds the walks to the special anchor from each vertex where the charge difference is one. Taking those walks in one rooted spanning tree gives the subtree formula in the proof.
* `Routes.fromHost` takes a gadget with a fixed row embedding reading either column entry. It converts a size $s$ cover to a size $s$ cover of the source relation. `Routes.index` and `Routes.ip` instantiate both full products. All five printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

The source uses $`\mathbb Z/2`$ for Bob's bits. Identifying false and true with zero and one gives the Boolean table convention of the release. The source graph, counting, guest construction, minor and its conversion to walks, and the threshold are hand arguments. This file does not import the external lifting or degree development.

## Adverse cases

[replay.py](replay.py) builds the trees on the complete graph on four vertices with one edge subdivided. The minor model includes branches where all three attachment points coincide, just two coincide, or all three are distinct. The only host charge lies at the end of an unused pendant bridge attached to a data path interior. Its correction crosses both this bridge and a data wire.

Each word in Bob's symbols is represented by its vector of affine coefficients including a constant bit. Equality of vectors covers every Bob assignment. The program checks both host maps, every coordinate of the defect identity and every defective name against the fixed decoder. Deleting just the bridge correction makes the tip an illegal answer for a concrete Bob column on **each** row. The column sets one addressed bit at the source charge and all others to zero, so the charge vertex returned by the default decoder is satisfied.

| Addresses | Guest vertices / edges | Host vertices / edges | Alice rows | Input pairs per gadget | Rows exposing omitted flip |
|---|---|---|---|---|---|
| 2 | 116 / 173 | 292 / 349 | 128 | 2,097,152 | 128 |
| 3 | 426 / 638 | 1,064 / 1,276 | 2,187 | 4,586,471,424 | 2,187 |

A separate full DAG test starts from a three-vertex host path charged at its last vertex and one source edge charged at its first vertex. It splits the full row set into overlapping intervals, shares row nodes and enlarges sinks to whole valid sets of rows. The program checks **every** node and sink on the original host product, then checks all inverse images on the source product. In each version two nonempty sinks after pullback have multiple parents. Every sink naming the extra vertex becomes empty.

| Gadget | Physical nodes before and after | Sinks retained | Empty after pullback |
|---|---|---|---|
| Index | 21 | 8 | 4 |
| Inner product | 85 | 24 | 20 |

## Replay

From the repository root with the sibling Mathlib cache, run the following commands in a subshell. The historical file is copied from the pinned Git object into a temporary build directory.

```sh
(
set -eu
d="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d/proof.md" "$d/checks.md"
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
p="$(mktemp -d)"
trap 'rm -f "$p"/Transport.lean "$p"/Transport.olean "$p"/Routes.olean && rmdir "$p"' EXIT
git show b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3:programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/Transport.lean > "$p/Transport.lean"
export LEAN_PATH="$p:$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" --version
"$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true --root="$p" -o "$p/Transport.olean" "$p/Transport.lean"
"$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true --root="$d" -o "$p/Routes.olean" "$d/Routes.lean"
)
```
