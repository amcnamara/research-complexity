# Recovering 32 graph sections from the global pins

**Candidate for transfer.** The [one-profile result](rigidity.md) can be used even when different graph rules are allowed on different tree inputs. Here is a class with a completely arbitrary outer function on six bits and **all** graph edges. The two original branch outputs can be discarded.

Use the [fixed seed and K3 convention](https://github.com/amcnamara/research-complexity/blob/979228086523ccaad0c5a89fc1dc19689cf21f43/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The six disjoint input groups are the four $`T_{j-2}`$ blocks and the two fresh seeds at the tops of the two branches. Call these four large and two small groups. The original branches each take majority on two large outputs and one small output. The root takes majority of the branches and HC. Let $`j=\lfloor\log_2(Q/m)\rfloor`$, $`Q=\binom w2`$, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`k=\lceil w/2\rceil`$ and $`r=2m(2^j-1)`$.

Suppose an increasing control on the same cube matches the two pinned weight counts of K3 at every named coordinate. Each graph section is invariant under vertex permutations. Assume the following about the **function**, regardless of how a circuit implements it.

* Each of the six groups enters through a single bit of that group, with any redesign of those bits. Thus a tree assignment selects one of 64 arbitrary graph functions. No identities between them are assumed.

For all sufficiently large lengths with $w$ an odd prime power or a power of four, exactly 32 of the graph functions are nonconstant, and **every one of these is HC on words**. The result applies at any other sufficiently large length where the HC biased mean has degree $Q$. It also applies at all sufficiently large lengths without that degree condition if the six bits already have their original individual weight profiles.

In particular no polynomial-size positive family in this class can match all pins, even if one only requires the six-group condition on these infinite subsequences. The factorization assumption alone permits extensive graph mixing. For instance, it permits a different edge-count threshold for each selector weight with cutoffs decreasing in the weight. The conclusion does not require a gate for any group in the physical circuit.

## Recover six probabilities and their joint moments with the answer

Use the [diagonal inverse and proof for the full seed degree](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/recovery.md#an-inverse-for-a-diagonal-mean-and-one-group-derivative). With independent common bias $p$ the data specify the mean $M$ and for each group $i$ the sum $`G_i`$ of its bit influences as polynomials. Padding is ignored because those influences vanish individually. Every group is essential, so orient its bit increasingly by exposing a nonconstant section on it. Every combination of the six values is attainable, and increasingness of the resulting outer function follows by using all-zero and all-one representatives of each bit.

Write $C$ for the HC mean. Its top coefficient at $Q$ equals the sum of $`(-1)^{Q-|E|}`$ over accepted edge sets $E$. This is an alternating enumerator, compare [Döring, Marx and Wellnitz, equation (1) and Lemma 4.8](https://arxiv.org/pdf/2311.08988#page=10). Two elementary fixed-point calculations suffice.

* If $`w=q^h`$ for an odd prime $q$, translate the labels cyclically modulo $w$. All nonfixed orbits vanish modulo $q$. In a fixed graph, any missing difference would forbid a clique larger than half the vertices, since that clique and its translate by the difference must overlap. Only the full graph contributes. The coefficient is one modulo $q$.
* If $`w=2^{2h}`$, use the automorphisms of a perfect rooted binary tree on these leaves. Independent child interchanges, recursively, give a group of order a power of two. Each height of the least common ancestor is one pair orbit, since the two subtrees there admit independent transitive actions on leaves and nodes at each depth are transitive. A fixed graph joins the two equal subgraphs at each selected height completely and otherwise takes disjoint union. The clique number doubles precisely at joins. At least $`2h-1`$ of the $2h$ heights must be selected, giving $`2h+1`$ accepted fixed graphs. The top coefficient is odd.

When $`\deg C=Q`$, the disjoint majority product gives $`D=\deg M=r+Q`$. If a group has $s$ inputs and mean $P$, write $`M=U+PV`$, $`G_i=P'V`$. Blanking this bit leaves $`\deg U\le D-s`$, so $`MP'-G_iP=UP'`$ has degree below $D$. The inverse gives **the same** $P$ as in K3. This is the only use of full degree.

Thus the six independent bits have two designated probabilities $a(p)$ for the large groups and $b(p)$ for the small ones. The same proof allows repartition into disjoint groups of these sizes with the same respective sums of input influences. In either formulation $`V=G_i/P'`$ and $`U=M-PV`$ recover
```math
\mathbb E[F],\qquad \mathbb E[F Y_i]=P(U+V)\quad (1\le i\le6), \qquad (3)
```
where $F$ is the control and $`Y_i`$ its group bit. Each quantity agrees with its K3 counterpart. Both $a$ and $b$ equal one half at the same interior bias $`p_0`$, since $b$ is a nonconstant seed mean and fair independent bits give a fair majority.

## Identify the endpoint tables up to a small list

Index each selector word by its set $S$ of ones. Write $`f_S`$ for its graph rule and $`P_S(p)`$ for that rule's mean. Let $`L_S=f_S(0)`$ and $`U_S=f_S(1)`$ use the empty and complete graph. We show that for **each** endpoint the count and six incidences of accepting words match those of the original endpoint, separated by type $`(i,s)`$ counting large and small ones.

Let $d$ be the minimum number of ones of a winning seed and $`d'`$ the minimum number of zeros of a losing seed. Both are between one and $m$. In $`T_{j-2}`$ the corresponding numbers are $`(j-1)d`$ and $`(j-1)d'`$. Inductively one takes the fresh seed and one child, since taking both children cannot be cheaper. This also gives representatives using at most $`(4j-2)m`$ ones, or at most that many zeros, for any selector word. These statements about minima survive profile equality.

In any increasing function, the first positive coefficient in the weight enumeration of graph-pivotal pairs counts transitions at their **winning** total weight (shift the remaining weight up by one). The reverse enumeration counts at their **losing** total number of zeros. The pins specify both enumerations. In K3 a graph crossing needs at least $`e=\binom k2`$ ones and at least $`w-k+1`$ zeros respectively. Fewer missing edges allow deletion of at most one vertex per missing edge leaving a $k$-clique. It follows that in any nonconstant $`f_S`$ every winning graph has at least $`e-(4j-2)m`$ edges, and every losing graph misses at least $`w-k+1-(4j-2)m`$ edges. Indeed a winning graph can be pared down to a minimal winner, and a losing graph filled out to a maximal loser. Use the appropriate selector representative. The same bounds apply to K3 itself.

In (3), replacing every rule by $`L_S`$ thus introduces error vanishing at zero to order at least $`e-(4j-2)m`$. A word of type $`(i,s)`$ has probability
```math
a^i(1-a)^{4-i} b^s(1-b)^{2-s},
```
of order $`((j-1)i+s)d`$ there. These 15 orders are distinct eventually and all at most $`(4j-2)m`$. Since $`jm=o(w)`$, even the largest is smaller than the error order. A discrepancy in the counts or any incidence would survive at the smallest differing order. At one, use $`U_S`$ and count zeros in the same way, with $`d'`$ and error order at least $`w-k+1-(4j-2)m`$. This proves the endpoint claim.

Hence the nonconstant selectors $`L_S=0,U_S=1`$ are precisely

* six pairs $B$, of which two are disjoint pairs of large positions and four use one large and one small, each large once and each small twice among these four,
* all 20 triples,
* complements of six pairs $J$ of the same description as $B$.

To see the counts, the original upper endpoint is OR of two triple majorities, so at weight two the winning pairs lie within one of the two branches. All triples win that OR and lose the corresponding AND. Complementing gives the missing pairs at weight four. At other weights the endpoints coincide. Type counts and named incidences force exactly the description above, allowing different choices for $B$ and $J$.

## A matching argument identifies the bottom and top rules

The contribution of constant selectors in (3) is known by type and incidence. In K3 every nonconstant rule is HC. Subtracting its mean on the nonconstant selectors and taking the affine score $`|S|-3`$ therefore gives, at **all** biases,
```math
\sum_{T\in J}\Pr[Y=\overline T](P_{\overline T}-C)
=\sum_{S\in B}\Pr[Y=S](P_S-C). \qquad (4)
```
The bar takes the complement in the six positions.

Form the bipartite graph joining $`S\in B`$ to $`T\in J`$ when the pairs are disjoint, so $`f_S\le f_{\overline T}`$ on every graph. Keep all edges belonging to any perfect matching. The following finite fact is proved by [exhaustion](mix.py).

1. There is a perfect matching.
2. In every component of the kept edges, each side has twice as many mixed pairs as large-large pairs, with the same respective counts on both sides.

The check starts with **all** six-element subsets of the 15 pairs, filters by the type counts and six incidences, and tries every bijection for each ordered pair of surviving patterns. There are 18 choices on each side, hence 324 cases. The kept graph is connected in 258 cases and has two components in 66. The check uses no sampling.

At $`p_0`$ all selector words have equal probability. Equation (4) gives equality of the two sums of the means. Along any perfect matching every difference is nonnegative, so every matched difference is zero. All graph words have positive probability. Ordered Boolean rules with the same mean at this bias agree everywhere. Hence a component has one common rule, even away from $`p_0`$.

In each component the average selector probability on the bottom is the same function $`u(p)`$, by the two-to-one proportions. The same holds on top with $`v(p)`$. These differ for small positive $p$, since the bottom has mixed pairs with order $jd$ and the top has at least two large ones. Factoring (4) now gives
```math
(v-u)\sum_{S\in B}(P_S-C)=0,\qquad
\sum_{S\in B}P_S=6C. \qquad (5)
```
This is an equality of polynomials. It has not assumed equality of individual profiles.

## From a sum of profiles to all the words

**Bounded multiplicity extension of [first-layer rigidity](rigidity.md).** For any fixed positive integer $h$, if $h$ increasing invariant ballots have means summing to $hC$, then all $h$ are HC eventually. On layer $e$ take the disjoint union of their accepted families, tagged by ballot. Its size is $`hN`$ with $`N=\binom wk`$. Use exactly the two cycles of the linked proof. The prime is larger than $h$, and the internal labeling bound eventually exceeds $`h2^w`$. For a fixed graph with $u$ exceptional vertices, (2) now needs the ratio to be below $`1/h`$. This is uniform for positive $u$. For $`u\le\sqrt p`$ it is bounded by $`27/\sqrt p`$ eventually, and otherwise by $`(0.55)^{\sqrt p}`$ as $`27u/p\le27(w-2p)/p\lt0.55`$. Thus a tagged full clique orbit must occur. Remove it and repeat with the remaining size $`(h-1)N`$. Each tag can supply that orbit at most once. All ballots contain all HC winners by monotonicity, and equality of the total profile rules out any extra winners.

Apply this to (5), then use the matching for the top. Every triple with three large positions contains a bottom large-large pair and avoids some missing mixed pair. Every triple with both small positions contains a bottom mixed pair and avoids some missing large-large pair. Thus all these triples are sandwiched between HC rules. The remaining triples all have two large positions and one small position, hence identical selector probabilities. Subtract the known terms from the mean in (3) and cancel that common probability. The sum of their 12 profiles is $12C$. Apply the same bounded multiplicity argument. This proves exact recovery on all 32 nonconstant sections.

The argument leaves the tree labels flexible. Permuting the four large blocks among themselves in K3 preserves their named pins by branch and child symmetry. Exchanging just one child across the branches can change which large-large pairs give a nonconstant section. Exact graph recovery does not identify the full labeled K3 answer.

## Verification

[Mix.lean](Mix.lean) verifies overlap with a translate, the matching sum argument, equality on words from positive weights, and uniqueness of the orders used to read endpoint counts. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. [mix.py](mix.py) proves the finite component statement by enumeration and checks the signed top coefficients $`1,-1,-4,3,43`$ directly on all labeled graphs at $`w=3,\ldots,7`$. The remaining deductions are hand proofs using the indicated dependencies. Replay with `python3 -B "$ev/mix.py"` and add `Mix.lean` to the [Lean and Markdown checks](rigidity.md#checks).
