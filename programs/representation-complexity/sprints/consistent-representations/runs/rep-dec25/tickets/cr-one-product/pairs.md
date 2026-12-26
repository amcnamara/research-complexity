# Removing one NOT is equivalent to stability under identifying disjoint input pairs

We can strengthen [the reduction obstruction](lift.md) in two ways. A linear additional cost in full source size suffices, nonuniformly. More importantly, the question about **one** missed column has an exact reformulation using a particularly simple operation on inputs.

Take any increasing total bit $f$ given by a binary circuit with at most one paid NOT, full binary cost $B$, free constants and wires, arbitrary reuse. As throughout, the default producer freezes every consumer of the NOT high and the default language accepts a proof exactly when its support makes the guard zero. Use [the mixed tables](../cr-common-wire/transfer.md) with width $`w\ge1`$. Let the following bounds be nonuniform with a universal polynomial in $`B+w+1`$.

* **Removal.** For every such circuit with at most one missing prime query at one AND, the same answer has a positive circuit within the bound.
* **Identification.** For every such circuit with at most one miss, identify disjoint pairs of its raw input bits, feeding the same new raw input to both members of a pair. The resulting total function has a one-NOT circuit within the bound whose **own** default proof matrices admit width within the bound. Allow arbitrarily many failed products here, or even arbitrary independent covers by all-one rectangles at each gate instead of prime tables. Full redesign is allowed.

**These statements are equivalent.** In the reverse direction it suffices to handle just the identifications in (21) below. Each member of a pair has just one outgoing wire in the constructed input circuit. The proof also applies starting with exactly one miss. When removal is available for exactly one miss, the zero-miss case is already covered by the direct table simulation. The identification conclusion only asks for small width, including the possibility of no misses.

The forward direction follows by first removing the NOT and then identifying the wires in the positive answer. With a dummy NOT of zero used as a true conjunct this has width one. For the reverse direction we give the construction, the quantitative dichotomy and the extraction. No external lower bound is needed for this equivalence.

## Before identifying the pairs

