# Replaying the contour

Run from the repository root using the pinned Lean toolchain, Python 3.12 or newer without optimization, and the Git history.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/unique-loops
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/Contour.lean"
python3 -B "$d/stress.py"
python3 -B "$d/verify.py"
```

## General composition

[Contour.lean](Contour.lean) checks three statements in Lean 4.19.0. The product has explicit associativity and unit hypotheses.

* `classify` composes the local relation for a list of bits and a separate list of auxiliary labels. The intermediate through pairs and the multipliers in `walk` are existential. The hypothesis restricts the step only on the incoming active pair. The result in both directions forces the entire list to be the corresponding choices of $Y,Z$, returns the same through pair and gives multipliers $`1,Y^n`$.
* `decode` inverts this choice by testing inequality with $Y$ whenever $`Z\ne Y`$.
* `framed` cancels the extra factors and framing for any seed writhe $w$ in the natural numbers. It uses $YC=CM$ on the returning segment of the closed seed and $MJ=1$ for the inverse meridian $J$. The proof works for noncommuting factors.

All three `#print axioms` outputs report only `propext`. The [finite step tables](../single-fibers/Return.lean) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2` are a separate check. The interpretation of those tables as the hypothesis on the step, conjugacy reduction, topology of the drawing, PL assembly and orbit classification are hand arguments. This file does not import the earlier verification.

## Layout and geometric words

[layout.py](layout.py) accepts tree edges, then ordered triples listing the two ends and the earlier walk including its endpoints. The host vertices are numbered from zero. Each requested pair must be an edge of this host. For example the following prints the one-corner case.

```sh
echo '{"s":1,"tree":[],"extra":[],"marked":[0],"pairs":[]}' | python3 -B "$d/layout.py" --degree 0 --limit 0
```

It validates the input, walks the two sides of every tree edge in cyclic order, reserves actual reading intervals and crossing blocks, expands mark polygons to unit grid vertices, and gives port matchings, surgery walks, periods and slopes. The printed template schedule uses no cover or score. Its dimensions determine the meshes by [the assembly instructions](assembly.md). The code stops at the schedule. It does not expand PL templates or run the hyperbolic replacement.

[stress.py](stress.py) checks the seam, lengths, incidences, embedded paths, disjointness, tube clearance and route pairs. In each reading it decodes the path by counting oriented crossings of the slits below the square tubes at $x=b+1/2$ for every center $b$. This sees the actual sign, including the inverse letter on the second end. Distinct grid edges can meet only at vertices. Each surgery circle is checked against the available edges, without expanding a parent edge recursively.

| Input | $s$ | $n$ | Pairs | Host degree | $P$ | $m$ | Maximum circles through a tree / other edge |
|---|---:|---:|---:|---:|---:|---:|---:|
| Disk | 1 | 1 | 0 | 0 | 538 | 2332 | 0 / 0 |
| Branch | 6 | 3 | 2 | 3 | 1442 | 6640 | 2 / 2 |
| Path | 2049 | 2049 | 2048 | 2 | 881174 | 4278544 | 0 / 0 |
| Tower 1 | 5 | 4 | 4 | 4 | 1880 | 8832 | 2 / 1 |
| Tower 2 | 21 | 16 | 40 | 7 | 8064 | 38880 | 6 / 9 |
| Tower 3 | 85 | 64 | 208 | 11 | 33760 | 163872 | 8 / 9 |
| Tower 4 | 341 | 256 | 928 | 13 | 138464 | 673440 | 8 / 9 |
| Tower 5 | 1365 | 1024 | 3904 | 13 | 561120 | 2730912 | 8 / 9 |

## Why the tower is an expanding test

At level $r$ use pairs modulo $`2^r`$ with the four forward maps

```math
      (x,y)\mapsto (x+2y+i,y),\qquad
      (x,y)\mapsto (x,y+2x+i),\qquad i\in\{0,1\},
```

and their inverses. Use [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69) for the labeled degree-eight graph and upper bound $`5\sqrt{2}`$ on the nonconstant eigenvalues. For a set $A$ of size at most half the level, its centered indicator has squared norm at least $`|A|/2`$. Applying the unnormalized Laplacian gives at least $`(8-5\sqrt{2})|A|/2`$ directed exits counted with multiplicity. Delete loops and merge parallel edges. A nonloop edge fixes which coordinate changes. Modulo two, the increment determines $i$, leaving at most two signs at either specified endpoint. Thus at least $`(8-5\sqrt{2})|A|/4`$ simple edges cross. Expansion is used only for the example.

Take levels $0$ through $k$ and join each vertex to its reduction modulo half on the preceding level, giving a tree. Mark exactly the last level and its simple horizontal edges. Then $`n=4^k`$, $s=(4n-1)/3$ and the host degree is at most $13$. List horizontal edges by increasing level. The two parents coincide or are adjacent because the maps commute with reduction. Go through these parents to get the required earlier path of length at most three. Every tree edge is used by at most eight incident horizontal requests. A horizontal edge has at most four lifts of a given endpoint and at most two signs for each, hence at most eight child requests plus its own pivot. Both bounds are attained in the table. The lift bound was also checked by calling `tower(6)` and `tower(7)` without building the grids. The edge from $(0,0)$ to $(1,0)$ has tree distance $2k$ but a single direct host cylinder. For each top graph all vectors and scores share one marked sphere.

## Physical replay

[verify.py](verify.py) obtains [the plat printer](../single-fibers/family.py) and [signed path routine](../framed-period/replay.py) via `git show` at the same revision as the finite tables. It traces the contour separately, keeping physical origins and underpass records. It takes a step at each local up leg and joins through both caps. The walk must visit every leg once and close at its starting meridian. It computes the preferred product both by local corrections and by the total writhe. For all $`15^3`$ local triples, the numbers of closings grouped by order $1,2,3,5$ of the incoming product were $15,30,60,240$, with the two output labels and multipliers checked in every closing case.

The small tests below enumerate double-transposition tuples before imposing any window test. Every exterior survivor was replayed on **both** the old literal signed source plat and its alternating output, comparing the raw and preferred multipliers. For each filled tuple all selected mark values agree as permutations with the old probes in vertex order. Orbit membership was checked by relabeling the generating example.

| Marked vertices | Visit order | First meridian | Tried | Exterior | Filled | Filled per vector |
|---|---|---|---:|---:|---:|---:|
| 1 | 0 | All | 50625 | 255 | 240 | 120 |
| 2 | 0, 1 | All | 759375 | 495 | 480 | 120 |
| 3 | 1, 5, 3 | Fixed | 759375 | 65 | 64 | 8 |

Each includes the zero vector. Odd sizes gave trivial raw multiplier on active triples, but the preferred value was the meridian. The three-bit test fixes one meridian, leaving its eight-element relabeling stabilizer. Sorting the labels by visit order instead of vertex order would exchange the last two entries in this comparison.

Finally the program took zero, all ones and a deterministic mixed bit pattern through each layout above, checking every reading and the entire physical knot. The path used $43039$ crossings with $2049$ separate references to $Y$ in singleton readings. Tower 5 used $21514$ crossings. These samples test the formulas. The conclusion for arbitrary size and the polynomial triangulation construction rest on the proofs.
