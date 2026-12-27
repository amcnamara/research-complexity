# Checking all cuts at every length

Use the [finite criterion and notation](finite.md). The budget $h$ is an input to compilation and stays fixed as the count $k$ grows. In particular the answer for $`h=2`$ also covers the separate case $`h=1`$ by setting the parameter accordingly.

## Boundedly many words far from the surviving starts

Fix one admissible realization, a set $`X\subseteq C`$ of at most $h$ deleted named vertices, and suppose $`2k\gt h`$. Let $Z$ be the nonempty set of surviving selected roots. For survivors put $`\delta(x)=\mathop{\mathrm{dist}}_{G-X}(x,Z)`$. **Keep every original view**, including the views at deleted starts. A partial word at level $j$ consists of all the flags and all slots of depth at most $j$ in the original graph.

**Lemma.** Among survivors with $`\delta(x)\gt j`$ there are at most $`B_j`$ different partial words at level $j$, where
```math
 B_0=1,\qquad B_{j+1}=B_j\,2^{h+2B_j}.
```
The bound counts words within one graph and one cut. The labels themselves need not be shared across different realizations.

At level zero every such flag is false. Assume the bound at level $j$. For a source $x$ at distance greater than $`j+1`$, retain these data.

1. Its level-$j$ word, and its adjacency pattern to the individual members of $X$.
2. Two subsets of the level-$j$ words realized at distance greater than $j$. One records words of adjacent survivors there. The other records words of **distinct nonadjacent** survivors there.

For equal records the previous source words agree. A witness which is deleted uses the very same vertex in both tests, with the same adjacency, inequality and original target word. A surviving target at distance at most $j$ can likewise be used unchanged. Every such target is a distinct nonneighbor of both sources by the distance inequality in $`G-X`$. For the diagonal take the other source itself. Every further target can be matched by the appropriate subset of words, preserving its previous word, equality and adjacency. Thus every existential slot of depth at most $`j+1`$ has the same truth, by matching targets in both directions. Its inner quantified tests have at most one free variable and depth at most $j$. The reasoning holds simultaneously for every view and includes closed slots. Counting the records proves the bound.

