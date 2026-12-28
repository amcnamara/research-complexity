# Checks of four-round votes and restoration

The [pinned claim](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md) concerns one simultaneous replacement. The two checks below isolate the observation made by the logic and the effect of local port pairing. I also replayed the pinned computations.

## A direct two-pebble test

[games.py](games.py) uses only Python's standard library. It does not import the proposed projection, contact record or any graph library. Vertices are numbered identically on each side. Before each replacement comparison it checks degree equality at every number. It moves the singleton through **all** numbers without any change to the graph pair.

For a fixed pair of marks let $`R_0(v,w)`$ mean agreement of the two mark bits. To compute $`R_{i+1}`$, keep $`R_i(v,w)`$ and require in each direction that every move from one vertex have a reply related by $`R_i`$, using the same relation to the retained vertex. Those relations are equality, adjacency and **distinct nonadjacency**. The equality move is already included. Grouping requests with identical sets of replies preserves both existential tests, including an empty reply set. Both sides must be covered by $`R_3`$ after the first placement. In the two-name game only one old pebble remains when the other moves. After a reply either pebble can next be retained, and both pairs then satisfy the previous round's relation. This proves the recursion by induction, independently of the proposed local record.

Run from the repository root.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split
python3 -B "$here/games.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/Ports.lean")
```

The direct comparisons gave

```text
omitted protections (order, differing marks) [(23, 12), (24, 12), (24, 16)]
agreeing pairs, same-label mark comparisons 26 1573
isolate comparisons at 2/3 and 3/4 passed
```

**Negative controls.** In each of the following pairs the mark at number zero agreed through rank three and failed at rank four. These deliberately change a required contact.

1. Switch two six-cycles into a twelve-cycle, retaining a separate eleven-cycle to give exactly 23 live vertices. The opposite point of a six-cycle was a saturated pair.
2. Attach one leaf at each cycle vertex instead of the separate padding component. At a cycle mark the opposite point has a spare incidence but covers both eligible partial sources. Splitting loses coverage.
3. Use three disjoint copies of two poles joined by three paths of length three. Interchange one final edge destination between the first two copies. A saturated triple disappears at a pole.

**Positive controls.** With a two-edge tail at each cycle vertex, splitting the opposite contact leaves its coverage and spare-edge answers unchanged. I checked that change with zero to four extra isolates. I also broke circuits of 14, 15 and 17 matched stars into two circuits with the same vertex names, testing all six closing permutations. On paths I extracted seven, eight or nine middle stars into a circuit and retained both ends, a bridge to a diamond and an isolate. All 1,573 mark comparisons agreed. Separately, on a 23-cycle accompanied by isolates, marking an isolate distinguishes two isolates from three, while three and four agree. This last comparison also tests the global effect of the remaining components.

These examples test individual explicit replacements. They do not exhaust large graphs, enforce every possible pairing or compute the absolute bound.

## Which parts of re-pairing are formal

[Ports.lean](Ports.lean) uses a reversible graph with deterministic departure ports. A trace remembers **both** port numbers on every traversal. The net can have loops or parallel edges. There is no injectivity requirement on labels. I used Lean 4.19.0, zero trust and warnings as errors. The nine printed axiom lists were empty or subsets of `propext`, `Classical.choice` and `Quot.sound`.

* `splitWalk`, `uniqueEnd` and `closed` verify that a trace built from the empty trace, concatenation and enclosure by swapped port pairs must return. A free reduction to empty supplies this grammar by matching the first traversal to the traversal that cancels it. The interior cancels first and the suffix cancels separately. Reversibility and local uniqueness force an actual retracing even when matching port numbers recur elsewhere.
* `restrict`, `chain`, `preserves` and `follow` check preservation of finite views. The hypothesis `Pairing` says each old port now meets a partner with the same return port and the old partner's old view to depth $L$. The depth induction gives a matching trace in the new graph, starting at the same block and ending with the same decoration. It works even when a trace visits one block several times.
* `keepReturn` checks retention of the specified cancellable returns. `reflectReturn` checks the reverse implication given separation of the old endpoints for the trace in question. In the application the latter uses agreement of the terminal slot and the old distance-six colour together. The file does not assume different blocks have globally different decorations.

The construction of the matching data, separation for original walks, reconstruction of reciprocal instructions and conversion from actual edge inverses to the trace grammar are hand arguments. No Lean theorem here proves the contraction sequence or the complete graph theorem.

## Parent replay

All nine files in the default parent scope matched the recorded hashes at `315f4a8bfc2818c5d9633d9d0b3993ed5a604a38`. I used the pinned versions throughout.

```sh
set -eo pipefail
rev=315f4a8bfc2818c5d9633d9d0b3993ed5a604a38
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split
git show "$rev:$src/Stars.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin)
python3 -B - "$rev" "$src" <<'PY'
import subprocess,sys,tempfile
from pathlib import Path
rev,src=sys.argv[1:]
with tempfile.TemporaryDirectory() as d:
    for f in ('projection.py','checks.py','families.py'):
        Path(d,f).write_bytes(subprocess.check_output(['git','show',rev+':'+src+'/'+f]))
    for args in [['families.py'],['checks.py','10']]:
        subprocess.run([sys.executable,'-B','-u',*args],cwd=d,check=True)
PY
```

Both pinned Lean declarations passed. `MatchedStars.intersection` used the three standard axioms above and `MatchedStars.twins` reported none. Their incidence premises must still be derived from the selected links.

| Pinned suite | Presentations | Original roots | Restored roots |
| --- | ---: | ---: | ---: |
| Discovery through order ten | 148,553 | 1,444,932 | 160,461 |
| Constructed cases | 1,185 | 39,763 | 119,289 |
| Fixed-seed varied cases | 2,000 | 58,971 | 176,913 |

The discovery suite has repetitions and runs the restoration check only through order eight. No three-path links survived its preprocessing. The constructed suite exercised 594 circuit cuts, 45 path cuts, a twin merge and four multiple-matching cases. The largest direct family went from a connected 6,480-vertex example to components of order at most 30. The three-copy lift tests a particular pairing. The family examples compare record populations. Neither calculation implements arbitrary bounded grouping by the integer balance equations.
