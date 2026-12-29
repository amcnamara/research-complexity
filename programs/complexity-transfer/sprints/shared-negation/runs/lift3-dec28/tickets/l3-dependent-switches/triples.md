# One vector for all projections with few ambiguous leaves

Keep the [model and physical detector](laws.md). The observer has no advice about the active network. On a fixed value of the monotone data $B$ let $T$ be the omitted vertices and $Q$ the affine projection of the other vertices' system $Z$ onto the address tuples of $T$. If $Z$ is empty give a constant rejecting branch. Otherwise the following construction uses every component of $Q$ jointly. It does not require a decomposition or a bound on the number of points.

## A property of a set of openings

For $`R\subseteq T`$ of size at most three let $Q_R$ be the projection. Say a subset $`J\subseteq T`$ is **stopped** if there is no $`i\in J`$ and no such $R$ with

```math
 R\cap J=\{i\},\qquad
 a,b\in Q_R,\quad a_{R\setminus\{i\}}=b_{R\setminus\{i\}}
 \ \Longrightarrow\ a_i=b_i .
```

In the second condition the implication is required for every pair. Thus knowing the other tuples in $R$ determines the tuple at $i$. Only the direction space matters. Any union of stopped sets is stopped, since an exposing test for the union also works for a constituent containing its exposed vertex. Write $a(S)$ for the size of the largest stopped subset of $S$. This is the usual stopping-set condition on erasures when the determining relations are parity checks. Here use **all** such projections and allow four-bit tuples.

There is a single monotone observation of size $`O(P^5)`$ with these guarantees on the whole unpinned template, including arbitrary common edge translations.

* On a chain with data $B$ fixed, ending with two choices only at vertices in $S$, it has at most $`1+a(S)`$ changes. If $`a(S)=0`$, the only varying signal is the answer on the promise. Each fixed-sign chain then has height zero.
* It suffices to bound $a(S)$ only at the **last** prefix being charged. The test is independent of the closed baseline and of whether the full switch set is feasible. It covers negative chains which could later become positive.
* If the full projection is empty the report is constant at the fixed data. The decoder is exact on both full closures, even outside the installed family.

## Positive gates on a data slice

A list $L_i$ at an omitted vertex has at most two enabled tuples. Otherwise a pair would differ in two or more positions. Start with all those raw ports. In parallel at each round keep a listed address $b$ at $i$ just when for every set $R$ as above containing $i$ there is a point of $Q_R$ with address $b$ there and with each other address still listed at its vertex. Use AND over $R$, OR over the bounded tuple choices, AND over the corresponding address bits, then AND with the previous bit. This is a positive circuit in the raw lists at fixed $B$. After $`16|T|+1`$ rounds it is stationary by the total number of bits that can fall. Write $F_i$ for the final lists.

Every point of $Q$ allowed by the original lists survives all rounds by induction. Conversely a point meeting the final lists also meets the original ones. The final lists are monotone functions of the initial lists, despite the decreasing sequence within one evaluation.

Let $N$ indicate that every $F_i$ is nonempty. Let $M$ indicate $N$ and at least one $F_i$ with two or more choices. When $N$ holds, read the first, second, third and fourth address bits in both signs from each $F_i$, by OR over the matching addresses. With singleton lists these are the exact two signs. Feed them to a test of membership in $Q$ using a fixed equation presentation computed from the data. Propagate both signs through the test by De Morgan rules. Call the resulting positive signal $V$, ANDed with $N$. For the empty projection use $`N=M=V=0`$ and empty lists. Give just the following extra signals on this slice.

```math
 M,\qquad M\lor V,\qquad M\land [b\in F_i]\quad(i\in T,\ b\in\{0,1\}^4).
```

When $`M=0`$ the second bit is the right decision. When $`M=1`$ the decoder has the final lists and the visible data. Require feasibility with the affine hulls off $T$ and those final lists on $T$. They are affine, being pairs, singletons or empty. Any positive witness survives and feasibility excludes a negative by [the summed table equations](laws.md#no-height-from-the-original-extreme-laws-at-a-common-baseline). No requirement is imposed on $V$ at ambiguous lists.

## Height and physical cost

If $N$ holds, the ambiguous vertices form a stopped set. Otherwise an exposing projection would force the same address at the chosen vertex in every supporting tuple, contrary to two surviving choices. This set lies inside the raw two-choice set. Along any chain with $B$ fixed, the final lists can only grow. While $`M=0`$ the record can change at most once by a rise of $V$. When $M$ rises all lists are nonempty and at least one already has two choices. At most $`a(S)-1`$ more vertices can gain a second choice. Thus even counting entry, there are at most $`1+a(S)`$ changes. If the final lists include an empty list then $N$ has always been zero. These arguments cover the cases of empty $T$ and early inconsistency.

Use the [weight clipping](laws.md#implementation-and-scope) on $B$. In each of $`O(P)`$ slices recover a point and homogeneous basis of $Q$ by binary row reduction on $Z$ and projection. For each triple or smaller set, membership of the constantly many possible tuples costs $`O(P)`$ gates by adjoining projected basis directions one by one to an initially singleton reachable list on at most twelve bits. The homogeneous equations testing $Q$ itself come from row reduction in $`O(P^3)`$ gates. Thus all small projections together cost $`O(P^4)`$ per slice. The rounds cost $`O(P)`$ times $`O(P^3)`$ gates per slice too. Index by all possible omitted vertices and skip absent indices using data signs. All selectors, data, clips and reports fit $`O(P^5)`$ physical monotone gates. The clipping makes every report monotone globally. Other slices contribute constants as long as $B$ stays fixed.

For the signed decoder search the data weight and then the weight of the selected masked list bits, as in [the baseline calculation](laws.md#implementation-and-scope). Their two signs together with those of the data suffice for the feasibility check and selection. This takes $`2\log_2 P+O(1)`$ NOTs with the joint physical count still $`O(P^5)`$, hence within the literal cap eventually. No decoder work is included in the height.

**Limit.** A minimum-distance assumption excludes small supports of actual nonzero directions. A stopped subset need not support any such direction. A variable can be determined by many remaining coordinates collectively without being determined by any pair of them. The restriction to triples is a sufficient test on the instance, with no restriction placed on competing observations.
