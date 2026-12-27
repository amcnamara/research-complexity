# Where global comparisons are needed

**SUPPORT · refinement for the global weight test.** Use the [same four-regular hosts and two closures](thresholds.md#model-and-estimate). Say a circuit handles a weight if it answers every promised word of that weight correctly. For each fixed $`a\gt0`$ there are constants $`A,D`$ depending only on $a$, expansion and the source parameters, such that for every sufficiently large host the following holds under the [same leaf lower bound](thresholds.md#source-used-for-one-block).

* A single monotone circuit of size at most $`P^a`$ can handle at most $`D\log_2 v`$ distinct weights in
```math
I=[v+A\log_2^2 v,\ P-A\log_2^2 v].
```
  These weights need not be consecutive.
* Consequently every interval of constant comparison results in $I$ has at most that many integer weights for a global-comparison separator at that cap. Even if repeated outcomes are decoded by a common continuation on scattered weights, that continuation has the same limit.

At both ends there are unconditional polynomial-size monotone circuits on intervals of width $`O(\log v)`$, with polynomial degree allowed to depend on the constant in the width. At the upper end, girth at least $`\gamma\log v`$ for fixed $`\gamma\gt0`$ permits width $`O(\log^2 v/(\log\log v)^2)`$. These are separate circuits for each end. The interval $I$ deliberately excludes both ends.

## Keeping the routed subgraph small

In any of these hosts a simple subcubic graph of order $`M=O(\log v)`$ can be routed using $`O(M\log v)`$ host vertices total. Here is a version of the [tile argument](regions.md#deleting-vertices-and-keeping-an-expanding-graph) that controls the number of vertices actually used. All hidden constants can be taken uniform for $`M\le v^{1/4}`$ and large $v$.

Take $`L=\lceil v^{1/3}\rceil`$ and $`N=\lfloor\epsilon v/L\rfloor`$ for fixed sufficiently small $`\epsilon\gt0`$. Choose disjoint tiles of exactly $L$ vertices. At each step apply the pruning lemma to the host deleting all previously chosen tiles. In the expanding remainder take the first $L$ vertices of a breadth-first tree, in order of increasing distance from its root. Their tree has depth $`O(\log v)`$ by the diameter estimate. Only the actual tiles are deleted at the next step. The prescribed deletions stay below the threshold for the pruning lemma.

After the last step let $H$ be the pruned remainder. At each vertex of $H$ adjacent to a tile mark one edge into a tile. As before, $`\Omega(v)`$ marks belong to tiles with at least $`\alpha L/8`$ marks each, using degree four. No tile has more than $4L$ marks. Pick $M$ of the well-marked tiles and identify them with the graph vertices. Join each prescribed pair by going from one tile to a surviving mark in $H$, through the current pruned remainder of $H$, and back from a mark into the second tile. After each path delete the vertices of $H$ on all paths so far and prune again from $H$. At most $`O(M\log v)=o(L)`$ vertices of $H$ are lost even with the temporary pruning. This follows inductively by the diameter bound and proportional loss estimate. Hence **every** chosen tile retains a mark.

In each selected tile keep only the paths between its at most three attachments in its shallow tree, using its median or an attachment as the representative. For isolated vertices keep just one vertex. The paths to a representative are disjoint except at that vertex, allowing arms of length zero. This gives the claimed total size. Unselected edges of the host, including chords, can be ignored.

## From scattered layers to the whole leaf

Apply the routing to the [one-leaf subcubic construction](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#the-projection-into-two-address-ports) with $`m=tq^3+q^2`$ independent variable ports, each occurring exactly once. The guest has $`O(m)`$ vertices. Choose $t$ a multiple of six of order $`\log v`$ large enough that $`2^{c_2t}\gt P^a+2P^2`$. With $q$ fixed this uses $`h=O(\log^2 v)`$ host vertices. The projection sends every source positive above an Alice word and every source negative below a Bob word. In particular at every one of the $v-h$ exterior vertices Alice uses one fixed tuple and Bob satisfies **all** tuples, since all its incident tables are constant, including after charge correction.

Take the exterior words initially to be the fixed singleton tuples. If all variable ports are off, the common weight $b$ lies between $v-h$ and $v+15h$. The other $`F=15(v-h)`$ exterior positions are independently optional on both signs. Given any $m+1$ distinct integer weights $`w_0\lt\cdots\lt w_m`$ in $I$, put

```math
p_j=w_j-b-j\qquad (0\le j\le m).
```

For $A$ sufficiently large, $`0\le p_0\le\cdots\le p_m\le F`$. Indeed $`b+F\ge P-16h`$ and consecutive weights differ by at least one. On source weight $j$ enable exactly the first $`p_j`$ optional positions. Each is a constant or an increasing threshold of the source weight. All such thresholds together cost at most $`2m^2`$ binary gates by the prefix count recurrence. This uses the [earlier padding device for scattered weights](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) on this host.

The image always has weight $`w_j`$. Any monotone circuit handling those weights therefore gives a monotone separator on the source pair at total cost below the leaf bound. This contradiction proves the first claim with $`m\le D\log_2 v`$. Fixing the NOT outputs on an interval of constant comparison results gives the second.

## Monotone tests at the ends

Call the enabled tuples at a vertex its row. Every positive contains a globally consistent choice, and no negative does. For $`r\ge1`$ take the AND over all nonempty connected vertex sets of size at most $`5r+2`$ of the following monotone test. Ask whether there is one enabled tuple per vertex in the set agreeing at both ends of every **internal** edge. Use an OR over such choices of the AND of their ports. The size is $`v\,2^{O(r)}`$. Indeed a connected set of size $j$ has a spanning-tree traversal from a root of length $`2(j-1)`$, giving at most $`v4^{2(j-1)}`$ sets, and there are at most $`16^j`$ choices for each.

Every positive passes even outside the windows. Suppose a word passes.

* At weight at most $`v+r`$, all rows are nonempty, so at most $r$ have size above one. Adjacent singleton rows agree. For each connected component of nonsingletons, include all its neighbors. This uses at most $5r$ vertices. A choice on each such set works simultaneously as the overlaps are singleton rows. Thus the whole word permits a consistent choice.
* At weight at least $`P-r`$, at most $r$ rows are nonfull. Make consistent choices on each of their components. Full vertices can accommodate all prescribed boundary bits, and every remaining edge can take any common bit.

These tests exclude all negatives at the claimed weights. For weights below $v$ there are no positives. The tests are unconditional and do not assume the hardness premise.

## A larger upper tail on high-girth hosts

Let $`g\ge\gamma\log v`$ be the girth, using natural logs in this part. Put $`r=\lfloor C(\log v)^2/(\log\log v)^2\rfloor`$ for any fixed $`C\gt0`$. We give a polynomial-size monotone separator on weights at least $`P-r`$.

**Small feedback sets.** Every induced subgraph on at most $r$ vertices has a set of $`O(r\log(2r)/g)`$ vertices whose deletion leaves a forest. To check this, strip vertices of degree zero and one. Components which are cycles cost at most $`r/g`$ deletions in total. Suppress degree-two paths in the other components to a multigraph of minimum degree three, with positive edge lengths totaling at most $2r$. Loops and parallel edges are allowed. If this multigraph has $M$ edges and is nonempty, start a nonbacktracking walk from a uniformly random oriented edge, continuing uniformly among all orientations other than the immediate reversal at the current vertex. Each oriented edge is uniform at every step by counting predecessors. For $`h=\lceil\log_2(8r)\rceil`$ edges the expected length is at most $`2hr/M`$.

With probability at least one half the length is at most $`4hr/M`$. Fix a starting oriented edge attaining that conditional probability. Each walk from it has conditional probability at most $`2^{-(h-1)}`$, so at least $`2^{h-2}\gt r`$ distinct walks qualify. Two end at the same vertex. In the original graph their union contains a cycle because a tree has at most one nonbacktracking walk between fixed endpoints. Hence $`g\le8hr/M`$. The branch vertices, at most $M$, together with one vertex per separate cycle suffice. This proves the feedback estimate, also when the multigraph was empty.

**A random restriction test.** Independently mark each vertex with probability $`p=1/\log v`$, forming $U$. For each prescribed choice of one tuple per vertex, at a marked vertex retain its chosen port and replace each other port by the AND of the entire original row. These are monotone gates. This leaves full rows unchanged and reduces every marked nonfull row to at most one tuple. Other rows stay unchanged.

On these rows run the following monotone test. Starting with the current port bits, in each round retain a tuple only if it survives the previous round and for each neighbor some previously surviving tuple agrees on the common bit. After $16v$ rounds check that all rows are nonempty. This costs $`O(v^2)`$ binary gates and is at a fixed point since each nonstationary round loses at least one port. A global solution always survives.

If the marked vertices meet every cycle of the graph induced by the original nonfull vertices, passing this test guarantees a global solution. First fix the singleton choices at marked nonfull vertices, which agree with each other by the fixed point. On each remaining tree of originally nonfull vertices, start at any root and choose surviving tuples outward, agreeing with each parent. Each tuple already agrees with the adjacent fixed singletons. The originally full rows can now be filled freely as above. Thus a negative fails for **every** prescribed choice in this case.

Use the OR over a fixed polynomial-size family of prescribed choices realizing every pattern of tuples on every set of at most $`H=\lceil A'\log v\rceil`$ vertices, for a constant $`A'`$ chosen below. Such a family exists by taking $`O(16^H v)`$ uniform independent choices. Each pattern is missed with probability at most $`\exp(-\Omega(v))`$ and there are at most $`17^v`$ patterns, so the implicit constant can ensure success. If a positive has at most $H$ marked nonfull rows, one such choice retains its witness. Call this OR the test for $U$.

**One deterministic threshold.** On any negative in the upper tail the probability of marking a whole fixed feedback set is at least $`p^{O(r\log(2r)/g)}\ge v^{-B}`$ for a fixed integer $`B\gt0`$ depending only on $C,\gamma$. Hence the test fails with probability at least $`\delta=v^{-B}`$. On any positive there, the number $X$ of marked nonfull vertices has $`\mathbb E e^X\le\exp((e-1)pr)`$. Choose $`A'\gt B+3`$ so that $`\Pr[X\gt H]\le\delta/8`$ for large $v$. Thus the test fails on positives with probability at most $`\delta/8`$.

Take $`O(v/\delta^2)`$ independent sets $U$. With a sufficiently large constant, the binary sample-mean deviation bound $`2\exp(-2N(\delta/4)^2)`$ for $N$ samples and a union bound over $`2^{16v}`$ words give a fixed list with every empirical success fraction within $`\delta/4`$ of its mean. A positive threshold at fraction $`1-\delta/2`$ now separates the upper tail. Compute it by binary monotone prefix counts. All sizes are polynomial at fixed $`C,\gamma`$. The final circuit has no randomness or error. This proof gives no analogous enlarged lower tail and needs no assertion of existence of high-girth hosts at particular orders.
