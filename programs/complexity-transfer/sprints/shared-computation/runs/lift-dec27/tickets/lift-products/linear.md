# Linear exponent on the original WIDTH host for one-bit products

**Supervisor transfer, tested by SYNTH. Candidate under external premises.** The argument received at alignment `cef66317f2144e3e924b8054b7a8dd04cb82279b` works, including a bridge at the last removal. We give both the direct network and the supervisor's alternative using the previously reviewed layout. The exponents below supersede the log-loss estimates in [receivers.md](receivers.md) on the indicated hosts and charges. The result for arbitrary charges on this host remains open.

## Statement

Use [WIDTH's exact graph](../lift-width/width.md) at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f`. It has a cycle of eight ports at each pair of residues modulo $q$, with the matching given by the two horizontal shears and their two transposes. Write $`N=8q^2`$ and $h=1/40$. For every fixed $`0\lt\varepsilon\lt1`$ and all sufficiently large $q$ we can choose a set $A$ of at least $`(1-\varepsilon)N`$ vertices. At **every odd charge** arbitrary on $A$ and with at most $`\delta N`$ ones outside $A$, one-bit product vertex search satisfies

```math
\log_2 s\gt k^2/36864-2=\Omega_\varepsilon(N),
\qquad k=\lfloor q/L\rfloor .
```

Here $L$ is a sufficiently large fixed integer and $`\delta\gt0`$ sufficiently small after choosing $L$. This includes **every singleton** and every sufficiently sparse odd charge without location restrictions. The same set and estimate work after **any two edge deletions**, including fewer. A connected remainder after a sufficiently small linear number of deletions also suffices. The [shifted crossing argument](crossings.md) gives another choice of $L$ for the **exact earlier free set** of [grid.md](grid.md). Sparse exception constants may shrink. This is a claim about these particular hosts. For general expanders [the large-set argument](dense.md) still has the logarithmic loss.

The DAG has a full root, arbitrary binary covering children, possible overlap, enlargement and reuse, and a single answer valid on each entire sink rectangle. Count every physical node once. All pairs of independent input strings are allowed. Each wire value is the product of one bit from each player. There is no error, distribution, local complexity bound or assumption of injectivity.

## Layout and number of physical edges

Fix $`M=2^{32784}`$ for the external full Index theorem. Let $`H_k`$ have $`t=8k^2`$ vertices. Apply the [WIDTH layout lemma](../lift-regular/minor.md) and [construction](../lift-regular/proof.md) at `76e034c471ab67166c79a23d82874e61a1443002` with $`L\ge100000M^3`$. The lemma permits $q/k$ nonintegral.

**Direct version.** Leave $`H_k`$ unchanged. Give each logical vertex one center per tuple of its three incident addresses. For each incidence and address use a full binary tree with the $`M^2`$ matching tuple centers **as** its leaves and fresh internal nodes. Join the roots across the edge at that address. The two trees and their link form a connection. There is no charge tree. Connections for distinct edge-address pairs are edge-disjoint and meet only at centers, which are leaves of each incident connection.

Each coarse cell has $`V=8(4M^3-3M)`$ vertices and $`I=48M^3-40M`$ internal edges. Indeed the 24 incidences give $24M$ trees of $`2M^2-2`$ edges each, and eight cycle edges supply $8M$ root links. Each of the four outgoing moves has $M$ links. All $8M$ external ends at a cell are distinct roots, even for moves back to the same cell. These counts satisfy the lemma, giving a subdivision inside $`H_q`$.

**Reviewed layout as an alternative.** Take precisely WIDTH's original subdivision of $J$. Discard the extra charge tree and **all** connections of both halves of the originally subdivided edge $`e_0`$. Debit one logical edge $`e_0`$ of $`H_k`$ at the outset. For its missing incidences the same dummy-address rule below applies. The remaining connections still have the required leaves. The initial debit $`\iota`$ is one here, zero in the direct version. The [previous review](../../results/lift-check-regular.json) at `a0606070193a14fb94d1edb1813b1e0a8b80bc05` concerns the original two-address statement. It does not certify either new product argument.

**Counting the union.** Put $`\sigma=q/k`$. In each cell the explicit layout uses at most $V$ columns, $8M$ horizontal turns and $I$ horizontal internal segments, each of length at most $`\sigma`$ in grid steps. Here use $`V\le34M^3,I\le51M^3`$ for the original $J$, including its exceptional cell. Each unit step costs two direct fine-base edges. Each internal connection between columns uses two further fine-base edges, each external link just one. Count segments at their source even when the segment lies in another cell. The number of fine-base edges used is at most

```math
k^2\left(2(V+8M+I)\sigma+2I+4M\right)\le\begin{cases}256 M^3 q k & \text{direct},\\[0pt]277 M^3 q k & \text{original }J.\end{cases}
```

For the first case on the right use $`V+8M+I\le80M^3`$ and $`2I+4M\le96M^3`$. For the second use $`87M^3`$ and $`103M^3`$. In passing to ports, keep one matching link per fine-base edge and at most eight cycle edges at each of its endpoints. Every used fine point is incident to a used edge. Taking the trees inside branch sets, choosing medians and shortening to a subdivision requires only a subset of these edges. Thus the actual subdivision edge count $R$ satisfies

```math
R\le C M^3 qk,\qquad C=4352\ \text{direct},\quad C=4709\ \text{for }J .
```

This counts the entire fixed layout, before addresses or a charge are known. Once a subdivision is taken, each actual network edge belongs to exactly one logical connection, including any port-cycle segment used as part of an arm. A shared center is a vertex, never a shared wire.

## Bulk correction and sparse damage

Choose $L$ also at least $`CM^3/(2\varepsilon h)`$, so $`R\le\varepsilon hN/4`$. WIDTH's [cut estimate](../lift-width/width.md) gives expansion $h$ on both $`H_q`$ and $`H_k`$ using [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). After removing the network edges from $`H_q`$, there is a component larger than $N/2$. Otherwise summing component boundaries costs $`hN\le2R`$. The complement of this component has size at most $R/h$. Use the component as $A$. In fact all we require is that $A$ lies in one connected component using no network edge.

Sum paths between pairs of charged sites in $A$ modulo two, leaving at most one unpaired there. This gives $`F_0`$ using no network edge. Let $D$ be the set of forbidden physical edges. Simply discard $D$ from $`F_0`$. With $`F'_0=F_0\setminus D`$ the remaining charge

```math
c'=c\oplus\partial F'_0
```

has odd weight at most $`\delta N+1+2|D|`$. For $`|D|\le2`$ this is at most $`\delta N+5`$. By [the two-edge argument](receivers.md) the remaining host is connected and has expansion at least $h/3$. Pair all but one remaining terminal by [the nearest-pair argument](positive.md) in that graph. The resulting $`F_1`$ leaves one defect $r$ and costs

```math
|F_1|=O_h\!\left((\delta N+5)\log(2N/(\delta N+5))\right).
```

Since $`t\ge N/(4L^2)`$ for $`q\ge2L`$, choosing $`\delta`$ sufficiently small and then $q$ large makes this at most $ht/16-4$. The supervisor's alternative repair by replacing each deleted one-edge along a shortest surviving path works too. The added cost is $`O_h(\log N)`$ by ball growth. Discarding the edges first absorbs the same difficulty into four possible extra terminals.

**More deletions, assuming connectivity.** Suppose $`|D|\le\lambda N`$ with $`\lambda`$ sufficiently small. In $`H_q-D`$ split the current part larger than $N/2$ on cuts of expansion below $h/8$ while possible. The total number of split edges is at most $h/8$ times the number of discarded vertices, charging each to the smaller part. If all final parts have size at most half we would have $`hN/2\le |D|+hN/8`$, impossible. The surviving part therefore has expansion at least $h/8$. The $u$ vertices outside have $`hu\le |D|+hu/8`$ by the boundary of their union, so $`u\le 2|D|/h`$.

Contract the surviving part and use a spanning tree of the connected quotient to realize the remaining parities outside by removing leaves toward the contracted root. This costs at most $u$ edges and adds at most $u$ terminals inside. Apply the same nearest-pair bound inside with weight at most $`\delta N+1+2|D|+u`$. Include the tree edges in $`F_1`$. Since $`x\log(2/x)`$ tends to zero with $x$, taking $`\delta,\lambda`$ small after $L$ and then $q$ large again gives

```math
\iota+|D|+|F_1|+1\le ht/16. \qquad (1)
```

Thus (1) holds in both regimes. Connectivity matters. For example three deletions can isolate a charged vertex, giving a constant answer.

## Damaged connections and the last removal

The assignment $`F=F'_0\mathbin{\triangle}F_1`$ has boundary $`c\oplus\delta_r`$. Delete from $`H_k`$ the initial edge if applicable and each logical edge with **any** physical wire of **any** of its connections in $`D\cup F_1`$. Charge at most one logical edge per physical wire. Drop all addresses of each damaged edge. The bulk correction requires no further debit. By (1), even after one more deletion the accumulated losses are at most $ht/16=t/640$.

There is a component of order greater than $t/2$, both now and after any one further deletion. If none existed, summing the original expansion over components would require at least $ht/2$ lost edges. Keep only the connections belonging to edges of the present large component. From $r$ in $`H_q-D`$ take a path up to its first vertex $z$ on this kept network, possibly $r$ itself. Toggle the fixed assignment along that path. It uses no kept edge, so the residual becomes the singleton at $z$ with every kept edge still zero.

Select any connection $(e,j)$ containing $z$. This includes a hit at an unselected tuple center or a subdividing vertex. Now sacrifice the logical edge $e$. The final component of order greater than $t/2$ lies inside the previous one and contains at least one endpoint $w$ of $e$. In fact a walk in the old component from any surviving vertex to either endpoint reaches an endpoint before it would first traverse $e$. This handles bridges as well. Retain only this final connected source $G$. If a cut of $G$ has both sides of order at least $`|V(G)|/3`$, each has order greater than $t/6$. In $`H_k`$ both shores of the same vertex-set cut have at least this size. An edge leaving $G$ was necessarily lost, and hence

```math
b(G)\gt ht/6-ht/16=t/384 \qquad (2)
```

for the minimum such cut. Dropping whole small components does not decrease this estimate.

## Separate maps and final exponent

Use full Index of range $M$ on the edges of $G$, with odd singleton charge at $w$. Alice gives the retained addresses. Pad **every** missing incidence by a fixed public letter, giving the two incidences of $e$ the hit letter $j$. These triples select centers in the original network even at logical vertices whose degree fell. Every retained connection for a chosen address still reaches both selected endpoints since the missing incidences restrict only the choice of leaves.

For each retained edge, Alice marks the path between its selected centers at its chosen address. Bob puts his table bit for each address throughout that connection, on **all** address choices, without seeing Alice's choice. Products give just the desired bit on the marked path and zero elsewhere. On $(e,j)$ Alice marks the path from $z$ to the chosen center of $w$ and Bob puts one throughout. Its boundary cancels the singleton at $z$ and adds it at that center. If the two vertices coincide the path is empty and the residual is already correct. Set all other kept wires to zero. Realize the corrected fixed assignment on wires outside these connections by constants. No correction uses a retained or pivot wire. Only the selected centers of genuine source defects can now fail.

Take separate preimages of every host rectangle and label any surviving terminal by the logical vertex of its defective center. Empty preimages may be assigned arbitrary labels. The full root and every cover survive. No physical node is added and no map needs to be injective. This includes every possible vertex output on the image.

Use exactly the [external rational polynomial calculus premises](positive.md) at [the December 26 pin](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG). The final source is connected, has at least four vertices for large $q$, has two distinct endpoints per edge and has odd charge. For $`d=\lceil t/1152\rceil`$, (2) gives $`b(G)\gt3(d-1)`$. Thus `PCL.tseitin_pc_connected` excludes degree $d-1$ for common defective-vertex answers. The `PCAll.all_degrees` and `PCAll.lifting` implications on this full Index source give

```math
256\lceil\log_2(2s)\rceil\ge d,\qquad
\log_2 s\gt d/256-2\ge k^2/36864-2.
```

The component need not still be regular. No polynomial calculus theorem is applied directly to the one-bit product, converted formula or padded variables. The formal release was read without a local rebuild.

## Copies, games and reversed promises

The [original maps](receivers.md) from the raw graph duplicate the two local inputs to its four copies and fix both inputs to one on all private and padding bits. Any violated clause therefore names an old vertex. For a feasible reversed product port, the same local settings there force the reverse while leaving every added clause true and fixing at most two original products to zero. The remaining input is the unrestricted graph with at most two deletions and unchanged charge. The argument above chose $A$ **before** those deletions. Consequently its lower bound holds for every feasible reversed-port promise, also on the converted and padded family.

If $n$ counts variables in the converted WIDTH formula, $`n\le576q^2`$ at the matched lengths. Therefore $`\log_2 s\gt n/(576\cdot4\cdot36864 L^2)-2`$ there. The [forward-port comparison](receivers.md) transfers clause minima exactly and gives at least $(s-1)/2$ binary monotone gates from a total vertex bound $s$. This yields a linear exponent on the monotone promise. Full input revelation supplies the matching exponential upper scale. The unrestricted separator and the issue of arbitrary charges are separate.

## Attribution and tests

The supervisor proposed the sparse use of WIDTH's layout, charging damaged logical connections, the final sacrifice inside the giant and the alternative using the original $J$. WIDTH supplied the geometric lemma, graph and occurrence conversion. The earlier [startup network](../../reports/2026-12-27-032445-startup.md) and [degree attribution](positive.md) remain in force. SYNTH checked the transfer, priced both layouts, used the discard-first correction and extended the budget to connected remainders. The [same-grid placement](crossings.md) is an additional SYNTH calculation. There is no new CHECK verdict or claim of independent replication.

* The supervisor's [alignment.py](alignment.py), replayed with `python3 -B` and its full relative path from the repository root, checks the pinned auxiliary construction with both halves and the charge tree discarded. It counts 123,252 hit and goal pairs including 5,178 coincidences, 102,321 successful deletion and pivot cases including 642 bridges, and three adverse losses of the giant. It checks the logical connections and pivot property, **not** their fine-grid embedding.
* [damage.py](damage.py) checks the direct $M=2$ network for $`H_1`$, with each wire subdivided once to allow interior hits. Its 208 vertices and 312 wires precede those subdivisions. The 299 initial damage sets give 2,488 cases retaining both endpoints, 288 bridge cases and eight failures of the strict majority beyond the budget. It verifies 903,744 charge-boundary choices, including 33,472 empty paths and 234,304 hits at other tuple centers, and 694,784 local data-path choices.
* [Loss.lean](Loss.lean) proves endpoint reachability after dropping one edge, the two damage inequalities and the shifted-grid arithmetic. Use `~/.elan/bin/lean` from `lean/` and its relative path. Lean 4.19.0 reports at most `propext`, `Classical.choice` and `Quot.sound`. I also replayed the pinned [WIDTH interval checks](../lift-regular/grid.py) and [grid lemmas](../lift-regular/Grid.lean). The full graph and asymptotic arguments remain hand deductions.
