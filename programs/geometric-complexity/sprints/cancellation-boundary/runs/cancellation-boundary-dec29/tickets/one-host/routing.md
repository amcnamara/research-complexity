# A quadratic ordered host for the full dictionary

For even $`n\ge4`$ the proposed routing in [EXPERIMENT](../../../../EXPERIMENT.md) works with maximum degree **nine**, earlier paths of length at most **four** and **six** passages per cylinder including a possible tree tube. The two reviewed constructions then give one closed oriented hyperbolic integral homology three-sphere, with bounded stars, $`\Theta(n^2)`$ tetrahedra and $`13\binom n2`$ pairwise disjoint simple marked edge loops of bounded combinatorial length. Its simultaneous readings on connected five-sheeted covers give exactly the requested binary dictionary up to the linear XOR change. This application is an author argument. The earlier reviews cover the component theorems.

## Printer and certificate

Use one-based indices. Put $`p=n-1`$. Row $i$ has neighbors $`j_i(t)=t+\mathbf 1_{\{t\ge i\}}`$ for $`1\le t\le p`$. Write $`a_t=a_{i,j_i(t)}`$ and $`s_t=s_{i,t}`$ within a row. Distinguish grid vertices, directed bits and prefix bits by separate tags. In the full $n$ by $n$ grid attach $`a_t,s_t`$ by separate spokes to

```math
g_{it}=(\min(i,j_i(t)),\max(i,j_i(t))).
```

Attach $`s_0`$ to $`g_{i1}`$. Never identify $`s_0`$ with $`s_1`$. Each off-diagonal cell above the diagonal gets four bits plus one initial prefix per row starting there. Row one starts in $`(1,2)`$, every other row $i$ starts in $`(1,i)`$. Thus $`(1,2)`$ has six spokes and three grid neighbors. Every other grid vertex has degree at most eight. Unused cells stay in the grid and carry no bits.

Use the bit vertices and **only** the following measurement edges for the simple graph $G$.

| Kind | Number | Why unique |
|---|---:|---|
| Reciprocal $`a_{ij},a_{ji}`$ | $`\binom n2`$ | One per unordered pair, the only edges across rows |
| Consecutive $`a_{t-1},a_t`$ | $`n(n-2)`$ | One per row gap |
| All three pairs of $`s_{t-1},a_t,s_t`$ | $`3n(n-1)`$ | The prefix pair determines the step. Each directed bit sees two distinct prefixes |

A directed bit has at most two successive neighbors, two prefixes and one reciprocal. A prefix sees at most two triangles. Each bit also has one spoke. In particular even at the first and last steps the three tags in a triangle denote distinct vertices. The ordered host $H$ has $`3n^2-n`$ vertices. The grid contributes $`2n(n-1)`$ edges, the spokes $`2n^2-n`$, and $G$ contributes $`(9n^2-11n)/2`$. The marks count all $`2n^2-n`$ bit vertices and all edges of $G$. There is no mark for a spoke or grid vertex.

1. Take all horizontal edges and the first vertical column. This joins the disjoint row paths in a tree. Attach all the spoke leaves.
2. Insert missing verticals in increasing column order. Go left, cross in the preceding column, go right. This uses exactly three earlier edges each time, including for the first missing column.
3. Insert all measurement edges in any fixed order. Go up the first spoke, across the grid and down the other spoke. Slots in a row run down column $i$ and then right along row $i$. For $`1\lt i\lt n`$ the transition from $`(i-1,i)`$ to $`(i,i+1)`$ goes through $`(i,i)`$, two steps. The endpoint rows have no transition of this kind. Other gaps are single steps. Same-cell pairs visit the grid vertex just once.

The earlier path histogram for step 3 is

```math
N_2=\binom n2+n(n-1)+2n,\qquad
N_3=3(n-1)(n-2),\qquad N_4=3(n-2).
```

Indeed $`a_ts_t`$ stays in its cell, and the two other triangle edges also stay there at step one. Every gap has exactly three crossing edges, from $`a_{t-1}`$ to $`a_t`$ and from $`s_{t-1}`$ to $`a_t,s_t`$. This also counts both edges from the prefix leaving the cell of $`s_1`$ when $`i=2`$ at its bend. Each path is simple and has the stated earlier support. Four is required at a bend for these grid-and-spoke paths. This does not optimize over other edge orders and route types.

