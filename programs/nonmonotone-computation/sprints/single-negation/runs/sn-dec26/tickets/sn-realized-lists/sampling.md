# An exponent of six fifths from one predicted neighbor

Use [the exact model and notation](signals.md#inputs). Lists are prescribed. A map need not identify which list causes an edge. Its price is the joint positive size of its vector of missing bits, as in [the signal bound](signals.md#the-two-signals). All random choices below specify a deterministic circuit before evaluation.

## A condition on the remaining graph

Suppose first that there is a distribution on maps $v$ valid at the winner end. Thus $`v(z)`$ lies above a winner for each loser $z$, for each map in the support. The expected vector price is at most $P$. Write $`N(y)`$ for the set of distinct exceptional neighbors of $y$ and $`e_y=|N(y)|`$. For some $`K\ge1`$ assume

```math
\Pr_v[\exists z\in N(y):\ v(y)\le z]\ \ge\ \min\{1,e_y/K\}
\qquad\text{for every }y .
\qquad (6)
```

The distribution is independent of the evaluated input. No correlation between the index of a list and the sampled map is required. For example, if $k$ maps suffice to give each of the neighbors of a winner a distinct slot, where the map of that slot reaches that neighbor from the winner, uniform choice gives $`K=k`$. If up to $H$ neighbors share a slot, use $`K=kH`$. A slot can have different neighbors at different winners. A fractional distribution can also be used without a bound on its support.

Put $`B=T+P`$, $`S=R+1`$. Then

```math
M\le O(d^4)\left(B+S+\sqrt{KBS}\right).
\qquad (7)
```

In particular let $`p(d)\ge1`$ be a fixed polynomial. If $`K\le p(d)t`$ and $`P\le p(d)(T+R)`$ then, uniformly in the number of lists,

```math
\frac M a\le \mathrm{poly}(d)\left(\frac{T+R}{a}\right)^{6/5}.
\qquad (8)
```

This is a sufficient condition for an exponent below $`4/3`$ on total increasing bits. It applies also to the separator price on a promise at fixed base charge $a$. Existence of a distribution satisfying (6) at the indicated price is an additional hypothesis. There is also a dual statement with the roles of winners and losers exchanged and the map inequalities reversed.

## Sampling only until the residual degree is affordable

Fix any real $`1\le q\le K`$. Choose $`\lceil4dK/q\rceil`$ independent maps. At each winner with $`e_y\ge q`$ the probability of no hit is at most $`\exp(-4d)`$. A union bound over $`2^m`$ points and Markov's inequality allow a choice with a hit at every such winner and total vector price at most four times its expectation. For zero expectation all maps have zero price almost surely.

For each chosen map, use **all lists** in (3) of [the substitution proof](signals.md#why-real-lists-allow-this-substitution). One successful comparison repairs the winner on every subsequent use, including edges of other indices. All losers are protected by the same map. After removing covered winners, the remaining winner degree is below $q$. The dual of [the bounded-degree assembly](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#separating-with-bounded-degree-on-just-one-side) now applies. Equivalently complement the input words, exchange labels and dualize the gates of each query and the final circuit, so no NOT is incurred. The price in (1) is bounded by

```math
O(d^4)\left(K B/q+qS\right).
\qquad (9)
```

Take $`q=\sqrt{KB/S}`$ clipped to $`[1,K]`$. At an interior optimum the terms are equal. Below the interval $`KB\le S`$ and above it $`KS\le B`$. This proves (7).

The distinction from covering edges individually is essential. If a winner has many exceptional neighbors, even a single detected one lets us pay for that winner once. When few neighbors remain we can afford the full product queries. In particular assignment of different pairs in a single slot to many different lists does not require paying the entire list family at every slot.

## Eliminating the slot parameter

Set $`F=M/a`$, $`X=(T+R)/a\ge1`$. Under the hypotheses of (8), (7) gives $`F\le A\sqrt t\,X`$ for $`A=\mathrm{poly}(d)`$. The [single-list lower bound summed over the lists, (21)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/power.md#the-price-inequality-for-actual-lists) gives $`F t^2\le B_0 X^2`$ for $`B_0=O(d^3)`$. Hence

```math
F^5\le A^4 t^2 X^4 F\le A^4 B_0 X^6 .
\qquad (10)
```

This proves (8). A more general version with $`K\le p(d)t^\beta`$ in place of the linear bound gives exponent $`(4+2\beta)/(4+\beta)`$ for fixed $`0\le\beta\lt2`$. Indeed use $`F\le A t^{\beta/2}X`$ and $`t\sqrt F\le\sqrt{B_0}X`$. A quadratic number of slots would return exponent $`4/3`$.

## It suffices to check sparse residual incidences

One can require (6) just after the [earlier deletion on a small hard set](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#charging-the-degree). Here is a precise sufficient quantifier.

For every hard set supplied by that argument at $`k=\lfloor M/(2c_0d)\rfloor`$, allow a choice of the deletions there, including the dual choice of which side is trimmed by raw clauses. On the remaining points, require (6) with the same parameter bounds in (8). The distribution may depend on the hard set and the chosen deletions. Validity need only send a remaining loser above some original winner. The value $R$ still uses the original prescribed lists.

In detail, unless $`M=O(d^2)`$ or the direct size bound already suffices, the earlier argument spends $`O(d^3 T)`$ for preparation and at most $`k/2`$ for all repairs. With unit cover weights the remaining **winner** degree can be made $`O(d^6 t)`$ by trimming winners instead of losers, using their minterms. Apply (9) on the remaining product and attach the reserved repairs last. Everything is correct on the hard set, hence costs more than $k$. This gives (7) with $`d^5`$ in place of $`d^4`$, leaving (8) unchanged. In particular $`K=O(d^6t)`$ corresponds to a hit probability of order the fraction of the available degree used by that point.

A bound on the degree alone gives no procedure producing the maps. In (6) the probability of a hit has to be achieved by a distribution whose signals are cheap and whose every map is valid on the opposite side. Neither implication follows from the [probability estimates for abstract matchings](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/graphs.md#matchings-as-a-test-of-the-estimates).
