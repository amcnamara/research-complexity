# When an allowed overlap forces a computation

**MERGE · reuse · candidate.** On the [same coarse cover](tradeoff.md) put $`s=B-2^k`$. A number and a list of allowed positions have different effects. With just a numerical cap $`b_C`$ per test chain $C$, in the range zero through $m$, the minimum NOT count at $`P^8`$ is

```math
 \left\lceil\log_2(B-\min_C b_C)\right\rceil .
```

Use the most restrictive chain for necessity and the same disjoint joins on every chain for sufficiency. With **positions** constrained, even a permission rule on the first two blocks can impose an arbitrary monotone circuit cost on every implementation at $k$ NOTs.

## Two chains cannot choose answers separately

For each test chain allow double rejection only at a specified subset of the source positions. The circuit sees one port word, without a chain identifier. Choose two different orders of freeing incidences in the [one-column family](tradeoff.md#lower-bound-and-saturation). Take representatives at the prescribed block starts. Make the rank-zero word common and use different free sets at the next representative. Allow exactly $s$ positions on each,

```math
 A=\{0,2,\ldots,2s-2\},\qquad A'=\{1,3,\ldots,2s-1\}.
```

Both are within the source positions since $s\le m$. Leave other chains unrestricted. Each requirement alone is feasible at $k$ NOTs and $`P^8`$ by disjoint joins. Together they are impossible at $k$ even with unbounded size. Tightness requires using every permitted position on each chain. The common first word would have to return both $`(0,0)`$ and $`(0,1)`$. The zero-overlap pair realizes $k+1$ at the cap.

The next test makes permissions intrinsic to a port word. It removes the possibility of conflicting external instructions at that word.

## A fixed rule on words

Let $z$ be a specified vector of $p$ existing port bits chosen below. For **any** Boolean function $f$ on these bits set $u=f(z)$. This defines a relation on the original inputs, with no additional wires or oracle at run time. Keep every required acceptance and rejection of [the tradeoff](tradeoff.md). On a live negative of block index $j$ permit both outputs to reject exactly at the following positions,

```math
 j=u\quad\text{or}\quad j\in\{3,5,\ldots,2s-1\}.
```

The fixed set is empty at $s=1$. Permission never requires double rejection. Outside these positions the unassigned bit must accept. Both bits still reject on dead negatives. In this test there is no further numerical cap on overlap. Write $`S_k(f)`$ for the minimum physical size realizing these requirements with at most $k$ NOTs, including one final AND. Let $`C_+(f)`$ be the minimum binary AND/OR size for $f$ with constants and free wiring. Use infinity for infeasibility.

For every sufficiently large order the same choice of ports works simultaneously for all $f$, with $p$ as large as $`\lfloor v/2\rfloor`$. The price satisfies

```math
 C_+(f)+k\ \le\ S_k(f)\ \le\ C_+(f)+L(P),\qquad L(P)=O(P^7). \qquad (1)
```

Here $L(P)$ is the exact [layout price](price.md#exact-inner-ledger) before adding the circuit for $f$, with the bases below, $`K=2^k`$ and $J=2$. Thus feasibility at $k$ without a size bound is equivalent to monotonicity of $f$. At the literal cap, $`C_+(f)\le P^8-L(P)`$ suffices and $`C_+(f)\le P^8-k`$ is necessary. There is no claim that these size bounds coincide. At $k+1$ the zero-overlap pair works in $`O(P^6)`$ for **every** $f$, ignoring the rule entirely.

### A common negative column with independent free ports

Fix a crossing with opposite endpoint requirements as before. At a vertex without the chosen crossing, call a port extra if its tuple is one on a selected **internal** edge and zero everywhere else. Select one such port at each of $p$ distinct nonendpoint vertices. There are enough vertices since each vertex without an internal edge contributes four crossing incidences, so at least $`v-D/4-2`$ are available. Two chosen vertices may use the same internal edge.

For each assignment $z$, add the indicated extra ports to **every** word of the rank chain, keeping the original product tuples. All original internal addresses are zero. Thus the new ports are disjoint from the original ones and remain under the same column, which is unrestricted at those vertices. Every new tuple projects to the same local crossing coordinates as an old all-zero tuple. Even if extra tuples now fit together internally, any extension using them can be replaced there by all-zero internal addresses, retaining its boundary choices. Indeed the original tuples include all products of the currently allowed boundary values with internal zeros. The lists, ranks and liveness are unchanged.

Let $`x_j(z)`$ be the resulting word of rank $`a_j`$. For each $z$ these words form a test chain. The map $`z\mapsto x_0(z)`$ uses constants and positive wires only. More generally $`x_i(z)\le x_j(z')`$ for $`i\le j`$ and $`z\le z'`$. All these inputs are required negatives of the actual host. The ambient graph, charge and internal edges are unchanged.

### Extraction from every circuit

On each chain with fixed $z$ exactly $s$ positions are allowed. The chain count forces at least $k$ NOTs. With exactly $k$, every permission is used and the initial code is zero by [saturation](tradeoff.md#lower-bound-and-saturation). On $`x_0(z)`$ the first output rejects and the second equals $f(z)$, since permission at zero is equivalent to $f(z)=0$.

The code is the integer of the actual **inputs** to all NOT gates. Its initial value is zero for **every** $z$. Substitute $`x_0(z)`$ for the raw inputs and one for every NOT output. In topological order these substitutions preserve every wire's value on the restricted cube. The second output is now a monotone circuit for $f$ with at most the original size minus $k$ gates. No particular selector, order of original gates or prior implementation has been assumed. This proves the first inequality in (1).

### One split test that moves the join

Suppose $f$ has a monotone circuit and compute $u$ once. On the first three blocks give the selector two leaves. The cut to the second leaf is the positive bit

```math
 [r\ge a_2]\ \lor\ (u\land[r\ge a_1]).
```

The cut moves from $`a_2`$ to $`a_1`$ when $u$ becomes one. Crucially the two **fixed bases** used by the offset graph remain zero and $`a_1`$. The first leaf covers a subset of blocks zero and one, the second a subset of blocks one and two. Both therefore stay within eight ranks of their own base, with offsets zero through seven. All later splits are static. In the suffix join each odd source $`3,5,\ldots,2s-1`$ to its next block. There are $`2+(B-3)-(s-1)=B-s=2^k`$ leaves in total.

On the first leaf use release bits $`([r\ge a_1],u)`$. On the second use $`(0,[r\ge a_2])`$. The remaining leaves use the ordinary releases. Each output is live AND (feasibility OR release). For live negatives the first three blocks give

| Marker | Block zero | Block one | Block two |
|---|---|---|---|
| $u=0$ | $`(0,0)`$ | $`(1,0)`$ | $`(0,1)`$ |
| $u=1$ | $`(0,1)`$ | $`(0,0)`$ | $`(0,1)`$ |

This uses every allowed overlap, includes all positives and preserves the same AND $F$ on the entire cube. The split costs two binary gates beyond the marker. No complement of $u$ is supplied. This proves the upper price in (1).

### A conflict even for consistent permissions

On an arbitrary test chain a monotone marker can switch between the first two words. If constant there, the chain permits $s$ double rejections. A switch from zero to one permits $s+1$. Every chain thus passes the separate numerical test for $k$. For a nonconstant marker no fixed set of $s$ positions works universally, since the two constant-marker chain types share only $s-1$ positions.

Now require **also** at most $s$ actual double rejections per chain. Pick the all-zero and all-one vectors of extra bits, giving marker values zero and one. Their constant chains already force every permitted rejection. Splice the first word of the former to positions one onward of the latter. This is an increasing test chain by the embedding. Its words force $s+1$ double rejections, contradicting the additional cap. The two initial chains each needed just $s$. This obstruction already holds for one raw marker bit. At $k+1$ zero overlap works. Without the additional numerical cap (1) applies.

## A size separation and its scope

Counting gives examples without any external lower-bound premise. On $`p=\lfloor v/2\rfloor`$ bits, the upward closures of arbitrary subsets of the middle layer yield $`2^{\binom{p}{\lfloor p/2\rfloor}}`$ different monotone functions. Numbering gates and naming two predecessors and an operation per gate gives at most $`2^{O(P^8\log P)}`$ circuits of size at most $`P^8`$. Some rules therefore require $k+1$ NOTs at this cap even though $k$ suffice with unlimited size. Counting places no small-description guarantee on the rule.

There is also a **conditional example with polynomial ordinary rule cost**. In (1) choose $`p=16\lfloor v/32\rfloor`$ and let $f$ be grouped affine feasibility on the [ordered family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at order $`\lfloor v/32\rfloor`$. This smaller instance defines only the permission function on existing ports. It replaces neither the tested host nor either closure. This $f$ is monotone on the full cube, separates its two closures and has an ordinary polynomial implementation by the [list and signed consistency construction](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md#local-lists-ranks-and-signed-consistency), using ordinary NOTs to supply missing signs. Block membership itself has polynomial cost by local dimension tables and rank tests. Retain the [three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication) of simultaneous induced packing, fixed-alphabet Index lifting, and the connected rational Tseitin degree bound. At zero NOTs on the smaller instance these give $`C_+(f)=2^{\Omega(P)}`$. Consequently the permission rule alone forces exponential size at $k$ and permits polynomial size at $k+1$. The example does not impose this cost on the sign.

## Erasing the outputs

With just the full positive and negative requirements and no constraint on which output rejects, copy any separator wire to both outputs. It always double-rejects on negatives, independently of the marker. If a physical AND must be added, leave one gate of slack. Concretely the width-eight design with $m$ fixed joins already computes $F$ with $k$ NOTs and $`O(P^7)`$ size. Reuse its feasible answer with the live guard twice and one AND. This has the **same total sign** as the marker construction even outside the promise. If only the sign is required the original separator wire alone suffices at any budget. Thus no overlap condition or marker complexity is forced by erasure. The restrictions above concern what a pair has to disclose, even after arbitrary redesign.
