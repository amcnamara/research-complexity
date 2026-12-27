# Two consecutive row sizes on one graph at every budget

**Supervisor candidate, 27 December 2026.** Fix the [closed two-address vertex promise](../../../CONTROL.md) on a simple four-regular graph with one charged vertex. A row is the set of enabled tuples at one vertex. Limit **both** sides to words in which every row has either $a$ or $`a+1`$ tuples. The choices of sizes may differ from vertex to vertex. The positive side contains a coherent global address assignment. The negative side lies under a Bob table image.

There is a single sequence of four-regular expanders, one of each sufficiently large order $v$, with $`P=16v`$ ports. Choose the graph and charge before $a$, circuit size, negation count or wiring. For each $`a\in\{2,3,4\}`$ the following lower bound holds **even if the negatives must be covered by a Bob image with exactly eight tuples everywhere**. Count physical binary AND, binary OR and unary NOT gates once each, including producers and input complements. Inputs, constants, wires, fan-out and depth are free. For every deterministic exact separator of size $s$ using $k$ NOTs,

```math
\log_2(2s+1)\ \ge\ c\left(\log_2 v+\frac{v}{L(D)}\right)
\ \ge\ c\left(\log_2 v+\frac{v}{2^k}\right). \qquad (1)
```

Here $`c\gt0`$ is absolute and $D$ records the direct dependencies between NOTs, defined below. This is a conditional hand proof. It uses McGuire's fixed-alphabet lifting and rational degree bounds and the earlier graph packing theorem. It does not use the general minor theorem. No independent review or priority claim for (1).

### Why the two sizes matter

