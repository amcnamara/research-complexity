# Reserving a linear path without sacrificing scales

**Graph statement.** The [shared flag layout](flag.md#a-sufficient-layout) exists in the **already fixed host**, with a path on $`\Omega(v)`$ vertices and a connected subcubic source of order $`\Theta(v)`$. One choice works at every NOT budget. The source retains the simultaneous packing estimate, up to absolute constant factors. The graph argument uses the first of the three premises in [the reviewed construction](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication).

## Fixed choices and sizes

Use the lexicographically first valid labelled construction at each sufficiently large order $v$ for one fixed set of admissible constants in [the pinned proof](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Break ties by ordered incidence lists, tree labels, filler and matching, with charge one just at the first core vertex. All estimates are uniform in these choices. Auxiliary choices in the projection can likewise be the first valid labelled ones, made before the budget. This is a nonuniform comparison.

Use the following data of that construction.

* The [induced packing premise](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) gives a simple skeleton $`F_n`$ with maximum degree $`\Delta`$ and fixed $`h,\rho\gt0`$. For each integer $`\lceil\log_2 n\rceil\le t\le n`$, some disjoint induced $t$-vertex expanders of edge expansion at least $h$ cover at least $`\rho n`$ vertices. In particular $`F_n`$ has that expansion. Use $`\rho\le1`$ and $`h\le\Delta`$.
* With $`q=2^{32784}`$, $`L=\max(4,\Delta+1)`$, $`A=(4L+2)q^3`$ and $`n=\lfloor v/(10A)\rfloor`$, the pinned proof builds cycles of sockets at the skeleton vertices. Each carries tuples, with cell trees for cycle edges and links, and a unit tree and anchor per cycle. The entire subcubic part before filler has at most $An$ vertices. For a skeleton set $W$ write $`H_W`$ for the graph induced by all tuples and anchors over $W$, the interiors of their unit trees and of the cell trees for internal socket edges. These are exactly the sets called $`U_W`$ in the [construction before selecting a set](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). They are connected when $`F_n[W]`$ is connected, nested under inclusion and vertex-disjoint for disjoint skeleton sets. They have order between $`|W|`$ and $`A|W|`$. For the upper bound count at most $`Lq^3`$ tuples per retained cycle and charge each retained tree interior against its own leaf incidences as in the pinned count. Tuples for omitted links remain in place.
* Each subcubic vertex has a request edge to the simple cubic core, distinct requests ending at distinct core vertices. The core has order $`r=\Theta(v)`$ with $`r\ge n`$ and fixed positive edge expansion $`\delta`$. The [core construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) can use the same packing premise. No extra routing theorem is assumed.

## Choose the path first

Set $`\tau=h/(16\Delta)`$ and choose a fixed $`\epsilon\gt0`$ sufficiently small that

```math
\epsilon\le\delta/20,\qquad
(1+3/\delta)\epsilon\le\tau,\qquad
(1+2\Delta/h)(1+3/\delta)\epsilon\le\tau\rho/2 .
\qquad (1)
```

There is a simple core path on $`b=\lfloor\epsilon n\rfloor`$ vertices. Indeed run depth-first search until $`\lfloor r/3\rfloor`$ vertices have finished. None has an edge to an unseen vertex, so at least $`\delta\lfloor r/3\rfloor/3`$ vertices of the search stack are needed for their boundary. The stack is a simple path. Take a segment of the desired order. This is [Krivelevich, Section 7.1 and Proposition 7.1](https://www.claymath.org/wp-content/uploads/2022/03/Krivelevich-Clay-Lecture.pdf#page=14).

Delete these $b$ vertices temporarily from the core. One remaining component $D$ has more than $r/2$ vertices. Otherwise the sum of boundary sizes gives $`\delta(r-b)\le3b`$, impossible by (1). The other components have at most $`3b/\delta`$ vertices together by the same count. Choose a path vertex adjacent to $D$. Approach it from the farther end along the segment. The resulting subpath ending at this junction has at least $b/2$ vertices.

Among the first half of this subpath choose a vertex at host distance greater than $2R$ from the junction. Indeed the ball about the junction contains at most $`2\cdot3^{2R}-1=P^{o(1)}`$ vertices by degree four, whereas the first half has linear order. Retain the suffix from the chosen vertex to the junction as $`z_0,\ldots,z_d`$. It has at least $b/4$ vertices and satisfies (2) of [the projection](flag.md#a-sufficient-layout). Reinstating edges cannot invalidate the distance estimate because we used the entire target graph to measure it. Take the chosen edge from the junction into $D$ as the joining edge. A spanning tree in $D$ will distribute the flag. At most $`(1+3/\delta)b`$ core vertices have been lost for distribution. The path, its unused chords and its edge into the tree cost no separate allocation per tested piece.

## Keep one connected source

Mark a subcubic vertex if **none** of its requests reach $D$. There are at most $`(1+3/\delta)b`$ such vertices, by distinctness of request endpoints. For each marked vertex remove one owner from the skeleton. A tuple, anchor or unit-tree interior is owned by its cycle. A cell-tree interior is owned by either one of the cycles containing an endpoint socket of that tree's edge. If a cycle is removed then no cell tree needing that cycle is included in the induced construction. Thus for the set $X$ of removed owners,

```math
|X|\le (1+3/\delta)b\le\tau n,\qquad
W\subseteq V(F_n)\setminus X\quad\Longrightarrow\quad
\text{every vertex of }H_W\text{ has a request to }D.
```

Use the [deletion calculation](https://github.com/amcnamara/research-complexity/blob/a2a6b660ca90a9db67585173b0baaceae44d5789/programs/complexity-transfer/sprints/beyond-monotone/CONTROL.md#keep-a-large-connected-graph) with its actual loss. In any graph of order $N$, degree at most $`\Delta`$ and expansion $h$, first remove $`x\le\tau N`$ vertices. Repeatedly remove a nonempty set of at most half the remaining vertices whose remaining boundary is smaller than $h/2$ times its size. The cumulative set of these **later** removals of size $u$ has original boundary at most $`\Delta x+hu/2`$. As long as $`u\le N/2`$, this gives $`u\le 2\Delta x/h\le N/8`$. A first crossing of $N/2$ would end at $`u\le9N/16`$, with boundary at least $7hN/16$ and at most $11hN/32$. Thus it never occurs. The surviving induced graph has expansion at least $h/2$ and loses at most $`(1+2\Delta/h)x`$ vertices altogether.

Apply this to $`F_n`$ with initial removals $X$. Obtain $W$ with $`|W|\ge13n/16`$ and

```math
|V(F_n)\setminus W|\le\tau\rho n/2. \qquad (2)
```

Now fix $`H=H_W`$. It is connected and has order $`\Theta(v)`$. Each of its vertices chooses one request to $D$. All remaining incidences beyond the source and flag tree can be fixed. The source has $`p=\sum_{u\in H}2^{\deg_H u}=\Theta(P)`$ ports, with $`p\le8An\le P/20`$. It may have degree below four. It carries the **full** two-address closures for its own edges and any single charge, for example the first anchor alone. The target graph, ports and charge have not been modified.

## Preserve the simultaneous estimate

For each permitted scale $t$ use the given disjoint skeleton sets of size $t$. Discard a set when more than $`\tau t`$ of its vertices lie outside $W$. By (2) at most $`\rho n/(2t)`$ sets are discarded. At least $`\rho n/(2t)`$ remain. In each remaining original expander take its intersection with $W$ and apply the same deletion calculation within that original expander. We obtain pairwise disjoint $S$ of order at least $13t/16$ with expansion at least $h/2$. Each $`H_S`$ is now a connected induced piece of the fixed source and has order at most $At$. This proof also covers $t=n$ and does not need the different scales to be disjoint from one another.

Two further premises give the hardness of each piece. Use the pinned statements with the precise model of [the uniform review](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication).

1. McGuire's [lifting declaration](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) with the [fixed witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L29) gives a rational polynomial-calculus derivation of one of degree at most $`256\lceil\log_2(2s)\rceil`$ from a size $s$ rectangle DAG for the full Index product at $q$ above. Count physical nodes including sinks, full root, binary child covers, overlap, enlargement and reuse. Any defective vertex is a legal answer.
2. The [connected degree theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes this derivation on a connected simple source of order at least four with odd charge if each set in the inclusive middle third has boundary larger than three times the stated degree.

In the [socket expansion estimate](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) replace $h$ by $h/2$. The resulting constant is $`\lambda'=(h/2)/(3(1+(\Delta+h/2)/2))`$. The [cell and unit path simulation](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#simulate-each-source-under-every-adjusted-odd-charge) still uses the original tuples, padding every omitted link coordinate. Thus for the minimum two-address search size over odd charges on any of these pieces,

```math
\log_2 D(H_S)\gt \kappa t-2,
\qquad \kappa=\frac{13\lambda'}{16\cdot768}\gt0. \qquad (3)
```

This establishes the needed scales on a single source **after** reserving a linear path. Only this last hardness step invokes the two external degree statements.
