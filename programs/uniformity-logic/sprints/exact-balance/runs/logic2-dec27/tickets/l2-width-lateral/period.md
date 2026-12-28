# A positive-density test for the unrestricted decision problem

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Fix any Boolean combination of the ordinary rank-four singleton votes and $`\phi_7`$. Write $S$ for its unrestricted exact-half spectrum. Use either row of [the common test](sites.md) with fixed $k$, and write $s(G)$ for the corresponding deletion number. The constants there apply to **each** balanced graph $G$, even if it is the only witness at its order. The following deduction uses the bound on the **start** of a progression, in addition to the bound on its step.

**Claim.** There are computable constants $`\epsilon\gt0`$ and $`B,N`$ with these consequences.

1. At an accepted $`n\ge N`$ with either $`n-B`$ or $`n+B`$ rejected, **every** balanced witness has $`s(G)\gt\epsilon n`$.
2. Suppose every accepted $`n\ge N`$ has at least one witness with $`s(G)\le\epsilon n`$. Then $S$ is periodic from $N$ with period $B$. All accepted orders have balanced witnesses with **computably bounded component orders** for the first row, or **computably bounded pathwidth** for the second. The permitted fraction is a positive constant. Neither the supplied widths nor the deletion numbers have to be bounded.

Take an integer $C$ at least one as in that test, $`B=C!`$, $`N=\max(46,4C,2B)`$ and $`\epsilon=1/(4C)`$. At a witnessing order in the second hypothesis,

```math
 C(s(G)+1)\le n/4+C\le n/2.
```

Thus there is a progression containing $n$ and starting at or below $`n/2`$, with step dividing $B$. Both neighbours at distance $B$ are in that progression. This proves the first assertion and gives both directions of $`n\in S\iff n+B\in S`$ above the threshold under the second hypothesis. To bound witness costs, take just the accepted orders in $`[N,N+B)`$. Each has a witness giving the bounds of the common test along its **entire** progression, including all further orders of that residue modulo $B$. The parameter charged there is that of the initial witness. It is at most $`N+B`$. Take $`C(N+B+1)`$ for the bound and keep smaller orders directly. The finite initial table can be computed by exhaustive graph enumeration. A supplied later start for the density hypothesis may also be used by increasing $N$.

In particular, nonperiodicity forces infinitely many accepted orders with **linear** deletion number in every witness, for each fixed $k$. Taking the treewidth row with $k=2$, even the number of marks having at least three neighbours in the graph on marks must be linear at these orders. Indeed deleting all those marks leaves just paths, circuits and singletons. This conclusion does not require the spectrum to have diverging gaps, or to avoid infinite progressions. It gives a structural test on witnesses only.

## An effective sufficient test by local counts

For the last consequence, the number of such marks of degree at least three is an additive local count after the isolate cap and the sign of the single edge are fixed. Every test in [the definition of the marks](sites.md) has a computable radius. To test proximity, enumerate paths to the specified bound and for each edge test membership in a cycle of length at most sixteen. For paired triangles also inspect both endpoints' configurations and votes. Composing the finite radius tests by adding their radii gives an effective radius $R$ for the contribution of a root, with the true degrees. Include also its success score and liveness.

For each cap enumerate the finite rooted possibilities of radius $R$. A larger radius by one records ambient degrees. It suffices to include all balls from graphs of order bounded by the ball size at radius $`R+1`$, since one can truncate an actual graph there. Compute the contributions with the frozen conventions, ignoring inconsistent isolate contexts. Take nonnegative integer multiplicities. Require the live threshold, the cap, zero signed total and order at least $N$. Ask for a sum of the indicated degree-at-least-three contributions **greater** than $`\epsilon n`$. One can impose any additional sound necessary linear tests, for instance equal totals of directed edge views in the two orientations using the induced neighbourhood of radius $`R-1`$ about the two ends, which is visible from either. A negative answer at all caps proves the second hypothesis by Presburger arithmetic. A positive answer gives no realization. The test uses the same graph for all marks in the proof of sufficiency and does not identify an arbitrary feasible inventory with a graph.

## A family with an effective decision without a density promise

Let $A,B',C'$ here denote the first three exact distance layers at a root. Consider the guard requiring **no** edge internal to $B'$ and one of the following.

* There is no edge internal to $A$, every member of $A$ has a neighbour in $B'$, and every member of $B'$ has a neighbour outside $A$.
* There is an edge internal to $A$, and every member of $C'$ has a neighbour outside $B'$.

Every Boolean combination of arbitrary ordinary rank-four votes and the **guarded bit** (guard and $`\phi_7`$) has an effectively ultimately periodic unrestricted spectrum and bounded-component balanced witnesses at all its accepted orders. The guard itself is ordinary rank four. Use the recursive exact-layer tests of rank equal to distance, with one further neighbour quantifier and one outer quantifier for the second-layer tests. In the last test the third-layer conjunct and the neighbour test outside the second layer both have rank at most three before the outer quantifier.

For the first alternative there is no leaf in the two-ball and no triangle meeting the one-ball. A triangle through a first-layer point avoiding the root would give adjacent children. For the second alternative any simple witnessing cycle through a triangle at the root either already loses two edges or has the configuration of [the triangle-root argument](triangle.md#the-root-is-on-a-triangle) with three exits. That part of the argument needs only subcubic degree up to the saturation test, which the guard excludes. For clarity, in the working graph $M$ of the common test a missing exit makes the triangle block low. Two triangle steps, an enlargement of the block, or a low first-layer point on the outside branch gives the second loss. Otherwise the outside ends are distinct and pairwise nonadjacent by the same small attachments. The children of the outside branch are then distinct from the two children via triangle edges. A leaf among them makes that branch low in $M$. A leaf at either other child removes a triangle exit. The second layer therefore has exactly the unsaturated pattern with no internal edge in the [nine-of-twelve example](triangle.md). All its children have a neighbour beyond the first layer. The same three-step refinement proof applies independently of their degrees. That pattern cannot be dangerous in the one-sided case. Here one uses the ordinary triangle contraction and the four-exit choices without reserving double squares, since this second alternative needs no requests.

Thus all dangerous marks have either the first, already handled geometry or an automatic shortening. In the class selection for the first alternative include any required cycles of the second alternative with only their automatically shortening witnesses eligible, as for the low-point exemption in [the common proof](sites.md#compatibility-proof). Short nonsimple witnesses need no selection. This protects the shared graph at the original order by the one-sided criterion. The two-sign branch already gives bounded components. Enumerating component types and testing multiplicities at each cap proves the asserted decision. No promise on input graphs occurs in this family.

For general unguarded use the density hypothesis remains open. No time lower bound for an unrestricted algorithm follows from the cost of producing witnesses.