For the local surgery count a pivot edge and its earlier path once each, the tree tube once, and two extra arcs on each measurement edge. A horizontal grid edge serves at most two square paths, at most three gap crossings (only its own row) and the tree. A vertical serves at most its own pivot or tree, the next column's square and three gap crossings (only its own column). A spoke serves its tree tube and at most five measurement paths. A measurement edge serves only its own pivot and two direct arcs. Thus no recursive expansion of earlier paths is necessary. The total length of the path lists in edges is $`3(n-1)^2+2N_2+3N_3+4N_4`$ and each surgery circle uses at most five cylinders.

## From the certificate to the space

The component proofs and reviews are in `programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/`. The input dictionary is from `programs/geometric-complexity/sprints/cancellation-boundary/EXPERIMENT.md` at `d3e8bf007d295f201c6dd7126941b1b8586c5724`.

* Apply [the ordered-host theorem](https://github.com/amcnamara/research-complexity/blob/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) with $`(D,L)=(9,4)`$, using [check-local/review.md](https://github.com/amcnamara/research-complexity/blob/2a9097e08b82d3d3de73ddb2f8b922aea2abc38a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md). Use one cap per bit, one extra parity cap, and the final filling. The two distinct port arcs across a measurement cylinder become the two connectors of a **single** mark. The simply connected exchange makes the connectors agree relative to their end disks, so the two longitude factors use the same transport. Independent conjugations would not suffice. The theorem supplies all assignments simultaneously as a set of readings and excludes others. Neither grid sites nor the parity cap give extra measured coordinates.
* Feed the resulting closed, connected, oriented simplicial PL three-manifold with its constant star bound $B$ to [the graph-preserving replacement](https://github.com/amcnamara/research-complexity/blob/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops/transfer.md), using [check-hyperbolic/review.md](https://github.com/amcnamara/research-complexity/blob/17eaa83e6cf7de47538d2b19d5140864fed4e50d/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic/review.md). Use the prescribed tree switches and preferred filling, with $`q=60\gt8`$. Every permutation of five letters has order dividing $60$ by cycle decomposition. The degree-one integral homology equivalence fixes the old graph after bounded subdivision, preserving disjointness and multiplying each length by at most a constant. Pullback gives a bijection on based actions into $`S_5`$ preserving images, hence transitivity. It commutes with conjugation. Passing to simultaneous conjugacy classes gives the cover correspondence over the fixed bases. One may choose any access path per marked loop for the moved count, which is conjugacy invariant.
* The resulting normalized coordinates are $u$ at a bit and $`d_{uv}=u\oplus v`$ at a measured pair, each obtained by dividing the moved-sheet count by four. Keep the singles and put $`z_{uv}=(u+v-d_{uv})/2`$. The inverse on those coordinates is $`d_{uv}=u+v-2z_{uv}`$. On assignments $`z_{uv}=uv`$. These mutually inverse linear maps commute with dropping designated pairs while retaining the singles. They carry hulls and faces in both directions. Equality of readings need not be equality of cover classes.

The construction is deterministic before any scores, choice of rows or selection of ports. From unary $n$ the ordered host takes $`O(n^2)`$ word operations on $`O(\log n)`$-bit indices by direct generation. The two transformations use deterministic polynomial bit time by their theorem statements and local template constructions. Each produces $`O(n^2)`$ tetrahedra with bounded stars. Conversely disjoint simple cycles each need at least three vertices, while $T$ tetrahedra supply at most $4T$ vertices. Thus $`4T\ge39\binom n2`$ already from disjointness. Indexed simplices, marks, paths and the ordered certificate use $`O(n^2\log n)`$ bits in conventional explicit lists. This is also the order for fixed-width global indices in those lists. A response itself uses $`13\binom n2`$ bits when normalized and encoded as bits. No metric length, homology upstairs or one-class-per-assignment guarantee is used.

## Replay

[host.py](host.py) prints the complete combinatorial input to the two mathematical constructions, including the order of the singletons and the path endpoints in product order. It does not implement their PL templates. With no argument it independently reconstructs the required edges, verifies the tree, replays each path before insertion, checks loads and rejects a reverse column order, missing spoke, repeated product, missing product and skipped diagonal.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/host.py"
python3 -B "$d/host.py" 22 | wc -c
```

At $`n=22`$ the output with its final newline has 159870 bytes, 1430 vertices, 3927 edges, 3003 marks and 6817 earlier edge traversals. At $`n=88`$ there are 23144 vertices, 65076 edges, 49764 marks and 114397 traversals. These are certificate tests. The geometric conclusion uses the two cited proofs.
