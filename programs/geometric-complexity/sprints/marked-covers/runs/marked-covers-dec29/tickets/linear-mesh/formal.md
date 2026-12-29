# Formal scope of the winding calculation

[Winding.lean](Winding.lean) uses the pinned Lean 4.19.0 toolchain and `Std`. Run from the repository root.

```sh
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/linear-mesh/Winding.lean
```

The six `#print axioms` reports give the following dependencies.

| In namespace `MeshWinding` | Axioms |
|---|---|
| `seam`, `shear` | `propext`, `Quot.sound` |
| `core_row` | `propext`, `Classical.choice`, `Quot.sound` |
| `Axis.corrected`, `Axis.triangle`, `Axis.based_loop` | `propext`, `Quot.sound` |

## Statements and use

* `potential` is integer floor division of $4Ax+Bym$ by $4m$. For arbitrary positive widths at the two ends of an edge, `seam` proves invariance of the difference under a common pair of deck translations. `shear` proves the exact pullback in either direction of shear, with any signed multiplier on the four-by-four grid. `core_row` checks the signed row update for the entire two powers in the [cap](dictionary.md#winding-and-basing-in-the-filling).
* `Axis` assumes only a group law with inverses and a homomorphism from the additive integers into that group. Here the homomorphism sends each integer to that power of the based preferred parallel. There is no centrality assumption. `corrected` proves that taking differences of the block potentials in [the code](transport.py) yields the stated corrected edge label. For initial and final local floors $p,q$, path sums $s,t$ and endpoint words $x,y$, that label is $`x^{-1} H^{s+q-p-t} y`$.
* `triangle` allows the three local lifts of the triangle edges to have independent additive shifts. `path_formula` computes the ordered product on an arbitrary list of corrected edges. `based_loop` shows that at a root with identity correction and zero path sum a closed path has exactly the holonomy of its total winding.

The choice of lifted coordinates on adjacent prisms, the orientation and topology of the cap, the spoke and meridian interpretation in the exterior, the triangulation counts and the implementation are outside these formal statements. The [mesh proof](mesh.md) and [word argument](dictionary.md) specify those premises. The formalization concerns the algebra needed to glue the signed labels even when the attached core has nonidentity transport.
