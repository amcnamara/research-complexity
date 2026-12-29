# Reproducing the checks

Use Python 3.12 or later without optimization, the repository's pinned Lean and the Git history. Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/dense-unique
p=0b11c8d638ede05f612345783e455e955aa9975e
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/Exchange.lean"
git show "$p:${d%/*}/dense-loops/Meet.lean" | "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true --stdin
python3 -B "$d/triangle.py"
python3 -B "$d/test_triangle.py"
python3 -B "$d/sector_actions.py"
python3 -B "$d/layout.py" 3 --emit | wc -l
python3 -B "$d/verify.py"
```

## Output format and coverage

[layout.py](layout.py) takes a positive integer. By default it prints dimensions, curves, slope and cell bounds as counts and cap data. With `--emit` it prints JSON Lines. The header is followed by one complete [triangle template](triangle.py) and one record per level of [the grid](mesh.md). For $n=3$ there are $8203$ lines including the header and template. Either `crossings` lists the simultaneous signed letters, or `readings` lists a center, a first strand, the requested indices and a direction for each reading. Take the positive template cycle for direction $1$ and its reverse for $-1$. Use distinct copies, translated by the specified centers. Vertex names refer to the old grid simplices, so the template's outer triangles specify the interface. Indices in each cycle are local to the copy.

The stream specifies the superimposed braid, old literal plat, locations and full local replacements. It does not expand the whole grid, preferred filling overlays or all face lists. Their deterministic polynomial constructions and the general simplex transport maps are given in [the mesh proof](mesh.md). Even the first full grid would be very large.

## Group checks

With Lean 4.19.0, [Exchange.lean](Exchange.lean) reports only `propext` for `exchange`, `undo`, `everyCut` and `identity`. They cover a positive or negative tile on intact pairs, inverse cancellation on an unrestricted four-tuple, exact permutation of paired labels at arbitrary completed exchanges and the inverse schedule. The imported mathematical assumptions are the explicit group laws in that file. The separate rerun of [Meet.lean](../dense-loops/Meet.lean) reports `propext` and `Quot.sound` on `start` and `finish` and additionally `Classical.choice` on `advance`, `occurs` and `unique`. The hand proof identifies the block indices, letters and scheduling convention. The topology is outside these formalizations.

[verify.py](verify.py) tries both signs with all $`120^2=14400`$ pairs of permutations. The [rectangle walk](layout.py) is decoded from oriented slit crossings. It gives signed slot lists $(3,2)$ and $(-2,-3)$. All positive and negative products and all exchanges agree. Two purposely weakened models each failed $13560$ times.

* Starting a positive circuit at the front instead of the back gives $`a^{-1}b`$ instead of $`ba^{-1}`$. The legal bit labels alone would miss this error.
* Moving only the first leg of each cap past the other one sends the left label to $`b^{-1}ab`$, losing the literal common frame in precisely the noncommuting cases.

[actions.py](actions.py) uses five images numbered from zero for each permutation. For instance `encode([0,1])` supplies an old tuple, `forward` produces an expanded action and the based mark values, and `backward` recovers the tuple. `decode` returns bits and the relabeling, or `None` on the trivial action. For a connected action `vector` recovers the bits from the mark values and checks the pair readings. The separate connectivity test matters because the trivial action also has all readings zero.

## Physical and geometric checks

The replay compares to the published [single-fibers printer](../single-fibers/family.py) and [signed physical traversal](../framed-period/replay.py) using `git show` at the revision in the commands. It checks the old letters individually, disjoint slots in every parallel layer, reversal and return of physical origins, signed writhe, full meeting coverage, disjoint boxes and tube clearance, plus literal counts. For the labeled tests it compares the complete old and new physical traversals including raw transport, preferred longitude and writhe, imposes the slope, recovers the tuple both ways and compares **all** marks as permutations with the old words. An invalid seed, a wrong bit label and a changed crossing pair were rejected.

| Bits | Loops | Literal crossings | Connected labeled actions tested |
|---:|---:|---:|---:|
| 1 | 1 | 3379 | 240 |
| 2 | 3 | 5796 | 480 |
| 3 | 6 | 8221 | 8 |
| 4 | 10 | 10654 | 16 |
| 5 | 15 | 13095 | 32 |
| 12 | 78 | 30406 | 4 |
| 31 | 496 | 79369 | 4 |

The first two rows try all relabelings of every vector. The next three try every vector once. The last two include zero, all ones, alternating bits and just the last bit. Add the trivial action in each row. Other layout sizes checked were $6,7,8,9,10,11,32,63,64,127,128$. These tests use the known legal tuple forms. Exhaustion of possible actions follows from the [reviewed classification](../check-unique/review.md) and cancellation in the exterior group.

[test_triangle.py](test_triangle.py) checks the actual replacement balls against the old mesh as [detailed here](triangle.md#executable-patch-and-checks). [sector_actions.py](sector_actions.py) integrates vertex potentials on the three retained boundary spheres and extends the supplied edge labels over the cones. It checks all triangle relations and every one of the $20568$ given edges among $27691$ patch edges. In varying vertex coordinates, identity, double-transposition and five-cycle holonomies each give the same product around the old $64$-edge loop with its radial approach and the new triangle. The reverse products agree too. Changing one input edge triggered the required consistency failure.
