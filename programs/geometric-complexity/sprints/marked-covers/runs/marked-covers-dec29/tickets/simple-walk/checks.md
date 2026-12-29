# Replay and verification limits

## Running the printer

From the repository root, with Python 3.10 or later and the pinned Lean toolchain, run the following. The program imports `Host` and the Beneš primitives from [local-loops/check.py](../local-loops/check.py) at `a01b581ec1412201bef63c6010418afd0af9a781`. The tests additionally use [short-stems](../short-stems/verify.py) at `8653f9fe9d766dafb5e8075e119a4738a7906ba0` and [linear-mesh](../linear-mesh/check.py) at `4ae31a05ef45223dfc63b176b84db26407ce3095`, with their adjacent dependencies.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/simple-walk
python3 -B "$ticket/verify.py"
python3 -B "$ticket/stress.py"
python3 -B "$ticket/down.py"
for file in Walk Intervals
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" "$ticket/$file.lean"
done
```

[The printer](simple.py) accepts JSON with `tetrahedra` as a list of four-element lists and `walk` as a nonempty closed list of vertex indices, with the starting vertex included again at the end. The manifold and valid walk are promised. Use distinct integer names for distinct vertices. A one-element list is stationary. Output has `tetrahedra`, `cycle` and `projection`, the latter a list of new and old index pairs. Use `dict` on the pairs to look up the labels. Orientation can be recovered from the input orientation and the labels as in [section 7](construction.md#7-a-computable-inverse-on-based-words). For example, with the same `ticket` setting, this prints a reversal on the boundary of a four-simplex and reads back its sizes.

```sh
echo '{"tetrahedra":[[0,1,2,3],[0,1,2,4],[0,1,3,4],[0,2,3,4],[1,2,3,4]],"walk":[0,1,0]}' |
  python3 -B "$ticket/simple.py" |
  python3 -c 'import json,sys; d=json.load(sys.stdin); print(len(d["tetrahedra"]),len(d["cycle"])-1)'
```

The result is `64870 14`. For a streamed consumer call `build(tets, walk, emit, projection)` with a callback on tetrahedra and a dictionary for the projection. It returns the closed cycle. Keep assertions enabled.

## Actual mesh tests

[verify.py](verify.py) checks the simple cyclic vertex list, presence of each marked edge, a simplicial image for every tetrahedron, equality of the cleaned image with the old walk for moving inputs and the exact length rule. It constructs [the inverse edge dictionary](section.py), testing all vertex fibers, every old edge and the lift of the supplied walk. The reversal uses a serialized round trip with an extra stationary step. The closed-link tests rule out duplicate tetrahedra, match faces, check orientability and connectedness, and verify a sphere at each vertex by connectedness, circle links, two triangles per edge and Euler characteristic two. The inputs are the boundary of a four-simplex and the product of the tetrahedral sphere with a four-edge circle. Winding refers to that circle with the indicated sign.

| Input | $W$ | Tetrahedra | Vertices | Maximum star | Cycle edges | All links |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Constant | 0 | 5 | 5 | 4 | 3 | Yes |
| Reversal | 2 | 64870 | 13119 | 2312 | 14 | Yes |
| Triangle | 3 | 169890 | 33687 | 2312 | 18 | Yes |
| Two arms | 4 | 277260 | 54425 | 5944 | 28 | Yes |
| Three arms | 8 | 1099056 | 212119 | 15256 | 58 | No |
| Winding $1$ | 4 | 240152 | 47432 | 2312 | 24 | Yes |
| Winding $-2$ | 8 | 740872 | 144359 | 7272 | 56 | No |

A separate forced-network reversal builds $1484822$ tetrahedra with $287439$ vertices, maximum star $7608$ and cycle length $14$. Its packed incidence check covers every link, global orientation, marked edges and the projected walk. The full inverse dictionary is tested on the seven ordinary cases above.

[down.py](down.py) feeds a negative first down-meridian through both printers. It uses the three-row expansion of the empty two-strand source at period two, with seven output crossings. On the $127416$-tetrahedron input the short stem gives a walk of $60$ edges using $32$ distinct edges. The new print has $11692494$ tetrahedra, $2290492$ vertices and a $416$-edge cycle with the correct exact projected walk. This counts the stream. The giant stream did not undergo a full vertex-link or cover test.

## Routing tests and cost

[stress.py](stress.py) checks $3280$ small time orders from up to seven steps on four vertices, closing back to the first vertex. With a hub at each visited vertex, the following counts sum over all the local hosts.

| Pattern | Moving steps | Host vertices | Chords | Maximum host degree |
| --- | ---: | ---: | ---: | ---: |
| Repeated reversal | 20000 | 40002 | 19998 | 4 |
| Interleaved | 3330 | 6664 | 12642 | 8 |
| Four arms | 16 | 37 | 44 | 10 |

It also tests all $945$ perfect matchings of ten terminals divided into arms of sizes $3,4,3$, using both automatic and forced universal routing. Across those pruned network plans the peak host size was $208$ vertices, the peak degree was $11$, and the peak number of passage pairs in a block was $13$. The test checks incidence data, earlier paths and the matching. It does not build all $945$ three-manifolds.

For the ten-step repeated reversal both constructions were also run as streams. The chronological print used $687222$ tetrahedra and $133893$ vertices with maximum star $5944$. The forced pruned network used $14932374$ tetrahedra and $2875343$ vertices with maximum star $12888$. Both recorded a simple cycle of length $78$ projecting to the repeated walk. The larger $64$- and $512$-step network checks cover the graph plans only. These tests demonstrate the large constants in this literal grid construction. Earlier intermediate checkpoints used other host selection rules. The linear bound and these counts use the time order from `de565f03b97437261b529c5f4cc1f048f776b9f0`.

## Formal checks

Both files use `Std` under Lean 4.19.0. The table records all `#print axioms` outputs.

| File | Statements | Axioms |
| --- | --- | --- |
| [Intervals.lean](Intervals.lean) | `TimeOrder.incident`, `TimeOrder.arm` | `propext`, `Classical.choice`, `Quot.sound` |
| [Walk.lean](Walk.lean) | `SimpleWalk.skip`, `SimpleWalk.advance` | `propext` |
| [Walk.lean](Walk.lean) | `SimpleWalk.decoded` | `propext`, `Quot.sound` |

`incident` counts at most two charges at any rank for any fuel in the alternating interval rule, including a sharper bound at the endpoint about to move. `arm` uses increasing ranks in one arm to bound total path work by the available rank range and vertex charges by four. Suppressing an edge already present can only reduce the charges.

`Route` in `Walk.lean` omits the initial vertex of each track and includes its following turn. It assumes the local projections, distinct successive old labels, absence of repetition within each piece and disjointness of each such half-open list from the later ones. `decoded` proves no repetition after omitting the original starting vertex, equality of successive changes with the old tail and the count $`|J|+2E=8W`$ with $E$ the number of last stations. The block argument supplies these hypotheses, closure and the identification of last stations with distinct edges. Neither formalization checks the topology, the Python implementation, all graph hypotheses, or the application to a table.
