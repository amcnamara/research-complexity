# One negation with a cost controlled by local edge excess

Fix a connected simple four-regular graph $G$ on $v$ vertices with one charged vertex, or any odd charge. Use the [two-address vertex ports](../../../../CONTROL.md#the-promise-matters), $P=16v$. A positive word contains a single global assignment of address bits, with at most $b$ additional ports **in total**. A negative word is any subset of a raw Bob word. We count physical binary AND and OR gates and unary NOTs, including producers and input negations, with free sharing, constants, inputs, wires and depth. Let $`C_1(G,b)`$ be the minimum size with at most one NOT and no errors.

For $`1\le b\le v`$ let $`e_G(S)`$ count induced edges, and include the empty set in the maximum

```math
D=D_G(b)=\max_{|S|\le b}\bigl(e_G(S)-|S|\bigr).
```

**Unconditional upper bound.** There is a deterministic nonuniform circuit with

```math
C_1(G,b)\ \le\ v^{O(1)}2^{O(D)}.
\qquad (1)
```

It even accepts every coherent word with at most $b$ rows of size at least two. This replaces the exponential dependence on connected group size in the [earlier upper bound](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/alice.md#quantitative-extension). A long tree or any number of disjoint single cycles can have zero excess. The proof does not assume that the circuit is told the edited positions.

## How many edges can break the last extra cycles?

For any graph $F$ define $r(F)$ by the same maximum without the size cap. A graph with $r(F)=0$ is a pseudoforest, meaning that each connected component has at most one cycle. Indeed a connected component with two or more cycles has more edges than vertices, and every subgraph of a pseudoforest remains one.

Suppose $`r(F)=j\gt0`$. The function $`e_F(S)-|S|`$ is supermodular. For two sets the contributions of vertices agree in the two sums, and edges between their exclusive parts can only increase the sum for the union and intersection. Thus maximizers are closed under intersection. Take their intersection $X$. It still has excess $j$, so it has edges. **Every** edge in $F[X]$ lowers $r$ by exactly one when removed. All maximizing sets lose that edge and the other sets already have excess at most $j-1$. This also proves that $r(F)$ deletions suffice, and clearly fewer cannot suffice.

### Fixing a possible dense part before the input

Assume $`D\gt0`$ and set $`\lambda=2D/b`$. Choose $T$ maximizing $`e_G(T)-(1+\lambda)|T|`$ over sets of order at most $b$. Comparing with the empty set gives $`\lambda|T|\le D`$, hence $`|T|\le b/2`$. Fix a set $J$ of at most $D$ edges in $G[T]$ whose removal leaves a pseudoforest there. These edges will be guessed on **all** words. Write $`G'=G-J`$. For every $`|S|\le b`$ we now have

```math
e_{G'}(S)-|S|\le\lambda |S|.
\qquad (2)
```

For $`|S|\ge b/2`$ use the original bound $D$. Otherwise $`|S\cup T|\le b`$. Comparing the objective at $T$ with that at $`S\cup T`$ bounds the number of edges induced by the union with at least one end outside $T$ by $`(1+\lambda)|S\setminus T|`$. The remaining edges of $`G'[S]`$ number at most $`|S\cap T|`$ by the pseudoforest property. This proves (2). Maximizing density without removing a fixed set could overcharge one small dense region by a factor growing with the budget.

### A common list of colorings

Consider **any** subgraph $F$ of $G'$ supported on at most $b$ vertices. It has $`m\le 2b`$ edges and $`r=r(F)\le D\le b`$. Whenever the current excess is $`j\gt0`$, the intersection $X$ of maximizers above can be taken inside the support. By (2), $`|X|\ge j/\lambda`$. There are at least $`j/\lambda`$ ways to delete an edge lowering the excess by one. Multiplying over the steps and dividing by at most $r!$ orders, at least $`\lambda^{-r}`$ distinct sets of $r$ edges leave a pseudoforest.

Assign each edge of $G'$ independently to one of $D$ colors, each with probability $`1/(2b)`$, leaving it blank with probability $`1-D/(2b)`$. For a given $F$ it suffices that the colored edges of $F$ be exactly one such deletion set, assigned bijectively to the first $r$ colors. The other edges of the **host** are unrestricted. These events for different deletion sets are disjoint. Their total probability is at least

```math
\lambda^{-r}\frac{r!}{(2b)^r}
\left(1-\frac{D}{2b}\right)^{m-r}
\ \ge\ 4^{-r}\frac{r!}{D^r}e^{-2D}
\ \ge\ (4e^3)^{-D}.
\qquad (3)
```

Use $`\ln(1-x)\ge-2x`$ for $`0\le x\le1/2`$ and $`D^r/r!\le e^D`$. This covers $r=0$ too. There are at most $`2^{2v}`$ edge sets. With $`\lceil(2v+1)(4e^3)^D\rceil`$ independent colorings the union bound on a miss is at most $`2^{2v}\exp(-(2v+1))\lt1`$. Fix a successful list for this host and budget. For $D=0$ use no fixed edges and one all-blank coloring. Neither the fixed set nor the colorings depend on the observed input.

## Gates and witness consistency

Use the **only NOT** on the monotone test that at least $b+1$ rows have two or more enabled tuples. Test row multiplicity by OR over pairs of enabled ports. Compute all necessary prefix count thresholds by the recurrence that keeps a previous threshold or reaches the previous threshold one lower and adds the new flag. This costs $O(v(b+1))$ binary gates. Conjoin the negation with the monotone circuit below.

For an edge $e$ and bit $a$, form a permission wire $`L_e(a)`$ by ANDing, over its two endpoints, the OR of all ports assigning $a$ to that edge. Require nonempty rows and at least one permitted value per edge. Call an edge **free** when both permissions hold. Every endpoint of a free edge is in a multiple row. On inputs passing the NOT guard, the free edges outside $J$ therefore form a graph $F$ as in (3). Free status and the graph are used just for analysis.

Take the **AND** over the list of colorings. For each coloring take the **OR** over $`2^{|J|+D}`$ guesses. A guess specifies one value on each edge of $J$ and one parity on the entire edge set of each color. The initial permissions are restricted as follows.

* On $J$ keep only the guessed value, if permitted. Blank edges outside $J$ retain both permission wires.
* For a colored edge and a candidate bit, keep its permission only if the other edges of its color can supply the remaining parity using their initial permissions. Store two wires for the possible parities on a segment. Join two segments by OR of the two ANDs for each requested parity. Start empty segments at even only. Prefixes and suffixes give each omitted-edge test. Require that each color, including any empty one, can realize its guessed parity. These are monotone binary operations on permission wires. No input XOR or complemented permission is used.

In each guess keep only row tuples compatible with these filtered permissions on all incident edges. The remaining monotone computation is the following test. For **each** vertex $w$ separately, OR over its 16 tuples, restricting that row to the specified tuple by zeroing the other ports. In that copy repeatedly delete a tuple with no surviving match across some incident edge. In gates, AND the old availability with the four ORs of old matching availabilities at neighbors. Use $16v$ simultaneous rounds and require every row to remain nonempty. Take the AND of those vertex tests within the guess. All copies start with the same filtered rows. We do not require guesses for distinct colorings or different tested vertices to agree.

A coherent assignment survives in every coloring with its own guessed bits and parities. Each vertex test then has the branch using that assignment's tuple, which is never deleted. This proves completeness under the one guard.

Conversely, suppose the circuit accepts. Choose a coloring guaranteed for the actual $F$. In a successful guess all edges of $J$ have at most one value. Each colored edge of $F$ is the only free edge of its color. The other edges in the parity test are already fixed, so it too has at most one value. Empty permissions would prevent acceptance. The graph of edges still having both values is a subgraph of a pseudoforest.

For clarity, in any fixed point of the local deletion process with nonempty rows, a tree of still ambiguous edges can be assigned from a root outward. At a child choose a surviving tuple agreeing on the parent edge, available by support. All other fixed edges agree automatically. The iteration reaches a fixed point since a strict round removes a port. For a unicyclic component of the graph **before** the vertex tests, use the test at a vertex on its cycle. Pinning its tuple fixes all its incidences, so in its successful branch this component becomes a forest of ambiguous edges. Obtain choices there as above. For a tree component use any successful test. Choices from different components agree because the connecting edges were fixed **before** the tests. This constructs a single global address assignment in the original word. It need not realize the guessed parities. Its existence alone excludes every word below Bob, since summing Bob's claimed parities on this assignment counts each edge bit twice and the charges sum to one.

Permission and parity filtering costs $O(v)$ per guess. At fixed degree and alphabet one round costs $O(v)$, with $16v$ rounds and $16v$ vertex branches. Including all reductions, the price is $`O(v^3)`$ binary gates per guess. The entire circuit costs $`O(v^4(16e^3)^D)`$ gates including the single NOT. In particular (1) holds. No running time for finding the fixed wiring is asserted.

**Comparison.** The [CHAIN construction](https://github.com/amcnamara/research-complexity/blob/e59ae9c3fac24cc6c83edc5fe6816f89103a1c5e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) uses fixed masks on witness parities to isolate unknown classes of free edges at bounded graphic nullity. There a degree-two meeting propagates a choice. Here two free incidences may admit all four pairs, so that propagation can fail. The argument above uses the surplus over pseudoforests, pays for a fixed exceptional part and counts the sets whose deletion suffices. It can leave arbitrarily many free cycles. This is a hand proof pending independent review.
