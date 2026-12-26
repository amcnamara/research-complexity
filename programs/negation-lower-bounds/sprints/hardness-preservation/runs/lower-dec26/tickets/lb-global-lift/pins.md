# What unrestricted hardness must preserve under repeated vertex choices

**GLOBAL · conditional.** The [fixed-pair lower bound](loss.md) needs restrictions on what justifies a comparison. Here neither the separator at the root nor the initial separators at the other states have a design restriction. Assume one ordinary price bound $R$ for recognizing each fixed template on $n$ vertices as in [the single-move equivalence](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives). Then a hard pair must allow repeated choices of vertices preserving both anchored hardness and many possible locations of edge gains. The same positive gates can be reused through all rounds of this test.

## States and conclusion

Write $A,B$ for the ordered graph templates, $`N=\binom n2`$, $`|A|=t`$, $`|B|=t+d`$, Write $A,B$ for the ordered graph templates, $`N=\binom n2`$, $`|A|=t`$, $`|B|=t+d`$d\ge0`$, with no copy of $A$ contained in $B$. Use a partial bijection $f$ matching at most $k$ vertices of $A$ to as many vertices of $B$, $`2\le k\le n`$. To define its positive price, assign distinct physical labels to the matched pairs. A separator must accept all labellings of $A$ placing the specified vertices there and reject all labellings of $B$ doing likewise. The price does not depend on which distinct labels we chose. One fixed relabelling of the input wires changes between choices.

Fix positive integer budgets $s,H$. At price

```math
(n+1)^{3k+O(1)}(s+R+1)(H+1)^2 \qquad (20)
```

there is a positive separator at the empty state, or there is a collection of states containing the empty state with **all** the following properties.

1. Every retained state has anchored positive price greater than $s$. It preserves all edges among the paired vertices in the forward direction. The number $l$ of paired nonedges sent to edges satisfies $`l\lt d`$.
2. Forgetting pairs stays within the collection. At a state with fewer than $k$ pairs, there is a bijection of the remaining vertices such that **every** one-pair extension along it stays in the collection.
3. At any state with at most $`k-2`$ pairs, call an edge of $B$ possible if some retained extension matches it with a nonedge of $A$. The extension here just adds its missing endpoints, at least one new. Dually call a nonedge of $A$ possible if it can be matched to an edge of $B$ in this way. In either direction the number $u$ of possible positions satisfies

```math
\binom{u}{d-l}\gt H . \qquad (21)
```

These properties concern **one collection**. In particular the extensions in 3 have to survive the same tests. The player offering the bijection in 2 can answer any number of rounds of naming and forgetting, changing that bijection between rounds. An extension guaranteed in 3 need not be offered by one particular bijection in 2. This distinction is needed for the count of choices below.

## Building the gates without paying per history

Delete states in any sequential order when one of the rules below applies. Store a separator for every deleted state at each physical label assignment. Deleting a state is an operation on a finite table of proofs. No circuit must discover which states to delete. All earlier gate outputs are available for fan-out on the **same physical input**.

* Delete states of price at most $s$ using those circuits. A forward violation among pins is a direct edge test.
* At a state with no such violation the lower and upper labels on the pinned pairs determine $l$ known gains. Clear these bits by constants. The lower is unchanged. The upper now has $`t+d-l`$ edges and is still missing every lower copy. For $`l\gt d`$ use the threshold at $t$, and for $`l=d`$ use the ordinary test for $A$ on this common slice by [the omitted-bit test](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/flag.md#equal-weights).
* If a restriction of a state has been deleted, use its separator with the smaller physical assignment.
* For property 2, join each free source vertex to the free target vertices whose corresponding extensions have not been deleted. If this has no perfect matching, use [the deficient-set threshold (18)](blocks.md#local-comparison) on the unused physical vertex positions. Each required child test for position $p$ is the already stored separator with that pair assigned to $p$. Each labelling occupies all remaining positions bijectively. This suffices for the two counts, regardless of dependencies between the positions.

The last rule deals with property 3. It uses previous **anchored** replies directly. Replacing those replies by independent new computations on changed input words could multiply prices through many rounds.

### Which positions can be omitted?

Fix a state with $`l\lt d`$ and $`|f|\le k-2`$ and its physical positions. We describe the version with possible positions in $B$, collected in $U$. Put $`h=d-l`$. Write $z$ for the input with the $l$ known gains cleared. At each coordinate $i$ form a positive permission $`a_i`$ for leaving $i$ out of a proposed $t$-subset of $z$. Allow the cleared positions unconditionally. Otherwise, fix one order of the endpoints of $i$ and use the following rows and columns.

* A row is a possible assignment of the ordered physical endpoints to vertices of $A$ consistent with the pinned positions and forming a nonedge.
* A column is a possible assignment of those endpoints to vertices of $B$ consistent with the pinned positions and forming an edge.

A row and column together specify an extension, with physical labels given by $i$ and the old pins. Use

```math
a_i=[|z\setminus\{i\}|\ge t]\ \land\space
 \bigvee_{\text{rows}}\ \bigwedge_{\text{deleted columns of that row}}
 F_{\text{row,column}}. \qquad (22)
