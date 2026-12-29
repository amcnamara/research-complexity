# The exact two-dimensional example

**PRIOR · compare · candidate.** Strengthen the [coupled construction](cuts.md) and [local obstruction](local.md) simultaneously. For every sufficiently large $n$ the nine matchings can have

1. the original balanced cut guarantee,
2. at least $`9t/5`$ neighbors for every set of $`1\le t\le\delta n`$ vertices on either side, and
3. **only the four constant-by-type solutions on each side**.

Thus the required state dimension plus the exterior loss at some cut is at least $`n/300-2`$. The impossible odd query in the local obstruction may use **two coordinates**. These are unconditional statements about the six types. Their placement uses exactly the earlier host premises.

## Leave room for changes

Start with the [permutation calculation](cuts.md#a-graph-with-three-colors), using $`n/80`$ for the balanced cut bound. All six fractions still lie between a quarter and three quarters in a bad cut. The binomial sum numerator is now at most $`(80e)^{n/80}\lt2^{0.10n}`$, so the ninth power still pays for the $`2^{6n}`$ sets. Use the [small neighborhood calculation](local.md#a-sparse-odd-query) with $`19t/10`$ on **both sides**. The power of $`t/n`$ becomes $`1/10`$ and one can decrease the fixed $`\delta\in(0,1)`$ accordingly. These two properties hold with probability tending to one.

All but $`o(n)`$ edges may be required to have tree neighborhoods of radius 100 around the edge. Indeed expose the incident matchings out to radius 101 from a given vertex. Each fresh partner comes uniformly from at least $`n-O(1)`$ unused positions of its type. The number of exposures and previously seen vertices is bounded by an absolute constant. Backtracking over an exposed edge needs no new draw. A collision has probability $`O(1/n)`$ over this exploration. The expected number of vertices failing the tree test is bounded, so one can require at most $`\sqrt n`$ of them by Markov's inequality. Include the earlier kernel size bound with its failure probability at most one quarter.

## Eliminate an extra dimension

Suppose the current kernel has a vector $x$ other than the four type assignments. There is also such a vector $y$ for the transpose by equal rank. We maintain that the current kernels are contained in the initial ones and all nine type matchings are still perfect.

In some variable type both values of $x$ occur at least $`\delta n/3`$ times. Otherwise replace each type by its majority bit, changing fewer than $`\delta n`$ positions. If the new triple is odd, every one of the $`3n`$ initial checks must have met a changed position, impossible by degree three. If it is even, the difference from $x$ is a nonzero initial kernel vector on fewer than $`\delta n`$ positions. It has a unique neighbor by expansion, again impossible. Apply the same argument to $y$ on the check side.

Use the matching between the two split types. Exclude the edges lacking the tree property and every edge within original distance 100 of any edge used earlier. Only $`o(n)+O(\log n)`$ positions have been excluded since the initial dimension is logarithmic and each step will decrease it. The remaining matching entries are original. On these entries both the variable bits of $x$ and the check bits of $y$ are nonconstant. We can choose two edges at original distance greater than 100 differing in **both** bits. To ensure the distance, choose a most frequent ordered bit pair. Its two opposite bits either occur together somewhere, in which case choose that occurrence and a distant most frequent pair, or occur separately. In the latter case each separate alternative has linear multiplicity, and the two alternatives differ in both bits. Only constantly many positions lie near any one position.

Exchange the check endpoints of those two edges. Write $u$ for the indicator of their two check vertices and $v$ for the indicator of their two variable vertices. The new matrix is

```math
 A'=A+uv^\top,\qquad y^\top u=v^\top x=1 .
```

If $`A'b=0`$, multiplying by $`y^\top`$ gives $`v^\top b=0`$. Conversely every old solution with that property survives. Thus $`\ker A'=\ker A\cap v^\perp`$ and the dimension drops by one. The transpose has the same property with $u$. The four type assignments survive on either side because each exchange stays inside one type pair. After $`O(\log n)`$ exchanges there are exactly four solutions on each side. [Switch.lean](Switch.lean) checks the kernel identity and strict dimension decrease over any field given the indicated separation.

## Keep expansion at every scale needed

A balanced cut loses at most two crossing edges per exchange, so its size remains at least $`n/100`$. For small sets, first delete all the exchanged original edges. In this intermediate graph **all** their endpoints have mutual distance greater than 100. For endpoints of the same removed edge this follows from its tree neighborhood. For the other pairs it follows from spacing in the initial graph. Now insert the new edges. They form a matching of the endpoints. A path of length at most 100 between distinct endpoints in the final graph must just be a new edge, since any nonempty old segment between distinct endpoints is too long. In particular affected vertices on one side are still at distance greater than 100. The radius-20 neighborhood of each affected vertex is a tree, being contained in two disjoint old tree neighborhoods joined only by their new edge.

Break a set of $`t\le\delta n`$ same-side vertices into components by sharing a neighbor in the **final** graph. Their neighbor sets are disjoint. Write $r$ for a component size. If untouched, the old bound applies. If touched and $`r\lt10`$, the component and all its neighbors fit inside the tree neighborhood, at distance at most $`2(r-1)+1`$ from a touched vertex. There are $`3r`$ edges, so there are $`2r+1`$ neighbors. If $`r\ge10`$, radius-nine balls around the touched vertices in the component's same-side adjacency graph are disjoint and each has at least ten vertices by connectivity. Their centers would otherwise have bipartite distance at most 36. Each touched vertex changed only one edge. The new neighborhood therefore has size at least

```math
 19r/10-r/10=9r/5 .
```

This proves the simultaneous claim, without needing a limiting distribution for the rank of a random lift.

## Consequences on the physical words

Take any two checks of the same type at distance greater than six. The vector $c$ of these two positions annihilates every true dual solution and hence is a compatible primal shift. In [the local test](local.md#a-sparse-odd-query) use precisely $`y_i+y_j=1`$ on these checks. The separated-support proof applies verbatim. An equivalent short verification is that at most three ordinary rows could sum to $c$ among small sets by unique neighbors. The row count must be even by parity. Two rows producing it must share two neighbors, placing the prescribed checks at distance at most four. Hence even learning equality of these two bits by bounded local inference fails through linear width. The global type information gives the equality immediately. Every local allowed tuple is still supported.

One can grant definitional auxiliaries that are each a function of at most $a$ original check bits, with $`a\ge1`$. Count an original bit as its own function. Substitute these definitions in each inference, requiring that the resulting axioms are original constraints or identities. A guessed value is answered by revealing its support and evaluating the function. A joint scope of size $b$ expands to at most $`ab`$ original variables. Thus even with such freely chosen definitions a branch survives whenever $`a(k+b)\le\lfloor\delta n/10\rfloor`$ for $k$ adaptive guesses. The same pushforward works on the local probability tables. A supplied global equality between distant checks is outside this rule despite its small support, because it adds a new axiom. No conclusion follows for arbitrary global summaries.

The first-moment estimate, exchanges and width argument concern only the routed coordinates. The [linear family of coupled cycles](fibers.md#linear-correlated-deficiencies-alongside-the-obstruction) may be present at the same time. The zero-NOT test still costs $`O(P^3)`$ at logarithmic band width with bounded internal cuts. For the bare initial shifts one can even test just the four routed slope choices, with padding independently guaranteed. More generally the fixed kernel guard handles additions without needing such a promise on the padding. The deductions are distinct from the classical [use of switches to increase rank](sources.md#comparisons-with-primary-work).
