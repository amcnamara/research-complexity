# A depth tradeoff for paid shared circuits

**Cost candidate.** Use [the same exact problem and local lists](lower.md). Now take a physical acyclic circuit supplying the designated signals and exact decision. Charge actual binary AND and OR gates once, allowing arbitrary reuse, negations, constants and $Q$ arbitrary one-bit gates with any sharing, arity or nesting. Suppose at most $`(3-\delta)N`$ ordinary binary gates are used for fixed $`0\lt\delta\lt1`$. This includes the budget that also charges NOT and constants.

Cut inputs to the arbitrary gates, treating their answers as sources. Optionally detach any $k$ more ordinary signals the same way. Retain ancestors of the designated observations in the resulting graph. Let $D$ be the largest number of ordinary binary gates on a remaining path, or one if this is smaller than one. Then

```math
Q+k=\Omega_\delta\!\left(\frac{H}{\log(2D)}+T\log\log n\right).
\qquad (12)
```

In particular a circuit with $`Q=O(T\log\log n)`$ must still have depth at least $`2^{\Omega_\delta(\log n/\log\log n)}`$ in this graph after any $`k=O(T\log\log n)`$ such cuts, with the constant also depending on the bounds in the two big-O hypotheses. At polylogarithmic depth in $n$ we obtain $`Q+k=\Omega_\delta(H/\log\log n)`$. The parameter here is ordinary depth *between* arbitrary answers, with only list ancestry retained. It need not equal the query nesting or the number of endpoint rounds in an implementation.

