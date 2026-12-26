# One read per vertex versus two

For the very same family from [the lower bound](cut.md#linear-source-lengths-and-costs), width one is possible with at most **two port occurrences per vertex in every complete proof**, including rejected proofs. This sharpens the [width-one construction](escape.md) while keeping the exact producer function $D$, the maximal sound language $`K=\{p:f(s(p))=1\}`$ and zero missed columns.

Keep the two spanning paths $`P_1,P_2`$ whose simple union is the graph. This uses the [earlier product of path constraints](https://github.com/amcnamara/research-complexity/blob/e1ae57ba1ad497694c730e8904b5d725a23d5742/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-045058-alignment.md). Instead of multiplying normalized amplitudes, use orientation proofs in the paid circuit.

## A path

In path order $`v_1,\ldots,v_n`$, start with $`L_1=z_{v_1}`$ and $`R_1=o_{v_1}`$. At each step $`j\gt1`$ use

```math
L_j=z_{v_j}\land(L_{j-1}\lor R_{j-1}),\qquad
R_j=o_{v_j}\land L_{j-1}.
```

Output $`L_n\lor R_n`$, for $`3n-2`$ binary gates. The two states give exactly all choices of one port per processed vertex with no consecutive one-ports, ending in zero or one respectively. This follows by deleting the last port or appending it to an allowed prefix. Every product adds a fresh vertex to the path, so is decomposable even by vertex.

## The single exceptional product

Take the AND of the two path outputs as good branch. It costs $`6n-3`$ gates. If the two chosen orientations agree, their one-ports form an independent set of the union. Any disagreement gives a collision, and coverage is automatic. All its proofs are sound. Every independent orientation is enabled in both paths. On any word with $`D=1,G=0`$ there is an independent orientation subset, since choosing one present port at each vertex cannot create a one-port edge.

As in [the unchanged-producer construction](escape.md#keeping-the-producer-function-unchanged), add the $e$ bad alternatives $`P_{uv}`$ for $`uv\in E`$. They supply every remaining required word by one orientation containing an edge. Every proof of an alternative fails the support test. Thus $`Q=D`$ and all the tables use one state or fewer. The same rectangle argument at the outer choice applies to any sharing within the branches. With the $n$ occupancy ORs and $`l\le 2\Delta-1`$ matching orders from [the earlier count](escape.md#costs-and-scope), the binary producer cost is at most

```math
6n-3+n+2l(n-1)+3e+e .
```

Only the one product joining the paths needs overlapping child scopes. A proof here contains either two port occurrences per vertex in the good branch or one per vertex in a bad alternative. The join can use separate decomposable path circuits of logarithmic depth too. On each interval store four possible endpoint values, one entry per pair, with a singleton contributing its one port if both endpoint values agree and zero otherwise. Combine two intervals by OR over the three compatible inner endpoint pairs, using three ANDs and two ORs per entry. This uses at most $`20(n-1)+3`$ gates per path. Bad alternatives can likewise use balanced prefix and suffix products. For each ordering compute the products of a balanced binary tree upwards, then pass to each child the prefix before and suffix after its interval, adjoining just the sibling product where needed. This takes at most $`3(n-1)`$ gates and logarithmic depth per order with no overlap. Balance the last OR as well.

## Limiting each product separately

Alternatively feed the entire first path output $T$ into both initial states of the second path as $`z_{v_1}\land T`$ and $`o_{v_1}\land T`$, using the second path's order. No other change to that path is needed. A complete proof reaches exactly one initial state. It gives one proof per path with unrestricted choice on the first. This serial version costs $`6n-2`$ gates for the good branch and has at most **one raw label** in the intersection of the child scopes at each AND. Both versions preserve the two-read guarantee.

In contrast, requiring even one accepting proof per maximal independent orientation with each raw bit used at most once gives zero overlap at every cut of that proof and hence the [exponential bound (2)](cut.md#any-sound-language-with-a-limited-number-of-repeated-labels). At such an orientation only one of the two labels per vertex is enabled. This comparison counts repeated leaves on selected proofs of the producer. It imposes no bound on wire fan-out, on the number of proofs per word, or on the read complexity of a different circuit for the answer.
