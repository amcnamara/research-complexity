# The four-occurrence transformation also keeps the two other upper bounds

**Receiving decision.** The [simultaneous construction](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740` meets the hypotheses for the reduction to [exactly three literals and four occurrences](four.md) at `3196cb25c9e761a94437950b8a624065cbcce549`. The prediction before inspecting the simultaneous construction was that two additional blocks with separately cheap proofs could coexist with binary easiness if their signed tests composed at controlled cost. The published construction supplies those blocks. The new step here is preserving all the upper and lower bounds through the three-literal splits and the exact occurrence reduction.

The result is one CNF, with no restrictions on the assignments to any of its bits. For $`n\ge512`$ it has $`N=\Theta(n^3)`$ variables, all occurring four times, and $4N/3$ clauses on three distinct variables each.

* Resolution takes $`O(n^2)`$ steps at width at most six.
* Unary Sherali–Adams takes $`O(n^2)`$ units at degree at most 15 including slack.
* Binary integer Nullstellensatz takes $`O(n^3)`$ terms, $`O(n^4)`$ bits, at degree at most 15.
* Unary Nullstellensatz takes $`2^{\Theta(n)}`$ units even allowing arbitrary degree.

The step and unit counts above exclude the cost of writing the input. Add $`O(n^3\log n)`$ bits if charging it. The binary list includes source and literal names. All upper constructions except printing the exponential list of units run in polynomial time. The lower bound covers every mixed refinement including all new variables of every block. There is no restriction that a refutation use the component giving one of the upper bounds.

## Applying the lower bound before the upper proofs

Use disjoint raw blocks. The count chain $A$ is the one in [split.md](split.md) at `f77a99d1d9875b277c90ed14b034949909bc30ad`. The optional link $B$ uses the same raw cut construction with $n+1$ constant-one left ports and $n$ right ports with distinct activities $`z_v`$. The pyramid $P$ has one bit per interval of $[n]$. It requires each singleton true, the two immediate subintervals together to imply their parent, and the full interval false. A bit occurs in its own rule, in at most two successor rules and at the apex in the final requirement instead of successor rules. The raw clause width across all three blocks is at most four and occurrence at most 21. Apply the transformation independently with fresh bits in each component.

One must account for the $`2^q`$ cost of expanding surviving functions in (3) of [split.md](split.md). Simply inserting the simultaneous proof's full test degree $`\lfloor2n/3\rfloor`$ into that estimate would lose the exponential mass guarantee. Use $`q=\lfloor n/8\rfloor`$ instead. The following are the exact raw properties used.

1. On $A$ the signed law of [the cut calculation](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867` charges any cube of width $`a\le q`$ by at most $`9^a`$ in absolute value. There is a further factor $`2^{-n}`$ if it extends a violation. For an arbitrary cube use the same port expansion without inserting a defect. Each tested activity costs at most one by the small marginal bound, and each additional edge costs at most $2/n$.
2. On $B$ use the signed law of the simultaneous proof. All ports are available, and inclusion weights are $`1/(n)_{\underline j}`$ for partial matchings through $q+1$ edges, zero otherwise. Put $`z_v`$ equal to the incident edge sum, and use the usual cut words of the selected edges. Thus the right defect vanishes pointwise. Against an edge monomial requiring $j$ compatible edges, a fresh left port sees $n-j$ free right ports with extension factor $1/(n-j)$, so its defect integrates to zero. At a used port the edge is already fixed. Every bit of the block is a subset sum of incident edges on this support, including $`z_v`$. Adding a subset costs at most $(n+1-j)/(n-j)$ in the price given by the inclusion moments, and a complement adds at most one more. This is at most three. Hence any cube of width $`b\le q`$ costs at most $`3^b`$ and every violation refinement in range vanishes by the same descent difference as on $A$. This signed law gives $`\mu[1-z_v]=-1/n`$, so it is allowed to be negative on slack.
3. On $P$ use the reversible pebbling functional of [de Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) as applied in [the simultaneous proof](../ge-synth-simultaneous/product.md). A positive monomial is assigned one if its vertex set is reachable from the empty set using at most $q$ pebbles, zero otherwise. Implication violations vanish by toggling the consequent with predecessors present. The apex is unreachable since its pyramid needs at least $n$ pebbles. Indeed at the first configuration blocking all paths the new pebble must be at a singleton. For a previously free path from that singleton, each other singleton has a path joining it when its index first enters the growing interval. Keep this other singleton as an outer endpoint until joining. Those paths require distinct earlier pebbles because the prefixes before joining are disjoint. Two on the same side have different fixed endpoints, while intersection from opposite sides would require each index to enter the interval before the other. This also excludes any reachable superset of the apex. By literal expansion every cube of width $c$ costs at most $`2^c`$.

All three laws have mass one. In their product a raw term with widths $a,b,c$ totaling at most $q$ is annihilated if charged to $B$ or $P$. If charged to $A$ its absolute value is at most

```math
2^{-n}9^a3^b2^c\le 2^{-n}9^q\le 2^{-\lfloor n/2\rfloor}.
```

Thus the raw mass premise for (3) holds on the conjunction. Project consistent copies and constant fillers as in [four.md](four.md). Then apply (3) to this **one** split formula. For any real identity of support $S$ and mass $L$ the result is

```math
S\ge (4/3)^{q/(16\cdot1682)}
\quad\text{or}\quad
L\ge 2^{\lfloor n/2\rfloor-q}.
```

The integer lower bound follows from $`L\ge S`$. The binary certificate and its unit expansion from the count component alone supply the two integer upper bounds.

## Transporting the other two proofs

**Unary Sherali–Adams.** The raw optional link has a signed bare-violation list for

```math
(n+1)-\sum_v z_v=1+\sum_v(1-z_v).
```

It uses $`O(n^2)`$ signed units. Lift the nonnegative slack to its two parity words per activity on the **representative** coordinates. Transform the left side exactly as in [four.md](four.md), including the difference corrections, so the equality holds even when copies disagree. The slack on representatives remains unchanged. This gives the claimed cost since each input term needs a bounded number of corrections of degree at most 15. If nonnegative coefficients are required on violation terms, move every negative term to the right as additional nonnegative slack. This counts each unit once. Formal complement terms cost a constant factor at this degree.

**Resolution.** A unit forcing $t$ in each enforcer takes constant work. Resolve the third and fourth enforcer clauses in [four.md](four.md) to obtain $`b\lor c`$, then use the second and first to get $`a\lor b`$ and $`t\lor a`$. Resolve the last two to $`t\lor\neg a`$. This yields $t$, then the original binary implication. Within the triangles compose implications along directed paths to get both directions between a leaf and its representative. Each path has bounded length. Replace the leaf in a copied three-clause by resolving with the appropriate implication. The width never increases.

For a padded pair resolve the two instances on the pad. For a longer split clause resolve from the first block forward on successive split variables. Every intermediate clause contains an exposed prefix of positions and at most the next split literal. This derives the lifted pyramid clauses at width at most six. For a vertex in order of increasing interval length derive the two prohibitions of false parity on its bit pair. For an internal vertex fix one of these two false patterns. Each of the 16 assignments on its two predecessor pairs either falsifies an already derived clause or, together with the fixed pattern, falsifies an input rule of the lifted pyramid. Weaken to six literals and resolve the four predecessor bits away. At the apex all four patterns are excluded, yielding the empty clause. This takes constant work per vertex. Weakening can also be eliminated by keeping subclauses and omitting an inference when a pivot is missing.

## Replay and comparisons

Run `python3 -B simultaneous.py` here. [The script](simultaneous.py) checks every inference including the enforcers, paths and split clauses on pyramids of side two, three and four. It reaches the empty clause at width six in 2,343, 6,433 and 12,777 steps including weakenings. It checks the optional raw link and the projection after regularization for $n=1,2$. For $n=1$ it expands the whole regularized unary Sherali–Adams identity, with 17,988 positive units and 17,342 slack units. These are finite checks of separate components. The unrestricted mixed bound, transports and costs are hand proofs. The Lean coverage of the packing and copy corrections is listed in [split.md](split.md) and [four.md](four.md).

* [Göös et al., v3, §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) give the simulation benchmark. [Braulov, Filmus and Smal, v1, Theorem 3.4(b,c) and Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) identify Signed and Weighted Hitting with the corresponding unary and binary systems up to polynomial cost and report qualitative strictness by Cavalar, Göös, Riazanov, Sofronova and Sokolov via personal communication. That attribution is no proof premise here. The explicit occurrence cap, constant binary degree, all-degree lower bound and simultaneous proof costs require separate justification.
* [de Rezende, Meir, Nordström and Robere, v1, Theorem 1.1](https://arxiv.org/pdf/2001.02481v1#page=4), [journal Theorem 1.2](https://jakobnordstrom.se/docs/publications/NullstellensatzSizeDegreeTrade-offs_CompCplx.pdf#page=8), give 3-CNFs with an exponential size bound through degree $`\sqrt[3]{n}`$ and a near-linear-size proof at a larger degree. Their trade-off charges monomial size under a degree bound. Our hard cost is signed integer multiplicity, even with unbounded degree and a small binary list. [Atserias, Lauria and Nordström, v1, §3](https://arxiv.org/pdf/1409.2731v1#page=8) also use three-clause splitting and restrictions in a different size comparison. Here the completion must handle **all** literal tests of the introduced variables.
* The shared index and semantic search, S2AG CS through 2026-11-10, arXiv metadata through 2026-12-25 and current primary web texts were checked under integer and unary Nullstellensatz, weighted and signed hitting, size-degree trade-offs, reversible pebbling, bounded occurrence, enforcers and three-clause restrictions. Checks included the benchmark preprint and [journal DOI](https://doi.org/10.1145/3663758), the pebbling preprint with its linked journal record, the Tovey and enforcer records, and the December hitting preprint. Some reference lists are empty in the snapshot. In particular it gives no useful later citation coverage for the December preprint. Priority and overlap remain unresolved.

The immediate review target is whether a wide mixed cube can evade the independent forced values or the projection on all copies. The degree-15 upper bound leaves open the minimum binary degree compatible with the same occurrence and unrestricted unary guarantees. These statements concern the stated proof systems and do not imply a lower bound for ordinary algorithms.
