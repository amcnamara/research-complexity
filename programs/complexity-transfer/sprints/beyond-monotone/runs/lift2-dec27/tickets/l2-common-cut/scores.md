# A common comparison from approximate scores

Use the [fixed graph, singleton charge, full closures and gate model](../l2-residual/counter.md#what-one-trace-of-guard-comparisons-can-retain). In particular $`P=16v`$, logs are binary, $s$ counts each binary AND, binary OR and unary NOT once including input complements, and $k$ counts the NOTs. Arbitrary reuse, depth, constants, wires and inputs are free. In this note $p$ records the **inputs** of the NOT gates in one topological order. Compare lexicographically, or read the bits as an integer most significant first. Put $`Q=2^k`$.

Under inclusion of port words, $p$ never decreases. At the first differing bit the previous NOT outputs coincide, and the binary computation with these outputs fixed is positive. Given one word $a$, set all NOT outputs to $`1-a_i`$ in all uses. Keep each binary gate once. Starting with the resulting output, sweep from $k$ down to one, taking AND with the corresponding cut producer if $`a_i=1`$, OR if $`a_i=0`$. Prior to the first mismatch each producer is exact, and on those matching bits the operation passes its tail unchanged. The first mismatch forces the actual input bit there. Ties run the original separator. This is a monotone circuit of size at most $`(s-k)+k=s`$.

For a single positive wire substitution mapping yes inputs above rows and no inputs below columns, this comparison works exactly when

```math
 \max_{\rm no} p \ \le\ a\ \le\ \min_{\rm yes}p. \qquad (1)
```

Ignore a missing side. Thus failure for every cut supplies **one no with higher transcript than one yes**, both for that same substitution.

## Hypothesis and conclusion

Write $`Z_w`$ for the enabled set of tuples at vertex $w$. Designate **any one** tuple $`a_w`$ per vertex. All other ports are individually visible. Fix $`J\ge1`$ real scores

```math
 S_j(Z)=\sum_w s_{jw}(Z_w)
```

with arbitrary functions on local tables nondecreasing under adding the designated tuple. All choices are fixed across prefixes. On pairs of promised words reaching the same proper prefix of $p$, impose the following condition at that prefix. If all visible labels agree and the vector of scores increases weakly in every coordinate, the next bit cannot fall. Allow at most $B$ arbitrary exceptions **counted by prefix** in the entire tree. There is no restriction on the binary continuation. A different monotone function of the scores can operate at every prefix and every visible assignment. Scores are a condition on actual values, with no gates granted. The coefficients of even one nonnegative weighted sum may all be distinct, and equality of that score could identify the entire word.

Let $`r=B+1`$ and let $`H(n,d)`$ denote the [worst monotone binary size for span on a window](../l2-residual/span.md), one enable per column and at most $d$ consecutive weights. Fix $J$. For sufficiently large $v$, $`n\ge2`$ and $`d\ge1`$, the following bounds suffice, for small enough $`c\gt0`$ depending on $J$ and the expansion bound.

```math
 r n^{J+1}\log(2r n^{J+1})\le c v/\log v,\qquad
 (Q-1)d\le c v. \qquad (2)
```

Then each binary span instance and window admits a single wire substitution and cut as in (1), and $`H(n,d)\le s`$. The map is correct into the closures on the **whole cube**. The cut is required only on the window. Every window image also has the six-word coverage of [the product test](../l2-residual/span.md#six-equal-weights). The proof uses the additional minor premise there.

In particular for $`r=O(P^{1-\eta})`$, $`0\lt\eta\le1`$, choose any $`0\lt\epsilon\lt\eta/(J+1)`$, $`n=\lfloor P^\epsilon\rfloor`$. With $`Q=o(P)`$, even $`d=\min(n+1,\lfloor c v/Q\rfloor)`$ grows. This keeps the exact $`P^8`$ cap if supplied. An all-orders hypothesis gives a polynomial in $n$ at a changed exponent by choosing the first large order with the prescribed $n$ (eventually no integers are skipped). No such hypothesis is established here.

## Separate padding from data

Write $`\alpha\le1/2`$ for a fixed lower edge expansion bound. For each vertex and score form

```math
 D_{jw}=\max_{b\ne a_w}
 \left(s_{jw}(\{b,a_w\})-s_{jw}(\{b\})\right).
```

For each $j$, in sequence, reserve a pool of $`L=\lfloor c_0 v\rfloor`$ vertices. Repeatedly take a remaining vertex of maximum $`D_{jw}`$ for this pool and delete its closed neighborhood from eligibility for *all* pools and the routing below. Take $`5JL\le\alpha v/64`$ by choice of $`c_0\gt0`$. Thus the pools together are independent. At such a vertex put the maximizing singleton $b$ and designate $`a_w`$ as an optional pad. The prescribed singleton is implemented by a translation below. Write $`W_j`$ for the least selected value in pool $j$. At every remaining vertex $`D_{jw}\le W_j`$ simultaneously. One round enables one new pad in **each** pool and raises each score by at least $`W_j`$.

For clarity the [expander pruning calculation](../l2-direct/observations.md) works directly on these physical vertices. After the closed neighborhoods of total size $R$ have been excluded, keep removing sets of at most half the current graph with outgoing boundary smaller than $`\alpha/2`$ times their size in the current graph. For the union of extra removals of size $z$, original boundary is at most $`4R+\alpha z/2`$. As long as $`z\le v/2`$, expansion gives $`z\le8R/\alpha\le v/8`$. A first larger union would have size at most $`9v/16`$, boundary at least $`7\alpha v/16`$ and at most $`11\alpha v/32`$. So an induced graph of order at least $`v/2`$ and expansion at least $`\alpha/2`$ remains. Exclusion here only concerns routing. We still use the original graph and charge.

## Choose permission sites after routing

It suffices first to treat a nonconstant question with binary matrix $A$ and target $`\tau`$. Put $r$ copies on one guest as in [the prefix argument](../../reports/2026-12-27-180342-prefixes.md#pack-copies-leaving-the-padding-shared). For each copy $i$ impose $`A y_i=z_i\tau`$, with unrestricted flag $`z_i`$, and require $`\sum_i z_i=1`$ over the binary field. A coefficient can be one only with its permission. Feasibility is the OR of the copy answers, since some flag must be one and one successful copy suffices with all others zero. Retaining independent augmented rows gives at most $`n+1`$ equations per copy before splitting. Use [equality trees for occurrences and binary sums for parity](../l2-escape/projection.md#from-variable-occurrences-to-a-simple-subcubic-graph), allowing a free end for a coefficient without occurrences. This costs $`O(r n^2)`$ vertices plus edges.

Route permissions through a rearrangeable permutation network. Take the least power of two $`M\ge5rn\,n^J`$. Give each input channel a unary site allowing zero and optionally one. Attach the first $rn$ output channels to the coefficient uses, pin the other outputs to zero. Use $`O(M\log M)`$ additional vertices plus edges. Here are details ensuring that changing the programmed permutation does not move a site.

* A switch is a four-cycle alternating two inputs and two outputs, each vertex with one external wire. Choose one of the two perfect matchings. At every vertex equate the external bit and the matched bit, pinning the unmatched bit to zero. This implements straight or crossed routing by local tables.
* With two channels use one switch. At larger widths pair inputs and pair outputs, use a switch at each pair and join the two layers via two networks of half the width, each getting one line of each pair. For any desired permutation, make a bipartite multigraph on the input and output pairs with an edge for each requested connection. Its cycles are even, including a possible doubled edge. Color alternately. This sends one request at each pair through each subnetwork and induction finishes the routing. The recurrence is twice the half cost plus linear cost.
* Subdivide edges twice with equality, keeping the graph simple and subcubic. Include a disjoint spare edge and length-three path as in [the span routing](../l2-residual/span.md#route-once-with-spare-paths). Use [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) on the remaining expander. The guest size including **both vertices and edges** fits its constant times $`v/\log v`$ by (2). In a tree in each branch set use the median of its at most three incident attachments, extending the paths to this center by internally disjoint arms, possibly of length zero. This gives a subdivision. Use equality on extra relays, initially zero on spare incidences. Use the reserved components exactly as in the span routing, and zero tuples elsewhere.

From the $M$ unary centers take an independent set of at least $`M/5`$ in the original graph by greedy deletion. At such a center $w$ the incident used coordinate has unit vector $e$. Translate the local baseline zero to $`b=a_w\oplus e`$, so the optional tuple is exactly $`a_w`$. The increment $`\delta_{jw}`$ now belongs to $`[0,W_j]`$. For each $j$ split this interval into $n$ bins of equal length (break ties consistently, use just one for zero). A joint cell contains at least $rn$ centers. Choose $rn$ of them and program the permutation to the coefficient channels. Pin all unchosen permissions to zero. For certain fixed $`0\le\gamma_j\le W_j`$ every chosen increment satisfies

```math
 \gamma_j\le\delta_{jw}\le
 \min(W_j,\gamma_j+W_j/n). \qquad (3)
```

Translations at these centers and all pad vertices are simultaneous. Prescribe XOR bits on the incident **edges**, extending by zero on all unspecified edges. Independence and neighborhood deletion prevent conflicts. Translate every table by the same edge assignment restricted to its star. At a pad the pretranslation baseline is zero and the optional tuple may be anything different, since all incidences there are spare. This leaves every varying port hidden. Constancy of the visible labels holds across all choices of data and pads after programming.

## Full closures and the two-vertex test

On a yes, extend a solution through the trees, switches and relays, then translate. This is an enabled coherent row. On a no, before optional unused pads and table enlargements, the guest equations with permissions fixed are inconsistent. A linear combination gives $`0=1`$. The local sum at each vertex provides a parity constraint on its routed bits, with the same coefficient at both ends of each edge since their total vanishes. No spare coefficient is used. A translation adds an even total to the right sides. The [offset argument](../l2-residual/gap.md#the-product) realizes these local equations as a covering Bob column at the **original** singleton charge. Indeed the charge plus the demands has even sum and is the incident sum of offsets solved on a spanning tree. Pad tuples are unrestricted by these equations.

Set the all-off weight to $`4v`$ before charging any failure. This can be done by single fixed table additions away from all original guest centers, reserved vertices and pools. Relays already start with two choices and admit up to eight keeping the translated equality of their two routed coordinates. There, either both coefficients in the negative constraint occur or neither does. Unused sites start with one and admit up to eight. Thus baseline starts at most $`2v+O(v/\log v)`$, and can reach at least $`8(v-JL-O(v/\log v))`$. All choices are fixed before evaluating the transcript. In particular (3) and every pad increment are unchanged. All resulting weights are in $`[3v,6v]`$, since the extra contribution is at most $`JL+rn`$.

The six-word argument in [span.md](../l2-residual/span.md#six-equal-weights) applies verbatim after undoing the common translation. At unused vertices there is always a zero tuple, including at pads. At every singleton guest center the neighbors on the paths are relays, and every relay has another relay neighbor. A center with no routed incidence can be omitted. Thus in the negative exchange one can meet singleton prescriptions in both assignments and change the other path bits, with every nonsingleton guest vertex seeing a change. All tables have size at most eight. The extra edge gives the positive witness, the reserved path and exchange give the negative one. Reapply the same tuple permutations to each word of a product. These preserve weight and both closures by coherent translation and the offset rule. For a constant question take any fixed yes or fixed no of a nonconstant routed question of the same order (such as the first permission), and the constant cut given by its transcript. The auxiliary six-word products may depend on the whole evaluated input. Only the initial projection, with the choices below frozen, substitutes into the circuit.

## Charge inversions directly

Start with one active copy, all later copies zero and offset $`u=0`$. Earlier copies, if any, carry saved no inputs. Enable the first $u$ rounds in a fixed order. For the current matrix and window $`[\ell,h]`$ try the substitution that places $x$ on this active copy. Inversion of (1) supplies a low yes and a high no. Charge their **first** differing prefix, at which the yes takes zero and the no takes one.

* At an exceptional prefix save the high no in its copy and move to the next copy, keeping $u$. Every future image contains that no image. Thus every future transcript is at least the no transcript. A word extending this prefix with zero would be strictly lower. This prefix cannot recur as a charge.
* At any other prefix increase $u$ by one, keeping the active copy. Suppose that same prefix is charged again at offset $`u'\ge u+d`$. Compare the **earlier no** to the **later yes**. Both reach the prefix. Earlier saved copies persist. Even if the earlier active copy was later saved with a completely different no, we can ignore that saved contribution since all increments are nonnegative. In score $j$ the earlier active no exceeds the later active yes by at most
  $`(h-\ell)W_j+\ell W_j/n\le d W_j`$
  using (3), by pairing $`\ell`$ enabled positions and bounding the rest individually. The added padding supplies at least this much. All visible labels agree, so this next bit cannot fall from one to zero. Contradiction.

Offsets never fall and increase on each ordinary charge. Thus each ordinary prefix gets at most $d$ charges across **all** copies. There are at most $`Q-1`$ proper prefixes and at most $B$ exceptional charges. Choose $c$ so $`(Q-1)d\le L`$. Running out of either resource on a failure would itself violate the corresponding count, since a charge is certified *before* changing the substitution. A successful stage supplies a fixed projection, with no input-dependent choice of copy, padding or threshold. Apply (1).

## Relation to bounded exceptional prefixes

The [prior argument at 79f99408](../../reports/2026-12-27-180342-prefixes.md) compares each word with a padding chain at exactly equal observations, also handling exceptional first differences against the chain. It works for a particular choice of host constants and a rich collection of observations including bounded tests and affine ranks. The proof here instead compares the two sides across **different failed trials**. Its order hypothesis allows genuine heterogeneity even when all score ties between different assignments disappear. It costs $d$ per prefix in place of $`d-1`$, uses more room in routing, and does not cover arbitrary decoders of those ranks or overlapping tests. It works for any fixed expansion parameters with the minor premise. Nothing shows that an arbitrary circuit has such a list of scores or so few exceptions.
