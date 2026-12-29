# The exact cost of testing opposite requests by linear equations

The [sampling argument](slopes.md#few-varying-bits) spends exponentially in the number of open choices. This cannot be replaced by a polynomial in that number for the following decision method. We can also price joint queries of several equations exactly.

## One family in every fresh copy

Use the [same routed tests](forced.md#constancy-on-the-directed-tests), any base, and any earlier history outside a chosen fresh copy. Fix $`d\ge1`$ edges of one matching in the fresh copy. Reverse its common parity terminal. Double the information leaf of each selected edge. At that edge double **one** ordinary endpoint specified by a word $`\sigma\in\{0,1\}^d`$. All other leaf values stay at the base, with previous openings unchanged. This costs $2d$ fresh doubles. All these words are in $Z$, by the same private paths and free-boundary repairs.

Every one of the $`2^d`$ masks $`Y_\sigma`$ is negative. Add the common equation and the ordinary equation at the still pinned endpoint of each selected edge. Each doubled information coefficient cancels, while the common pin changed. The [slope and offset construction](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#the-negative-test) gives a common column with the original singleton charge. All earlier copies can use zero slopes. A positive control keeps the common pin and the same openings. It retains the coherent base.

Every two different negative masks have a **positive union**. At a differing coordinate both endpoints are open in the union. Flip just that information bit from the base and evaluate the trees. Its two endpoints can follow the change and the reversed common parity is now correct. All other choices fit, including the earlier copies. The union need not be used as a further terminal step. Moreover there is a common selection $`y_*`$ of one raw tuple per row lying in **all** the negative masks. Use the base choices except at the common leaf, disregarding agreement of the two ends of an edge for this selection.

## Allowed tests and charge

Form the concatenation of all vertex tuples, treating the two ends of each edge as separate bits. A query of rank $r$ fixes a space of $r$ independent homogeneous binary linear forms on these bits, all vanishing on coherent assignments. It asks whether one enabled tuple per row can be chosen so that all the forms vanish simultaneously. One may also allow such a query to ask for a choice from the row affine hulls. These types of query need not agree when the exterior padding is arbitrary. Rank counts independent equations within the query. Each form has equal coefficients at both ends of any edge, as follows by turning on that edge alone in a coherent assignment. Rank one includes an arbitrary scalar slope test.

The decision can choose the queries adaptively with unrestricted computation of the next query from previous answers and side information constant across this family, including the positive control. It can stop as soon as it knows the decision. It receives just the Boolean answer to each query. Supplying the placement, base, selected edges, all old history or the visible data does not weaken the bound. At $`2d\le K`$ the actual [component selector](selector.md) also has the same value for all these inputs, independently of earlier demands. Arbitrary direct accesses to the still hidden lists outside the queries are beyond this particular lower bound.

On the positive control every query passes. On its path let $`\mathcal J`$ be the **distinct** nonzero query spaces used. Repeated uses need only be counted once. Every negative must fail somewhere along this path, since otherwise it has exactly the same observations and output. Then

```math
 \sum_{j\in\mathcal J}2^{r_j-1}\ \ge\ 2^d .
 \qquad (5)
```

For the lower bound restrict the choices in every exterior row to its zero tuple, keeping all routed lists. This restriction is only for counting. A failure on either type of query implies failure on the restriction. It keeps the common selection (choose exterior zeros), and every pairwise union still has a coherent selection with exterior zeros. On the routes the lists are singletons, affine lines or the full even triple, so the restricted products are affine. Thus if a query fails, the image of the corresponding restricted product under its basis of tests is affine and misses zero. Some binary linear functional is one throughout the image. Indeed extend a basis of the image direction space by an anchor outside it, and prescribe zero on the former and one on the latter. Composing gives one form in the query space identically one on the whole restricted product. In particular it takes value one on $`y_*`$. At most $`2^{r_j-1}`$ forms in that space can do so.

No such form rejects two different masks. On each rejected restricted product its local contribution at each row is constant, by varying the tuple there alone. The common selection forces the constants to agree for the two masks. Hence the form would remain one on every selection from the union, contradicting coherence of one such selection. This proves (5), including for a shared graph of adaptive queries.

## Tightness on these requests

Fix $`1\le r\le d+1`$. Exactly $`2^{d-r+1}`$ query answers suffice and are necessary at maximum rank $r$ in this experiment. For each $`\sigma`$ take the form supplied by the common equation plus its selected ordinary equations above. Use the slopes themselves on the two copies of each edge. This form vanishes on coherent assignments, and is one on every selection from $`Y_\sigma`$. The construction of the slopes is linear in the choice of equations, including the backward propagation at splitters.

Fix the first $d-r+1$ choices. The resulting forms lie in the span of one reference form and $r-1$ differences obtained by exchanging the endpoint on one remaining edge. Their entire span therefore uses at most $r$ dimensions. Make a single simultaneous query for that span. Repeat for the fixed prefixes and AND the answers. This accepts every positive and rejects every specified negative, since these forms are zero off the routes and their local values extend to the row hulls. Equation (5) proves optimality. This is a tight count of Boolean observations for this experiment, without a claim to optimize physical size for a general decision.

One query can be implemented by a positive table over the $`2^r`$ possible contribution sums. At each vertex OR the choices of one enabled tuple and the appropriate prior sum. The price is $`O(P2^r)`$ binary gates. Thus the displayed implementation costs $`O(P2^{d+1})`$ gates, with zero NOTs and fixed polynomial degree for $`d=O(\ell)`$. For $`d/\ell\to\infty`$, polynomially many queries require some rank at least $`d-O(\ell)`$ even with arbitrary adaptivity and sharing. In particular scalar probes alone cannot maintain complete decisions on these larger families at any fixed polynomial count. This does not price a general positive continuation that sees the raw ports. The [all-choice fitting rank](forced.md) does apply to that continuation under its signed hypotheses.

## When the tests can see some of the choices

Permit $u$ free side bits before any queries. Their value can depend arbitrarily on the orientation word, but for each word require it to be the same for the negative and its own positive control. Allow the actual equation coefficients to be chosen from the side bits. For $`0\le u\le d`$ the best possible worst-case number of queries at rank at most $r$ is

```math
 \max(1,2^{d-u-r+1}),\qquad 1\le r\le d+1 .
```

Indeed at least $`2^{d-u}`$ words have one common side value. Apply (5) to their positive path with that many words on its right. At least one query is required even on a singleton class. Conversely provide the first $u$ orientation choices, then group the remaining words by the prefix rule above. The bound is exact even at the two extreme widths. The same argument with $H$ surviving words in place of $`2^d`$ gives a lower bound $`H/2^{u+r-1}`$ if only $H$ opposite pairs keep the same side value within each pair.

For a *fixed* collection of spaces shared between side values, (5) still applies to their entire union with all $`2^d`$ words. Pick the rejecting form for each word on its own positive path. The common selection and the pairwise unions in the proof compare forms across distinct paths as well. Thus seeing all orientations can save queries on a path without saving a single space in the minimum shared collection. This distinction matters for a circuit whose coefficients are computed from raw ports. The number of possible spaces then need not bound the number of gates from below. If a side bit itself separates each opposing pair, no such query cost follows.