* With **one prescribed size per row** on both sides, even different prescribed sizes at different vertices, the complement of each port is the positive threshold on the other ports in its row at that prescribed size. The [polynomial total span extension](../../../../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension) therefore gives a monotone polynomial separator by maintaining both polarities.
* Allowing the two consecutive sizes in (1) already costs $`2^{\Omega(v)}`$ for one shared NOT. With sizes one or two [ESCAPE's pair test](../tickets/l2-escape/radii.md#one-extra-tuple-in-every-alice-row) uses one NOT. With minimum size five [the affine dimension test](../tickets/l2-escape/bob.md) uses one NOT. Both are polynomial for bounded degree.
* The same sequence realizes the stronger exponent in **every hard region** of [the joint edit calculation](joint.md) at degree four. A witness at $a$ uses at most $a$ additions to each Alice row and at most $`8-a`$ deletions from each Bob row. For hard allowances $`i,j`$ choose $`a=\max(2,8-j)`$.

The construction fixes a single system of parity equations and changes only the available input tuples. In fact for $`a=3,4`$ it embeds the same total span predicate on a subcube with a linear number of free bits. The basic construction at $`a=2`$ handles the promised cases. The [sum triangle extension](#extension-after-the-cubic-projection-appeared) embeds that total predicate for all three sizes on one graph family.

## A single system for all choices of blocks

Use the [graph premises and cycle construction](../tickets/l2-uniform-host/proof.md#graph-and-lifting-premises) of HOST at `541af4c54`. Specifically, the [induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) gives one simple graph $`F_n`$ of fixed maximum degree $`\Delta`$ for each sufficiently large $n$. For every integer $`\lceil\log_2 n\rceil\le t\le n`$ it has disjoint induced expanders of order $t$ covering at least $`\rho n`$ vertices, for fixed positive expansion and $`\rho\gt0`$. The [historical review](https://github.com/amcnamara/research-complexity/blob/c2a5bfcca1f325c07d34d3f9f41666a967d1a2d7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-packings/review.md) covers this graph premise alone.

Replace each vertex of $`F_n`$ by a cycle of length $`J=\max(4,\Delta+1)`$, attaching links to distinct vertices of that cycle. Write $B$ for this graph. A chosen set $S$ of $t$ vertices of $`F_n`$ induces $`B_S`$ on the corresponding cycles. Every vertex, called a socket, retains both cycle edges and has degree two or three. When $`F_n[S]`$ expands, [the cut rounding bound](../tickets/l2-uniform-host/proof.md#split-the-degree-once) gives middle-shore boundary $`\Omega(t)`$ on $`B_S`$.

Take the fixed alphabet $q$ of [McGuire's lifting theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L8-L16). On **all** of $B$ put one independent input bit $`x_{w,b}`$ for each socket $w$ and local address tuple $b$ over $`[q]`$. There are $`Z=\sum_w q^{\deg_B(w)}=\Theta(n)`$ such bits. Let $`T_B`$ test feasibility over the binary field of

```math
u_{w,b}=0\ \text{if}\ x_{w,b}=0,\qquad \sum_b u_{w,b}=1,\qquad
\sum_{b:\,b_e=j}u_{w,b}=\sum_{b:\,b_e=j}u_{z,b}
\quad(e=wz,\ j\in[q]).
```

Equivalently the enabled columns must span the fixed right side. A coherent address choice works by setting just its coefficients to one. Any input contained in one Bob image of odd total charge is infeasible. Multiply the sum equation at each socket by its charge and the equation for each edge and address by its table bit. Every enabled coefficient cancels and the right side is one. The same argument applies on each $`B_S`$ with a single charge there.

### Crossing links use a common address

Given disjoint sets $`S_1,\ldots,S_m`$ as above, keep the input variables of $`B_{S_i}`$ as follows. At a socket in a block, extend each internal tuple by address zero on all incident links leaving the block. Retain the corresponding bit and set **all** other bits at that socket to zero. At a socket outside all blocks retain only the zero tuple, setting its bit to one. This restriction uses each remaining input bit just once. It gives the exact identity

```math
T_B\big|_{\mathrm{restriction}}=\bigwedge_{i=1}^m T_{B_{S_i}}.
```

Indeed on a crossing link the sum for address zero is one at both ends by the socket equations. All other sums are zero. Outside the blocks take the unique available coefficient. Conversely zero coefficients on the removed tuples leave exactly the internal equations. This works even with links directly between two chosen blocks. Using different pads at the two ends would force $`1=0`$ on the crossing link. For coherent choices the padded tuples themselves give one coherent ambient choice.

## Build the four-regular graph once

Realize the equations for $B$ by [the local construction](joint.md#keep-a-small-set-of-positive-witnesses), using an edge for each binary wire. A coefficient has one unary availability test and at most four uses in sums. Join these occurrences by a tree of at most three trivalent equality vertices. Replace each such vertex by a triangle whose three vertices, called taps, each require their three incident bits to agree. Use binary trees of ternary sum equations. Pin the socket sum to one. For each edge and address join the two endpoint sums by a single wire. Every endpoint sum has at least $q$ summands, so the two trees have distinct roots. With fresh tree vertices there are no loops or parallel edges. Each occurrence of a coefficient goes to a different sum.

The resulting simple subcubic graph has at most $`14Z`$ vertices. Per coefficient allow one input test, nine taps, one vertex for its share of the socket tree including its pin and at most three for the endpoint trees. Put $`A=14Jq^3`$, take $`n=\lfloor v/(10A)\rfloor`$ and use [HOST's completion](../tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). In brief, request a fresh cubic core vertex per missing incidence. Before matching, adjust to exact order $v$ with isolated vertices and edges, contributing five and eight vertices respectively including requests. The system and its requests use at most $`5An\le v/2`$ places and the remaining difference is eventually representable using at most four isolated edges. The core order is even. The cited construction supplies such cores at every sufficiently large even order from the packing premise. A side with at most half the core vertices, of total size $u$ including $b$ core vertices, has at least $`\max(\delta b,u-2b)`$ crossing edges for core expansion $`\delta`$. Charge one core vertex. The graph and charge do not depend on the blocks.

Call all edges outside the system unused. On the unused edges with neither endpoint a tap impose one additional even-parity check at each incident vertex. Every nontap has at least one such edge. A system vertex has a core neighbor, and core vertices have all three core edges. Padding vertices have core neighbors too. This replaces the spacing lemma needed on arbitrary supplied hosts. All unused bits can be zero on positive witnesses.

For an infeasible input take a linear inconsistency certificate before triangle replacement. Each edge coefficient agrees at its two ends and the right sides have odd sum. At an equality the three external coefficients have even sum. If all are zero, take all three triangle edges. If two are one, take the path of length two joining them. Each tap now has exactly two selected incidences. Add the extra parity check at every nontap. By [the mask argument](joint.md#force-every-negative-witness-to-have-half-full-rows) all local masks are nonzero, coefficients still agree, and the right sides still sum to one. Offsets on a spanning tree therefore supply a Bob image with exactly eight tuples per row covering every local affine relation. This uses the same public charge for every inconsistent input.

## Keep only two sizes

For each $a$ the next choices are made once, before choosing any blocks. There are at most two independent affine conditions at each vertex, so at least four local tuples are available. At a fixed row retain the following patterns on the used bits with unused bits zero.

* At a sum use $`000,110,101`$ in parent-first order. Also keep $`011`$ if $`a\ge3`$.
* At each tap retain both equality patterns, at a pin its required bit and elsewhere the zero assignment when there is no system constraint.

Pad each fixed set to size $a$ if smaller using other valid tuples. No retained set exceeds $`a+1`$. At a unary input row keep $a$ valid tuples with tested bit zero, including the zero tuple. Add only the tuple with tested bit one and unused bits zero, controlled by the corresponding input bit. This is a subcube with exactly $Z$ free ports. All rows have the required sizes and trimming preserves the negative certificate. The positive witness for any coherent choice survives because each sum tree then has at most one selected leaf. For $`a\ge3`$ **every** feasible assignment survives, since all four sum patterns are retained. Thus every separator on the restricted promise computes $`T_B`$ on the entire subcube for those two values of $a$. For $`a=2`$ the conjunction identity is used only to certify negatives. A coherent choice in each block is sufficient on the positive side.

## Extract a block and count gates

As in [SYNTH's criterion](../tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d9`, index the NOT gates topologically, drawing an arc $`j\to i`$ for a path between them with no intervening NOT. Write $`L(D)`$ for the maximum number of distinct binary words in an ordered list with the following property. Whenever a bit $i$ falls between **any** two positions, a predecessor $j$ rises between those positions. On an increasing input chain the words entering the NOT gates have this property. Each producer is monotone in the primary inputs and direct predecessor outputs. Hence the first differing bit rises and repeated words are contiguous. We need only this elementary necessity, including $`L(D)\le 2^k`$.

Set $`m=L(D)`$ and $`t=\lfloor\rho n/m\rfloor`$. If $`t\ge\lceil\log_2 n\rceil`$, use $m$ disjoint blocks of order $t$ from the packing. The composition above requires acceptance if every block contains a coherent choice and rejection if any block lies below a source column, regardless of the other blocks. Start with every block full. In order, lower a fresh block to a positive word changing the NOT-input word, if possible. The reversed chain is increasing, so before the $m$th change some block has no such positive replacement. As in [CHECK's descent](../tickets/l2-check-circuit/descent.md#a-decreasing-sequence-of-positive-restrictions), cut all NOT outputs to their saved values. Conjoin the cut producers whose saved input is one. A negative replacement with a changed word fails at its first differing bit. Unchanged words give the true output. All positives pass. At most one binary gate per deleted NOT is needed, with no duplication of producers.

This gives a monotone separator of size at most $s$ on the chosen source block. Its gate rectangles give at most $`2s+1`$ full-product search nodes, since a connected cone with $s$ binary gates uses at most $`s+1`$ different inputs and every differing tuple identifies a defective vertex. By fixed Index lifting and [the connected rational degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L70-L75), the log cost is $`\Omega(t)=\Omega(v/m)`$ under [the stated source conventions](../tickets/l2-host/proof.md#source-theorem-and-its-price).

Finally **all $Z$ free bits are necessary**, even for $`a=2`$. Extend the corresponding tuple to a coherent ambient address choice and enable exactly its chosen tuples. Removing that one tuple makes the corresponding socket sum impossible. The two projected host words differ in just that port, and both are promised. Counting incoming wires in the output cone gives at least $`Z-1`$ binary gates. This supplies the logarithmic term in (1), absorbing $`v/m`$ also when $t$ is below the packing threshold.

For polynomial size this forces $`L(D)=\Omega(P/\log P)`$ on one fixed family even for these restricted rows. In particular, with at most $`d\ge1`$ NOTs per path for fixed $d$, [the layer count](layers.md) bounds the number of successive words by $`(1+k/d)^d`$ and the same proof gives $`k=\Omega_d((P/\log P)^{1/d})`$. No analogous linear exponent for every given host is inferred.

## Scope and replay

The [local checks](joint.py) cover masks and trimming. [The new finite replay](stock.py) checks two linked four-cycles with two addresses. It covers 256 coherent choices, 4,096 single-block negative certificates and 163,840 coefficient incidences. All 64 pairs of odd local selections agree at a common pad and disagree at opposite pads. The small alphabet tests wiring only. The large fixed alphabet, graph packing and circuit estimates are separate hand or external inputs.

The permanent sum equations, common padding and adjacent size restriction combine the [joint result](joint.md) with the graph idea from [HOST](../tickets/l2-uniform-host/proof.md). The proof uses the graph packing at its historical statement, without transferring a matching result. The earlier [independent circuit review](../tickets/l2-check-circuit/review.md) allows the graph to depend on the budget in its stronger bound. Its verdict does not extend to this construction or to the joint thresholds.

## Extension after the cubic projection appeared

[ESCAPE's sum triangle](https://github.com/amcnamara/research-complexity/blob/6f6fe2f743b2937874035b1264e7fd1c6ef379d8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-cubic-edits/projection.md#the-guest-and-its-rows) supplies the missing local operation for **total** feasibility at $`a=2`$. The simpler construction above suffices for (1). Here is a strengthened version using one slightly larger graph, still chosen before all budgets and row sizes.

Replace every ternary sum by a triangle, distinct from the equality triangles. Each corner has one external bit and two cycle bits. Retain $`000,110,101`$ in that order of coordinates, with unused bits zero. Every even external triple extends. Use no cycle edges for the zero triple, and just the edge joining the two external ones otherwise. Each pattern is even, so no odd triple extends. Pad to size four at $`a=4`$ by including $`011`$. These vertices are nontaps and their spare bits satisfy the extra check.

When the original sum has multiplier one in an inconsistency certificate, use one on every triangle edge. For multiplier zero use zero throughout the triangle. The latter choice is the case that needs care here. The extra spare-edge check makes the local mask nonzero even on a completely inactive triangle. Every selected pattern remains in the resulting affine half. Thus arbitrary feasible assignments extend and all infeasible inputs have the required negative witnesses at each of the three values of $a$.

There are at most $`4Z`$ sum vertices before replacement. The extra cost is at most $`8Z`$, so use $`A=22Jq^3`$ in the order calculation. With this choice the same total $`T_B`$ occurs for all three two-size restrictions, and the argument for (1) is unchanged. This application uses only the local triangle identity from the cubic projection. It needs neither its odd-component predicate nor its hardness assumptions.
