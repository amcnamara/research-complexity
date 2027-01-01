# Six visible polygons and their original columns

Author controls for [the visible construction](visible.md) at `05d891968ee448d485077272fbaf3bd72004bb4c` and [the deficit column criterion](cone.md) at `82a3ba5f3eb4d4386a553470e226584843567a21`. The two proofs are hand results with six local Lean checks. Independent review of these results remains open.

## What is tested

[polygons.py](polygons.py) works on the segment of laws on masks 124 and 135 at $n=36$, so $r=3$ and $k=9$. In this restricted test the price consists of the two probabilities, read exactly by the pair slots 12 and 13. The 2,048 assignments to the relevant bits give 14 profiles of two pure losses, including the two coordinate profiles. Use these as the word vectors, normalizing only after restriction. The minimum normalized loss here is the smaller probability. The all-mask theorem uses its own full list and normalization.

For each $R$ generate every direction in (3) of the construction for these profiles and each nonzero word direction. Keep one primitive integer generator per line, oriented in the upper half-plane. Take the Minkowski sum of segments from zero to the generators. The refined case adds three more segments with new directions. This direct enumeration tests the geometry and the column maps. The polynomial cost in the bit length of the radius relies on the separate sign construction in the proof.

Walk the projected polygon by angle in both directions around the generator list, taking the generators followed by their negatives. At each edge verify its complete set of maximizing vertices against the support sum. At each vertex take the sum of incident outward normals and check strict signs. Verify that exactly one retained direction changes sign per edge. Use all edge normals and these interior directions lying in the positive quadrant including the axes, hence every possible tied price on this segment. Add both prices with coordinate ratio $`2^{-180}`$. Integer arithmetic uses homogeneous price numerators.

Take three more **original vertices** over the polygon. One repeats a vertex, one projects to the center and one projects to the midpoint of the edge exposed at equal prices. Place them at three different unused singleton unit vectors and keep the original polygon at zero in those slots. These successive pyramids preserve all base vertices. In particular, a path through the center's preimage can connect distant base vertices in two physical edges. Only the projected polygon distances enter the requirement. The physical lift needs at most two inequalities per generator plus three. Multiply the segment bounds by the remaining base weight after assigning a nonnegative weight to each added point. A negative remaining weight is infeasible. Read off the weighted sum by a linear image.

At each visible vertex represent the signed translation in (5) as a nonnegative combination of its two outgoing edges using determinants. Take $`\gamma`$ at least each coefficient sum and $`\lambda=2^{80}\gamma`$. Check the actual coefficients on the vertex and its two neighbors after dilation. For a positive sign these coefficients pay the column. For a negative sign they verify the reverse displacement and (6) pays the vertex deficit plus the single shared minimum times the word norm. Interpolate column weights at all three added points. Check domination, relative error at most $`2^{-80}`$, exact visible distances, zero words and contacts.

## Results

The last three columns count losing entries at base vertices in the prescribed balls with word multiplicity. The last counts the ones where the negative-sign rule contributes a strictly positive extra payment.

| Radius | Extra segments | Projected vertices | Rows | Scale parameter | Required losers | Of these, at tied prices | Positive minimum used |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 240 | 79 | 187 | 323,584 | 159,744 | 2,016 |
| 1 | 3 | 246 | 83 | 187 | 339,968 | 167,936 | 2,016 |
| 2 | 0 | 396 | 131 | 510 | 1,073,152 | 532,480 | 5,376 |
| 2 | 3 | 402 | 135 | 510 | 1,105,920 | 548,864 | 5,376 |
| 5 | 0 | 836 | 275 | 822 | 5,632,000 | 2,805,760 | 23,520 |
| 5 | 3 | 842 | 279 | 822 | 5,713,920 | 2,846,720 | 23,520 |

All 8,586,032 row, profile and original-vertex entries passed. This is 1,256,013,824 entries after applying word multiplicities. Each graph also exhibits remote shortfalls. At the horizontal edge exposed by mask 135, the minimum total deficit-column weight forced by a nearby legal price overpays at mask 124. The comparison with one extra row function instead misses exactly one at mask 124 for the low endpoint and the pair word 12. A separate rectangle control at three positions checks all 256 left families with their maximal allowed right families and obtains a maximum disjoint count of eight.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-visible
python3 -B "$d/polygons.py"
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walls.lean" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cone.lean")
```
