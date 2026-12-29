# When all choices give a basis

Keep [the binary quotient, permissions and guards](reduced.md). We give a class of incompatible changes for which the [one-copy result](prune.md) follows from a rank condition alone. The criterion allows independently released local rows, arbitrary interactions within a block and linear width before the restrictions. The tight rank hypothesis matters even if **every** transversal is independent.

## A common projection with full rank on each transversal

Use $n$ nonempty groups of possible vectors in $E$, partitioning the **indices** of the groups among the physical blocks. Each group belongs to just one block. For each proposed space $C_{i,\lambda}$ at block $i$, require containment in the span of some selection of one vector from each group at that block. Selection can depend on $\lambda$. Thus even correlated subspaces, inactivity and loss of rank are allowed. Suppose there is a fixed linear map

```math
 \rho:E\longrightarrow\mathbb F_2^n,\qquad
 \rho S=0 ,
```

under which **every** selection of one vector from every group is a basis. In particular it suffices that their aggregate span modulo permissions has dimension $n$ and every such selection is independent there.

Then all $D_i^n$ in (11) are zero. The test needs no input telling which of the spaces is present, even when different choices on the full quotient would force opposite permission values. The positive pruning and fixed point reduction (14)–(17) apply. The number of steps is also bounded by the total initial dimension in (11).

