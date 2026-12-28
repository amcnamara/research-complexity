# Width of the cycles needed by dissenting marks

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [profiles](reduction.md) · [regions](regions.md) · [controls](support.py) · candidate

Use girth at least seven, live degrees two and three, arbitrary isolates, positive order, and one fixed ordinary two-variable singleton sentence of quantifier rank at most five. There are two distinct conclusions.

1. **A sufficient condition for the unrestricted problem.** On one balanced witness per accepted size, bound the treewidth of a subgraph certifying just the votes *opposite* to `N-G` under edge deletions with degrees restored. The bound must be computable. A certificate need only protect these votes and may initially allow extra dissent. Even the union of all seven- and eight-cycles through dissenters suffices as a choice of certificate. This condition implies a computable width bound for exact balance on the original class.
2. **An internal theorem.** Fix a square grid to exclude as a minor. In each region above 46 vertices where at least half the vertices minus one are outside the nine [majority profiles](reduction.md#nine-strict-majorities), impose this exclusion on just the edges that can change those exceptions, as defined below. All the indicated spectra are effectively ultimately periodic in this class. No condition is imposed on the width of other regions or of the ambient graph.

The first condition is also necessary for a computable bounded-width witness theorem, by taking all edges of a bounded-width witness. It need not be necessary for ultimate periodicity. The second result permits a uniform affirmative conclusion even for unboundedly many interacting exceptions, for example in regions made by joining bounded pieces along a line. Neither condition is assumed for general graphs.

## The local deletion operation

Fix an isolate stratum and at least 47 live vertices. Use scores $+1$ for the live baseline answer `N-G` and $-1$ for dissent. Isolates have a single answer. Evaluate profiles at this fixed environment even in small pieces. In a graph $G$ with edge set $E$ and true degrees, write $`p_r(F)`$ for the profile of site $r$ when keeping just $`F\subseteq E`$. Complete each lost incidence by a separate capped port as in [the intrinsic profile lemma](regions.md#all-profiles-are-intrinsic-to-the-regions). Count only the old sites. These temporary caps specify a local test.

Let $E_r$ be the edges on seven- or eight-cycles through $r$. For every choice $F$,

```math
 p_r(F)=p_r(F\cap E_r).
```

Indeed every lateral or shared outward arrival occurs on a short cycle through $r$ in the retained graph. A nonbacktracking fourth step arriving early is a lateral step. Any part of the depth-three tree not on those cycles, if attached by a deleted edge, is replaced by paths supplying only $N$ and $G$ and still missing each full comparison. The true degrees at the points on the cycles fix all spare incidences. This is the [region argument](regions.md#all-profiles-are-intrinsic-to-the-regions) applied at just one root. It also gives equality whenever the retained short cycles through $r$ agree. In particular $E_r$ lies within the old closed radius-four ball. It is enough to inspect subsets of a constant number of edges.

## Completing ports with bounded treewidth

Suppose the graph on the old vertices with retained edges has treewidth at most $k$. There is an even number of ports, the deficit from the original degrees. Use $`M=16(3\cdot2^8-2)`$ as in [the pairing proof](regions.md#a-bounded-component-construction-at-exactly-the-old-order). If there are at least $M$ ports, complete them on these same vertices at width at most $`k+6M`$, with no new short cycle.

To see this, take a rooted binary tree decomposition. For each free port put a new leaf with its vertex in a bag attached to a bag already containing that vertex. Restore binarity by copying bags as needed. Order the port leaves from left to right. Split into consecutive even groups of size $M$, merging the final short tail with the preceding group. In each group use the old distance switch, measuring distances in the **whole** evolving graph. At a stuck step there are more than $6(3\cdot 2^8-2)$ added pairs from the current group alone, so only pairs within this group need to be switched.

Put all endpoints of a group into every bag of the minimal subtree spanning its leaves. A tree edge separates an interval of leaves from the remainder, so at most two groups cross it. At an internal node each visiting group uses at least two of the at most three incident tree edges. Thus at most three groups visit a node. The new bags grow by at most $6M$, cover the new edges and preserve connectedness for each vertex. If there are fewer than $M$ ports and simply keeping the old edges is allowed, put all endpoints in every bag and use the original graph. For realizing a partial graph as a strict majority one can instead always take $M$ disjoint copies first, even if a single copy has odd deficit. Zero deficit needs no action.

## Why protection in one direction suffices

A certificate is a set $`C\subseteq E`$ such that whenever $`C\subseteq F\subseteq E`$, every original live dissenter still dissents at $`p_r(F)`$. It can always be taken inside the union of the $E_r$ of those sites. Intersecting with that union preserves the property by locality. For the three hard profiles one may retain every lateral cycle of the site and just the two or three paths witnessing one saturation. Indeed all lateral comparisons then persist. With every third site lateral all the branches are protected. Otherwise an unprotected branch continues to supply $N$ and $G$. A proper saturated arrival still misses some third site, since a lost early branch still supplies a site and a shared arrival uses at most one per branch. A generic contact persists, possibly by a replacement path from the first lost edge.

Assume a balanced graph has a certificate of width $k$. Small live order gives a constant bound. If there are at least three isolates scoring negatively, use half isolates and positive long cycles at all large even orders. Otherwise the original live score is at most two. Call an originally positive site $r$ changeable if some intermediate $F$ as above makes it dissent. Test this in its own four-ball.

* If there are two changeable sites at distance greater than eight, choose one intermediate edge set for each. To $C$ add only its chosen edges inside the corresponding $E_r$ for each of the two sites. Their edge sets are disjoint and the two changes occur together. No old dissenter is lost. The live score is now at most $2-4=-2$. The extra edges raise width by at most $2\cdot46$, by putting both four-balls in every bag. Replicate if necessary and complete the ports. This produces a strict negative live graph of width at most $`k+92+6M`$.
* Otherwise, if there is a changeable site, all such sites are within eight of one of them. Add the full $E_r$ of each changeable site. A single old ball of radius twelve contains all the added edges. This restores all positives, and all negatives were protected. With no changeable site use $C$ directly. Completing ports now gives the original votes on the same sites at width at most

```math
 k+(3\cdot 2^{12}-2)+6M.
```

Keeping all original edges in the small-deficit case only restores the original answers.

[AllVotes.repair](Support.lean) checks the abstract dichotomy using propositional extensionality, classical choice and quotient soundness. It uses disjoint dependency sets for the first case. Otherwise every changeable site shares a dependency with one fixed site, unless there are none. With $E_r$ for the dependencies, sharing one implies distance at most eight. The locality and protection hypotheses, width estimates, live scores and passage to an actual graph are external to Lean.

In the first alternative the strict negative graph might depend on the given order. The [bounded-width calculation below](support.md#effective-calculation) tests existence of **any** strict negative live graph within the displayed smaller bound, in each fixed environment. If one exists, compute a finite example. Apply the [residue proof](reduction.md#a-strict-majority-at-the-prescribed-order), including small orders, with this fixed graph. This makes the eventual order and width bounds independent of the input. If none exists only the second alternative can apply. Hence any computable $k$ covering one certified balanced witness per accepted order suffices.

## A host condition with a complete decision

Let $`\chi(p)`$ collapse the nine majority profiles to one symbol, keeping every other profile distinct. For a live site $r$, include an edge $e$ in a subgraph $J$ if it is essential for this map at $r$ for **some** retention. In symbols there must be $`F\subseteq E_r`$ with $`e\in F`$ and

```math
 \chi(p_r(F))\ne \chi(p_r(F\setminus\{e\})).
```

Take the union over the possible sites, keeping all vertices. This definition depends only on the degree-labelled regions. It is a first-order test by finite local enumeration. The inequality tests the effect of the deletion under arbitrary preceding deletions.

Deleting any number of edges outside $J$ never changes the collapsed profile of any site. In fact the entire family of tests restricted to the essential variables is unchanged. This follows by deleting the inessential variables one at a time in an arbitrary argument of the functions. Every essential edge still has a witnessing deletion after all the inessential ones are omitted. Hence after keeping $J$ and completing ports with no new short cycles, the new essential graph is exactly $J$. Edges of a retained small region outside $J$ can also be kept without effect.

Fix an integer $`g\ge2`$. For a region of size $n$ write $t$ for the number of sites with profile outside the nine. Require the following implication **only** inside each region.

```math
 n\gt46\ \text{ and }\ n-2t\le2
 \quad\Longrightarrow\quad
 J\text{ in this region has no }g\times g\text{ grid minor}. \qquad (1)
```

This applies to the full class at every fixed per-component degree-two budget, with $g$ chosen large enough since every hard site outside $R$ in [the region estimate](regions.md#which-sites-in-a-large-region-can-dissent) is within four of degree two. At most 31 sites per degree-two vertex need be charged. More generally [the weighted budget](regions.md#the-budget-and-the-decision) bounds the size of every region triggering (1) by taking **all** exceptional sites as dissenters in its inequality. Choose $g$ with square exceeding that bound. These containments concern inputs. The earlier proofs also keep the witnesses inside their own narrower classes.

For computation impose temporarily the stronger condition excluding this grid in $J$ in **every** region above 46. Call it the restricted test. It is expressible in monadic second-order logic. Region adjacency is first-order and connectivity can be expressed by closure under that adjacency. A minor model uses pairwise disjoint nonempty connected vertex sets with the prescribed edges between them, all in one region. For each such region the width of $J$ is at most

```math
 L=20^{2a^5},\qquad a=2g^2+8g(g-1),
```

by [Robertson, Seymour and Thomas, (1.2), p. 324](https://thomas.math.gatech.edu/PAP/quickplanar.pdf#page=2) applied to the grid with $g^2$ vertices and $`2g(g-1)`$ edges. This explicit older bound suffices.

If the answers differ among the nine, the [majority pieces](reduction.md#nine-strict-majorities) and [small corrections](regions.md#small-corrections-in-every-stratum) already decide all sufficiently large orders in the stratum. Every region they use is small. For remaining small orders one can check (1) directly. As before take out the small live orders and the variable negative isolate case. Now all nine answers agree. For any graph passing the restricted test, keep all small regions intact and just $J$ on larger ones. Complete ports at width

```math
 U=\max(46,L)+6M.
```

The original regions can only split, no essential edge changes, and the restricted test still holds. Every actual vote persists. Check for a strict negative live graph passing the restricted test through width $U$. If found, use it with the same small corrections, positive fillers and direct finite check for exceptions. These witnesses satisfy (1).

Otherwise **every** region in a graph satisfying (1) has nonnegative score. Indeed any negative region would have $`n-2t\lt0`$ and hence pass the restricted test. Taking $M$ copies, keeping all edges if small and just $J$ otherwise, and completing ports yields the forbidden bounded-width negative graph. In a balanced graph the live score is at most two, so every region has score at most two as well. Then $`n-2t\le2`$ in each, so every region passes the restricted test. The replacement through width $U$ now applies to the whole graph and proves the stated decision. In particular no logical test comparing two unbounded counts **within a region** was used in the bounded-width step.

## Effective calculation

Use [PRIOR's one-witness observation](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md#precisely-how-much-replacement-is-needed). For balancing, replace the singleton predicate in the sentence by equality to a fresh root variable, renaming bound variables to avoid capture. Require a fresh unary predicate $`\mathrm{Good}`$ to agree with that formula everywhere. This expansion is unique and leaves the Gaifman graph unchanged. For the strict-negative test on a live graph alone use the fixed finite profile table in the chosen environment instead, marking dissenters by the unary predicate. The profile tests are first-order on the unexpanded graph, even without actual padding. Require positive live order in this test.

All host constraints in the bounded-width calls, including the restricted test if used, are expressible in monadic second-order logic. Apply [Adler and Harwath, STACS 2018, Lemma 13, p. 6:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol096-stacs2018/LIPIcs.STACS.2018.6/LIPIcs.STACS.2018.6.pdf#page=9) for exact histogram semilinearity and the [remark after the proof of Theorem 5, p. 6:10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol096-stacs2018/LIPIcs.STACS.2018.6/LIPIcs.STACS.2018.6.pdf#page=10) for computable spanning vectors. Lemma 16 addresses approximation. Project the radius-one histogram to order and marked count. Intersect with positive order and exact half, then project to order. In the strict-negative test use strictly more than half instead and recover a finite graph by enumeration if the result is nonempty. This completes the effective steps. No randomized graph search or multiplicity assertion is needed.

## Tests of the two conclusions

Run `python3 -B support.py`. These tests are independent of the general existence proof.

**One change versus two.** Let the negative marks be the isolates and the profiles `NP-GS` and `PQ-G`. Use the [numbered cubic tree](packing.md#finite-proof-of-the-local-step) through distance three. Add edges from 10 to 14 and 12 to 18 and give 16 and 20 a new common neighbour. Cap all remaining degree-one points, and also 12 and 18, with separate nine-cycles. This makes 95 sites. Adjoin a nine-cycle on 95 through 103. Swap the edges $`(12,18),(95,96)`$ to $`(12,95),(18,96)`$. Degrees are preserved and no new short cycle arises. The profile at zero changes from `NPQ-GS` to `NP-GS`. It is the only new negative in the module.

Use one or two such modules and two isolates in both cases. With one module adjoin three copies of $`P(17,4)`$. With two modules adjoin seven copies and a 32-cycle. Both start balanced. Every short cycle through every original negative mark persists. At order 208 the negative count changes from 104 to 105 and the **live** score from two to zero. At order 480 the count changes from 240 to 242 and the live score from two to minus two. Thus a single extra negative need not supply a strict negative live graph. The replay compares the changed and unchanged graphs to the full support recursion on 1,376 marks.

**An empty essential graph with a large grid in a single region.** For even $`m\ge6`$ take $m$ horizontal rings of length $2m$ with cyclic coordinates $i,j$. Join column $i$ in row $j$ to the same column in row $j+1$ by a two-edge path if $i+j$ is even. All horizontal vertices are cubic. A short cycle needs at least two vertical paths. Between consecutive ones there is at least one horizontal edge. Thus at most two vertical paths can occur, since three already cost nine edges. The two are between the same rows with columns of the same parity, forcing at least two horizontal steps on each side. The shortest cycles are the resulting octagons. Their edges cover the graph. Contract the vertical subdivisions and pair columns $`2i,2i+1`$ in each row to get a toroidal grid, hence an ordinary square grid minor of side $m$.

There is no lateral edge. At any site a full contact is impossible since some first or second site is cubic. A generic fourth contact exists by the order bound. Thus the profiles are `N-G` and `N-GS`. Under arbitrary retention a generic contact persists, and no new full contact is possible. Indeed every full contact would require arrivals in all branches, with its three-step prefixes retained and all the degree-two constraints on their first two layers. It would already have been full before the deletions. Hence $J$ is empty despite the large region. The replay checks orders 108, 192 and 432, including all retained cycle unions at representative sites of the first. This example tests the scope of the width assumption, irrespective of balance.

**Residual question.** In the unresolved stratum some answer on `NP-GS`, `PQ-GS` or `Q-GS` differs from the nine. One would need to control the width of a sufficient negative certificate on just one witness per accepted order, supply a bounded strict majority, or decide the remaining orders by another argument. A large minor in one witness alone cannot disprove periodicity.
