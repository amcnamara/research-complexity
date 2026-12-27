# Literal selectors force a small prefix cut

**Confirmed for the assigned statement.** One absolute choice is

```math
C=3\cdot 2^{37}+5,\qquad
\max_S |\delta_G(S)|\le C N/g,\qquad
N\ge \frac{\alpha}{3C}\,ng\quad\text{under edge expansion at least }\alpha.
```

The maximum runs over the prefixes of a single ordering. Edge expansion means $`|\delta_G(S)|\ge\alpha|S|`$ for sets of at most half the vertices. The constant is deliberately loose.

**Scope.** Both graphs are finite, simple and cubic, with $n,N$ edges respectively and public odd total charge on each. Only $G$ needs to be connected. The host has girth $g$. All address vectors over $`M\ge3`$ letters and all binary tables are legal in every combination. A selector may read all of Alice's addresses. Each host edge offers two fixed entries, each a bit or one Bob cell with an optional complement. One fixed vertex decoder works on every defective host vertex with zero error and no communication. No external mathematical premise is needed. This verdict covers the [cutwidth argument](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md#L7-L109) and its expansion consequence only. The converse, rectangle costs, lifting statements and richer slots are outside this review.

**Record and exposure.** The independent test and prior exposure were frozen at 07:40:38 UTC on 27 December 2026. I had reviewed TRACE, SIGNED, the two-address host comparison, Boolean range, the regular family, the certificate-free estimate and the bare pyramid. I knew the sprint, routing by selected tuples and word trees, charge and minor transfers, graph widths and field rank, and had seen related assignments and commit text. I had not audited this general implication. After freezing, a program search surfaced the proposed edge support measure. I used the supervisor's exact revision `bc2b95e7119189ad007626894671eda163fd2f95` at 07:46:29 UTC. I verified all five SHA-256 digests against `git show` and checked ancestry on `origin/main`. The parent credits the supervisor with the path test. The assessment below includes the parent's recursive argument.

## What is forced in each row

Fix the entire address vector $x$. Write $D_v$ and $d_w$ for the source and host defect bits, viewed as affine functions of the free table bits. Toggle one of the three cells in $`D_{\pi(w)}`$. This flips that source defect. The corresponding host difference is a constant bit $a_w$. At the member of each toggle pair with zero source defect, soundness forces zero host defect. At the other member the host defect is $a_w$. Thus $`d_w=a_w D_{\pi(w)}`$ on the whole row.

Here is an independent check of odd multiplicities that avoids choosing any special table. Put $`b_v=\sum_{\pi(w)=v}a_w`$ modulo two. Summing host defects cancels each physical edge twice, yielding the identity

```math
1=\sum_v b_v D_v.
```

For each $`e=uv`$, the coefficient of its addressed cell is $`b_u+b_v=0`$. Connectivity makes all $b_v$ equal. The constant coefficient forces their common value to be one. This works across bridges and disconnected hosts. It does not choose compatible representatives across rows.

At an active vertex ($`a_w=1`$) the three distinct required cells use all three incident edges. Inactive vertices have even multiplicity of each selected cell. Constant offsets and signs disappear from these coefficient tests. For a simple source path of length $L$ retain just the host edges reading its addressed cells. Mark each by the corresponding path position. Active preimages of the two ends have degree one. Active interior preimages have two consecutive marks. Inactive continuations have two equal marks, and other vertices are isolated. Same-end path components use up endpoints in pairs. Odd parity at each end forces a simple component joining opposite ends, also for $`L=1`$. Its marks go from $1$ to $L$ with steps of magnitude at most one. Every word occurs because the path uses distinct source edges and any word extends to a row.

## What can be counted once

For each source edge $e$, let $B_e$ consist of physical edges offering any cell of $e$ in either slot. Put $`Q=\{e:|B_e|\ge g\}`$. Then $`g|Q|\le\sum_e|B_e|\le2N`$. For $`e\notin Q`$ an off-address cell of $e$ has even selected degree everywhere and is supported in a forest. Its selected edge set is empty. Two slots reading edges outside $Q$ on one physical edge are impossible. Among three constant address vectors there is one avoiding both offered letters, even for repeated cells or different source edges. This is the step using $`M\ge3`$.

Thus along any simple path in $`G-Q`$, the union of the corresponding $B_e$ has a unique position and letter on each edge. This graph has at most $N$ edges. One selector can respond to many single-coordinate changes. Counting those changes would not bound physical size. The proof charges a physical edge by its fixed position, regardless of how the selected paths change. The separate majority argument for two slots is unnecessary here.

## Checking the recursive count

