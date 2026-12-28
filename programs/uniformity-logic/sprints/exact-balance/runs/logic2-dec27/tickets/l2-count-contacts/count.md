# Exact labelled counting for ordinary two-variable rank four

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate proof pending independent review

**Claim.** Fix an ordinary two-variable first-order sentence of quantifier rank at most four over equality, adjacency and one singleton predicate. For each positive unary size $n$, compute

```math
 P_n(z)=\sum_G z^{b(G)},\qquad
 b(G)=|\{v\in[n]:(G,\{v\})\models\theta\}|.
```

Here $G$ ranges over **all** simple undirected labelled graphs on $`[n]`$ of maximum degree three. All marks for a term use the very same graph. The algorithm below takes deterministic polynomial bit time, with very large computable constants. It gives the plain middle coefficient at even sizes, hence exact balance by positivity. Reject zero and odd sizes for decision.

In fact we count each exact histogram of the [records (3)](records.md#initial-information), jointly with the induced two-balls and degrees already included in those records. This implies simultaneous counting for any fixed finite list of the indicated sentences. The method uses sets of contact rows. It makes no claim for exact populations of the third layer, arbitrary coloured contacts, counting quantifiers, larger ranks or the complete clock.

## Why a single anchor is used

[LOCAL's common folds](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md) give a same-order replacement. There can be several ways of making the first fold even before counting the original graphs above each replacement. In particular a chain of three successive links on four disjoint stars has two maximal disjoint families, the middle link alone or the two ends. Activating just the end links has one. Using the same divisor for these two selections in an alternating sum would be unjustified.

We keep the full graph recoverable by recording bounded fibres, including the actual incidences. For each *active list* the first fold is chosen by the [weighted selection lemma](selector.md). A single auxiliary bit marks an anchor in a connected graph. It is independent of the marks used for the votes. The bit breaks homogeneous cyclic dependencies in the choice rules. A directed path can be handled by constraints using just its predecessor, without walking to the beginning to determine the choice. On an unanchored component one can have zero or several solutions. We allow the entire weight of such a component to be wrong. Equations (6) and (7) below eliminate it, using just two evaluations of the same local counting procedure per order.

## One connected anchored term

Fix a labelled connected $G$ and one anchor. Give its incidences port numbers and orient its edges, with weight $`1/(2^{|E(G)|}\prod_v\deg(v)!)`$ per choice. These data serve only for the construction. At every step a chosen orientation constrains bookkeeping and leaves both directions available to walks.

1. Use the [initial contractions](records.md#shortening-with-controlled-numbers-of-choices), a fixed number of passes, to obtain a simple subcubic graph $H$ with the anchor transferred to its image. Provide the same kind of free port and orientation choices at each stage with their reciprocals. All extra initial choices have total weight one on this connected anchored input. The resulting $H$ may depend on these choices.
2. Let $`\Omega(H)`$ be the set of all true links described by a starting vertex and an ordered triple of three-step port words, with ends at distance three. We can allow every ordering and both directions. A particular ordered description appears just once. There are at most $`3^9`$ candidate triples per start by counting departures. The **only** six-step equality queries left by [the record reduction](records.md#reading-the-projected-words) ask for membership in this set.
3. For $`L\subseteq\Omega(H)`$ calculate each original root record by this reduction, answering only the final link queries by $L$. Use a fixed deterministic total extension on inconsistent answers. Denote by $`f(L)`$ the product of variables for the resulting letters, one per original vertex. With full bits this is the monomial for the correct histogram. The same $L$ is used at every root.
4. Sum over two lists $`L\subseteq S\subseteq\Omega(H)`$ with sign $`(-1)^{|S|-|L|}`$. For the active list $S$ include **all and only** the presentations specified by [selection](selector.md) and [the transfer](transfer.md). Write $`w(S,\pi)`$ for their weights after the auxiliary names and orders are divided out. The anchor lies in the connected graph $H$. Therefore for every $S$ the sum over these presentations is one. In this normalization the underlying decorated $H$ is held fixed. Labels of the smaller quotients, port orders and slot orders are handled separately by (1). In particular this normalization is inside the signed sum.

The contribution with the choices through $H$ fixed is consequently

```math
 \sum_{S\subseteq\Omega(H)}\ \sum_\pi w(S,\pi)
 \sum_{L\subseteq S}(-1)^{|S|-|L|}f(L)
 = f(\Omega(H)). \qquad (5)
```

For fixed $L$ the supersets cancel in pairs if any element is missing. This is the same Boolean inversion as [COUNT's earlier sieve](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/Sieve.lean). The active coordinates here are triples, rather than individual cycles. Neither uniformity of the number of legal folds as $S$ varies nor absence of additional links is required. The correct histogram is independent of every choice made through $H$, so averaging those choices keeps it unchanged.

## Computing that sum without the input graph

The preceding order was for the proof of multiplicity. The actual enumerator uses the opposite direction. Start with the final simple graph $Y$ and the degree-two graph of cuts from [the transfer](transfer.md#summing-the-auxiliary-graph). Sum their types and populations by the five-step algorithm and recurrence (2), respectively. Then the finite decorations, read as nested fibres, describe all the preceding graphs and choices. Each original step across an ordinary quotient maps to at most one step. Across a cut one can go via the two segment centres with one auxiliary edge. The number of stages is fixed. All local constraints therefore compile to a bounded tree of mixed walks with ordinary short-return flags. Reading an original vertex inside a fibre also uses its explicit slot.

Here is the verification order to distinguish actual identities from guesses.

* Construct the graph of disjoint stars and specified matchings from the checked segments, cut data and collapsed circuits. This gives actual matchings, true short tests and the listed geometric links. The inverse multiple-pair and twin steps and first fold check their original positive lists by the three-path test or by these actual matchings plus terminal slot equality. Check their exact image sets and all fibre conditions. The selection constraints can now use the verified positive $S$. Links absent from $S$ are completely unrestricted.
* Before $H$ the ordinary quotient steps supply **all** earlier short flags by projection and checking terminal slots, irrespective of which links were activated. Verify the initial contractions against those data. The $L$ bits are a subset of the checked $S$ and are used for scoring, with no effect on the earlier short tests. Keep one factor $`-1`$ per entry in $`S\setminus L`$.
* All slot, edge and consistency data from different stages can be kept at the final vertices, because each fibre at each stage is bounded. A guess for a deterministic list or a tree is required to equal its local definition. Each original weight is taken once at its stored slot. Use (1) at every quotient and the original orientation and port weights once. The dimension of the vector of order counters, exponents and populations is fixed.

This constructs the two sums below directly over **all** labelled graphs. Connectedness is never part of the local verifier.

## Removing the unanchored presentations

Write $`A_n`$ for the polynomial produced with no anchor, $`B_n`$ for the one produced with exactly one anchor anywhere in the original graph. Use a population counter on the anchor bit and take degrees zero and one. Take $`A_0=1`$ and $`B_0=0`$. A possible error letter of the partial calculation is included as another variable.

For a fixed graph the semantic choices before quotient labelling factor over components. In particular all fibres and cuts stay in their original components. Global names and order counts in (1) cancel exactly, even across isomorphic components, because original labels distinguish the slots. No population test across components is used for the record itself. Separating out the anchored component leaves precisely the arbitrary zero-anchor calculation on the other labels. Let $`C_s`$ be the true record polynomial on connected graphs on $`[s]`$. Choosing which $s$ labels lie on the anchored component and which of them is the anchor yields

```math
 B_n=\sum_{s=1}^n\binom ns s C_s A_{n-s}. \qquad (6)
```

The anchored component has the correct monomial by (5), for each of its $s$ possible anchors. Equation (6) only needs the value of the **same** auxiliary unanchored sum for smaller sizes. In particular the zero-anchor rule on an odd directed ring may reject it entirely. Extract in increasing order

```math
 C_n=\frac{B_n-\sum_{1\le s\lt n}\binom ns s C_s A_{n-s}}{n}. \qquad (7)
```

This is triangular even when some $`A_i`$ vanish. Now assemble the true unrestricted record polynomials by separating the component of the least label,

```math
 T_0=1,\qquad T_n=\sum_{s=1}^n\binom{n-1}{s-1} C_s T_{n-s}. \qquad (8)
```

The auxiliary error letter has disappeared. The finite inversion, component extraction and unrestricted assembly are separate operations. In particular no assumption about the cancellation of six-step terms in a different expansion enters this argument.

## Cost and ordinary votes

All intermediate graphs have at most $n$ vertices. There are constantly many levels and symbols and polynomially many population vectors and polynomial coefficients through order $n$. The [fibre and matching costs](transfer.md) include the additional degree-two enumeration and the short-return algorithm's rational conversions. In particular a positive list requires no search over input graphs, and each local alphabet is bounded effectively before the size varies.

For the outer arithmetic there are at most $`n^{O(n)}`$ labelled simple subcubic graphs for $`n\ge2`$ by listing their edges. On the semantic side all choices, after cancelling arbitrary auxiliary labellings, cost at most exponentially many decorations and bounded rational products per graph, including $`3^{|\Omega(H)|}`$ signed-list pairs. A fixed integer $D$ can clear all semantic denominators by $`D^n`$, by the bounded number per original vertex. Hence $`A_n,B_n`$ have $`O((n+1)\log(n+2))`$ bits per coefficient with that denominator. The true $`C_n,T_n`$ satisfy the same magnitude bound and are integral. In (7) one may work scaled by $`D^n`$, with exact integer division by $n$ by (6), then undo the scale. Convolution and binomial multiplication in (6)–(8) have polynomial bit cost, including partial sums. [Anchor.lean](Anchor.lean) checks triangular recovery and uniqueness from the scalar version of (6) after clearing denominators, with the component factorization as a premise. For instance each integer evaluation gives that recurrence. The graph reasoning and multivariate cost bounds are hand arguments.

For at least 23 vertices of positive degree the [ordinary logical criterion](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md#which-returns-to-keep) reads each bit from its record and the isolate count capped at three. Include the automatic row from a live vertex beyond the radius-three ball, which has at most 22 vertices. In particular there is no need to infer an uncounted population of contacts. Each histogram in $`T_n`$ gives exact root populations and the cap. Sum the multiplicities of its successful letters and put the coefficient in that exponent of $`P_n`$.

At $`m\lt23`$ live vertices instead take each graph with no isolates on $`[m]`$, choose the $m$ labels by a factor $`\binom nm`$, and put isolates on the remainder. Include $`m=0`$. Evaluate the original fixed sentence with each singleton in this graph, which costs polynomial time in unary size even by direct iteration over quantified variables. This branch replaces the rows with fewer than 23 live points when forming the vote polynomial. It avoids any extrapolation of the large-population logical test. There is no hypothesis on missing degrees or on the number of components.

**Status.** This is an extension of the five-step candidate by positive matching constraints and component extraction. It requires the five-step proof, the ordinary local criterion and the finite selector calculation, with detailed scope and checks recorded separately. Independent verification and priority remain open.
