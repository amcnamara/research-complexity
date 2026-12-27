# A branch with two parity choices and one prescribed input

FACE · `alg-dec27/bt-orders` · [many orders](orders.md) · [previous greedy example](../bt-even/joint.md)

This is the local construction for the common-input obstruction. We use the [greedy constraints](../bt-even/forest.md#one-witness-per-row) on one fractional edge vector $z$. For clarity, the auxiliary variables are a forest vector $`0\le h\le z`$, odd star marginals $`0\le p\le h`$, incoming weights certifying the forest inequalities, an earlier-edge bypass flow of value $`z_e-h_e`$ for each edge $e$ with capacities $h$, and potentials imposing $`h_e`$ at most the earlier alternate path distance with lengths $`1-z`$. Each edge has its own bypass capacities. We also treat the stronger requirement that at each prefix one joint law of a graph and a spanning forest realize the restricted $z,h$ means. This is an extra convex hull condition. The laws need not couple between prefixes.

A branch has a single attachment to an external vertex $r$. Its active state contributes one selected edge at $r$. Its passive state contributes zero. Both satisfy every private odd star constraint. The common input will be obtained by mixing these states. Only the active state needs a particular order of path completions.

## Core of the active state

Take $`k\ge4`$, $`B=2^k`$ and use either $d=1$ for the polynomial lift or $d=k$ for the prefix strengthening. Put

```math
M=B^d,\qquad \alpha=\frac1{Mdk},\qquad \beta=\frac1{Mk}.
```

Use one side of the [dyadic construction](../bt-even/joint.md#two-odd-parts), with a private reservoir in place of the opposite side. The main path is

```math
v_0,u_0,v_1,u_1,\ldots,u_{M-2},v_{M-1}.
```

The edges $`v_i u_i`$ are fixed, and $`u_{i-1}v_i`$ is gap $i$. The reservoir is a tree on $`S=2k`$ additional vertices with a designated vertex $w$. Add one spoke $`v_iw`$ at each $v_i$. The binary reference graph $y$ has no spokes. It contains the main path, the reservoir tree and every chord below. All fixed and reservoir edges have $`z=h=1`$. Spokes have $`z=h=\beta`$ and $`p=0`$. The reservoir can be a path with the alternating perfect matching for $p$.

Partition the consecutive indices into aligned blocks of lengths $`B,B^2,\ldots,B^d`$. For a block of length $`Bc`$ starting at $a$, use the indices

```math
i=a+jc,\qquad 1\le j\lt B,\qquad
\ell_j=2^{\nu_2(j)},\qquad \epsilon=\alpha c,\qquad D_i=\alpha c\ell_j.
```

Each gap occurs once. Assign gap $i$ the values $`z=1-\epsilon`$, $`h=1-D_i`$ and put a chord $`v_a v_i`$ with $`z=1`$, $`h=D_i`$. The core order need only respect the following rounds, allowing every permutation within a round.

1. Put all spokes in one round, then all fixed edges in one round. The reservoir tree can interleave arbitrarily.
2. For each block size in increasing order scan the gaps of **all** blocks of that size in $k$ rounds of increasing $`\ell_j`$, then their chords in $k$ rounds of decreasing $`\ell_j`$.

There are $`2+2dk`$ prescribed rounds. For each block the sum of the $`\ell_j`$ is $`kB/2`$. Thus

```math
\sum_i D_i=\tfrac12,\qquad
\sum_{\text{gaps}}\epsilon=\frac{1-1/B}{k},\qquad
\sum_{\text{spokes}}z_e=\frac1k.
```

Let $`z^*`$ denote this active input. Its ordinary distance to $y$ on this branch is $`(2-1/B)/k`$. We verify the needed properties explicitly since the private reservoir and the simultaneous rounds differ from the earlier example.

**Odd stars.** Put $`p=D_i`$ on chord $i$. Write $t_j$ for the chord mass incident to $v_j$ and $`T_i=\sum_{j\lt i}t_j`$. Then $`T_M=1`$. Give gap $i$ mass $T_i$ and fixed edge $`v_j u_j`$ mass $`1-T_{j+1}`$. Each core star sums to one. The chord ending at $v_i$ ensures $`T_i\le1-D_i`$. Thus every star is a mixture of singleton choices under its capacity.

**Bypasses.** Just before gap $i$ the adjacent groups of $`c\ell_j`$ indices on either side are each connected by earlier main path edges. The smaller scales in this block and all smaller blocks have been processed. Route $`D_i-\epsilon`$ through $w$, distributing uniformly to the two groups of spokes. The load per spoke is at most $`\alpha\le\beta`$, and the path segments have capacity at least $`1-1/(2dk)`$.

For chord $i$, supply $`1-D_i`$ from $v_a$ to $v_i$ along earlier edges. A completed child has unit capacity from its start to each of its vertices separately. Use induction on block sizes and then on chord rounds. The child starting at index $`a+(j-\ell_j)c`$ is either the first child or has already received a unit route from $v_a$ using a larger-scale chord and its bypass. From there to $v_i$, gaps between children have scale at most $`\ell_j`$, and inside children use the induction hypothesis. The successive intervals are edge-disjoint. Including the new chord gives a full unit to $v_i$, and thence to each vertex in its child. Singletons start the induction.

**Potentials.** A detour through $w$ costs at least $`2(1-\beta)`$. A fixed edge or gap has no earlier alternate path within the main side. For a chord collapse each of its children to a point. Earlier chords in the block terminate at multiples of $`\ell_j`$ other than $j$. Reaching $j$ from any such multiple or zero costs at least $`\ell_j\epsilon=D_i`$ on the intervening gaps. Ancestor blocks have not been scanned. A spoke has no earlier alternate path during the spoke round. These distance bounds supply the potentials by truncating distance from one endpoint. Zero-input edges of length one cannot violate them.

## Exact prefix laws when requested

For $d=k$, fix any prefix. Give the gaps disjoint events of probabilities $D_i$ and leave the rest of the probability space free. On event $i$ take all available main path edges except gap $i$, and take chord $i$ if seen. Outside all events take just the available main path. Include the available reservoir tree. If the omitted gap and its chord are both seen, the single chord restores the break. Every other seen chord has connected endpoints as well.

Call a seen gap pending when its chord has yet to appear. Only one block size can have pending gaps. On a pending event add two spokes to $w$, one uniform in each adjacent group above. The groups lie in different pieces, so this restores connectivity without a cycle. At each scale the groups are disjoint even across different blocks of the same size. Each spoke therefore spends at most $`k\alpha=\beta`$ probability on pending events. If the pending mass is $D$, the unused spoke probabilities sum to $`1/k-2D\le1-D`$. Allocate them disjointly elsewhere, adding at most one spoke there. Before all spokes have appeared there are no pending events and one uses only seen spokes.

This is the forest sample. For the graph take the same spokes, all seen fixed and reservoir edges and chords, and all seen gaps except that on event $i$ omit the seen gap $i$ with conditional probability $`\epsilon/D_i`$. Every graph edge has connected endpoints in the forest, which uses only present edges. The means are the required $`z^*,h`$. In particular the final law supplies the incoming weights by orienting its sampled forests. For $d=1$ only this **final** law is used. There are no pending events at the end and the final construction works for either value of $d$.

## The fractional leg need not be the last leg

Replace each main path edge, chord and spoke by a private path. Add a unit pendant to every internal vertex. Before choosing any order fix **one carrier leg** in each path, with the original $`z^*`$ and $y$ values. Every other leg and pendant has input and reference value one. For a spoke put the carrier adjacent to $w$, so all its internal vertices stay on the main side of $y$. These choices are common across orders.

For an order whose path completions respect the rounds, let the last leg of each path carry the entire forest deficit $`z^*_e-h_e`$ of its logical edge $e$. Set the forest value on every other leg to its own input. Thus if the carrier is earlier it has forest value $`z^*_e`$, and the last leg has value $`1-z^*_e+h_e`$. Copy $p_e$ onto all legs. At each internal star make both path bits equal with this marginal and take its pendant bit one. The degree is odd. All inequalities $`p\le h\le z^*`$ hold.

* Expand each earlier logical bypass along completed paths. Their least capacity is at least the original $h$. To connect the endpoints of the last leg, use also the two pieces of its own path. If one contains the earlier carrier, its capacity $`z^*_e`$ covers the deficit. No other leg needs a bypass.
* A route avoiding a last leg must traverse the remaining pieces, paying $`1-z^*_e`$ extra if the carrier is earlier. Its remaining length is at least the original $h_e$. No earlier positive-input path bypasses a nonlast leg. Pendants are bridges.
* At a physical prefix take the logical law on the completed paths, in their completion order. On a completed path absent from the sampled graph, delete its carrier in both graph and forest. If present but unselected, keep the whole graph path and break the forest at the last leg. If selected, keep the whole path in both. Thus the two kinds of deletion have precisely their prescribed probabilities, including when the two legs coincide. On each incomplete path include all seen legs in both, except that a seen carrier is sampled with its input probability. Each remaining segment touches at most one original endpoint. Adding available pendants and reservoir edges preserves spanning and acyclicity. This proves the prefix transfer, or just the final transfer for $d=1$.

## Switching a branch off in any order

Attach the main part by $`r-t-v_0`$ through one fresh vertex $t$, using two edges with input and forest value one. For the active state put $`(p_{rt},p_{tv_0})=(1,0)`$. These edges are bridges even when the other branches are present. The private vertex count is even, since the main part has odd size, all internal vertices come with pendants and the reservoir has even size.

For the passive state use either input $y$ or $`z^*`$, or any mixture of them. Sample the carrier bits with those marginals, keeping all unit edges. The main part stays connected. The fixed edges and chords alone already connect all the $v_i,u_i$, since chords link the first index of every child to the first of its parent, recursively. A missing carrier leaves both path pieces attached to endpoints. The reservoir is either separate and even, or attached. This argument holds for every sample, not just on average.

Inside each sample use the actual greedy forest in the given order. In its main tree prescribe odd degree at every vertex except $v_0$, which is prescribed even. In a separate reservoir tree prescribe all vertices odd. These are even-sized sets of target vertices in their respective trees. Select a tree edge precisely when its child subtree contains an odd number of targets. Now put $`(p_{rt},p_{tv_0})=(0,1)`$. This makes every private degree odd. The greedy bypass and potential constraints hold for each sampled graph, as do the prefix requirements. Averaging is allowed because all constraints, including the additional convex hulls, are convex. This construction works for **every order**, without a completion hypothesis.
