# Shared names and the cost of partial matches

This is an upper bound on how many restrictions a listed witness can leave behind. It needs a different treatment of dependencies from [the lower estimate for large families](avoidance.md). In particular many incoming arrows can use the same label, and several labels can come from just one random entry.

## Reducing a large fan

Fix all name constraints of one term at one core, after seeing the [printer](printer.md). Replace each disallowed tuple of each relation by its pattern of literals. Ignore impossible patterns, take the union without repetitions, and discard supersets of other forbidden patterns. A forbidden empty pattern makes the term impossible.

Process arities $r=h,h-1,\ldots,1$. Among the current size-$`r`$ patterns, if possible take a largest **proper** center $C$ (possibly empty) having at least

```math
m^{r-|C|}z^{A(r-|C|)}
```

extensions in that family. A center is just a subset of a pattern. Its link is the family of these extensions with the center removed. By maximality the link has the [large family bounds](avoidance.md#large-families), including at full size where a fixed pattern has just one occurrence. Hence at most $`O(z^{-p_*})`$ of all prints avoid the link. Charge such prints as exceptions. Every print avoiding the current forbidden family and containing $C$ must be among them.

Add $C$ as a forbidden pattern and discard all supersets. Repeat at this arity until no such center remains. An empty center ends the analysis of this term. Choices and ties here are fixed across the list. The new prohibitions imply the original ones, and outside the charged exceptions any original avoider still avoids them. A discarded pattern cannot return because a subset of the added ban stays forbidden. The total number of steps is $`O_h(m^{2h})`$ from the number of possible patterns. Thus the total exceptional fraction is $o(1/M)$.

Let $`\mathcal F`$ remain, with $`\mathcal F_r`$ its size-$`r`$ part. For **every** set $C$ of $l\le r$ literals, including the empty set,

```math
\#\{e\in\mathcal F_r:C\subseteq e\}
\le m^{r-l}z^{A(r-l)}. \qquad (1)
```

For example, if many prohibitions share one field value, whether that value is used can dominate the count of hits. This step charges a sufficiently large fan at a shared center instead of counting its extensions as independent trials.

## A weighted upper moment

For a print with set of literals $Y$, put

```math
D(Y)=\sum_{e\in\mathcal F}\sum_{S\subseteq e}
m^{-|e\setminus S|}\mathbf 1_{\{S\subseteq Y\}} .
```

We prove that outside another fraction $`O(z^{-p_*})`$ of the list,

```math
D(Y)\le z^{H_h}=z^{A(h+1)} . \qquad (2)
```

First take the actual outer choices with retained catalogs, and uniform independent inner indices. Expand the **uncentered** moment of order $`p_*`$. Write $`e_i,S_i`$ for the choices in factor $i$. If the requested literals disagree in any slot the contribution vanishes. Merge identical literals of the $`S_i`$ into one arrow each, retaining parallel arrows on different slots. There are at most $`hp_*`$ distinct arrows. The vertices are the distinct absolute labels appearing as source or target on these arrows.

Classify the terms by the following finite combinatorial data.

* Specify arities, selected slots within each pattern, arrow equalities, map and field numbers, and equality of all vertices. This records which occurrences use the same slot. Only vertices on selected arrows need be specified.
* Specify the actual level of each vertex. For a vertex of level $`1,\ldots,T`$ use **one** usable entry at that level containing the vertex as a witness. Group vertices with the same witness entry into a cluster. Each level-$`T+1`$ vertex is a separate cluster. All level-zero vertices belong to one cluster if any occur.

All numbers of types are bounded at fixed parameters, since $T$ is bounded. One can choose the first available witness and then upper bound by summing over all choices. The clusters are the vertices of an undirected multigraph formed by the distinct arrows, forgetting direction but retaining loops and parallel edges. Every arrow goes from a level at least as high as that of its target. By [the bound for a record](printer.md#choosing-names), the conditional probability given the catalogs costs at most one factor

```math
z^{20h}/s_i
```

per arrow, with $i$ the source level. This holds simultaneously since at most $`hp_*`$ records occur. For an upper bound charge the denominator to **either endpoint** because $s_i$ increases with level. After taking this bound we can drop the catalog checks and the exact least-level conditions, keeping the requisite witnessing memberships. Conditioning on acceptance costs a bounded overall factor.

### Components with a cycle or an anchor

In each such component assign a different incident arrow to every cluster except the anchor cluster if present. For a component with anchors, root a spanning tree there and use the parent edge for each other cluster. Without anchors, take a spanning tree plus one extra edge, assign the extra edge to one incident root and use parent edges for the rest. This also works for a loop or parallel edges.

For these components sum over **all** labels of their vertices, ignoring the family restrictions for this sum. In a catalog cluster of level $i$ with $v$ vertices there are at most $`r_i z^v\le s_i z^v`$ choices including the entry index, for every realization of the catalog. A top vertex costs $m$, and $v$ anchor vertices cost at most $`p^v\le z^{4v}`$. The factors $s_i$ for all nonanchor clusters are canceled by the assigned arrows. Unassigned arrows can use denominator one. These estimates include all choices of the positions and targets of every arrow in these components.

### Remaining tree components

For a fixed assignment of the labels in such a tree, a non-top cluster at level $i$ needs at least one specified member in its entry. For one entry the chance is at most $z/m$. Summing the entry index costs at most $`r_i z/m=s_i/m`$. A top vertex costs $`1=s_{T+1}/m`$. Root each tree arbitrarily, and charge every arrow to its child. The resulting cost is at most $`z^{20h}/m`$ per tree arrow, since the extra root factor is at most one. This step uses only one membership per cluster regardless of how many correlated labels it contains.

To justify combining the two summations, fix the distinct abstract catalog indices first, with their levels and equality partition. There are at most $`2hp_*`$ such indices. Their data are mutually independent before filtering and have the same law for all assignments with these levels. For any fixed data of the first group of components, sum the labels there by the preceding bound. The fixed-label tree estimate holds uniformly for the other independent entries. The count of concrete indices can be bounded by multiplying their individual catalog sizes after using distinctness to obtain independence. No independent thinning of points inside an entry is used.

### Paying for the tree arrows

It remains to sum the labels in tree components and the other pattern literals. For each assignment in the first group of components consider the factors in their given order. At factor $i$ all its selected arrows in the first group are already fixed, as are its tree arrows encountered earlier. Let $l$ be the number thus prescribed and put $`r=|e_i|`$. By (1) there are at most $`m^{r-l}z^{Ah}`$ choices of pattern, up to a bounded ordering factor. Once the pattern and its selected subset are chosen they determine the actual labels of every new tree arrow here, including both endpoints. A vertex incident with several arrows has only one label. Dropping extra equality checks increases the bound. The power $m^{r-l}$ is paid exactly by

* $`m^{-|e_i\setminus S_i|}`$ already in the definition of $D$,
* $`m^{-(|S_i|-l)}`$ from the first occurrences of the new tree arrows.

This explains why arity counts slots even at a shared name. Extra repetitions cost no new denominator and consume no new choice. There are at most $`2hp_*`$ vertices, so combining all charges gives

```math
\mathbb E D^{p_*}\le C z^{(Ah+20h^2+8h)p_*}.
```

The comparison with actual inner indices costs at most $`C(m^{2h})^{p_*} z^{hp_*}\beta_*`$ additively by fixing the outer data and summing probabilities of the involved index strings. This is $`O(z^{-p_*})`$. Markov's inequality proves (2) because $`A\gt20h^2+8h+1`$.

## What remains after copying

Consider a remaining avoider $Y$ of the original term's prohibitions. In each pattern $e$ of the reduced family delete every literal in $Y$. This leaves the nonempty pattern $`e\setminus Y`$. Its normalized weight is paid by the summand $`S=e\cap Y`$ in (2). The total weight of the resulting family is therefore at most $`z^{H_h}`$ using denominator $m$.

These stripped prohibitions imply all original prohibitions. **Every surviving literal disagrees with the listed print.** As a result any copied position disables every stripped prohibition touching it. The same is true for any further nonempty subpattern. This is the closure property used in [the completion proof](completion.md).
