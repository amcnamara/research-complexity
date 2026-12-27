# Locating the obstruction without knowing the packing

The [affine preprocessing](affine.md) leaves a local obstruction for every placement in the question. Even the **part containing it** can be unknown. In any graph of degree at most four, fix constants $`C\ge1`$ and $`h\gt0`$. For any fixed $`\eta\gt0`$, a family of at most $`P^{1+\eta}`$ vertex sets of order $`O_{C,h,\eta}(\ell)`$ can contain **every** set of order at most $`C\ell`$ supporting a connected spanning subgraph of edge expansion at least $h$. Here $P=16v$ and $`\ell=\log_2 P`$. Include singletons. A set is covered when it lies inside one listed set. There is no promise on the ambient edges outside it. The construction is nonuniform, like the host itself.

This permits local computations of width proportional to $`\ell`$ even when regions overlap arbitrarily. The [older ball count](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#one-test-for-all-bounded-radius-placements) uses width proportional to $`\ell/(1+R)`$ for a ball of growing radius $R$. Here the obstruction may have logarithmic diameter in its order. We spend a small power of $P$ on the number of sets to keep the support of each test only logarithmic in $P$.

## Connected sets of centers

Let $S$ be such an expanding set of order $s$ with spanning graph $F$. Use distances **in** $F$ for the argument. From expansion and degree at most four, while a ball has at most $s/2$ vertices it increases by a factor at least $1+h/4$ at the next step. Take a maximal set of centers at pairwise distances greater than $2r$, for an integer constant $r$ chosen below. The balls of radius $r$ about them are disjoint. Each ball has size at least $`(1+h/4)^r`$ unless it passed half the order earlier. **At most one** radius-$r$ ball can be larger than half. For the total count it suffices to use

```math
\#\{\text{centers}\}\le 1+\frac{s}{(1+h/4)^r}.
```

Every vertex is within $2r$ of a center. Assign it to such a center, assigning each center to itself. Contract the classes just to form the connected quotient. Each quotient edge has endpoints at distance at most $4r+1$ between their centers. Along a quotient spanning tree, join the centers by such paths in $F$. Their union $K$ with the centers is connected, dominates $S$ at distance $2r$ and has

```math
|K|\le 1+(4r+1)\frac{C\ell}{(1+h/4)^r}.
```

Choose $`\delta\gt0`$ with $`4\delta\lt\eta`$ and $r$ fixed so that $`(4r+1)C/(1+h/4)^r\lt\delta/2`$. For all large orders $`|K|\le\lfloor\delta\ell\rfloor`$. This proof also works whenever disjoint radius-$r$ balls except possibly one meet the indicated volume lower bound.

List the whole-host $2r$-neighborhoods of **all** nonempty connected sets of size at most $`\lfloor\delta\ell\rfloor`$. Each neighborhood has at most $`2\cdot3^{2r}\delta\ell`$ vertices. There are at most $`v4^{2(j-1)}`$ connected sets of size $j$, by traversing a spanning tree twice from a specified vertex. Summation gives the asserted number of regions. The list is fixed using only $G$ and the constants. No circuit is given centers, internal distances, a true cluster or a choice of an expanding subgraph.

## Coverage of the given pieces

The [pruned pieces](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#preserve-the-simultaneous-estimate) in $`\Pi`$ have order at most a fixed multiple of $`\ell`$. Their physical induced graphs have expansion at least a fixed positive constant. Here is the verification to avoid inferring expansion from small diameter. Group the vertices over each skeleton vertex together with its cycle trees and unit tree. Assign each retained link-tree interior to one endpoint group. A group is connected by the two retained cycle coordinates at a socket, as in the [carrier estimate](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/carrier.md#one-additional-region-in-the-existing-skeleton). Its size is bounded by a constant $D$ independent of the order. Each skeleton edge has a distinct intergroup edge. If a cut with smaller side $a$ has $d$ crossing edges, at most $d$ groups are split. Round to representatives. The smaller rounded side has at least $a/D-d$ representatives, and the rounded skeleton boundary has at most $`(1+\Delta)d`$ edges. For skeleton expansion $`h_0`$ and degree bound $`\Delta`$ this gives physical expansion at least $`h_0/(D(1+\Delta+h_0))`$. Use the retained bound $`h_0`$ from the pinned pruning. Extra host edges cannot decrease the cut sizes.

Choose $C,h$ once to include these pieces. The same list works for **all** placements satisfying the size and expansion bounds, even ones unrelated to the original skeleton. It contains the original pieces irrespective of the selected labeling, and hence irrespective of which odd component inside a piece is used. A component need have no expansion itself. Extra arbitrary regions of order $`O(\ell)`$ can be added within the same count by leaving slack in $`\eta`$.

The [common joint implementation](messages.md) uses this list to test both individual regions and obstructions assembled from many regions. Its exact cost includes conditioning on shared edge values.