```

The inner tests are the already stored extension separators, evaluated on the original unmodified input. Empty disjunctions are false and empty conjunctions true. If both endpoints are old, a simultaneous row and column would have been one of the cleared positions.

On a lower copy the permissions are **exactly** the absent bits. On an absence use its actual row, where all the listed separators accept. On a presence the count guard fails. On an upper copy a present edge with permission must be the image of a member of $U$. Indeed the actual column would force failure in every row if every extension with this column had already been deleted. Thus the remaining ambiguity in (22) is limited by the current table. In particular $U$ is counted on the fixed template. Its physical image may vary with the labelling and neither it nor a labelling needs to be supplied to a gate.


### Sharing all the omission tests

Use the [additive labels for feasible subsets](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#identifying-a-feasible-word-using-both-signs). Here is the argument for this application. If $`M=\binom uh\le H`$, delete the state as follows. A feasible word $w$ is a $t$-subset of $z$ for which every omitted position has permission. The lower copy itself is the unique feasible word on a lower input. On an upper input any feasible word omits exactly $h$ present edges of $z$ from the image of $U$. It is a subset of this upper input, so it cannot be a copy of $A$.

Choose $`N+1`$ labellings of the edge positions by residues modulo $`q=1+M^2`$, using sums for sets of positions. For each physical image of $U$, one labelling should distinguish the sums of all its $h$-subsets. This is automatic if $`M\le1`$, including the trivial group for $`M=0`$. Otherwise independent uniform coefficients distinguish any two distinct subsets except with probability $`1/q`$, by varying just one coefficient in the difference. The union bound gives failure probability below one half for each image. Take independent repetitions and sum over at most $`2^N`$ images to fix the desired labellings.

For each labelling and residue compute a flag for existence of a feasible word of that sum. Also compute flags imposing inclusion and omission respectively of each one coordinate. Use a positive table on prefixes with chosen count from zero through $t$ and current sum modulo $q$. Start at count and sum zero. Inclusion of $i$ requires $`z_i`$, adds one to the count and adds its coefficient to the sum. Omission requires $`a_i`$ and changes neither index. Take OR of the incoming options. Each imposed choice disables the opposite transition at that step.

Use the two flags per bit as the input signs of the ordinary recognizer of $A$, propagating both signs at each gate by De Morgan's laws. Conjoin its acceptance with existence at that residue. OR over residues and AND over labellings. On a lower input each labelling has the correct signs at the sum of the unique feasible word. On an upper input use the labelling that distinguishes omitted sets. Subtraction from the sum of $z$ shows that each occupied residue has just one feasible word. Thus all occupied residues reject with exact signs, while unoccupied residues fail the existence condition. No consistency is needed on collisions at other labellings.

This uses $`O((N+1)^4(1+M^2)(R+1))`$ gates beyond (22). Indeed there are $`2N+1`$ tables per labelling, each with $`O((N+1)^2 q)`$ entries. One copy of the ordinary recognizer suffices at each residue regardless of the number of possible omitted sets. The permissions, including their count guards, use a fixed polynomial number of gates per physical assignment for the state.

For the other direction apply the rule to $`\bar B,\bar A`$ with the pinned correspondence reversed. In this direction the forward violations and number of known gains are unchanged. Use the same table of deletions and dual separators, then dualize the resulting gates back. The earlier separators occur dualized twice. Thus one can use the **original outputs** on the same input for every such reference. The ordinary price is now for recognizing the fixed template $`\bar B`$.

There are at most $`\sum_{j=0}^k n^{3j}`$ states with physical assignments, by listing triples consisting of a source, target and label. Delete until no rule applies. The stored DAG therefore gives (20) if the empty state was deleted. Otherwise undeleted states have all three properties. Choosing the deletion order, small separators and residue coefficients is nonuniform. The gate count charges each stored computation once, including all signs used for ordinary tests. There is no bound on the number of rounds of removing and naming vertices in the surviving collection.

## Consequences

Suppose the ordinary bound is polynomial with one exponent. If positive separation fails to have a polynomial bound for some fixed $C$ and $`d\le C\log_2 N`$, pass to a sequence with price greater than $`n^p`$, $`p\to\infty`$. Choose

```math
k=\lfloor p/12\rfloor,\qquad s=H=\lfloor n^{p/8}\rfloor . \qquad (23)
```

Eventually $`2\le k\le n`$ since enumerating all copies takes at most $`n!(N+1)`$ gates. Now (20) is below $`n^p`$ since its exponent in $n$ is at most $`(5/8+o(1))p`$. Hence throughout a surviving collection with at least two places free, in each direction

```math
u\gt (p/8)\log_2 n-1
```

by (21) and $`\binom uh\le2^u`$. In particular, choose either side anew and forbid any fixed multiple of $`\log n`$ positions there. A gain outside this forbidden set can still be pinned by adding at most two pairs. Every intermediate state survives by restriction. Starting empty one can do this for $`\lfloor k/2\rfloor`$ consecutive steps, increasing $l$ each time, so $`d\gt\lfloor k/2\rfloor`$. All the choices preserve price greater than $s$ for the anchored problems on **the original two templates**. The count is of positions, with no assertion about the number of distinct isomorphism types. These moves can be interleaved with forgetting pairs and using the extension bijections, subject to the stated space requirements.

As a check, suppose $A$ is $r$-regular for bounded $r$. Take $`k=3`$ and $`s=1`$. In a surviving collection every vertex of $B$ must have degree at least $r$, by offering a bijection at the empty state, pinning that vertex and offering the next bijection. In any surviving two-pair state witnessing a gain, both target endpoints must have degree at least $`r+1`$. All $r$ neighbours of either source endpoint are still free and the next bijection sends them to neighbours, in addition to the pinned gain. There are at most $`2d`$ vertices with excess degree, and their degrees sum to at most $`2d(r+1)`$. Thus $`u\le d(r+1)`$ on the target side. For logarithmic surplus one can take $`H=2^{d(r+1)}`$, contradicting (21). This recovers a polynomial case even if the maximum degree on the upper side grows. The argument for general templates stops at (21).

## Comparison and checks

Compare the [bijective pebble game](https://simons.berkeley.edu/sites/default/files/docs/6006/slides.pdf#page=11) and the [game used for programmable controls](https://github.com/amcnamara/research-complexity/blob/06c26c50381ba0599bc7937c8dc903b741bad739/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/controls.md). Here only forward adjacency must persist, and there are extra rules from anchored prices and possible gains. The [previous deletion argument](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#the-other-direction-and-repeated-edits) recurs on changed graphs. The reuse in (22) is what permits testing the same graph pair through a whole elimination table. Priority is open.

[Pins.lean](Pins.lean) checks the row and column implications in (22) and the count and containment of unpinned omissions. Both statements passed at trust zero with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [pins.py](pins.py) checks 17,496 left and 17,496 right duties on three by three tables and 59,048 cases of forced clearings and surplus through eight present positions. Use the [replay commands](incidence.md#boundary-and-checks) with these file names. The gate construction, fixed point, prices and implications for graph pairs are hand proofs.
