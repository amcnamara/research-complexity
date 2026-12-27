# A comparison with one edge outside the short cycles

CLOCK · [multiplication test](covers.md) · additional candidate

This comparison changes just the **external witness condition**. It explains when the argument for disjoint unions has a connected replacement. Keep all the [inspector conventions](inspection.md). Fix any total computable function $d$ from nonnegative integers to nonnegative integers. For a sentence of quantifier rank $q$ require the graph to contain an edge that is not a bridge and lies on no cycle of length at most $d(q)$. This asks for **one** such edge, allowing short cycles elsewhere.

| Cutoff | Prescribed size | Inclusive size |
|---|---|---|
| $d(q)=o(q)$, including any fixed constant | $`\mathrm E=\mathrm{NE}`$ | Full order inspection |
| $`d(q)\ge 2q+3`$ for every $q$ | Full order inspection | Full order inspection |

Entries give equivalent conditions for a single deterministic inspector, polynomial per description. Full order inspection means bounded invariance in least fixed-point logic, equivalently p-optimality for tautologies. The inclusive column holds for every $d$. There is no assumption that the two endpoints differ. The table leaves intervening growth rates open.

## Joining two different witnesses

Put $R=q+1$ and $`K=5+\sum_{i=0}^{R}3^i`$. Fix $`d=d(q)\ge 2R+1`$ for the following argument. An eligible oriented edge $ab$ has the following data.

* On deleting it the graph stays connected, and the distance from $a$ to $b$ is at least $d$. Indeed an alternative shortest path, together with the deleted edge, is a shortest cycle through it.
* Its type is the ordered pair of isomorphism classes of the rooted, induced radius-$`R`$ balls of $a$ and $b$ **after deletion**. Only finitely many types occur, effectively bounded by the ball size and degree cap.

Take connected balanced graphs $G,H$ of size at least $K$ with eligible edges $ab,a'b'$ of the same type. Make the graphs disjoint, delete those edges, and insert $ab',a'b$. These edges connect the two remaining connected pieces, with no degree change. Deleting $ab'$ leaves a connected graph. The alternative path between its ends now has length at least $2d+1$, since it must cross the other inserted edge. The balls of radius $R$ at $a,b'$ in this deletion are the original deletion balls. Neither can reach the remaining crossing. The edge $ab'$ therefore retains the type and eligibility.

Every first-point answer is preserved, as follows. Fix a center $x$ in the piece $G-ab$. In this piece at most one of $a,b$ is within distance $R$ of $x$. If neither is within distance $R-1$, the old and new balls are just the ball there. Indeed the deleted edge cannot have both ends in that ball.

Otherwise let $a$ be the close end, interchanging both orientations if necessary. Write $s$ for its distance from $x$, and $u=R-s-1$. In the original graph the ball has exactly two parts.

1. The radius-$`R`$ ball at $x$ in $G-ab$.
2. The radius-$`u`$ ball at $b$ there, joined to the first part by just $ab$.

Shortest paths either avoid $ab$ or use it once in that direction. The two parts cannot overlap or have another edge between them. Either would give a path from $a$ to $b$ in the deletion of length at most $s+R+1+u=2R$, too short. After switching, the second part is instead the corresponding ball at $b'$ in $H-a'b'$. The other crossing is out of reach by the same distance bounds. Equality of types supplies the required rooted isomorphism, including all edges. Centers in $H$ work the same way.

By the [one-root consequence](covers.md) the answers on the very same set of points are unchanged. The successful counts and the sizes therefore add. The proof needs the complete induced balls. Two cycles of length $2R+1$ switched to one cycle of twice that length lose an edge between boundary points in a ball of radius $R$. Matching types alone at cutoff $2R$ would fail this argument. This tests the geometric step only.

## From addition to an inspector

For each type separately let $S$ consist of the balanced connected sizes at least $K$ admitting that type. The switch proves closure under addition. An empty $S$ contributes nothing. A nonempty $S$ contains, in each represented residue modulo any member $p$, every number in that residue starting at its least member there. Thus the entire spectrum is ultimately periodic. Computing the entire period and threshold uniformly in advance is unnecessary.