The proof uses two separate inputs from the earlier ticket. The [unrestricted count](../mag-charge-hybrid/pairs.md) has an [independent verdict](../mag-check-hybrid/review.md) at `ee8ef6af1c1f0be8549f3c17504d317511ec4816`. The stronger [local tests](../mag-charge-hybrid/reuse.md#2-obtain-many-local-tests-before-placing-changes) at `27b391b1956cf738475488de742bf515d22cbd65` are a hand argument outside that verdict. We use the tests **before** any hypothesis on upstream or downstream reachability. We give the reduction from those tests here because an arbitrary circuit need not choose one literal endpoint per pair.

## The local input and a path consequence

Pay the true bits of the extra detachments in the transcript. If $`Q+k\ge H`$ the claim follows directly. Otherwise work with $O(H)=o(N)$ formal bits. For a hypothetical setting $z$ of all of them, let $C_z$ denote the fixed observations in the ordinary computation. On the true setting this recovers the original observations even if the cuts were nested.

Here are the facts about the earlier local construction used below.

* It gives a background with a witness of cost $`O_\delta(m^2)=o(s)`$ per block, independent of $z$, and linearly many disjoint singletons or pairs. Disjointness includes their prescribed external controls, which stay at background. Other positions outside these units also stay at background.
* In the signed and simplified graph, with split drivers temporarily represented by terminals and formal copies, match raw sources to directly incident gates. Delete the opposite matched pins for path analysis, giving the retained graph $G$. For each pair $U$ there is an ordinary merger $`v_U`$. In $G$ the region reachable from its two inputs while avoiding $`v_U`$ contains at most $`2K`$ old vertices, for a constant $`K=K(\delta)`$, and no terminal. This includes driver terminals. Each removed edge leaving that region is controlled either by a raw of $U$ or by a prescribed outside raw forcing its destination. At most constantly many chosen pairs have any given merger. Indeed their raw inputs have retained paths of length bounded by $`2K+1`$ into the merger and incoming degree is at most two.
* For each pair at its two background bits, **for every completion** of all the other inputs respecting its controls and every $z$, flipping at least one of the two bits leaves its merger unchanged. Which bit works can depend on the completion. This is the [common center calculation](../mag-charge-hybrid/reuse.md#a-common-center-at-a-merger), including the use of the earlier matched gate and the exclusion of two opposite forcing uses with binary successors. A singleton is always invisible under its controls.

To clarify the scope of this input, the earlier proof restricts some raw variables to their own initial bits by a bounded number of local rounds. Each restriction spends at least three gates, preserving the absolute slack. It makes a maximum matching in bounded path or cycle components after excluding a small fraction. Marking both the removed pins and the vertices gives the bounded avoiding regions by the laminar estimate. Bounded independence is used on the final local tests, so none of the eliminated bits need to be overwritten by a different background.

Restore all ordinary pins but replace each destination forced by an outside prescription by the corresponding constant, with incoming edges removed. Rejoin copies and discard temporary terminals. Call this ordinary graph $G'$. The transformation is valid on all fillings of the units. All paths made by suppression of signs or gate simplifications are shortcuts through original directed paths. The ordinary merger vertices survive, and any chain of distinct comparable mergers has length at most $D$.

For a pair $U$ consider all vertices reachable from its sources in $G'$ avoiding $`v_U`$. They lie within the same bounded region in $G$, counting only surviving original gates and sources. In fact, as long as a path stays in $G$ it is in this region. On first taking a formerly removed edge, the outside case is impossible because the destination has no incoming edge. In the inside case the destination is reachable directly on the retained pin from a member of $U$, without using the merger. Restart there and repeat. This proves the assertion for each prefix, with no requirement that the restarted source differ. It cannot first cross from a split driver to a copy, since the driver would give an avoiding route to its temporary terminal. In particular **every** ordinary path from $U$ to an observation goes through $`v_U`$. A forced gate with no incoming edges cannot create any new path.

## Remove interference before each merger

If linearly many singletons occur, put them in one stage, with all flagged. They can change jointly by single-bit invisibility for every completion respecting the other controls. [The stage result](stages.md) gives $`Q+k=\Omega_\delta(H)`$.

Otherwise take linearly many pairs. First keep only one for each merger. For distinct retained pairs $U,V$ put an arrow from $U$ to $V$ if a path in $G'$ goes from a source of $U$ to $`v_V`$ avoiding $`v_U`$. Each outdegree is at most $2K$ by the bounded-region consequence. The underlying undirected graph has at most $2K$ times as many edges as vertices on every induced subgraph. Repeatedly selecting a vertex of degree at most $4K$ and discarding it and its neighbors gives an independent family of linear size. Keep these pairs, restoring the rest to their background values. There is a constant $`\gamma=\gamma(\delta)\gt0`$ giving at least $`\gamma N`$ retained pairs. We now have the implication

```math
\text{a source of }U\text{ reaches }v_V,\quad U\ne V
\quad\Longrightarrow\quad
v_U\text{ strictly precedes }v_V\text{ on every such path}.
\qquad (13)
```

It would not suffice just to sort the original mergers by topological order. An input of a later unit might otherwise feed the earlier one upstream of its own merger.

## Stages and simultaneous changes

Give each retained pair the level of its merger in the order of directed reachability of the selected mergers. The level is the largest number of selected mergers in a chain ending there. Its maximum $R$ is at most $D$. The two sources of a pair are placed in this same stage even when they occupy different blocks.

For each $z$ a merger value is a function of its own two bits and of the values of earlier mergers alone. To see this, trace any difference with identical own bits backwards. It must reach a differing source of another pair. By (13) the path of differences would include that earlier merger, so agreement of all earlier values is impossible. More precisely, for fixed earlier raw bits no peer or later raw can affect the current merger by (13). The four-entry truth table in the two own bits does not change when earlier raw bits are altered preserving earlier merger values. Those earlier values are themselves independent of the current pair.

Before each stage and using the earlier raw values, evaluate each such truth table at its center and flag an endpoint whose **single flip there** keeps the merger value. Use a deterministic tie rule. Fix a cube with at most one variable endpoint per pair. For any original input of that cube and any subset of its flagged variable positions, toggle that subset. Induct over the levels. Each earlier merger value persists by induction, so the current two-bit table remains the same. Any altered pair traverses the same center edge in one direction or the other, since its partner was fixed at background. This preserves the merger. Peers cannot affect each other. Thus all selected mergers keep their values and the path barrier to the observations shows $C_z$ is unchanged. This proves the joint requirement even if future flag choices could in principle change.

For $`R\le n^{1/10}`$ apply [the arbitrary-placement sampler](stages.md) with these stages. The result is $`Q+k=\Omega_\delta(H/\log(2R))`$. For larger $R$, $`H/\log(2R)=O(T)`$. In both cases the [unrestricted bound](../mag-charge-hybrid/pairs.md) supplies $`Q=\Omega_\delta(T\log\log n)`$ on the original circuit. This proves (12).

In fact it suffices that a linear subfamily of the independent mergers have small height. Freeze the other pairs to their background and repeat the argument on this subfamily. The proof counts each physical gate only once in obtaining the local tests. Neither total path length nor the sum of sizes of overlapping cones has been used as a gate cost.

## Scope

This bound constrains the minimum ordinary depth left by **any** choice of the $k$ additional cuts. It is a necessary condition on a paid implementation. The [matching free construction](upper.md) does not supply one. And a chain of ordinary reactions can be very long at linear gate count. No lower bound of order $H$ for unbounded ordinary depth follows here. The exact decision bit by itself has no joint recovery guarantee.
