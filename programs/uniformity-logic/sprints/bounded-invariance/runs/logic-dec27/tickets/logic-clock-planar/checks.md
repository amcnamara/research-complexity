# Reproduction and verification scope

CLOCK · [geometry](planarity.md) · [Euler variant](euler.md) · [inspection](inspection.md)

Use the repository root and its pinned Lean 4.19.0 toolchain. The checks here used Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Python 3.14.0. Run Python with assertions enabled. The first four Lean invocations rebuild dependencies in a fresh ignored directory. The Python drivers check their imported fixtures against recorded digests.

```sh
set -eo pipefail
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-clock-planar"
mkdir -p .research-cache
work="$(mktemp -d "$PWD/.research-cache/logic-clock-planar.XXXXXXXX")"
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$work:$(find "$HOME/Workspace/math/.lake/packages" -type d \
    -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_module() {
    "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "$@"
}
(cd "$root/logic-clock-connected" && check_module -o "$work/Grid.olean" Grid.lean)
(cd "$root/logic-symmetry-degree" && check_module -o "$work/ClosedRows.olean" ClosedRows.lean)
(cd "$root/logic-clock-cubic" && check_module -o "$work/Blocks.olean" Blocks.lean)
(cd "$root/logic-clock-cubic" && check_module -o "$work/Assembly.olean" Assembly.lean)
check_module "$here/Geometry.lean"
check_module "$here/Euler.lean"
python3 -B "$here/layouts.py"
python3 -B "$here/closed.py"
node graph/github_math.cjs "$here"/*.md
```

## Lean

[Geometry.lean](Geometry.lean) treats the northeast carriers as real segments. `meet` and `box` control their pairwise intersections and extents. `stub` shows that a horizontal displacement of nonzero length at most one from an eligible anchor stays in the open quadrant inside the site box and misses the skeleton. Both signs of displacement are covered so the result applies under reflection. `sameAnchor` handles intersections of two side leaves on the lattice. `pairs` and `parity` check the cyclic two-block condition for the permutation indices.

[Euler.lean](Euler.lean) works on the recovered finite board. `fullOfNoZero` uses the sign rules to obtain all four nonstay steps. `short` excludes a return in one, two or three steps of the face successor. `obstruction` counts four darts per face by injection. `planarSquare` derives the square cardinality using the imported sign theorem. Its inputs include the conditional face data described in [the proof](euler.md#formal-boundary).

All ten new `#print axioms` checks returned subsets of `propext`, `Classical.choice` and `Quot.sound`. The two Boolean lemmas use only `propext`, and `short` uses `propext` and `Quot.sound`. The other seven returned all three. The dependency checks also used subsets of these axioms.

The link from an actual drawing to face data, the global disk and strip construction, completeness of the first-point interpretations on arbitrary graphs, and the machine and inspector arguments remain hand proofs. The Lean statements do not assume a numerical bound on the number of cells.

## Finite drawings and votes

[certificate.py](certificate.py) checks neighbor lists, connectivity, the rotation permutation and Euler equality. Its straight-line test uses integer cross products and bounding boxes. Every potentially intersecting segment pair shares a box in the spatial index. Incident segments are checked for overlap beyond their common endpoint. The negative controls include a proper crossing, a collinear overlap and an endpoint touching another segment's interior.

For the six vertices after contracting the three-by-three neighborhood there are $`2^6`$ choices of rotations. The observed counts are as follows.

| East shares its hub with | One face | Three faces | Five faces, planar |
|---|---:|---:|---:|
| North | 24 | 38 | 2 |
| West | 24 | 40 | 0 |
| South | 24 | 38 | 2 |

[layouts.py](layouts.py) uses the shuffled graphs of the two pinned compilers. In the free case it walks back from tips, places every vertex, tests every edge for intersections and obtains rotations by angular sorting. In the cubic case it builds rotations through each hub and diamond, including cap diamonds. The drawing test can use constructor metadata. The voting test receives only the graph and fixed rule. It compares the **whole** set of successful starts with the designated positions, and also the recovered root for each cubic success.

| Encoding | Side | Vertices | Faces | Successful starts |
|---|---:|---:|---:|---:|
| Free | 1 | 390 | 1 | 195 |
| Free | 2 | 1,560 | 2 | 780 |
| Free | 3 | 3,510 | 5 | 1,755 |
| Cubic | 1 | 1,600 | 802 | 800 |
| Cubic | 2 | 6,400 | 3,202 | 3,200 |
| Cubic | 3 | 14,400 | 7,202 | 7,200 |

Both orientations of the first permutation were tested on different shuffles in the cubic rows. They give the same counts. This makes 50,260 starts overall. These fixtures use a common table per encoding for times zero, one and two, with alphabets restricted to the examples. The cubic side-three example has four doubled logical edges.

A separate drawing sweep used all 25 rectangles with each side from one through five, under four choices of reversing entire permutations. All 100 rotations passed. On 92 with doubled edges one chosen hub was flipped. The first test expected a loss of two faces every time. The one-by-two example retained its face count. After checking the second-route condition, the revised test found exactly 60 losses of two faces on genuine rectangles and 32 preserved counts on single rows or columns. A failed rotation tests only that particular ordering.

## Testing the carry removal

[closed.py](closed.py) uses the constant nonhalting stationary payload of the [omission examples](euler.md#three-ways-an-attempted-simplification-can-fail). It checks the two additional tests directly on the finite logical moves and runs the physical readers with that payload. For the two free planar examples it enumerates all rotations on the reduced hubs, finds exactly two planar orders in each case and extends one to the whole shuffled graph.

| Example | Distinct directions | No triangles | Vertices | Faces | True starts before applying the two tests |
|---|---|---|---:|---:|---:|
| Free doubled cycle | fails | passes | 792 | 6 | 396 |
| Free octahedron | passes | fails | 1,188 | 8 | 594 |
| Free periodic four-by-four | passes | passes | 3,168 | nonplanar minor | 1,584 |
| Cubic coincident cycles | fails | passes | 3,840 | 1,922 | 1,920 |

The cubic case uses the same logical neighbors as the free doubled cycle. Its two hub cycles receive opposite orientations. The periodic four-by-four case has a simple four-regular triangle-free quotient. The nonplanarity entry uses the mathematical bound on this minor. No exhaustive search over its rotations is needed.

The scripts implement the named-set tests directly with finite examples. They neither parse an expanded first-order formula nor exhaust all candidate graphs. In particular the omission examples test a rule with a deliberately restricted constant payload, separately from the positive history fixtures.