Consider a subcubic labelled subgraph with $m$ edges and no cycle shorter than $g$. For each word of length $L$ suppose there is a simple trace as above between prescribed start and end sets of size at most $B$ each. I checked the [induction](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md#L41-L97) with $`s=\lfloor\sqrt L\rfloor`$, $`L\ge16`$ and $`B\le2^s`$. Its target is $`g(L+s)\le2^{37}m`$.

* **Forest test.** A fixed trace visits every index and determines one word. A forest has at most $`B^2\le2^{2s}\lt2^L`$ possible endpoint paths. Hence $`m\ge g`$. This settles $`s\lt2^{18}`$ since then $`L\lt2^{36}`$. Also $`m\ge gL`$ suffices immediately.
* **Core.** In the remaining case peel vertices of degree below two. With $`r=\lfloor(g-3)/10\rfloor`$, take a maximal collection of centers at pairwise core distance greater than $2r$, using infinite distance between components. Their disjoint balls of radius $r$ each have at least $`r+1\ge g/12`$ vertices by following a nonbacktracking walk. The core has at most $m$ vertices by minimum degree, so the number $t$ of centers is at most $`12m/g\lt12L`$. Maximality gives covering radius $2r$. For nearest-center assignment with a common tie order, a closer or preferred tied center at a predecessor would also win at the original vertex. Each part thus has a tree of depth at most $2r$.
* **Junctions.** An extra internal edge would close a cycle of length at most $`4r+1`$. Two links between the same two parts would close one of length at most $`8r+2\lt g`$, even if one internal path has length zero. Contracting the trees therefore gives a simple quotient and preserves edges minus vertices. Since the core has only degrees two and three, its number $J$ of degree-three vertices is twice that difference, at most $`t^2`$. Following each outgoing edge from such a junction gives at most $`3J\le1000L^2`$ directed chains through degree-two vertices. A returning chain causes no extra choice.
* **Ends fixed before the inner word.** A peeled tree has at most one attachment, since a path between two attachments survives peeling. Removing the junctions leaves at most one cycle per component. At most $`2B^2`$ paths avoid junctions. A start has at most two possible prefixes up to a first junction, since reaching the core from a tree is forced and the first direction in the core determines the rest. Starting on a junction gives the empty prefix. The reversed suffix obeys the same count. Put $`k=4s`$. Exclude initial blocks forced by a junction-free path or a prefix reaching $k$, at most $`2B^2+2B\lt2^k`$ choices. Exclude final blocks forced by suffixes reaching $`L-k+1`$, at most $2B$ choices. The blocks are disjoint. Fix survivors once. For every extension, every edge indexed in the middle now belongs to a fully traversed directed chain between junctions. Leaving the core and returning would violate simplicity.
* **Offsets.** For $`k\lt p\lt q\le L-k`$, stop at the first $q$ and start at the last $p$ before it. All intervening indices lie strictly between them by the step bound. On the stopping chain the offset is its first $q$. On the starting chain the offset is its last $p$ before that chain's first $q$, or its last $p$ in the whole chain if there is no $q$ there. This also handles a common chain, repeated marks and reversals. Thus the two endpoint sets each have at most $3J$ vertices across **all** inner words. Counting arbitrary points along a partial chain would lose this bound.
* **Cost.** Pack $s$ disjoint intervals of length $`b=s-8`$, possible since $`sb=s^2-8s\le L-2k`$. Every word on each interval extends using the fixed ends. Keep all edges indexed there and shift the indices. Static labels ensure the cheapest child has $`sm'\le m`$, with girth lower bound inherited. For $`u=\lfloor\sqrt b\rfloor\ge256`$, we have $`s+1\le(2u)^2`$ and $`1000L^2\le2^{18}u^8\le2^u`$. The last step follows from $`18+8(j+1)\le2^j`$ for $`j=\lfloor\log_2 u\rfloor\ge8`$, starting at eight and doubling. The child qualifies. Since $`L+s\le s(s+3)\le s(b+u)`$, its inductive estimate pays for the discarded positions and proves the target.

## From path length to the same ordering for all cuts

Let $P$ be the maximum simple path length in edges of $`G-Q`$, possibly zero. Use all host vertices as endpoints, at most $`2N/3\le N`$. If $`P\ge16`$ and $`N\le 2^{\lfloor\sqrt P\rfloor}`$, the count gives $`gP\le2^{37}N`$.

For the other cases set $`d=\lfloor\log_2 N\rfloor`$. Nonbacktracking walks from one host vertex of every length up to $`\lfloor(g-1)/2\rfloor`$ are simple and have distinct ends. A repetition or two distinct paths to one endpoint would give a shorter cycle. Counting the last level gives $`2^{\lfloor(g-1)/2\rfloor}\le N`$, hence $`g\le2(d+1)`$. If $`P\lt16`$, use $`d+1\le2^d`$ to get $`gP\le32N`$. Otherwise $`P\lt(d+1)^2`$, so $`gP\le2(d+1)^3\le16N`$. Indeed $`(d+1)^3\le8\cdot2^d`$ through $`d=3`$ and the ratio at each subsequent step is at most $`(5/4)^3\lt2`$.

Run DFS in each component of $`G-Q`$ and list vertices on completion. At every prefix a surviving crossing edge must end on the unfinished stack. A finished vertex has already examined every neighbor, and no edge between different components survives. The stack has at most $`P+1`$ vertices. Cubicity, $`g\le N`$ and the one-time count of $Q$ give

```math
gW\le g|Q|+3g(P+1)\le (3\cdot2^{37}+5)N.
```

Here $W$ is the maximum number of original crossing edges. The empty and full cuts have size zero. Since $`|V(G)|=2n/3`$ is even, the half prefix gives $`W\ge\alpha n/3`$ under the expansion hypothesis. This yields the stated factor of three.

## Checks and limits

**Independent checks.** [Local.lean](Local.lean) proves the one-toggle implication, coefficient comparison, three-input affine derivative and exclusion of two light slots given off-address vanishing. [Budget.lean](Budget.lean) proves averaging for disjoint windows of statically labelled physical edges, the junction budget arithmetic from packing and excess, and the explicit width constant from the graph inequalities. Lean 4.19.0 reported only `propext` for the toggle implication and coefficient comparison and no axioms for the other two. The four budget lemmas use `propext`, `Classical.choice` and `Quot.sound`.

[The finite tests](audit.py) exercise the following cases.

* All 4,000 signed star and charge choices with three required cells and a spare gave 208 valid zero defects and 96 valid equal defects. For two source edges there were four ordered pairs of unavoidable offers over two letters and none over three.
* A fixed disconnected fixture uses three identical odd components and an even component. A representative odd component has a layer per ternary row of the complete graph on four vertices. A tree of constants and a complemented half-edge route the charge. Testing the affine coefficients on all 729 rows checks every table symbolically. There are three active copies per source vertex and 4,374 cyclic single-coordinate changes. One selector responds to every coordinate. The even component carries an unused cell around a triangle of length exactly $g$. Off-address vanishing needs strict lightness. The script also checks path and cycle selections through length 17.
* All deletion masks on $`K_4`$, $`K_{3,3}`$ and two subdivided copies of $`K_4`$ joined by a bridge gave 331,008 nonempty DFS prefixes. The respective edge expansions are $2$, $`5/3`$ and $`1/5`$.
* Twenty-four core partitions at girths from 3 through 103 checked ties, isolated cycles, returning chains and attached trees. Two controls show what can break. Parts on a ten-cycle at $`8r+2=g`$ have parallel links. Starting partway down the same directed chain changes both offsets.

**Pinned checks.** I replayed `walks` and `fringes` from the parent on 585 walks, 2,579 windows including 63 reversals, and 272,064 oriented paths. The pinned [Traces.lean](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/Traces.lean) checked all six reported declarations. Its induction assumes the forest bound and an admissible cheap child. The graph interpretation, odd multiplicity, path existence, packing, complete traversal, DFS and expansion arguments here remain hand proofs. Neither the finite checks nor the Lean files alone establish the theorem.

**Comparison and priority.** The closest parity analogy I checked is the odd count of odd vertices in each fiber in [Roberson, Definition 3.9, v1](https://arxiv.org/pdf/2206.10321v1#page=12) and [Kristjánsson, Definition 11, v2](https://arxiv.org/pdf/2607.03405v2#page=6). Those definitions start with a graph homomorphism. Here the decoder can send adjacent inactive vertices to the same source vertex. The row identity and the count over all words supply the needed constraints directly. I used the program and public indexes, web searches on Tseitin, cutwidth, girth and oddomorphisms, and citation samples for both preprints and Roberson's journal DOI. The local S2AG CS v2 snapshot dates to 2026-11-10 and arXiv metadata extends to 2026-12-25. Coverage and edition comparison are incomplete. Priority remains open.

### Replay

Use the checkout root with the sibling Mathlib cache at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
base=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27
here="$base/tickets/lift-check-literal"
rev=bc2b95e7119189ad007626894671eda163fd2f95
python3 -B "$here/audit.py"
node graph/github_math.cjs "$here/review.md"
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
python3 -B - "$rev" "$base/tickets/lift-literal" "$here" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy, subprocess as sp, sys
rev, parent, here = sys.argv[1:]
lean = [str(Path.home()/".elan/bin/lean"), "--trust=0", "-j", "3", "-DwarningAsError=true"]
for name in ("Local.lean", "Budget.lean"):
    sp.run(lean + ["../"+here+"/"+name], cwd="lean", check=True)
with TemporaryDirectory() as tmp:
    for name in ("Traces.lean", "checks.py"):
        (Path(tmp)/name).write_bytes(sp.check_output(["git", "show", rev+":"+parent+"/"+name]))
    checks = runpy.run_path(tmp+"/checks.py")
    checks["walks"]()
    checks["fringes"]()
    sp.run(lean + ["--root="+tmp, tmp+"/Traces.lean"], cwd="lean", check=True)
PY
```
