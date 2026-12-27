# Exact girth and the size of the source exponent

For every connected simple cubic graph on $n$ edges, every $`M\ge3`$ and every integer $`g\ge3`$, there is a connected simple cubic host of **exact** girth $g$ with the literal reduction of [the lower bound](proof.md) and

```math
N=O_M(ng+2^g).
```

Thus for expanding sources the loss is sharp throughout $`2^g=O(ng)`$. In particular it is sharp at $`g=\lfloor\log_2 n\rfloor`$. This is an existence bound for chosen hosts. Optimizing host order when the required girth alone dominates the cost is a different question. Even without a reduction one needs a cubic graph of that girth.

## A cubic router for any source

Use the [tuple construction at 76e034c4](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#a-cubic-graph-that-carries-the-addresses), before the clause conversion. Its routing input is attributed there to the [startup report](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md). The construction uses only connectedness and cubicity here.

First normalize the source charges to a single one at a chosen vertex $o$. Pair up the vertices whose charges change, join each pair by a path and complement the entire table on each edge used an odd number of times. These public flips preserve defects under the change of charges. Subdivide one edge at $o$ by a vertex $r$ and move the single charge there. Repeat its address on both halves. Complement its table again on just the half next to $o$. The new vertex always sees opposite bits. Each old defect is preserved.

For each vertex of the split graph make one vertex per tuple of incident addresses. For each incidence and address, make a full binary tree with leaves identified with precisely those tuples having that address there. All internal vertices are private. For each edge and address join the two corresponding roots by one link. At $r$ add an unrooted tree with its tuples as leaves and every internal degree three. For instance, join a new center to the roots for two singleton groups and the remaining group, using full binary trees within groups and singleton leaves as their own roots. Put the only charge at this center.

Denote the graph by $J$. Every tuple now has degree three, every data root has a link as third edge and all other internal vertices have degree three. Data groups have at least two leaves. Privacy of internal vertices and distinctness of leaves in each tree give simplicity. Tuples differing in only one coordinate share a tree because every split-graph vertex has degree at least two. This gives connectivity within each set of tuples, and links connect the sets. Writing $`t=2n/3`$, the count of tuples and internal vertices is

```math
|V(J)|=t(4M^3-3M)+4M^2-2M-2,\qquad R=|E(J)|=3|V(J)|/2.
```

Alice chooses the actual tuple at each vertex and enables the tree paths and link between the two chosen tuples of each edge at its selected address. She also enables the path from the charge center to the chosen tuple of $r$. Use address one on enabled edges, zero otherwise. Bob supplies $`(0,Y_{e,j}+b)`$ on both trees and the link for an edge at address $j$, with $e$ its original edge and $b$ its fixed flip. Use $`(0,1)`$ on the charge tree. An internal vertex sees two equal active values or none, except the center which sees one and is charged. Only chosen tuples can fail, and their defects equal those in the split graph. Map each old tuple to its original vertex. The remaining labels can be arbitrary since these vertices cannot fail on the image. The map is fixed for all rows and columns.

## Completion at a prescribed girth

Replace every edge of $J$ by a path of common odd length

```math
a=2g+1+2\left\lceil 12\cdot 2^g/R\right\rceil .
```

Repeat both inputs along the path. Every internal subdivision vertex has zero charge and two identical data values. Join the first and the $g$-th internal vertices on one path by a permanent zero edge. This makes a cycle of length exactly $g$. No shorter cycle is possible because the old subdivided graph had girth at least $`3a`$, so a shorter alternate path between these vertices would already have contradicted that girth.

There remain $`R(a-1)-2`$ vertices of degree two, an even number at least $`24\cdot 2^g-2`$. Add a matching on these vertices, using zero edges, keeping girth at least $g$. The following switching step adapts the classical Erdős–Sachs proof, as in [Reiher, Theorem 2.13 and Figure 2.5](https://arxiv.org/pdf/2403.13571v1#page=11). Here all paths and the permanent chord must survive.

Join unmatched pairs at current distance at least $g$ while possible. If unmatched vertices remain, take two, $u$ and $v$. All unmatched vertices lie in the ball of radius $`g-1`$ around $u$. In maximum degree three each such ball has fewer than $`3\cdot2^g`$ vertices. Consequently the current matching has more than $`6\cdot2^g`$ edges, so some matching edge $`xy`$ has **both** ends outside both balls about $u$ and $v$. Delete $`xy`$ and insert $`ux,vy`$.

A cycle using just one new edge is long by the distance test. One using both either uses an old path from $x$ to $y$, of length at least $`g-1`$ after deletion, or uses old paths from $u$ to $y$ and from $v$ to $x$, each of length at least $g$. Thus girth and simplicity persist. Every step increases the matching size until completion. All modifications are on zero edges. For arbitrary prescribed odd host charges the same pairing trick as before complements both slots on fixed edges and preserves all defect indicators.

The order is $`|V(J)|+R(a-1)`$, giving the claimed edge budget by cubicity. Each selector consults at most the three addresses at one split-graph vertex. On a link it needs just the common address and on a new zero edge none. Hence total dependence is at most $`3N`$ here. For three-edge-connected expanding sources and $`2^g=O(ng)`$ both this cost and physical size are of order $`ng`$ for fixed $M$. The matching need not certify any host expansion.

## Sources meeting all the graph hypotheses

The [eight-port source at b17b22d8](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) gives a suitable sequence. To check the connectivity qualification, take $`k\ge3`$. On $`(\mathbb Z/k\mathbb Z)^2`$ take forward moves

```math
(x,y)\mapsto (x+2y+b,y),\qquad
(x,y)\mapsto (x,y+2x+b),\qquad b\in\{0,1\}.
```

Use one undirected edge per forward move with multiplicity. At each point replace the eight incidences by an eight-cycle. Forward ports numbered zero through three have their corresponding inverse ports opposite. Matching the ports gives a simple cubic graph with $`8k^2`$ vertices and $`12k^2`$ edges. Loops of the base join opposite ports at a single point. The external spectrum bound $`5\sqrt{2}`$ for the eight moves including inverses is [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). The balanced rounding estimate at the cited revision gives edge expansion at least $`1/40`$.

Each base row is connected by horizontal moves, since following the shifted permutation and then the inverse unshifted one permits unit steps. Each row has even horizontal degree at each point, so a split row contributes at least two crossing horizontal edges. The same holds for columns. A nontrivial base cut splits at least two lines counting rows and columns together. Indeed if all lines of one direction are whole, every line of the other direction is split. Thus a cut splitting no port cycle has size at least four.

Deleting one base point leaves the other points connected. All unaffected rows and columns are intact, cover the survivors and intersect across the two directions. A cut of size at most two that splits a port cycle must split exactly one, into two intervals, with no matching edge crossing. All other cycles then lie on the same side by the deletion observation. The interval on the other side must be closed under opposite ports, since only loops can match it internally. A proper nonempty interval cannot be closed under a half-turn. For instance the first included port after an excluded one would have a distinct opposite port with the same property. This rules out every such cut. The graphs are three-edge-connected.

## What size bound transfers

**Structural conclusion.** For the above sources and $`2^g=O(ng)`$, the constructed hosts have $`N=\Theta_M(ng)`$. The [cutwidth argument](proof.md#size-and-the-transferable-exponent) gives a universal ceiling $`O_M(N/g)`$ on the logarithm of the minimum source DAG size obtainable through these literal maps, even from poorly expanding connected cubic sources. This also bounds what one can prove by comparing to such a source at unit cost per node.

**Conditional attainment.** Use the [external lifting comparison at 6b5e21f7](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md#which-result-to-import). I checked the following statement interfaces at McGuire's external release `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` without rebuilding that project locally.

* [RectDAG and Tseitin](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [IndexDAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) have the required full product, binary covers, common vertex answer and count including sinks. A reverse topological order supplies their indexing.
* If every middle shore (from one third through two thirds of the vertices) has boundary at least $b$, then [ShoreGap](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) holds at $`3d`$ whenever $`3d\lt b`$. A zero cut is trivial by connectivity. For at least four vertices [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes a rational polynomial calculus derivation of one at any such degree $d$. This is the **original cubic vertex relation**. There is no appeal to a degree bound for the four-occurrence formula, nor to resolution width as a substitute.
* At $`M_0=2\cdot32768\cdot2^{32768}=2^{32784}`$, [all_degrees](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) convert a DAG with $s$ nodes into a derivation of degree $`256\lceil\log_2(2s)\rceil`$ over the rationals.

These statements give $`s=\exp(\Omega(n))`$ on the expanding sources since $`b=\Omega(n)`$. The same follows for any larger fixed $M$ by restriction to the first $`M_0`$ addresses with fixed padding in the other cells. Thus the imported exponent reaches order $`N/g`$ for this range of $M$ on the constructed hosts. This argument provides no exponential source guarantee at every smaller $`M\ge3`$.

**Prescribed expanding hosts.** For comparison, on any growing family of simple cubic expanders with $`g=\Theta(\log N)`$, one can use [Chuzhoy and Nimavat, Theorem 1.1, v2](https://arxiv.org/pdf/1901.09349v2#page=3) as in the [prior synthesis](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L68-L82). With fixed expansion the host contains every minor of vertex-plus-edge size at most a suitable constant times $`N/\log N`$. Take $`k=\lfloor\eta\sqrt{N/\log N}\rfloor`$ with small fixed $`\eta\gt0`$ depending on expansion and $M$, so the router $J$ fits. Within each branch set take the median of its three attachment points in a spanning tree. Paths from it to the three attachments meet only there, allowing zero lengths for coincidences. This gives a subdivision. Repeat each pair of local inputs on its path, use zeros elsewhere and adjust public charges as above. All slots are literals or constants. The external size premises then give the same exponent order $`N/\log N=\Theta(N/g)`$. The factor here comes from the minor theorem. The structural upper limit on the import comes from the new path argument.

## Comparisons and verification

The [earlier synthesis](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#L68-L82) attributes the use of a subcubic router and median subdivision to ChihweiLHBird's December 24 discussion. It charges disjoint cycles **in that particular router**. The supervisor predicted the two-slot path test for more general maps. The new ingredient here is the static labeling of light edges and the repeated reduction of endpoint sets. No minor model of any router is assumed for the lower bound.

For comparison, [Glinskih and Itsykson, Theorem 4.5](https://logic.pdmi.ras.ru/~dmitrits/papers/tree_width.pdf#page=8) use a path decomposition for ordered binary decision diagrams of satisfiable Tseitin formulas. [De Colnet and Mengel, Theorem 1](https://arxiv.org/pdf/2103.09609v1#page=2) treat regular resolution length via treewidth. Here the purpose of the order is to cap the source rectangle DAG cost by a parameter forced by the two literal slots in a different graph.

Local searches covered the program records, semantic results for paths and excess in large-girth graphs, and academic graph searches for Tseitin treewidth, prescribed girth and Erdős–Sachs. The S2AG CS v2 snapshot of 2026-11-10 has restricted citation coverage. The arXiv metadata window reached 2026-12-25. Citation probes included `arxiv:1901.09349`, `arxiv:2103.09609`, `doi:10.1007/s00224-020-10007-8` and `arxiv:2403.13571`. The last had no resolved S2AG entry. I used the linked versions. Later editions and coverage outside the index remain incomplete. Priority and independent review are open.

[checks.py](checks.py) verifies the two sibling files by digest before reusing the source and tuple constructors. It checks 585 walks including 9,025 triple-position tests on the shorter ones, 2,579 interval extractions with 63 reversing interiors, and every containing substring as a possible directed chain. It tests the two-prefix and core claims on 272,064 oriented simple paths including single vertices, the boundary identity in 2,048 cases, and all 25,242 double edge deletions at sides two through four. On the complete graph on four vertices at $`M=3`$ it checks all 729 rows symbolically in Bob's cells. It then checks repetition of each old wire as an independent symbol, completes the graph at exact girths 3, 4, 7 and 8, forces a switch in each example and tests girth by deleting each edge in turn. These finite checks supplement the hand proofs and [partial Lean verification](proof.md#verification-boundary).

Replay from the checkout root with Lean 4.19.0, the pinned sibling Mathlib cache, Node and Python available.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal"
python3 -B "$work/checks.py"
node graph/github_math.cjs "$work/proof.md" "$work/sharp.md"
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Traces.lean"
```
