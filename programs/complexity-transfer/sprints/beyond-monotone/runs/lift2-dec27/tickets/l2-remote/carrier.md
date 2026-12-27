# Keeping the obstruction remote after local consistency

**Strengthening of the lower test.** The [first projection](flag.md) has an instructive weakness. The pin at the start is visible locally. Repeatedly discard a tuple if one of its addresses has no match at the other endpoint. This preserves all actual rows and propagates the pin through the tree. On an embedded source negative whose contradiction lies in a single small piece, the remaining tuples in that piece now have flag one, if any remain. The local source witness on the piece applies with all its exterior slopes zero. Thus the pruned word has a short obstruction even though the given word need not.

The following modification on the **same fixed host** prevents this. For some fixed $`\xi\gt0`$ use local consistency on up to $`w=\lfloor\xi P\rfloor`$ edge variables. Even **after** this test, every odd component of every witness must contain a particular induced expander of linear order, and every internal edge of that expander must have slope one. This holds for every embedded negative, with the same expander at every budget. The uniform [lower estimates](price.md#optimization-and-cost-convention) hold on this smaller negative set. The proof uses the same three premises for the lower bound. No local test is supplied to the circuit for free.

## The test

For a host word, take families of partial edge addresses on domains of at most $w$ edges satisfying the following rules.

1. Every completely assigned star has an enabled tuple.
2. The family is closed under restriction.
3. From each member one can extend to a member on **any** larger prescribed domain of at most $w$ edges.

Use the union of all such families, which itself satisfies the rules. Keep a tuple at a star if it occurs on that star in this union. Write $`T_w(y)`$ for the resulting subword. Here $`w\ge4`$ eventually. These are the partial-assignment strategies of the [existential pebble game](https://www.cs.upc.edu/~atserias/papers/width/ccc03.pdf#page=5), using variables on edges and a constraint per star. One-edge extension implies rule 3 by iteration. This definition is monotone in $y$, lies below $y$, and every global row survives by its restrictions. Applying it again has no effect, since every tuple used by the witnessing family already survives. If $`4\le w'\le w`$, restricting these families to the smaller domains shows $`T_w(y)\le T_{w'}(y)`$.

The circuit still receives $y$, with no information about a witnessing table or a surviving strategy. Restricting attention to words on which $`T_w(y)`$ remains remote is different from giving the circuit only the pruned word.

## One additional region in the existing skeleton

Follow [the layout calculation](layout.md), with these explicitly specified choices. Use a sufficiently small fixed $`\epsilon`$ satisfying (1) there with $`2+3/\delta`$ in place of $`1+3/\delta`$. Set $`b=\lfloor\epsilon n\rfloor`$. At this scale, reserve one induced expanding skeleton set $T$ of size $b$. Write $`J=H_T`$, disjoint from the source to be chosen. Select a vertex $o$ of $J$ and one of its request edges to core vertex $`z_0`$.

Start the core depth-first search at $`z_0`$ and take the **first** $b$ vertices of the long stack. Its bottom remains $`z_0`$ since the core is connected. Temporarily delete this segment as before and let $D$ be the component on more than half the core. The core boundary of $D$ has at least $`\delta b`$ edges by expansion of its complement. All these edges go to the segment. At most $`3\lfloor\delta b/12\rfloor`$ meet its first $`\lfloor\delta b/12\rfloor`$ vertices and only $o(b)$ meet the host ball of radius $2R$ about $`z_0`$. Choose a remaining contact $`z_d`$ and use the path from $`z_0`$ to it, its edge into $D$ and a spanning tree there. This path has linear order and endpoints at host distance greater than $2R$.

In the skeleton delete $T$ in addition to the owners lost for distribution. The combined initial loss is at most $`(2+3/\delta)b`$, so the ambient and per-piece pruning in [the layout](layout.md#keep-one-connected-source) apply unchanged. We again have one connected source $`H=H_W`$ with $`p=\Theta(P)`$ and the simultaneous hard pieces. In particular we use a **single** extra region across all scales, entirely inside the original host.

The graph $J$ has constant positive expansion $`\alpha`$. To verify this, group the tuples, anchor, unit tree and cycle cells of each skeleton vertex. Assign the interiors of all the cell trees on any one link to one endpoint group. Each group is connected. Inside a socket change one tuple coordinate at a time by using a retained cell tree on a different cycle coordinate, and on the cycle use its cell trees to move between sockets. The interior of a link tree is connected and touches its assigned side. All group sizes are bounded by a fixed constant $C$, since every degree and the alphabet are fixed. Every skeleton edge has a distinct edge between its groups. For a cut of smaller side $a$ and boundary $d'$, at most $d'$ groups are split. Rounding groups to their representatives gives a skeleton cut of smaller size at least $a/C-d'$ and boundary at most $`(1+\Delta)d'`$. Thus one can take $`\alpha=h/(C(1+\Delta+h))`$. Write $`N=|V(J)|=\Theta(P)`$.

## Force the bit only after adding all carrier equations

Use the previous logical convention. The flag tree now begins with the request edge from $o$ into $`z_0`$, which continues by equality down the path and through the distribution tree. At each vertex of $J$ permit exactly the tuples satisfying the following equation, with every unused position zero. Let $t$ be the address on this first request.

```math
\sum_{e\in E(J),\,e\ni u} j_e + [u=o]t=[u=o].
\qquad (1)
```

Keep the source and other fixed stars as in [the original map](flag.md#the-map-on-all-words). Denote the modified word by $`\Psi(x)`$. No source bit is repeated. Summing (1) forces $t=1$ on a global row, and that value permits all internal carrier addresses zero. Thus positive equivalence and the core address exclusion of prescribed crossings are unchanged.

In lifting a negative witness, the demands from the source sum to one on the first request. Assign slope one to every edge of $J$ and logical right side one just at $o$. This gives exactly (1), so the witness works. Conversely, the flag-one baseline address with all internal source and carrier addresses zero is enabled at every nonsource star. Translate any witness by that address as in [negative equivalence](flag.md#the-map-on-all-words) to obtain an odd source witness. The two port closures are again preserved in both directions.

Switching to flag zero at any one vertex of the old path, with $t=1$ on the first request, still satisfies all other stars. Alternatively use $t=0$ and all other noncarrier addresses zero. For **any** $`z\in V(J)`$ choose a path in $J$ from $o$ to $z$, setting its edges to one and all others to zero. This leaves a failure only at $z$, including the empty path at $o$. Consequently every original odd component contains the old path **and all of $J$**. All carrier edges have slope one by moving a failure across one edge. All switches refer to the logical coordinates, with any fixed swaps undone at the ports.

The [decoder](decoder.md) works with a new starting mark. Mark the first request if some enabled carrier tuple violates (1), evaluating only the indicated incidences. A coherent row with an unmarked first request must have $t=1$ by summation. When decoding an actual source negative this first mark must be zero since otherwise every decoded star is full. The lift uses (1) throughout, so the same proof applies. The extra OR costs at most $P$ binary gates. In particular the sharp [packed test price](price.md#where-the-improved-coefficient-is-lost) also holds for the modified map and decoder, even if we further require the following property on the host negatives.

## Partial assignments with a movable exception

Take $`w=\lfloor\xi P\rfloor`$ with fixed $`\xi\gt0`$ small enough that $`2w\lt\alpha N`$. Given an edge set $I$ of size at most $w$, remove those edges of $J$ that occur in $I$. The remaining graph has a unique component $L(I)$ of size greater than $N/2$. Otherwise summing the boundaries of all components in the original $J$ gives $`\alpha N\le2w`$. For $`I\subseteq I'`$ we have $`L(I')\subseteq L(I)`$, since components can only split and the two majorities intersect.

Consider the restrictions to $I$ of the following global addresses. All logical addresses off $J$ are zero, including $t$ and every flag, and there is a single parity exception at some $`z\in L(I)`$ in $J$. For each such $z$ they exist by the path from $o$ described above. All noncarrier stars have enabled tuples independently of $x$, because zero is the flag-zero choice even at a source vertex with an empty source list.

* The exceptional star cannot be fully assigned on $I$. Otherwise $z$ is isolated in the remaining carrier. This proves rule 1.
* Restricting to fewer edges preserves an allowed exception by nesting. This proves rule 2.
* To enlarge $I$ to $I'$, choose $`z'\in L(I')`$. Inside $L(I)$ connect $z$ to $z'$ by a path of edges outside $I$. Toggle those addresses. This preserves all previously specified values and moves the failure to $z'$. Restrict to $I'$. This proves rule 3.

These families are therefore included in the union defining $`T_w`$. The assignment with a given exception need not survive at its own exceptional vertex. To force a vertex in every odd component we need it to survive **at every other star simultaneously**.

## A fixed linear set of compulsory vertices after pruning

For $`u\in J`$ let $`L_u`$ be the largest component of $J-u$. It is $L(I)$ when $I$ is the full ambient star at $u$, with the isolated vertex omitted. Write $`D_u=V(J)\setminus(L_u\cup\{u\})`$. Every edge out of $`D_u`$ goes to $u$, so $`|D_u|\le3/\alpha`$ by the subcubic degree bound and expansion. Put

```math
Q=V(J)\setminus\bigcup_u D_u .
```

If $`u\in D_v`$, the connected majority $`L_v`$ survives in $J-u$ and lies in $`L_u`$. Also $v$ has a neighbor in $`L_v`$ by connectivity, so $`v\in L_u`$. It follows that $`D_u\subsetneq D_v`$, with $u$ witnessing strictness. Climbing this strict inclusion chain shows that every excluded vertex is in $`D_v`$ for some $`v\in Q`$. For distinct $`u,v\in Q`$, every point of $`D_u`$ is connected to $u$ avoiding $v$, hence belongs to $`L_v`$. Thus the sets $`\{u\}\cup D_u`$ for $`u\in Q`$ partition $J$. In particular $`|Q|\ge N/(1+3/\alpha)`$. Edges crossing between groups join their representatives. A cut of $Q$ expanded by whole groups has at least the original smaller-side cardinality and exactly the same boundary. This proves that $J[Q]$ has expansion at least $`\alpha`$.

Fix $`z\in Q`$. Every logical address with zero outside $J$ and the only carrier exception at $z$ survives at **each** star other than $z$. At another carrier vertex $u$, the exception lies in $`L_u`$ by definition of $Q$. At any noncarrier vertex no internal carrier edge is queried. In both cases that star is a projection of the family above on its domain. This is simultaneous survival for one fixed global address away from $z$.

Apply [the switch argument](flag.md#all-witnesses-have-the-same-compulsory-path) to $`T_w(\Psi(x))`$, using these same addresses. Every odd component of every witness contains $Q$. For each edge of $J[Q]$, neighboring exceptions can still be realized by two addresses differing only on that edge. Hence all these edges have slope one. Since a ball of radius $R$ has $`P^{o(1)}`$ vertices, the pruned word remains remote for every embedded negative. The conclusion persists for any intermediate word between this pruned word and the image by inclusion of witness sets.

There is even a fixed simple path of linear length in this compulsory subgraph, by the same search stack proof applied to the induced expander. Its endpoints can be chosen farther than twice the specified radius apart in the whole host by dropping a suffix if necessary.

The same construction gives consistent probability distributions on all the tested domains. On a domain take the uniform projection of the assignments for any one exception in its majority component. These assignments form a nonempty affine space. Switching the exception along unqueried edges gives a bijection preserving the projection, so the distribution is independent of that choice. For nested domains use an exception in the smaller majority component for both. The distributions agree on restriction. Each domain therefore has a locally valid distribution even at linear width.

This gives a stronger negative restriction in [the lower bound](price.md). The circuit has to answer on the original images, whose projections at width $w$ remain remote. Supplying only the projected words can destroy the source information. The [cost of that change](pruning.md) depends on which domains are tested. The lower bound here uses no additional lifting, resolution or consistency premise.
