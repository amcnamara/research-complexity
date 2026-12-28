# A matching bound using the whole support condition

Arbitrarily many uses may be irrelevant even if the original source affects many terminal rows. The following test discards uses **inside** the original graph. It requires only individual positive tests of the bits defining the slice. It applies to any pair in [the original model](one.md#setting), with arbitrary sharing and arbitrary primary or internal fan-out.

For fixed sources and forced bits call the original pin positions eligible for a change $P$. Fix the output designation. Delete from consideration the terminal addresses already known to have fixed answers. Write $A'$ for the remaining addresses. We build a bipartite graph with these two sides. If its maximum matching has size $r$, then

```math
 |\mathcal V|\le 2^r. \qquad (17)
```

Here $`\mathcal V`$ contains actual distinct supported tables. Neither the number of edges nor the size of either side must be small for (17) to be useful. For example, a few pins may affect all rows, while all other pins together affect only a few rows.

## Which pin can matter at which address?

Let $H$ be the $d+1$ primary bits of $Z,y$. At $w\in T$ a proof that the output equals one is a tree of requests for gate values. Start with a request for one at the output. At an AND, one requires both children and zero requires a choice of one zero child. At an OR reverse these rules. At a NOT request the opposite bit. Cross the original pin and continue, except that a forced pin ends the request at a constant. A primary leaf or a constant must have the requested value. Unfold shared wires separately at each occurrence. This is the usual [formal DNF expansion by terms](https://web.vu.lt/mif/s.jukna/ftp/hazards-prepr.pdf#page=3) with signs propagated through NOTs and the pin occurrences retained.

For a fixed change that is supported, **every** such proof contains a leaf requesting one at **each** $h\in H$. If a bit is missing, flip it in $w$. The leaf conditions still hold with the same choices of pins. The new output is one off the slice. A primary in $H$ cannot be requested at zero on this address.

For the edge test relax consistency. Each eligible pin occurrence can now stop at its forced value or continue to its source, independently. Use the following two conditions for the edge $we$, where $e\in P$.

1. For every $h\in H$ there is a relaxed proof at $w$ that visits $e$ and has the requested positive leaf at $h$. Visiting includes stopping at $e$. The proof may depend on $h$.
2. The **source** of $e$ can take the value opposite to the forced bit at $w$ under the relaxed rule, ignoring any intervention on this receiving pin.

Both tests use only fixed-size sets per gate for each $w,e,h$. For the first, at each request value keep pairs of flags recording a visit to $e$ and a positive leaf at $h$. Set the flags at the respective occurrences. Take union over alternatives, including the possible stop at a forced bit, and combine mandatory children by coordinatewise OR of flags for every pair of available records. The second test is ordinary one-address propagation. This costs $`O(c\cdot|P|\cdot|A'|\cdot(d+1))`$ elementary set operations on the given graph. No minimizer or search through consumer subsets is required.

## Why the projection is valid

Suppose two supported changes disagree at $w$, with the first yielding one. Take one true proof for the first. Since the second yields zero, some request fails for the second. Follow a failing child, using the proof's choice when it chose a child. At a pin where the intervention decision is the same, a constant cannot fail and otherwise one can descend. Primary inputs are fixed. Thus a visited pin $e$ has different decisions and different supplied bits. The unforced side realizes the opposite of the forced bit at its source, even if an earlier change influences that source. The proof on the first side supplies the positive leaf for every $h$. Both edge conditions hold.

Consequently the bit at $w$ is determined on the supported choices by their decisions at the neighbors of $w$. Let $I\subseteq A'$ and $J\subseteq P$ together meet every edge. Recording the $`|I|`$ actual answer bits and the $`|J|`$ decisions determines the entire table. The least $`|I|+|J|`$ equals $r$ by [Kőnig's theorem](https://users.eecs.northwestern.edu/~nickle/combOpt/lec1.pdf#page=2). Indeed from unmatched addresses in a maximum matching follow unmatched edges to pins and matched edges back. No unmatched pin is reached, or the matching could be enlarged by flipping the path. Unreached addresses and reached pins meet every edge and count one per matched pair, proving (17).

The same argument applies to any subset of the addresses. In particular every shattered set has a matching to distinct eligible pins. Thus we can also sharpen [the clique bound (8)](probes.md#a-bound-on-distinct-tables) to

```math
 |\mathcal V|\le
 \#\{I\subseteq A': I\text{ is a clique in (8) and admits a matching covering }I\}.
 \qquad (18)
```

This counts the empty set. All cardinality bounds concern the **same** fixed pair on the **same** graph. A large matching and a large clique on unrelated coordinates do not supply even this necessary joint condition. Many matchable cliques do not prove that many answers exist.

## What the test removes in the guarded experiment

Consider a presentation of the actual $G$ as

```math
 (\neg y\land Q)\lor (y\land[Z\text{ final}]\land E_\beta(p)),
 \qquad Q=G_0 .
```

Use a $y$-independent minimum graph for $Q$, plain conjunction trees in the right branch and no shared gates between branches. Every proof entering the left branch lacks a positive $y$ leaf, even under relaxed changes. Hence every pin unique to that branch fails condition 1. This includes the pins of a primary $`p_i`$ used there, regardless of how often it is read. The two branches share only raw primary names. Each source has at most one surviving use in the right branch or at its attachment to the output. Thus $`r\le2`$ per pair. Only $`O(d+a)`$ source names have any surviving use at all. Across all pairs and both tests there are at most $`O((d+a)^2)`$ answers, including the possible constant zero from the output. For $`\beta=1`$ any nonzero answer in this presentation is identically one on $T$, since the remaining branch only reads slice bits.

This example **is minimum** whenever $`\Delta=d+3`$ for $`\beta=1`$ or $`\Delta=d+a+4`$ for $`\beta=0`$. Indeed the left attachment takes two gates, the right branch takes $d$ or $`d+a+1`$, and the root takes one. This gives an example for each draw satisfying that equality, with no assertion on how often equality occurs. Even then it controls this presentation only. More generally any number of output OR branches with no positive path from even one required slice bit may be discarded by the same proof. This argument uses the off-slice condition for the final output.

For the surviving high $`y,p_i`$ pair in [the primary test](scratch.md), all direct uses of $y$ fail condition 2 on $T$, as do all uses of $`p_i`$ on its high half. For variation faster than every polynomial, some $`p_i`$ needs $`\omega(L)`$ distinct uses matched to distinct **low** hazard rows after dropping at most four exceptions. Each matched use admits the joint visits in condition 1. Even a large number of hazards might use just a few common pins.

Finally take the [minimum comparison graph (9)](comparison.md). In the large family, for each $i$ choose a terminal address with only $`b_i`$ high among the $b$ inputs, all $a$ low and $d=0$. The bit there can be changed by changing only the $i$th eligible $x$ pin. The $l$ addresses and their respective pins therefore form a matching. This shows why (17) permits the demonstrated exponential growth on that family. The two requirements of a positive $x$ and a positive $y$ on a proof there can both be met in the separate guard, leaving the term pin free to vary.