Using the original single far word from [the connected case](../logic-proof-connected/decision.md#how-far-can-a-singleton-distinguish-points) would miss the first adjacency pattern. Even one deleted start can leave two types arbitrarily far away.

## Testing connectivity by bounded walks

Set $`r=d+B_d`$. For each $X$ as above require both of the following in $`J-X`$.

* Every vertex has a walk of length at most $r$ to a root in $Z$.
* Every nonempty proper subset of $Z$ has a root on each side joined by a walk of length at most $`2r+1`$.

Given coverage by the first condition, the second is equivalent to connectedness. Indeed paths between roots induce crossings by choosing a nearby root at each step, choosing the endpoints themselves there. Conversely the graph on roots linked by such walks has no nontrivial cut without an edge and so is connected. Concatenation and coverage suffice. This includes a singleton surviving root. See [the earlier proof](../logic-proof-connected/Radius.lean) at `2595f70800bd34503f604faee52d52c7a72068ef`, `Radius.cuts`.

**Why coverage is attainable.** Take any one admissible realization, allowing activity to be calculated relative to a support containing all its ordinary words. Suppose all the links used by the [path projection](finite.md#a-finite-test-with-a-deletion-budget) of this realization are available. Every mapped survivor of distance at most $d$ projects within $d$ steps of a root. In the image of this one realization there are at most $`B_d`$ other vertices that lack such a short walk. Indeed each has a representative beyond distance $d$. Equal full words of mapped vertices have identical images, since a named word uniquely identifies its point and ordinary active words are identified by construction.

For a mapped point project a path to a surviving root. Erase repetitions, keeping a path in this image. Before first reaching a vertex with a walk of length at most $d$ to a root, the path visits at most $`B_d`$ vertices, so reaching such a vertex costs at most $`B_d`$ steps. This proves coverage. It only uses paths through the image of this realization until the last short walk. In a union of supports each link vertex has a representative in *some* graph. Apply the bound separately in that graph. Each graph projects paths between all surviving roots, which are common to the whole union.

## One certificate for all large counts

For a genuine table rule $R$ as in [the parent](../logic-proof-unbounded/finite.md#letters-and-tables), let $`G_R(k)`$ assert admissible realization with exactly its expanded table and prescribed signs. A rule depends only on finite tags and order and equality among at most four positions. Restricting to any nonempty subsequence preserves the whole graph, its admissibility and all surviving lookups. Formerly ordinary points stay ordinary.

Test certificates only at lengths $`k\ge k_0=\lfloor h/2\rfloor+1`$. In particular start at two for the double deletion. Every cut then leaves at least one selected root, a common anchor even if different words come from different realizations. This omission of small lengths costs nothing for the all-count question because of restriction. The finite decision still covers them individually.

Guess a finite automaton for the support language and a positive integer $t$. As in [the hereditary row proof](../logic-proof-unbounded/rows.md) at `18edf5fefcd33bd04bb31260074106a2c962e965`, represent an entire row by one coloring of the positions with $t$ colors and one finite table. At a pair of positions the two colors, order and finite tags determine the bit for the name there. Enforce alias consistency and zero at undefined names. The coloring and table may vary between rows. Use the same support and this same restriction on permissible rows for all cuts at a given length.

**Validation.** Check the finite conditions, replacing connectedness of each residual link graph by the two walk tests. All are effective synchronous word tests as in [the original validation](../logic-proof-unbounded/certificate.md#why-validation-terminates).

* Name variables require two position marks and finite tags each, using the rule for alias equality. Ordinary words and row colorings use individual word tracks. Slots require one position, a sign and an occurrence. Feasibility chooses a single row before checking all slot witnesses. For an inactive word quantify $`h+1`$ pairwise inequivalent names and test their bits on **this row**.
* Quantify each possible cut using zero through $h$ names, excluding all aliases of removed vertices from walk endpoints and intermediates. Keep every view for legality, activity, feasibility and payments. Links have the same meaning as before removal between surviving endpoints. The bounded walks require a fixed finite number of vertex variables. Mark a subset of surviving roots by two binary position tracks, one per sign. There is no need to quantify a set of words or of arbitrary name pairs.
* Products, complement on valid tracks and projection implement the Boolean operations and quantifiers. After removing the tracks test emptiness of the unary language of bad lengths at least $`k_0`$. The bound on variables may be huge, but is computable before validation.

Success supplies admissible graphs by the finite construction and restriction. In particular actual ordinary deletions do not change the table tests. Their effects on connectivity are handled by redundant copies.

**Completeness.** Suppose $`G_R(k)`$ holds for every positive $k$. Take the union of ordinary words from all admissible realizations at each length. With empty restriction allowed this is subsequence closed and therefore regular by Higman's lemma. Use the family of these words expanded by an actual row of bits to all names, as pair data on positions. It is hereditary under keeping positions because every retained name still denotes the same point. The parent row lemma supplies some bounded coloring for each word with a row from a genuine realization. The same holds with one or two prescribed incidences, by marking the union of positions of their names, at most **four**. Fix their finite patterns and bits, close under restriction after including marks in the alphabet and apply the lemma. On words still containing all the marks this can only return a restriction retaining the prescriptions. Take the maximum bound over the finite choices including the unmarked case.

The union respects the fixed data and the two-view compatibility test. Each compressed actual row has all its witnesses available in the union. If its word is inactive in the union, it has only named neighbors in every realization, so its actual degree already supplies the entire $`h+1`$ requirement. We need not preserve a designated list of those neighbors. For unpaid requests keep one prescribed incidence, possibly zero. For a link to an active word keep one positive incidence. For a bridge through an inactive word keep the two positive incidences at once. If a word becomes active only in the union, use the active links and the common partner in the reconstruction. Therefore all projected links of every realization are available, including after every named cut. The coverage and crossing arguments apply.

In particular the proof does not extract three arbitrary position marks from a degree requirement of three. Two named endpoints may already use four positions. No compressed graph need retain all original rows at once, and no independent choices of attachments on one row can be combined without the feasibility test.

## Decision and exact sizes

Alternate the terminating finite tests for a failed $`G_R(k)`$ with enumeration and validation of certificates in increasing encoding length. Exactly one search succeeds. There are effectively finitely many rules per input sentence. The [finite Ramsey argument](../logic-proof-unbounded/cutoff.md#choosing-the-rule) applies unchanged since taking sublists leaves the entire graph intact. Explicitly, let $b$ be the maximum of $`k_0`$ and all first failing counts for negative rules. Color subsets of one through four paired positions by all table entries using exactly those positions in rank order, including aliases as bits. Successive finite Ramsey bounds give a computable $M$ ensuring $b$ homogeneous positions among $M$ pairs. One may target at least four and then restrict. If $`P(M)`$ holds, the selected rule works at $b$, hence at every length by the choice of $b$ and heredity. This proves the all-count decision and bounds the first failure when finite.

## Exact sizes

For $`n\ge1`$ define
```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil,\qquad
 K=\max(M,4q+14+\lceil\log_2(h+1)\rceil),\qquad
 N=2^{(K-1)^2}.
```
By $`2k\le2^k`$ and $`q\le2^q`$ the bounds $`u\le2^{(q+1)k}`$, $`D\le2^{(2q+4)k}`$ and $`g^s=2^{(2q+2)k}`$ give
```math
 H_h(k)\le13(h+1)2^{(4q+8)k}
 \le 2^{(4q+12+\lceil\log_2(h+1)\rceil)k}
 \lt 2^{(k-1)^2}\qquad(k\ge K).
```
The block for count $k$ starts at $`2^{(k-1)^2}`$ and ends at $`2^{k^2}-1`$. Thus at every $`n\ge N`$ the exact-size bit is yes in the unbounded case by padding, and no otherwise by failure at $M$. The compiler computes these bounds and writes a table for all positive sizes below $N$ by exact enumeration and testing all cuts, followed by the constant bit. The cost of this terminating computation, including table writing and head repositioning, is total computable by counting its steps. A unary scan advances once per symbol and stays at the terminal bit. Even charging for generating unary size by decrementing a binary counter with geometrically summable borrow costs, the deterministic multitape cost is $`C(\theta,h)+O(n+1)`$. No small compilation bound is asserted.
