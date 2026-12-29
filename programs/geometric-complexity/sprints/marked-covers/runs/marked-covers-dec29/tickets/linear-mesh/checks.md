# Replaying the filled triangulation

The [printer](mesh.py), [port decoder](ports.py), [transport code](transport.py) and tests below are pinned together at `7b13f27baa2741b5f7b12c7c43564a7e0a321b90`. Use Python 3.12 or later in the checkout. Only the standard library and adjacent published files are needed. The printer imports [cap.py](../uniform-slope/cap.py) from `df16f06d36575118e9a11cff920f87a93055e678`. The replays also use [linear.py](../linear-diagram/linear.py) from `912c873f5e6557afeb3eaea8ba533cd498e55231` and [replay.py](../framed-period/replay.py) from `fc38596e04b128be2c3c7089aba73b5bcf8c303d`. Use a snapshot of the whole checkout at the first revision to keep the inputs fixed.

From the repository root, print the smallest example and run the tests. The first pipeline parses the entire emitted JSON. The long action test stores several million edges in memory.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/linear-mesh
printf '%s\n' '{"strands":2,"crossings":[]}' | python3 -B "$d/../linear-diagram/linear.py" 2 \
  | python3 -B "$d/mesh.py" \
  | python3 -c 'import json,sys; m=json.load(sys.stdin); print(len(m["tetrahedra"]), len(m["ports"]))'