Here is the linear algebra. Color each projected vector by its group, retaining parallel copies. There is no dependent set of distinct colors, since it extends to a full selection. Thus this is the rank-many-color case of [Bérczi and Schwarcz, *Rainbow and monochromatic circuits and cuts in binary matroids*, v3, September 1, 2021, Corollary 3 and Lemma 13](https://arxiv.org/pdf/2012.05037v3#page=3). The standard order assertion was also [indexed in the project](https://github.com/amcnamara/research-complexity/blob/083068f9fa2307ea50a4bae2ad4bae87c8a02570/graph/index.md#L3505). It gives an indexing and choice of basis in which every vector of group $j$ has coordinate $j$ one and no coordinates above $j$.

For clarity this last fact also follows directly. Use one chosen basis. Every possible replacement at position $j$ must have bit $j$ one, by a single substitution. Draw $j\to k$ for $k\ne j$ whenever an option has bit $k$ one. In a shortest directed cycle choose options witnessing its arcs. On cycle coordinates each chosen vector has just the diagonal and successor bits, since any additional arc within the cycle shortens it. Their sum vanishes on those coordinates. Keeping basis vectors off the cycle gives a dependent selection. Thus the graph is acyclic and we may index the targets before the sources.

**Application to the restrictions.** After $r$ rounds all remaining spaces project to zero on the largest $r$ coordinates. To advance, take $j=n-r$. In a single offered space, expand a vector of $D_i^r\cap C_{i,\lambda}$ using its selected options. Every coefficient with index above $j$ is zero by downward substitution in the triangular basis. Hence bit $j$ vanishes unless block $i$ owns group $j$. This also holds on $D_i^r$ itself for each nonowner, since at round zero it is spanned by the offered spaces, and at later rounds by the retained intersections, each lying in the current $D_i^r$ and an offered space. At the owner the test against $O_i^r$ forces that bit to zero since the other blocks and $S$ contribute zero there. Adding retained intersections preserves all these zeros. After $n$ rounds every generating intersection has zero projection and lies in a single offered space, on which $\rho$ is injective. This proves the claim. The aggregate span need **never** have been injective.

## A realization for arbitrary orders

In [the two routed graphs](wide.md) use a group and separate option block for each nonisolated $H$ vertex $v$ and each $H$ edge $e$. Their respective coordinates are $c_v,b_e$. Project onto these independent axes, killing all $a_v$ and the extra unit. This prescription on the span of the physical discrepancies extends linearly to $E$. Take **any** total order of these groups, fixed when the monitor is designed.

* Offer each group's own axis, and that axis plus its designated permission axis. Use $a_v$ at a vertex and $a_v$ of one chosen endpoint for an edge.
* For every incidence of $v$ and $e$ offer $c_v+b_e$ in whichever group is later. This option has designated end $v$.
* Each block can be idle or use one of its options. Use one fresh routed edge per chosen option as in (13), following a designated incident $H$ route for a vertex block and the edge itself for an edge block.

All shifts are incident to their designated end. At most $1201$ active options designate any vertex, within its 1206 duplicate draws. Even with all alternative wirings present a route is followed by at most $2(1200+2)+4$ extra paths. This is less than the reservation allowed in [the degree estimate](wide.md#the-options-and-their-local-ranks). The proof that opened discrepancies are precisely the stated axes is unchanged because each bank uses its own coefficient leaves and full internal transmissions. These groups are triangular, so every transversal in the projection is a basis. Replacing either of the first two options at a vertex still requires incompatible fixed forcing systems. There are exponentially many fully active strings at fixed count even varying only these vertex choices.

For the width in (1) put unit weight just on the vertex blocks. Fewer than $r/5$ of the $m$ surviving vertices are isolated in $H$ up to integer rounding, since otherwise they alone could form a side of a balanced cut. Thus more than $3r/5$ blocks have weight one eventually. The same binary tree argument as in [the width computation](wide.md#width-before-and-after-the-restrictions) gives a cut with at least $r/5$ vertex blocks on each side. Each of the more than $2r$ crossing $H$ edges has its own block on one side, hence at least one incidence split between blocks. Across that incidence the **earlier** axis is in both sums, by subtracting the later axis from the mixed option. Any one axis can be charged by at most 1200 incidences. This gives linear shared dimension independently of the chosen order. The old row independence and triangular shifts imply uniqueness on the active upper exactly as in [the full-row argument](prune.md#recovering-the-entire-row-when-it-is-unique). Thus the simultaneous observers here also erase the nested activations.

## One extra dimension and a fallback

In the basis $s,x,y,z$ take $S=\langle s\rangle$. In two groups offer lines generated by

```math
 \{x+s,y,z\},\qquad \{x+y,x+z,x+y+z\}.
```

Each transversal is independent modulo $S$. The projected rank is three for two groups. Both aggregate projections are full and the sum of the lifts contains $s$. Every option consequently survives every round of (11). No further projection to rank two makes all transversals bases, by the proved implication. This sharpens [the dependent example](reduced.md#when-the-restrictions-suffice). A failure of (11) does not prove hardness.

One can replicate these pairs on a linear matching of $H$, which exists by its edge and degree bounds. Use $b_e$ and two further reserved units on each matching edge for $x,y,z$, and one endpoint's $a_v$ for $s$. In (12) the extra units cost at most $2j$ more, so the local exponent is still at most $-5j-2046d$, and the large-set union bound at most $2^{-4m}$. The same avoidance bounds apply. Give the two endpoint blocks the respective options on that shared edge. Their aggregate stalls on every pair, but the matching separates the pairs for (1).

More generally the two tests compose. Stop (11) at **any** stage, with the presence and rival guards of (14), omitting its last membership and prediction. Use the retained block images as lists with shifts $q_i$ and spaces $D_i^r$. Add one list per permission, containing its actual possible contributions $p_j A_j$ with $A_j$ its column of $A$, shift zero and space $\langle A_j\rangle$. Use both signs of the other three bits when reading each list. For a valid guard the ancestor tests have preserved every solution. Apply (1) to these final spaces together, including the permission lists, and test sum $t$. On intended trials with an opened solution the guards hold, even if there is no solution with the supplied permissions. The sum test is now exact there and every actual raw row still witnesses a pass in the relaxed computation on arbitrary words.

For $w\le\ell/2$ in this final tree the price stays $O(P^4)$ per piece even testing support of each permission separately. Use a linear section for $t+\sum_i q_i$ on the full image as in (2). Compare each shifted leaf possibility with every retained state using the paired shift signs and $O(P)$ gates per comparison. There are $O(P)$ leaves, at most $\sqrt P$ possibilities at each ordinary leaf, and at most $\sqrt P$ retained states. Thus $O(P^3)$ gates suffice per tree, including all internal joins. Restricting the actual entries of a permission list requires no change of spaces or of the preceding opened tests. The positive pass and permission pruning of (14)–(17) therefore still work in this case. This argument does not promise full-row recovery if the final equations have multiple solutions.

[Colors.lean](Colors.lean) checks the descending-coordinate induction in elimination order and the final zero implication. [colors.py](colors.py) enumerates all 21,952 menus of three unordered pairs with repetition in the seven nonzero binary triples. Of these 1,554 have the basis property. Six lift patterns and two groupings give 18,648 successful systems including 14,448 with a permission in the aggregate and 4,032 requiring three rounds. It also tests all nine transversals, seven kernel lines and 36,864 translated target comparisons on the extra-dimension example. The matroid comparison, basis argument, host realization and cost analysis are hand arguments.