Write $x$ for the original $`n\ge1`$ input bits after dropping unused inputs. Thus $`n\le B+1`$. On a graph of maximum degree at most four with $N$ vertices and at least one edge, use [the independent raw ports](lift.md#an-encoding-on-large-vertex-sets) $`o_v,z_v`$, occupancy $`P=\bigwedge_v(o_v\lor z_v)`$ and conflict $`Q=\bigvee_{\{u,v\}\in E}o_u o_v`$. Add two banks of $n$ fresh raw bits $`a,b`$. Use exactly one copy of the entire circuit for $f$, including its guard, in

```math
M=\bigwedge_i a_i,\qquad
U_i=x_i\lor(Q b_i),\qquad
F_{\mathrm{sep}}=(PM\lor Q)\land f(U). \qquad (21)
```

This is increasing on the whole cube. The binary cost is at most $`B+6N+3n+2`$. Occupancy takes $`2N-1`$ gates, conflict at most $4N$, the bank conjunction $`n-1`$, routing $2n$ and the remaining logic three gates. Use one shared wire for $Q$. Keep the positive proof syntax at the original gates, folding the same constants as before.

**Preservation on this supplied circuit.** Take any complete proof in the new high cofactor. Erase the selector proof and collapse the chosen subproof of each $`U_i`$ to the old leaf $i$. The resulting old proof has support $S$. On the actual raw support of the new proof the logical word $U$ is **exactly** $S$.

* Every selected occurrence supplies $`x_i`$ or supplies $`b_i`$ together with a proof of $Q$.
* No other part can supply either private label for an unselected $i$. The bank used by $M$ is separate from $b$.

Thus acceptance is the old acceptance. Every old proof lifts, using the direct $`x_i`$ leaves, and every old one-hole context lifts, including when it uses a gate many times. Conversely every new context at an old gate collapses to an old one. At these gates the matrices only duplicate rows and columns. This preserves prime counts and each product test because the inside choices on each side still range independently over all old choices. At each $`U_i`$ there is only one logical row, just as at the corresponding old input. Every subproof of a new gate inside the selector or a route is interchangeable in each of its contexts, including all uses of $Q$. Give them row tables of width at most one, choosing the type at $`U_i`$ as at the old input if needed. The final AND can use columns and has a row child. In particular **no transition is lost and no new miss is introduced** in this choice. A constant high cofactor without any miss already has the previous direct upper bound.

## After identifying the pairs

Identify $`a_i=b_i`$ for every $i$, keeping the name $`a_i`$. Call the answer $`F_{\mathrm{eq}}`$. For every independent orientation, with exactly the ports $o$ in the independent set and the other ports $z$ on, fixing $a$ to all ones gives $`f(x)`$. At any conflict, setting $`x=0`$ gives $`f(a)`$. Consider any rewrite with $`B'`$ binary gates and guard $`G'`$, and use $R$ and $`\sigma`$ from [the reduction theorem](lift.md#statement) for this new function. We claim

```math
B_0(f)\le B'\qquad\text{or}\qquad
2^n R\ge (17/16)^\sigma. \qquad (22)
```

There is even one fixed check per graph edge. At each edge test $`G'`$ with just its two one-ports and the whole bank $a$ on, setting everything else to zero. If the guard is low, it remains low on varying $a$ freely below that word. The positive high cofactor $`D'`$ computes $`f(a)`$ there. This extracts a positive circuit at cost at most $`B'`$. A rewrite with no NOT gives one directly by the independent orientation.

Otherwise every word containing a conflict and the entire bank has high guard. At a fixed independent orientation, with the full bank, if the low cofactor $`A'`$ does not already compute $`f(x)`$, take a point where it misses a true answer. The new guard is low and some enabled proof of $`D'`$ has true low support, as in [the two cofactor implications](lift.md#why-even-a-new-guard-is-constrained). Without a conflict, (21) forces **every** occupied port and **all** markers $`a_i`$ to occur on this support.

For each such maximal independent orientation take the [balanced binary occurrence](lift.md#applying-the-proof-cut) and its rectangle. Further subdivide each rectangle group by the subset of $a$ appearing **inside** the chosen occurrence, at cost at most $`2^n`$. There is no need to classify markers repeated on both sides. Within a subgroup every splice retains every marker. Those missing inside must appear in its new exterior. The splice is accepted because the entries are covered by one all-one rectangle. Thus its guard is low by the default language. It must be conflict-free by the edge tests.

The cut argument now applies unchanged within each subgroup. A fixed set of at least $`\sigma`$ vertices is avoided by the whole subgroup. The uniform independent set followed by greedy extension assigns probability at most $`(16/17)^\sigma`$ to any such subgroup. This proves (22) if every orientation has a miss in $`A'`$. In fact it bounds the probability of those orientations by $`2^n R(16/17)^\sigma`$ even if there are others where $`A'`$ works. The graph is taken large enough for the balanced binary occurrence, in particular $`N\gt15`$.

## Cost and the two implications

Take the [two-path graphs](price.md#narrow-tables-can-cost-essentially-the-full-positive-size) with $`\sigma\ge N/80`$ and $`N=\Theta(B+1)`$, say $`N\ge32768(B+1)`$ for large sizes. Existence suffices for the nonuniform statements. By $`(17/16)^{16}\ge2`$ the second branch in (22) forces

```math
B'w'\ge R\ge 2^{N/1280-n}, \qquad (23)
```

where $`w'`$ bounds the rectangles per gate. Alternatively take the explicit grid of side $`4096(B+1)`$, with quadratic additional cost and $`\sigma\ge4096(B+1)/12`$. In either case if $`B'\lt B_0(f)`$, then $`B'\lt2^{n+1}`$, so $`w'`$ is exponential in $`B+1`$.

For the **identification implication**, start with a one-miss circuit for $f$. By preservation, (21) still meets the hypothesis at width at most $w$. Apply identification. If $`w\le 2^{o(B+1)}`$ along a growing family, polynomial $`B',w'`$ in $`B+w+1`$ force $`B_0(f)\le B'`$ eventually. More directly and for every $w$, the second branch of (22) already gives $`B'w'\ge 2^{n+1}`$ for the indicated graph sizes. Hence $`B_0(f)\le B'w'`$ unconditionally and the polynomial follows. The quantifier over **some** redesigned representation after identification is essential.

For the **same-function reduction** of the original question, start with any one-NOT $f$, with no tables supplied. Construct $`F_{\mathrm{eq}}`$ directly. The assumed reduction has to produce a small narrow rewrite for this very function. Equations (22)–(23) imply positive size for $f$. More precisely, if the reduction gives binary size at most a nondecreasing polynomial $p$ in full source size and even just subexponential width in that size, then $`B_0(f)\le p(C(B+1))`$ for a universal constant $C$ at all large sizes. This preserves the exponent. The converse for at most one miss is immediate using a positive answer. Thus obtaining a reduction by changing the guard would already be as strong, in nonuniform size, as removing one NOT on unrestricted increasing sources.

The two directions address different questions. Equation (21) **before** identification has the one-miss hypothesis only when we start with that hypothesis. There is no assertion that narrow width automatically survives tying.

## Extraction with high probability

Given the actual rewrite, the positive circuit can also be extracted by a randomized procedure for polynomial $`B'`$ and $`w'`$ in $`B+1`$. No table search is required. Test the edges as above. If all guard tests are high, order the vertices by a uniform random permutation. Keep each vertex earlier than all its neighbors, then extend the resulting independent set greedily to a maximal one. Output $`A'`$ at that orientation with the whole bank on.

In any fixed avoided set of size at least $`\sigma`$ one can greedily choose at least $`\sigma/17`$ vertices with disjoint closed neighborhoods. A radius-two ball has size at most $`1+4+12=17`$. Their events of being kept are independent by the relative orders on disjoint sets, and each has probability at least $`1/5`$. The probability that the resulting positive circuit is incorrect **anywhere** is therefore at most

```math
2^n B'w' (4/5)^{\sigma/17}. \qquad (24)
```

The output is always a lower bound. The error in (24) is exponentially small in $`B+1`$ for either graph size above, since $`(4/5)^4\lt1/2`$. This is randomness in constructing the circuit. On success one fixed positive circuit handles the entire input cube. It does not turn the nonuniform width promise into an algorithm for finding a rewrite.

## Quantitative comparison and checks

The same strengthening applies to [the price comparison](price.md). With the imported seed there of size $`O(K)`$ on $`n=K^{o(1)}`$ inputs, take $`N=\lceil K\rceil`$ in (21) and identify. The full length is now $`\Theta(K)`$ and the supplied binary size is linear in that length. The ports are essential by the single missing vertex test with $a$ all ones and $`f(x)=1`$. Equation (22) forces exponential width whenever $`B'\lt B_0(f)`$, since $`B_0(f)\lt2^{n+1}`$. Applying the same positive wrapper (21) to a minimum positive circuit shows that $`B_0(F_{\mathrm{eq}})\le B_0(f)+O(K)`$. Thus (20) holds with a **linear** source. Only this application needs the external size comparison.

[Lean](Pairs.lean) checks logical support recovery under separation, the two restrictions, marker necessity, preservation on a splice and the guard implication from a high edge test. [The finite test](pairs.py) uses the unequal-choice example at the end of [the transfer](../cr-common-wire/transfer.md). It checks the Boolean identifications and restrictions on all $65536$ tied words, and enumerates $729$ marker splits including repeated labels. On the displayed circuit before tying, the old product has one prime query and one failure. After tying, that gate has two prime queries and two failures. These are profiles on that syntax. The theorem explicitly allows other implementations.