python3 -B "$d/check.py"
python3 -B "$d/ports.py"
python3 -B "$d/actions.py"
```

## Reading the result

Vertices are zero-based. The output includes the list `tetrahedra` of four distinct vertex indices per simplex. Sorting each tuple and taking subsets determines the abstract simplicial complex. No face pairings or presumed geometric coordinates are needed. The preferred slope in the input and output is `[1,15]`. Width means the strand count `strands`. The input supplies its literal signed `crossings`, optional `start_down`, adjacent cap data and travel conventions exactly as in the [diagram contract](../linear-diagram/checks.md#contract).

The mesh has a single `base`. `rims` records the positive four-edge meridians in knot order. `ports` maps each end name to a rim index, and `directions` records its ordinary-to-geometric sign. For example `t1` and `b1` are the first top and bottom ports. At zero-based crossing $j$ append `N`, `E`, `S` or `W` to `x` and the decimal index for upper left, upper right, lower right or lower left. The two ends of an interval in `lanes` use the same geometric label. The first two fields of each interval give its inclusive range of cuts. The front disk tree is given by `front_parent`. The grid vertex over page point $v$ at height $z$ has name $6v+z$.

Given a decoded mesh `out`, `ports.original_port(out, j, i, after=True)` returns the end name at one-based position $i$ after source letter $j$, counted from zero. Omit the flag for the entry. `ports.geometric(out, tag)` lists the entire based geometric path, including the return stem. `ports.edge_walk(out, word)` concatenates any signed word, where positive port numbers begin at one in sorted name order. At a one-pair stabilization the extra crossing follows all retained letters. The original top ports are unchanged. The extra top labels for the action extension are specified by the [stabilization proof](../linear-diagram/proof.md#construction).

For the reverse direction construct `p = mesh.Page(diagram)` on the same input as the printer. `transport.literal(p)` maps increasing vertex pairs to words on `p.numbers`, the same signed numbering. For a decreasing edge reverse the word and negate its letters. Use `normalize_tree=True` for labels based along a single tree. For a supplied action, `transport.edge_table(p, G, labels)` uses the group interface `one`, `mul` and `inv` in travel order and the geometric label at each end name. `transport.recover(p, G, table)` returns the geometric labels. The [proof of the two maps](dictionary.md) works with all supplied filled actions. The input diagram and the mesh metadata suffice to reproduce the vertex numbering.

## Literal topology and counts

[check.py](check.py) uses the following inputs to the three-row printer, with the rightmost top port directed down. An exponent in the source column denotes literal repetition of a list. The face length counts exposed unit edges before adding the ring. The cap count includes all size changes, twists and the core. The maximum vertex star measured over **all** rows is $60$.

| Strands | Source | Period | Crossings | Longest face | Writhe | Drilled ball | Empty ball | Cap | Total |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | empty | 2 | 7 | 28 | 7 | 20,922 | 20,202 | 9,824 | 50,948 |
| 4 | $(-2)$ | 2 | 7 | 28 | −7 | 20,922 | 20,202 | 9,824 | 50,948 |
| 6 | $(2,4)$ | 2 | 14 | 42 | 14 | 38,334 | 36,974 | 16,288 | 91,596 |
| 2 | $`(1,-1)^{6}`$ | 4 | 37 | 80 | 37 | 79,602 | 76,482 | 34,736 | 190,820 |
| 4 | $`(2)^{501}`$ | 2 | 507 | 1,020 | 507 | 998,922 | 958,202 | 425,488 | 2,382,612 |
| 6 | $`(2,4)(-5)^{500}`$ | 2 | 514 | 1,042 | 514 | 1,016,334 | 974,974 | 432,240 | 2,423,548 |
| 64 | $`2,4,\ldots,62`$ | 2 | 217 | 448 | 217 | 543,282 | 523,362 | 203,408 | 1,270,052 |
| 4 | $`(2,-2)^{10}(2)`$ | 60 | 781 | 1,452 | 781 | 1,534,866 | 1,472,226 | 653,552 | 3,660,644 |

For every row the test counts both balls and the filling, checks lane breaks and tile bounds, checks all cap interface triangles with their actual vertex names, and sums tetrahedron incidences at every vertex. For the first three rows it also parses the entire emitted triangulation and verifies distinct tetrahedra, connectivity, every vertex link, every printed approach and disjoint active rims. A vertex link must be connected with edge incidence two, connected circles as links of its vertices and Euler characteristic two. These three tests covered $8155$, $8155$ and $14637$ vertex links respectively. The triangulation bytes agree after changing marks and scores.

The [port test](ports.py) reads the serialized fields including an inverted starting orientation. All $44$ paths and inverses agree with the printer for a source of two strands with two opposite letters. On the expanded six-plat below all $624$ readings at both cuts of every old letter on every lane agree with propagation in the source, with $208$ distinct active rims and $12$ cap ends. On a four-strand run of $10001$ middle letters at period two, all $10008$ cutting positions of the fourth lane are represented by one interval.

## Actions and words

[actions.py](actions.py) uses only supplied tuples. On the published six-plat with parameters $(30,3,5)$ it uses the adjacent pairs of $A,M,B$ and their inverses from the framed walk. The same tuple works on $(2,3,5)$ by the direct walk. These cases have nontrivial preferred longitude and filling core. The four-strand order-three control takes the two middle strands upward. The action agrees on its exterior and is rejected on adding the filling.

| Crossings | Writhe | Mesh used | Edges | Vertices | End labels recovered |
|---:|---:|---|---:|---:|---:|
| 5 | 5 | Exterior | 39,223 | 5,483 | 28 |
| 24 | 10 | Filled | 156,973 | 21,617 | 108 |
| 52 | 38 | Filled | 308,453 | 42,505 | 220 |
| 992 | −442 | Filled after $P=60$ expansion of the preceding row | 5,273,509 | 726,553 | 3,980 |

Every block assigns the same group element to every shared edge. All tuples return unchanged both before and after tree normalization. For the 24-crossing case the test evaluates every literal reverse edge word and checks the triangle identities again after normalization on every tetrahedron. The maximum reduced word length in the raw table was $5576$. The winding test checks agreement on all shared edges of the cap and integrates each outer period on every parallel grid line. At writhe $7,-7,-442$ the measured pairs were $(-104,-15),(106,-15),(6631,-15)$ respectively.

These are finite regression tests. The general topological claims use the [mesh argument](mesh.md). [Lean](formal.md) covers specific algebra of the signed cap, independently of the measured counts.
