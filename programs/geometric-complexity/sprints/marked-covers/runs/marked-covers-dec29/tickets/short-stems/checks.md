# Replaying the short paths

Use the repository root. [The printer](stems.py) and [tests](verify.py) use the adjacent programs in `linear-mesh`, `linear-diagram`, `uniform-slope` and `framed-period` as at `4ae31a05ef45223dfc63b176b84db26407ce3095`. The commands below need Python with `itertools.pairwise` and `zip(strict=True)`, and the repository Lean toolchain.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/short-stems
python3 -B "$ticket/verify.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" "$ticket/Depth.lean"
```

## Interface

Feed `stems.py` the same JSON plat as [the old printer](../linear-mesh/mesh.py). Its JSON output has the same tetrahedron, filling, rim and lane data format. In place of `front_parent` the field `parents` contains pairs of vertex and parent IDs on the common routing tree, with a null parent at vertex $5$. For an in-memory example run the following after setting `ticket` as above.

```sh
PYTHONPATH="$ticket" python3 -B - <<'PY'
from stems import Ball, Routes, literal, mesh, original_port, transport

linear = mesh.adjacent("linear-diagram", "linear")
plat = linear.replace(dict(strands=4, crossings=[2]), 2)
p = mesh.Page(plat)
header = Ball(p).header()
routes = Routes(header)
tag = original_port(header, 0, 2)
walk = routes.geometric(tag)
print(tag, walk)
raw = literal(p)
print(transport.evaluate(transport.Words, raw, walk))
PY
```

The last line reads the based walk on signed, one-based geometric port symbols, with adjacent inverse cancellations only. Use `Routes.edge_walk` for the forward map on a list, `literal` for raw reverse words or with `normalize_tree=True` for rooted tree words, and `edge_table` and `recover` for a supplied action. The optional `retain` set in the raw case limits computation of labels to the selected undirected edges. It checks common values only there. No cover search is involved.

## Finite checks

On 29 December 2026 both small closed prints had exact agreement of the old and new outer triangles by vertex names, with the outside sphere full in the replacement. The tests parsed the output, checked that altered mark and action fields left it byte-identical, verified the count and star bounds, ruled out repeated tetrahedra, propagated compatible orientations across the connected dual and checked the closed vertex links. The link check verifies connectedness, circle links at link vertices, two triangles at each edge and Euler characteristic two. It also checks all path edges, reversals and disjoint active rims.

| Input | Outside triangles | Vertex links | Tetrahedra | Largest star | Active rims |
| --- | ---: | ---: | ---: | ---: | ---: |
| Four strands, one positive middle crossing | 1314 | 9244 | 57576 | 92 | 12 |
| Expanded empty two-strand word, downward start on strand two | 2922 | 20080 | 125736 | 96 | 36 |

For a bottleneck control, the page consists of $1024$ concentric triangular belts, each made of three quads, capped by the innermost triangle. Only the empty ball is used. Every page edge changes the ring index by at most one. The replacement preserves all $24618$ outside triangles and reaches the designated innermost front vertex in $58$ edges after $12$ coarsenings.

The plat stress tests build the layers and compare the maximum stem lengths over all active ends against the parent tree. The first row uses a literal repeated middle index. The next three use the period-two three-row printer on a repeated index, a long negative tail, and a wide input with a long repeated index, respectively. The last uses the period-sixty expansion of a supplied fixed test. The face column measures the longest boundary cycle before the page is capped. The sum counts tiles across all levels, including the final one.

| $C$ | $b$ | $F$ | Face | $h$ | Sum | Old max | New max |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 501 | 2 | 17670 | 1012 | 16 | 44042 | 513 | 77 |
| 507 | 2 | 17880 | 1020 | 16 | 45438 | 521 | 77 |
| 514 | 3 | 18195 | 1042 | 16 | 46488 | 525 | 77 |
| 517 | 32 | 20330 | 619 | 18 | 52695 | 314 | 85 |
| 992 | 3 | 34925 | 752 | 18 | 90347 | 269 | 85 |

On the $24$-crossing control from [the parent action tests](../linear-mesh/actions.py), the given $`S_5`$ tuple has nonidentity preferred parallel and satisfies the filling relation. For all $402988$ edges, the raw reverse word evaluated to the directly computed action. The longest reduced raw word had $5576$ letters. Both old and new based loops recovered all $108$ port labels before and after normalization. Every tree edge became trivial and all triangles of all $347520$ tetrahedra passed the product test. A mixed signed word also agreed.

The $992$-crossing expanded case gave $624$ original cut readings, including $208$ distinct active source ends, in agreement with direct propagation. On that very expanded mesh both families of based loops recovered all $3980$ supplied port labels. This test retained the $86950$ raw edges used by those loops and found every one in the stream of $11980544$ tetrahedra. It did not store the entire normalized table, compare every unused edge, or test all links at this scale. The test suite took about $112$ seconds locally. These are regression tests on fixed inputs. The PL identifications and abstract word argument are in [the proof](proof.md).

## Formal scope

[Depth.lean](Depth.lean) uses `Std` with Lean 4.19.0. In namespace `ShortStems` the fields of `Round` are natural-number counts with explicit hypotheses on the degree partition, degree sum, edge count, forest bound, coverage by a maximal matching and tile count after contraction. A `Schedule` ends at one or two tiles. The four `#print axioms` reports were as follows.

| Lemma | What was checked | Axioms |
| --- | --- | --- |
| `shrink` | A round from $n$ to $m$ satisfies $`10m\le 9n`$. | `propext`, `Quot.sound` |
| `cost` | For initial count $n$, sum $s$ and height $h$, $`s\le10n`$ and $`10^h\le9^h n`$. | `propext`, `Classical.choice`, `Quot.sound` |
| `depth` | From $`n\le 2^k`$ deduce $`h\le7k`$. | `propext`, `Classical.choice`, `Quot.sound` |
| `counts` | The numerical tetrahedron, stem and letter estimates follow from this schedule. The writhe parameter here is its absolute value. | `propext`, `Classical.choice`, `Quot.sound` |

The graph counts as properties of the chosen tree and matching are proved by hand. Lean also leaves the block sizes, topology, star incidences, route construction, transport, sharpness and the Python implementation outside these statements.
