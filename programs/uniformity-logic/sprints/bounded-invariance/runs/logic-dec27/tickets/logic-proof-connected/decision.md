# Testing connectivity at every count

**Claim.** For the [two-variable syntax and connected graphs](construction.md), it is decidable whether $`\forall k\ge1\ P(k)`$. There is a computable bound on the first failing count when it exists. In particular the [exact-size tail](#an-effective-constant-tail) is computable.

## How far can a singleton distinguish points?

In a connected realization take distances $`\delta(x)`$ to the set of all $`2k`$ selected starts. Use the partial word of a vertex consisting of all flags and just the slots of quantifier depth at most $d$. Depth counts nested quantifiers including the one at the slot. All dummy bits are constant.

**Lemma.** In this one graph, all points with $`\delta(x)\gt 2d`$ have identical partial words through depth $d$, jointly across all views.

At depth zero all these flags vanish. Suppose the claim holds at depth $d$, and take any $x$ at distance greater than $`2d+2`$. All points at distance at most $`2d`$ are distinct nonneighbors of $x$. They are available as targets with the same letters and pair information for every such source. All other points have the same previous partial word as $x$, by induction. Among those points the diagonal, an adjacent target, and a distinct nonadjacent target all occur. Indeed on a shortest path from $x$ to the selected set, the first two successive vertices after $x$ have distances $`\delta(x)-1`$ and $`\delta(x)-2`$. The second cannot be adjacent to $x$. Both distances exceed $`2d`$.

Thus each candidate target of one source can be matched for any other source by a target of the same previous partial word, with equality and adjacency preserved. The previous source words agree as well. The matrix of each existential slot of depth at most $`d+1`$ uses only these data. Every quantified subformula in that matrix has depth at most $d$ and at most one free variable. This proves the claim in both directions, also for closed occurrences. In particular the full words agree beyond $`2q`$. No bound on degrees, number of roots, or diameter was used.

## A bounded test on the graph of links

Use $C,S,A,J$ from the [construction](construction.md#the-additional-test). The set of roots $Z$ is a subset of $C$ indexed by a position and a sign. Put
```math
 r=2q+1,\qquad \ell=2r+1.
```
Replace the requirement of connectedness of $J$ by two tests.

1. Every vertex of $J$ has a walk of length at most $r$ in $J$ to some element of $Z$.
2. For every nonempty proper subset of $Z$, there are roots on opposite sides with a walk of length at most $`\ell`$ in $J$ between them.

These imply connectedness. In the graph on $Z$ joining pairs that have such short walks, any component smaller than the whole would violate the cut test. Concatenate walks between roots and use the first test at the endpoints.

Conversely, in any connected graph with the first property, the second follows. Along any walk between roots on opposite sides of a cut, choose a root within distance $r$ for each vertex, choosing the endpoints themselves there. A consecutive pair of choices changes sides. Concatenate their two walks with that step to get length at most $`2r+1`$. We need the first property for a sufficiently rich support. Arbitrary guesses need not be known to satisfy it.

### Projection of a realization

Suppose $S$ contains the ordinary words of a connected realization, possibly also words from other realizations of its table. Use activity relative to this larger $S$. Suppose $J$ includes the links obtained from this realization by the [path projection](construction.md#necessity). Specifically, include positive named incidences of active vertices, every pair of named neighbors of one inactive vertex, the fixed named edges and the legal positive links on active words. An inactive vertex still has only named neighbors.

Every mapped vertex of the realization has an image within $r$ of $Z$ in $J$. For an original vertex at distance at most $r$ project a shortest path. For a farther vertex take the vertex on that path at distance exactly $`2q+1`$ from $Z$. They have identical full words by the lemma. Since the vertices are distinct, neither can be named by a singleton cell. They are ordinary of the same active word if the original vertex was mapped. So the path from distance $r$ already gives the required walk for their common image. No lifting along successively chosen incompatible rows is used.

This gives both tests if $S$ is the ordinary support of one actual connected graph with all its rows available. It also gives them when $S$ is a union over realizations and all their projected links are available. Each vertex of $J$ then occurs as an image in some realization. For a cut of $Z$ take **one** realization, project any path across the cut, and apply the preceding choice of nearby roots along the projected walk. Links can be realized simultaneously by the construction even when their rows originate in different graphs.

## All lengths of a fixed rule

Use the [parent's finite table rules](../logic-proof-unbounded/finite.md#letters-and-tables) at `18edf5fefcd33bd04bb31260074106a2c962e965`. An entry depends only on lookup kind, finite signs and letters, and the order and equality pattern of at most four positions. For a rule $R$ write $`G_R(k)`$ when some finite connected realization has exactly its expanded table at count $k$ with the prescribed signs. Keeping any nonempty subsequence of positions preserves the graph and all surviving entries, even though some names may disappear. In particular $`G_R`$ is downward closed.

A certificate consists of a finite automaton for ordinary words $S$ and a positive integer $t$. Use $`S_k=S\cap\Sigma^k`$ as support at length $k$. Restrict every row choice in [the additional test](construction.md#the-additional-test) to a decoder of the following form. Color the positions with $t$ colors. For each ordered pair of positions $`i,j`$, the colors at $i,j$ and their order determine by a finite table the whole vector of incidence bits for names there, indexed by the two signs and two letters. Use zero for undefined entries and enforce aliases. The table and coloring can change from row to row. Require steps 1 through 3, define links by step 4 using these rows, and require both bounded tests above, at **every** positive length.

**Decidable validation.** The [parent automata argument](../logic-proof-unbounded/certificate.md#why-validation-terminates) works with the following additions. All tracks are finite-alphabet words read synchronously. A position is a single mark, a view adds a sign, a name takes two positions and finite tags, and an ordinary word takes one track checked by the guessed automaton. The rule gives name equality and all fixed lookups by finite order tests. Check the capped multiplicities on names and two copies of each supported word by whether zero, one or two distinct occurrences exist. Legality quantifies over positions with finitely many signs and slots. Feasibility first chooses one finite table and one color track for all the incidences of a row, then permits separate targets for its true slots.

* Activity just asks for another supported track, possibly equal, with a legal positive bit. For inactivity the extra attachment condition existentially tests a name on the same row.
* For a link through an inactive word, choose that word and **one** feasible row, then test both positive incidences on it. Every link of $J$ is now a finite track test. A walk of bounded length uses a bounded list of such tests, with intermediate vertices represented by names or active words. Allowing shorter walks includes length zero.
* For cuts use two arbitrary binary tracks, one per sign. Each specifies membership of the corresponding roots. This covers all subsets of the roots since each selected start has exactly one flag. Require nontrivial cuts to have the crossing in test 2. No arbitrary subset of the named pairs or of the exponentially many words has to be quantified.

Products, projection and complement on valid tracks implement Boolean operations and quantifiers. After projection, the existence of a bad positive length is emptiness testing on a unary finite automaton. Thus each candidate can be checked effectively. Passing proves $`G_R(k)`$ for all $k$ by the cut argument and the connected construction.

**Existence of a certificate.** Suppose $`G_R(k)`$ for every positive $k$. Take all ordinary words at each length over all connected realizations of the rule. This language, allowing the empty restriction, is closed under subsequence. An ordinary point stays ordinary when positions are removed. The language is regular by Higman's lemma. Take the family of such words expanded by the vector of actual incidences to names at each ordered pair of positions. This too is hereditary with the induced pair data because the whole connected graph is kept and each remaining name denotes the same point.

Apply the [hereditary row lemma](../logic-proof-unbounded/rows.md) to this family. We need its marked version with **two** prescribed incidences. For each one choose a name. Mark the union of their positions with distinct marks, at most four, fixing the order, repetitions, finite tags and required bits. Each such family is closed under restrictions keeping the marks. As in the parent, freely close it under all induced restrictions after adding the marks to the letters. A restriction still carrying every mark must come from retaining all prescribed positions. Thus applying the lemma gives a compressed actual row respecting both prescriptions, for the exact word and positions in question. Take the maximum bound over the finitely many patterns with zero, one or two incidences. The lemma uses a finite forbidden basis on the word projection and Ramsey selection on repeated blocks in the gaps. It needs neither a computable basis for this family nor arbitrary pair data to be well-quasi-ordered.

The union support meets the count and pair conditions by [two-view compatibility](construction.md#necessity). A compressed actual row for a supported word has its witnesses in the union and respects the fixed named data. If the word is inactive for the union then all its actual neighbors in any realization are named, so its row contains a one. Every unpaid named request can preserve the bit of its actual ordinary witness by one prescription. For links from any realization use one prescription at an active word or two at the **same** inactive word. Each resulting row has its own witnesses in the union. Consequently every projected link required in the radius proof is present. Both bounded tests follow.

Activity can increase when passing to the union. In that event use the word itself as a vertex of $J$ and preserve a single incidence at a time. The construction connects the copies through their positive partner, even if the partner came from another realization. This is why activity in the projection was defined relative to the union from the start.

### Two kinds of deletion

Position deletion preserves the actual graph and all retained lookups. A newly ordinary point can join the new support. We need no claim that a particular chosen decoder or a particular walk survives every restriction unchanged.

For iterative removal of words, start with any superset of the certified support, keeping the table and names fixed. Each certified word retains its feasible row and all ordinary targets as long as that support remains present. Its attachment requirement can only relax with additional partners. Induction protects those words through arbitrarily many rounds of deleting words without feasible rows. Unpaid named requests retain their dedicated choices. In any intermediate superset, a certified active word remains active. If an inactive bridge word becomes active, its two incidences give a two-step walk via that word instead of the direct link. Thus connectivity between the certified vertices survives as well. Short walk bounds and coverage of **every** vertex are required on the proposed support itself. There is no instruction to discard extra words merely because the bounded tests fail on a larger set.

## Deciding the sentence

For each rule alternate tests of $`G_R(1),G_R(2),\ldots`$ by finite connected graph enumeration through $`H(k)`$, with enumeration and validation of certificates in increasing encoding length. Each individual test terminates. A failing count or a valid certificate exists by the preceding proof, and the other is then impossible. In particular this argument does not presuppose an algorithm to compute a forbidden basis or a color bound for an unknown family.

There are finitely many rules for the input sentence. Let $b$ be the maximum of one and the first failing counts of all negative rules. If a rule is genuinely realized at $b$ it works at every positive length by the downward closure and the decision just proved. Apply [the parent's finite Ramsey selection](../logic-proof-unbounded/cutoff.md#choosing-the-rule) to obtain a computable $`B\ge1`$ such that from $B$ pairs we can select $b$ with an actual homogeneous table. In detail, color subsets of sizes one through four by all the entries using exactly those positions in rank order, including aliases as equality bits. The finite color bounds depend only on the syntax. Successive finite Ramsey numbers for a final set of size $`\max(b,4)`$ suffice and can even be bounded by exhaustive finite coloring tests. Retain $b$ positions and every vertex. The graph remains connected and has the selected rule on those positions. Thus
```math
 P(B)\quad\Longleftrightarrow\quad
 \exists R\ \forall k\ge1\ G_R(k)\quad\Longleftrightarrow\quad
 \forall k\ge1\ P(k).
```
If the decision is negative then $B$ bounds the first failure, which can be found by finite search. This is an effective termination result without a small compilation bound.

## An effective constant tail

For positive $n$ put
```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil,\qquad
 K=\max(B,4q+14),\qquad N=2^{(K-1)^2}.
```
The block of a positive count $k$ consists exactly of sizes from $`2^{(k-1)^2}`$ through $`2^{k^2}-1`$. From $`2k\le2^k`$, $`q\le2^q`$ and $`g=2^{q+1}`$ we obtain
```math
 u\le 2^{(q+1)k},\qquad D\le 2^{(2q+4)k},\qquad
 g^s=2^{(2q+2)k}.
```
Expanding [the size bound](construction.md#sufficiency-and-sizes) gives
```math
 H(k)=D+uD+D^2+9u g^s+Dg^s
 \le 13\cdot2^{(4q+8)k}\le 2^{(4q+12)k}.
```
For $`k\ge K`$ we have $`(4q+12)k\lt(k-1)^2`$. Hence $`n\ge N`$ guarantees $`n\ge H(k(n))`$. In the unbounded case $`U(k)`$ holds at every count, giving yes by padding. In the bounded case $`P(B)`$ is false and $`k(n)\ge B`$, giving no. Thus for all $`n\ge N`$ the exact-size answer $`W(n,k(n))`$ equals the decision bit.

A deterministic compiler takes the sentence, performs all of the searches and bound computations, and writes the bit for each positive $`n\lt N`$ by exact graph enumeration followed by the constant tail bit. It can use integer powers and comparisons for the thresholds. This includes constructing candidate graphs, testing connectivity, and evaluating all starts. The compiler halts on each sentence, so a total computable startup cost $`C(\theta)`$ is given, for instance, by counting its actual steps including writing the table and returning its head to the start. Then scan a unary input once with a separate tape for the table, remaining on the marked last bit. Even charging for writing the unary size from scratch, the total is $`C(\theta)+O(n+1)`$ on a multitape machine. A binary counter can generate the unary string by decrements with total linear bit motion, since the lengths of borrow chains sum geometrically. No size-independent work is supplied as advice.

## Formal scope

[Radius.lean](Radius.lean) uses the pinned Lean toolchain with `Std`. `Radius.far` proves the simultaneous word collapse. `Radius.project` compresses walks to roots across omitted vertices. `Radius.radius` combines these to prove the bound for every kept vertex of one realization in the common graph of links. `Radius.cuts` proves the equivalence between the cut test and connectivity given coverage. All four print only `propext`, `Classical.choice`, `Quot.sound`.

The abstract distance function is assumed to have the edge inequality and a descending neighbor at positive levels. The input is loopless. Partial labels must agree off level zero initially and progress by the previous label and the set of realizable existential tests of the two labels, equality and adjacency. The kept set and projection must respect equal full words, preserve roots and edges and admit the simultaneous bridge across each omitted vertex. These hypotheses follow by the semantic and projection arguments above. Their instantiation, the uniform row and language argument, compilation and size calculations remain hand proofs. The [separate connectivity proof](Wiring.lean) checks the lift from links to the assembly under the stated incidence assumptions.
