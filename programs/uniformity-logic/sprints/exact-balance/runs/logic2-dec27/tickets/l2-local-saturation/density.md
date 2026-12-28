# A bounded progression or many adverse marks in large clusters

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [formal arithmetic](Density.lean) · candidate

Fix any Boolean combination in this ticket on **unrestricted** finite simple subcubic graphs. Let $S$ be the positive orders admitting an exact-half witness. The following test concerns every such witness individually. Compare the progression alternative of [WIDTH on short faces](https://github.com/amcnamara/research-complexity/blob/7030f2e6e3b5bf5a38f6c882c8b50625183f56e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-plain/proof.md). The counted sites here depend on the formula, the sign of the vote change, and the actual fourth-layer successes. They can all occur in an easy family.

If the formula is nonconstant on the four [common cases](boundary.md#two-ordinary-theories) in some isolate stratum, all even orders from 22,000 work and the progression conclusion below holds directly there. Otherwise orient the scores separately at each stratum so that their common answer scores $+1$. Evaluate at the given stratum with at least 23 live vertices, using external padding when necessary. Let $D$ be [the defect set](clusters.md), consisting of leaves, points on triangles or five-cycles, and degree-two points on squares.

Call a live mark **adverse** if all of the following hold.

1. It has a fourth-layer witness but no leaf as a fourth-layer witness.
2. Its actual score is $-1$ and would be $+1$ on changing just the bit to zero.
3. It is at distance at most two from $D$ and has no cubic twin.

Take the computable radius $R$ of [the metric estimate](clusters.md#why-the-block-enlargements-stay-bounded). Join two adverse marks at old distance at most $R$. Fix any integer $`K\ge0`$. Let $u$ count the adverse marks in connected components of **this auxiliary graph** of order greater than $K$. When the four-case test already gives the progression take $u=0$.

**Conclusions.** There is a computable $C$ depending on the formula and $K$ such that every balanced input at order $n$ gives

```math
 n\le C(u+1)
 \qquad\text{or}\qquad
 \exists p\in\{1,\ldots,C\}\quad
 \forall j\in\mathbb N,\quad n+jp\in S .
```

Moreover **in all cases** there is a balanced graph at that very order with component orders at most $`C(u+1)`$. This second assertion does not follow just from the progression.

Thus a computable bound on $u$ on one witness per accepted size suffices for effective ultimate periodicity. A sublinear bound on that choice forces ultimate periodicity, without an effective threshold from this inference alone. Indeed only finitely many step and residue pairs are possible. For each pair with a ray take its least starting point. These rays cover the accepted tail when the first alternative cannot hold there. Conversely, for spectra with only finitely many pairs at each fixed positive difference, every sufficiently large balanced witness has linearly many adverse marks in clusters larger than $K$, for **each fixed** $K$. For a nonperiodic spectrum this is forced at infinitely many orders, since otherwise the bounded progressions cover the tail. No one cluster is asserted to have linear size.

## Keeping ordinary votes at all defects

We need a refinement of [the cluster argument](clusters.md). Contract the same disjoint unions of cubic twin stars in an arbitrary graph, simplify and follow by the reviewed rank-four projection. This preserves **all** required rank-four comparisons even before fixing any additional walks at $D$.

In fact any disjoint connected patches with at most three exits per patch and at least two internal neighbours per patch vertex work for this statement. The simple quotient is subcubic. Returns through five and saturated contacts follow exactly as in [the endpoint argument](boundary.md#a-bounded-quotient-handling-identical-neighbourhoods). For a saturated endpoint in a patch, some last incidence contracts. A singleton endpoint still uses every adjacent quotient vertex if at distance three. It remains to check the [spare covering pair](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#what-must-cancel). This check must allow leaves and edges in the second layer.

At root $r$ let $A,B$ be the first two layers and $`A^+`$ the nonleaves of $A$. Let $P$ be the members of $B$ with a neighbour outside $A$ and missing some of $`A^+`$. Suppose two disconnected sources $`b,b'`$ exhaust $P$ at a cubic terminal $z$ in the third layer. Choose parents $`a,a'`$ in $A$. As before only a simple six-cycle

```math
 r,a,b,z,b',a',r
```

avoiding all patches needs checking. In particular these six vertices are singletons. If the possible third neighbour $h$ of $r$ lies in a patch, it has two internal neighbours in that patch. Both are in $B$, since $`a,a'`$ are singletons. Both have another internal neighbour, which cannot be in $A$ since only $h$ belongs to both $A$ and the patch. Each has at most one incidence outside the patch and so misses at least one of $`a,a'`$. They are two extra members of $P$, a contradiction.

Thus all of $A$ is singleton. Every other member of $B$ either has only neighbours in $A$ or covers all of $`A^+`$, which includes $`a,a'`$. In both cases it cannot have two internal neighbours in a patch. Thus all of $B$ is singleton as well. The two-ball adjacencies survive exactly. A point of $B$ retains the existence of an edge out of $A$ even if two remote incidences coalesce. Hence the same pair still exhausts $P$, with $z$ the same cubic terminal. The reviewed projection now protects this pair. This proves the refinement.

## Applying the sign comparison

Start with this refined projection. At each adverse cluster of order at most $K$, contract together the blocks visited by the original walks through length four from its members. Intersecting visited sets are in one cluster, by the same [metric bound](clusters.md#why-the-block-enlargements-stay-bounded) as for length six. The bounded enlarged projection still keeps every ordinary comparison. Its extended restoration has no new success. Every success with a leaf witness is forced, as is every success at a cubic twin by the contraction. At distance greater than two from $D$, the [local rerouting](boundary.md#moving-the-start-of-a-fourth-layer-comparison) forces the successes off the two common theories. On those theories the bit cannot affect the score. Hence among successes unforced by this projection, the number $x$ scoring $-1$ and changing to $+1$ on loss satisfies $`x\le u`$. Let $y$ count unforced successes with the reverse change.

We can assume $`n\ge22000`$. Then the live order satisfies $`M\ge n/2`$, since all isolates vote alike. In the stratum with at least three isolates, if they score $-1$, half isolates and half vertices on long cycles already give every large even size. In the other cases a balanced graph has live score $`d\le2`$.

Take the [common-multiple comparison](balance.md#realizing-exactly-the-forced-successes-at-a-common-multiple) for this enlarged projection. Write $t$ for the common sheet number and $W$ for the effective upper bound on the order of its live components. Freeze the isolation stratum. The graph made from the live slots has order $tM$ and score

```math
 t(d+2x-2y).
```

The following tests enumerate live components through $W$ with the specified padding.

* If there is one of strictly negative score, the [arithmetic lemma](balance.md#the-common-answer-and-a-bounded-strict-majority) gives an effective bound on components at the original balanced size. Also, if it has order $m$ and score $-b$, nine copies and $b$ positive nine-cycles give a zero-score addition of size $`9(m+b)\le18W`$. Append any number to the original graph. The environment stays fixed.
* Otherwise $`y\le x+1`$ by the score comparison. On the **original** slots protect the at most $`2u+1`$ sensitive successes of both signs, using [the group construction](balance.md#the-projection-with-one-extra-test). The component orders are bounded by a computable multiple of $`u+1`$ and every vote for this combination is preserved. In this case a zero-score live component through $W$ would give an immediate increment.
* If every tested score is strictly positive, each component of the comparison graph contributes at least one. Hence

```math
 tM\le Wt(d+2x-2y),\qquad
 n\le2M\le4W(x+1)\le4W(u+1).
```

This proves both conclusions by taking a computable maximum over the strata and finite thresholds. [Lean](Density.lean) checks the last numerical implication through the bound in $x$ with an arbitrary positive sheet number. The cluster construction, choice of signs and comparison of graph populations are hand arguments.

The progression test extends [the disjoint-component calculation](https://github.com/amcnamara/research-complexity/blob/ad2935efc919974f4f0eab585e3cc80b42568949/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/components.md). It still allows a large score-one or score-two connected component with many such adverse marks. No lower bound for a decision algorithm follows from this obstruction.