Assume full bounded order inspection. Use finite enumeration for inputs below $K$. For larger inputs and each type, ask whether $S$ has a member at most $n$. Use [the order translation](inspection.md#the-inclusive-question) with the extra order-independent guards. Name the two ends existentially. Check reachability in the deletion, exclude shorter paths, and specify each rooted ball by a finite diagram with distances capped at $R$, listing all its points, edges and nonedges. All of this is available in full logic. Include the lower size cutoff.

If no, skip this type. If yes, enumerate the first member $p$ from $K$ upwards. This search is called only when it will terminate. Its entire cost is bounded by a finite constant for the fixed description and type. Ask again through $n$ with the additional guard that size is congruent to $n$ modulo $p$. A positive least fixed point can start at the first vertex of the auxiliary order and jump by $p$ successors. Require the last vertex to be $`(n-1)\bmod p`$ successors past such a position. The truth of this guard depends only on the size.

A positive answer now gives $`j\in S`$ with $`j\le n`$ and $n-j$ a nonnegative multiple of $p$. Add $p$ repeatedly to recover $`n\in S`$. The converse uses $j=n$. Compare [the earlier residue argument](../logic-clock-squares/boundary.md#making-the-periodicity-useful-to-one-uniform-algorithm) at `96da699cad6b69a26b11155aaf0a87ba2b5b401c` and [its Lean lemma](../logic-clock-squares/Multiples.lean). Disjoin over types. A witness belonging to more than one type causes no problem. Over all horizons, each type uses one first query formula and, if nonempty, at most $p$ second query formulas. Only the unary bound can vary further. Charge computing $d(q)$, types, searches, expansions, residues and unary copying. The maximum over the resulting finitely many polynomial bounds is polynomial without needing its degree.

## Inclusive hardness with one extra return edge

For every $d$, the inclusive upper comparison with order inspection follows by guarding for an eligible edge as above. For the reverse direction use [the timer for order disagreement](inspection.md#the-inclusive-question), but change the cells to allow a single horizontal **return** from the last column of the last row of each square to the first column of the first row of some square.

Here are exact local conditions. Add two letter bits for logical absence of a horizontal predecessor and successor. Vertical availability is still physical. When the successor bit says present, require a physical outgoing horizontal join. When absent, require such a join exactly on the last row and classify it as a return. Dually require an incoming horizontal join when the predecessor bit says present, and otherwise exactly on the first row as a return. Require the two ends of every horizontal join to agree on whether it is a return. Apply the square rule, including the prohibition on self-steps, to the moves **with returns deleted**. These are still partial injections. Physical joins use [the same port test](ports.md), which allows the two endpoints to be tips of a single cell.

Consequently every balanced witness decomposes after deleting returns into nonempty accepting squares of the original machine. Each has one return going out and one coming in. A connected witness is a cycle of such squares, possibly just one. Every size is the sum of their individual costs with the new common $c$. Conversely any one accepting square can install its own return. This adds no vertices. Its return is a nonbridge. With $t$ actual transitions the path between its endpoints after deletion projects onto a walk between opposite corners, requiring at least $2t$ grid edges. Once $`2t\ge d(q)`$ the return is eligible.

Compute the final sentence first, then its rank and the cutoff. For source horizon $`n\ge1`$ write $B=T(n)$. Directly check blank acceptance up through $`\min(B,d(q))`$ by finite enumeration. This costs at most a constant depending on the description plus the cost of computing $B$. If successful, disagreement has been found. Otherwise query restricted inclusive balance through $`2c(B+1)^2`$. Any remaining accepting time at most $B$ is large enough for the single-square return. Conversely an affirmative query supplies an accepting summand at most the bound, hence a disagreement through $n$. Negate for invariance. This avoids a circular demand that the machine compute the rank of its own translated formula. The empty order case is unchanged. The prescribed inspector also gives this inclusive one by scanning all positive sizes through the bound.

## Stretching the arms for small cutoffs

For any fixed $d$ the prescribed upper direction under $`\mathrm E=\mathrm{NE}`$ uses [the same binary language argument](inspection.md#the-prescribed-question) with one extra binary input for the cutoff value. Check the proposed edge by reachability and shortest distance after deletion. Even for an arbitrarily expensive total function $d$, computing this extra input before the call costs a constant per fixed sentence.

For $d(q)=o(q)$, use the fixed hard machine in that argument with an extra deterministic initial transition, leaving the tapes blank with heads at zero. Shift its target times to $T(j)+1$. Now every successful square has side at least two. Use the **original free boundaries** and increase $k$ in the port layout, keeping the alphabet fixed. The girth of each successful graph is $8(2k+1)$ by [the face calculation](covers.md#the-actual-short-cycles-of-the-clock). Hence it suffices to make $d(q)$ strictly less than that length.

For clarity the quantifier rank $q=q(k)$ of the construction is $O(k)$, even though the written formula may be much longer. From any previously designated singleton, taking a neighborhood adds one quantifier level. Boolean combinations take the maximum and testing uniqueness adds at most two levels. Layer construction and backward propagation from a terminal layer each take at most the chosen radius many such steps, up to a constant per step. The largest radius is $c+k+1$. Classifying a hub is done once per visit. Along a given arm or tail the next point uses just its predecessor, the current point and the bounded leaf test. All position comparisons, neighborhood checks and alternatives for distances and letters are parallel Boolean combinations. Construct the next hub or root from these designations without nesting the conjunction of all checks into each forward step. A branch through the resulting formula traverses only a fixed number of roots and hubs, since the rule uses walks of length at most two and only a bounded extra inspection of neighbors. This gives the asserted linear depth. Unfolding repeated subformulas preserves this bound.

Thus $d(q(k))=o(k)$, bounding the finitely many small ranks separately. An effective search over $k$ constructs the actual syntax and halts at a suitable value. This is charged before the query and does not require a modulus of convergence. Every balanced connected witness of the resulting sentence contains a cycle and all cycles exceed the cutoff. The fixed hard reduction therefore survives with size $`2c(T(j)+2)^2`$. Together with the binary upper direction this proves the first entry. This reduction fixes the description independently of the horizon and uses no return edges.
