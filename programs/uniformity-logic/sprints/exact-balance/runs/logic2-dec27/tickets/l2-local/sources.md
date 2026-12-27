# Comparison with locality and query evaluation

[Rank and histogram proof](radius.md) · LOCAL · 27 December 2026 UTC

## The first prediction and its status

Before comparing sources I predicted that a Hanf threshold $t$ for marked radius-$`r`$ types should require at most $`V_r`$ additional units of headroom on unmarked counts, and that a doubled ball would suffice for rescoring. This was prompted by the assignment and prior knowledge of Hanf locality. It is a direct corollary of an effective normal form. It gives neither an optimal radius nor a new method of counting unary query answers on a supplied graph.

Use [Bollig and Kuske, Theorem 3.1, p. 5, v2 of 6 June 2011](https://arxiv.org/pdf/1105.5487v2#page=5) ([Journal of Applied Logic](https://doi.org/10.1016/j.jal.2012.01.002)). Apply the construction to the **sentence** with unary $F$ still in the signature. Unary relations do not change the degree bound. Its Hanf tests count one-centre types against fixed thresholds. Convert the sphere conventions to closed balls, refine to one common radius $r$ and take $t$ at least one and at least the largest threshold. When several refined types project to one coarser type, add and cap again at $t$.

For an unmarked type of multiplicity $c$, let $d$ count its centres within radius $r$ of the new mark. These centres alone acquire a visible flag. The rooted radius-$`2r`$ ball around the mark gives all their old and new radius-$`r`$ types exactly, since all paths of length at most $r$ from these centres stay in it. As $`0\le d\le\min(c,V_r)`$,

```math
 \min(t,c-d)=\min\bigl(t,\min(c,t+V_r)-d\bigr).
```

If the inner cap binds there are still at least $t$ left. Counts of types containing a visible mark start from zero and come from the local list alone. Always reset to the **unmarked** baseline before scoring a different root. Thus the prediction holds for ordinary first-order syntax even without a variable limit. The output count must still weight each successful type of mark by its exact multiplicity.

The naive substitution of $t$ for $`t+V_r`$ in this arithmetic fails already at $`d=1,c=t+1`$. A two-name example is the test that two different unmarked isolates exist, with isolation expressed by negating a neighbour quantifier using the other name. From a marked isolate, two versus three total isolates give different results, even with many disjoint edges. Before marking both isolate counts cap to two. This illustrates the subtraction error, without claiming that every choice of normal form needs the full additional volume. The isolate example already appears in the earlier degree work below.

## Moving the mark on one graph

Run `python3 -B saturation.py` in this directory with the [same pinned prerequisite](verification.md). The [control](saturation.py) compares full marked radius-one histograms capped at two against updates from the unmarked totals capped at six and the induced radius-two ball at each new mark. It traverses the vertices in both directions. The live test components are $`K_{3,3}`$, the cube and their disjoint union, each accompanied by a three-vertex path and three isolates. All 92 marked tables agreed.

Here is an actual saturation failure. Each vertex in the cubic part has an unmarked induced radius-one star before the move. Marking one of them changes four such types. In $`K_{3,3}`$ exactly two unmarked stars remain. Clipping six to five before subtracting four gives just one. All 56 moves inside the cubic parts failed with that smaller cap. This proves tightness for the indicated update of the whole capped histogram. A particular sentence may ignore this coordinate.

For the two-name test above, take eight disjoint edges with two, three or four isolates. Move the mark to each possible vertex. With two isolates, every endpoint succeeds and both isolates fail. With three or four isolates every mark succeeds. Direct evaluation, full updates and the smaller isolate cap of three give the same totals of 16, 19 and 20 respectively.

## What was available

* [Kuske and Schweikardt, v1, Theorem 3.2 and Corollary 5.3](https://arxiv.org/pdf/1703.01122v1#page=12) ([LICS 2017](https://doi.org/10.1109/LICS.2017.8005133)) give a more general effective normal form and Hanf locality for a logic with arithmetic. Replacing a flag test by equality to a fresh free parameter gives a unary query. Its truth can use the tuple neighbourhood and global counts. Arbitrary arithmetic on exact counts need not respect fixed thresholds. The argument above uses the ordinary first-order sentence case.
* [Berkholz, Keppeler and Schweikardt, v1, section 2 and Theorem 8.1](https://arxiv.org/pdf/1702.08764v1#page=15) ([ICDT 2017](https://doi.org/10.4230/LIPIcs.ICDT.2017.8), [journal version](https://doi.org/10.1145/3232056)) already allow counting answers to bounded-degree queries after linear preprocessing for a fixed query and degree. Put every vertex in an auxiliary unary domain relation to retain isolates under active-domain semantics. Use equality to a fresh parameter and restrict it to that relation. This use of a third name is external to the syntax of the input. The theorem starts with a database.
* [Berkholz, Krebs and Verbitsky, v4, Lemma 7.2 and proof](https://arxiv.org/pdf/1212.2747v4#page=23) ([journal](https://doi.org/10.1145/2732409)) use two-pebble replies on uncoloured graph kernels. Their kernel comparison alone does not account for the singleton. The rank-preserving [Gaifman normal form, Theorem 8.2](https://arxiv.org/pdf/2606.11993) concerns locality with basic local sentences. I do not infer this marked two-name radius or the prescribed-size test from it.

The proof of (1) is direct. The publications provide comparisons and the coarser normal-form route. The independent claims here rely on no conjectural class assumption.

## Reuse in this program

* The [one-root lemma](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md) and [degree review](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) give radius $`q+1`$ with capped isolates for many live vertices. Their small case can keep the full live graph. The sublinear threshold argument tolerates extra undesignated votes.
* [The separated-edge comparison](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/control.md) already distinguishes the first move and the later reserve using radii $`q-1`$ and $`q-2`$. It retains the original component. Here the second move is counted exactly when necessary. Even if the marked component is not shared, the degree data and three-vertex completion argument cover the missing reserve.
* [The earlier isolate split](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/boundary.md) proves eventual additivity separately for zero and at least three isolates. It explains why preserving designated roots on separate copies does not justify exact balance with one or two isolates.

The refinements proposed here are the all-size degree comparison, the reduced boundary data and matching worst-case path example for aggregate balance even with capped side information. These are candidates for independent checking. **Priority remains open.**

## Coverage

I searched program and historical records, two-pebble code and declarations, the academic index and semantic paper search under Hanf normal form, two-pebble comparison, locality radius, bounded-degree counting and moving singleton, then checked primary statements. The local S2AG CS snapshot is dated 10 November 2026 with citing years from 2020. The arXiv snapshot is release 316 with changes through 25 December 2026 and Crossref links from July 2026. Both directions were queried by preprint and publication identifiers for the first four author groups above. The ICDT DOI did not resolve in the local citation subset. The journal DOI did. The older reference lists were empty there, and the alternation record also had no citing items there. The local history snapshot signalled staleness. I used pinned program files for the direct comparisons. The web and forward citation searches do not exhaust later editions, corrections or results under other terminology. The theorem locators refer to the linked versions.
