# A single missed product and identification of disjoint pairs

**Confirmed for the equivalence only.** For the sources in [the statement](../../../../SPRINT.md#opening-independent-review), a universal polynomial bound on positive size is equivalent to a universal polynomial bound on both size and the individual rectangle covers after simultaneous pair identification. Neither bound follows by itself. The [reuse obligation](../../../../../../OBLIGATIONS.md) stays open.

This CHECK links to `sn-pairs` for routing. I reviewed [the historical proof through (23)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#L5-L64) at `89c7b5c21b038e656f417e72c55e2bb2dc55deec`. The verdict does not cover new work on that ticket, extraction algorithm (24), the imported size comparison or priority. Before the freeze I had seen only instructions, the statement and general definitions. I challenged the loss of proof identities under redesign and the independence of two uses of a shared gate. After disclosure I also checked the count with a different graph encoding.

## What the source must preserve

The model is nonuniform and exact on the full cube, with one increasing output, arbitrary depth and reuse, and at most one NOT. Count all $B$ binary gates, including the guard. Inputs, constants and wires are free. Charging the NOT separately would add at most one. The [table definitions](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#L73-L95) use actual proof contexts and all occurrences at a physical gate. The [counting convention](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md#L1-L5) charges each failed prime parent column once at a column AND with two column children. One table type serves all consumers, row gates require row children, and chosen prime counts are bounded by $`w\ge1`$. The hypothesis allows zero or one miss.

**From removal to identification.** Rewire the positive answer on the requested pairs. This costs no gates, even for unused inputs. With guard zero every entry at every gate is one, so a single rectangle suffices when both dimensions are nonempty. Empty matrices take none. This also handles outputs that are wires or constants.

**Input to the reverse implication.** Discard unreachable inputs. If the answer is constant use the free output. Otherwise $`1\le n\le B+1`$ raw inputs remain. In the connected output cone the number of incoming wires is twice the binary count plus the unary count, at least the number of nodes minus one. Unary gates thus do not raise the leaf bound.

Use two fresh banks $a,b$ of length $n$, and positive tests $P,Q$ on ports disjoint from the original inputs and both banks. Here $P$ tests occupancy and $Q$ detects a conflict. Keep one copy of the entire source, including all uses of its guard, in the following circuit from (21).

```math
M=\bigwedge_i a_i,\qquad U_i=x_i\lor(Q\land b_i),\qquad
F_{\mathrm{sep}}=((P\land M)\lor Q)\land f(U).
```

This is increasing. For the pinned simple graph with $N$ vertices and maximum degree four, $P$ requires at least one of the ports $`o_v,z_v`$ at each vertex. A conflict means adjacent one-ports. The two tests cost at most $`2N-1`$ and $4N$ gates respectively. The remaining additions cost $`n-1+2n+3`$. This fits $`B+6N+3n+2`$ with one shared $Q$.

In any complete high-cofactor proof collapse each route to its old input and forget the selector. At the new raw support the word $U$ equals the old proof support. Each selected route supplies its bit, and neither $`x_i`$ nor $`b_i`$ can occur elsewhere for an unselected index. This equality holds even if other occurrences make $Q$ true. It recovers the old guard value exactly.

At every old internal gate both projection maps, on subproofs and on contexts, are onto. Lift by choosing direct inputs elsewhere and any selector proof. An old AND projects its two subproofs independently, including when the wires coincide. These facts preserve inclusion and equality of actual columns, primality and coverage by prime products in both directions. The same argument after transposition preserves prime rows. [Reindex.lean](Reindex.lean) proves these statements about surjections. Its prime witness is a point outside the union of all strictly smaller columns, equivalent to the stated definition. Equal rows or columns can also be restored before any rectangle splice by taking inverse images of the rectangle sides.

Choose rows at all new selector and routing nodes. Each has at most one nonempty row because replacing a proof there does not change the collapsed proof. This includes all uses of $Q$ and all routes supplying an old input. At a former input the column count is also at most one. Using rows there can only remove a product test. Keep the old internal choices and choose columns at the final AND, which has one context and a row child. Dead or proofless gates have no nonempty primes. This gives the same width bound without new misses. No positive simulation theorem for zero misses is needed.

## Why a new guard cannot evade the count

Make just one application of the identification hypothesis to the $n$ disjoint pairs $`(a_i,b_i)`$, writing $a$ for the new bank. Let $F$ be the tied answer. Fix **any** proposed exact rewrite with $`B'`$ binary gates, guard $`G'`$ and positive cofactors $`A',D'`$ at NOT output zero and one. Use zero as a dummy guard. Then $`A'\le F\le D'`$, with equality on the left at high guard and on the right at low guard. In the positive DAG for the high cofactor, accept exactly the proofs on whose raw supports the new guard vanishes. Let $R$ sum the minimum rectangle cover counts over the physical binary gates of $`D'`$. Thus $`R\le B'w'`$ for a per-matrix bound $`w'\ge1`$.

1. With $`x=0`$, any fixed conflicting ports and the full bank, a low guard remains low for every smaller bank. There $`U=a`$, so the restricted $`D'`$ computes $`f(a)`$. Otherwise the guard is high whenever a conflict and the entire bank are present. Testing just the two ports witnessing each conflict suffices by monotonicity.
2. Fix a conflict-free occupied orientation and the full bank. Then $`F=f(x)`$. If $`A'`$ is correct there for all $x$, that restriction works. Otherwise it misses a true point. Its guard is low and $`D'`$ has an enabled proof. The raw support is coordinatewise at most that point, still low, and still enables that proof. The answer is true on the support. No conflict can occur, so every vertex and every marker must appear. This argument uses only the **new** proof syntax.

Either successful restriction gives positive size $`B_0(f)\le B'`$. In the remaining case choose one such proof per orientation. All-one rectangles in the rewrite's own matrices permit both crossed fillings at a common physical gate. The default language forces low guard on every such splice. Soundness alone would lose this step.

### Audit of the pinned count

For the original graph use maximal independent sets, with exactly one port per vertex. The [proof cut](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/lift.md#L94-L106) weights each occurrence by the size of the closed neighborhood of its inside one-ports. Maximality gives root weight $N$, leaves have weight at most five, selected ORs preserve weight and ANDs are subadditive even with repetitions. Descending to a heavier child until first reaching weight at most $`2N/3`$ gives weight above $`N/3`$ and a binary occurrence for $`N\gt15`$.

Assign its incidence to a covering rectangle. Within each rectangle group by the **set** of inside markers. Any marker absent inside must occur in both exteriors. Thus each splice retains every marker, including repeated ones. Thus neither splice has a conflict. For a group, let $`U_*,W_*`$ be the unions of inside and outside one-port vertices. There is no edge from $`U_*`$ to $`W_*`$, even if the sets overlap.

For one member let $L$ be the inside one-ports. Every edge $uv$ leaving the balanced closed neighborhood of $L$, with $u$ inside, meets the complement of $`U_*\cup W_*`$. Indeed $u$ cannot itself be in $L$, so it neighbors $L$ and cannot be in $`W_*`$. If $`u\in U_*`$ then $`v\notin W_*`$. Maximality of that member now forces $v$ to neighbor its outside one-ports, so $`v\notin U_*`$ either. Hence every member avoids a fixed set of size at least the minimum balanced crossing vertex cover $`\sigma`$.

Sample a uniform independent set and extend greedily. Conditioning the initial set to avoid earlier vertices just deletes them. Removing all neighbors of the next vertex and adding it maps sets missing it into sets containing it with at most $`2^4`$ preimages. Extension can only decrease avoidance. Summing over groups gives the second branch of (22).

```math
1\le 2^n R(16/17)^\sigma .
```

The square grid of side $`m=4096(B+1)`$ suffices for every size. Any balanced cut has at least $`m/3`$ crossing edges. Either that many rows are mixed, or a full and an empty row force all columns to be mixed. Thus $`\sigma\ge m/12`$. Since $`(17/16)^{16}\ge2`$,

```math
B'w'\ge R\ge 2^{m/192-n}\ge 2^{n+1}\gt B_0(f).
```

The last inequality follows by recursively joining ordered cofactors with at most two gates per internal node. The optional [two-path estimate](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md#L28) also checks out for sufficiently large $N$. The union bound after squaring the low-transition probability works since the binary entropy difference $`H_2(1/3)-H_2(1/20)`$ exceeds $`1/2`$, equivalently $`3^{60}19^{57}\gt 2^{70}20^{60}`$. The simple union keeps the crossings of either path, giving $`\sigma\ge N/80`$ and (23). The grid avoids any small-size qualification.

In both branches $`B_0(f)\le B'w'`$. The grid makes the new source size at most quadratic in $`B+1`$ and preserves $w$. A single nondecreasing polynomial majorant for both costs in the identification hypothesis, evaluated at this enlarged parameter and squared, is still a fixed polynomial in $`B+w+1`$. This works even for extremely large $w$. No iteration over pairs or compilation of arbitrary child rectangles occurs.

## Independent check with edge labels

I kept the two banks and changed the ports and count. Use a square grid of side $`m=12(B+1)`$. Write $E$ for its edge set. At each vertex give one raw bit to each labeling of its incident edges by bits, at most sixteen choices. Require a selected label at each vertex for $P$. For each edge OR the ports at either endpoint reporting zero, do the same for one and AND the two results. Their OR over edges is $Q$. This includes disagreements at a single vertex. Both tests together cost $`O(m^2)`$. The separated proof argument and both restrictions above apply unchanged.

Each of the $`2^{|E|}`$ edge words yields an occupied conflict-free orientation with just its prescribed label on at every vertex. In the no-extraction case the chosen proof uses every such label. Weight by the number of distinct vertices exposed. The same descent selects a binary occurrence with a balanced inside vertex set. Select one rectangle as before.

In a rectangle take one reference incidence for each inclusion-maximal inside marker set. Assign each member to a reference containing all its inside markers. Write $`K_n=\binom{n}{\lfloor n/2\rfloor}`$. There are at most $`K_n`$ references because each maximal set of size $j$ is the initial set of a random permutation with probability $`1/\binom{n}{j}`$, and these events are disjoint.

Splice the **reference inside** with the member's exterior. Any marker outside the reference set is absent from the member's inside and must appear in its exterior. The bank is full. Acceptance forces low guard, hence no conflict. The splice is true on its support, so it must occupy every vertex. At an edge leaving the reference inside, its far endpoint must therefore come from the member's exterior. Its bit must equal the reference bit at the near endpoint. This fixes every crossing edge of the reference for the entire group, regardless of the members' own cuts and repeated labels. Thus

```math
2^{|E|}\le R K_n\,2^{|E|-m/3},
\qquad R\ge 2^{m/3}/K_n\ge 2^{n+1}.
```

This directly counts independent bits. It uses neither maximal independent sets nor a probability bound on avoiding vertices.

### What goes wrong without marker control

Here is an exact redesign where one rectangle needs $`K_n`$ groups if each reference must splice conflict-free with every assigned exterior. Take even $n$, $`f(x)=\bigvee_i x_i`$ and let $F$ be the tied function just constructed, with a positive implementation. Put $`G'=Q\land M`$ and use the continuation

```math
H'(z)=(Q\land f(U))\lor \big(z\land(F\lor Z)\big).
```

Cut the grid vertically in half. Choose $n$ crossing edges. For each half-size subset $S$ of these edges take the left labels of the edge word that is one exactly on $S$, together with markers in $S$. OR the corresponding monomials to obtain $L$. On the right form $J$ using subsets $T$ of the same size and the markers **outside** $T$. Take $`Z=x_1\land(L\land J)`$. Both ORs have polynomial DAGs. Factor out the fixed labels and use a prefix count of chosen boundary positions, adjoining the label and any required marker for each of the two choices.

Every diagonal choice occupies all vertices with the bank full. For $`S\ne T`$ a mismatch creates a conflict and a position in $`T\setminus S`$ loses its marker. All choices make $F$ true because $`x_1=1`$ on the support. Thus $`Z\le F`$ by monotonicity and the rewrite is exact, including where the guard is high. In the high cofactor all these pairs occupy a single all-one rectangle at the balanced gate $L$ because the new guard is low on their supports. Choose the branch through $Z$ and break the tie at its inner AND toward $L$. The diagonal incidences represent $`K_n`$ orientations, yet crossing any two distinct ones gives a conflict. This proves sharpness **for this grouping step on a specified rectangle**. It gives no lower bound on the optimum after redesign.

## Adverse tests and replay

[check.py](check.py) counts proofs by ordered indices and computes the actual prime columns. It uses no existing table compiler. For a four-input OR $L$, read $`V=L\land L`$ and use $`G=x_1x_2\lor x_3x_4`$ with output $`V\land(\neg G\lor G)`$. Keep the displayed syntax. Substitute one only for the NOT output. Each of the four prime columns at $L$ omits a different choice. Every prime product hits a forbidden pair. Independent choices give twelve accepted pairs at $V$, while synchronizing the two reads keeps only the four diagonal pairs.

| All-column choice | Maximum width | Uncovered pairs per failed prime column at the shared product |
|---|---:|---:|
| Original | 4 | 12 |
| Separate banks, graph with one edge | 4 | 48 |
| Tie the second pair | 8 | 5 and 20 |
| Tie all four | 8 | 12 and 48 |

A selector proof can contain both one-ports and every $a$ marker while $V$ uses only $`x_1`$ twice. Tying just the second pair makes $`U_2`$ true on that support and the guard rejects it. The table changes concern that syntax. With all pairs tied, the script checks all 4,096 words against a positive rewrite and a rewrite using guard $Q$. It also checks a dead branch and zero and one leaves under a dummy guard.

The script tests the marker example at $`n=8`$ on the grid boundary and on a matching. On a matching choose the left one-port exactly on $S$ and the right one-port outside $T$, occupying the other vertices with zero-ports. The two examples have the same 70 diagonal entries and 4,830 accepted off-diagonal conflicts. On the two-by-two grid the script tests all edge words and balanced splits allowing overlap. Without enforcing occupancy, 10,368 ordered cases pass both conflict checks and agree on crossing edges. Checking one direction for conflicts alone leaves 1,536 disagreements. Requiring occupancy in that direction gives 8,832 passing cases, all agreeing.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs
python3 -B "$d/check.py"
for f in Reindex.lean Splice.lean
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f") || exit 1
done
```

The seven new `#print axioms` checks report no axioms in Lean 4.19.0. Besides the table lemmas, `fixed_edge` checks two-way agreement. [Splice.lean](Splice.lean) checks the directed argument, exact redesign with a decidable conflict bit and the off-diagonal implication. I replayed [Pairs.lean](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/Pairs.lean) and [Lift.lean](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/Lift.lean) from the pin at the same settings. Their axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The passage from circuit syntax to the premises, balancing, counting, gate budgets and polynomial composition remain hand proofs.

## Prior work and next decision

[Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) give the prime bottom-up residuals. [Bova et al., v3, Lemma 3 and Corollary 2](https://arxiv.org/pdf/1411.1995v3#page=8) use forced cover vertices for decomposable circuits and the corresponding counting bound. The [earlier proof cut](https://github.com/amcnamara/research-complexity/blob/e84b7f233eb5c8a06067605e922d981b98f71bc9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/cut.md) allows repeated raw labels. The pinned pair argument additionally forces a redesigned guard high on conflicts with the whole bank. The [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone answer, and [Kardeş, §§5–6](https://arxiv.org/pdf/2612.00464v1#page=14) addresses other negation budgets. No external lower bound enters this equivalence.

I compared the program index, lexical and available semantic hits, and sampled references and citations for the first two papers including the [conference identifier for Carme et al.](https://doi.org/10.1007/3-540-45007-6_13). Coverage includes S2AG CS v2 dated 2026-11-10, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Some vectors were stale and the local citation records lacked outgoing references. Priority remains open.

The missing step is a bound for **some** rewrite on every simultaneous identification, or a counterexample against **all** rewrites. Iterating a single-pair estimate with growing degree would leave that step open, as would showing failure for one supplied guard.
