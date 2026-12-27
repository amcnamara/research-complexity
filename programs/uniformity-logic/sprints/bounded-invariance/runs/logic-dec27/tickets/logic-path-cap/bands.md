# How the degree cap forces an exact active size

Let $`n\ge1`$ be the total size of one labelled simple undirected graph. Its maximum degree must be at most $`\lfloor\sqrt n\rfloor`$. Define $`L(n)=\lceil\log_2(n+1)\rceil`$, equivalently the least $L$ with $`n\lt2^L`$. The number $b$ of vertices voting true is the number of singleton interpretations of $F$ for which the same ordinary two-variable sentence holds. We need $`L(n)\le\min(b,n-b)`$.

**Claim.** For each blank one-sided nondeterministic machine $`\mathcal A`$ we can compute an integer $`d\ge3`$ and such a sentence. Its qualifying sizes are precisely the following union over integers $`a\ge1`$ for which $`\mathcal A`$ accepts by time $`2^a-1`$.

```math
 \left[(2^{d+2a}-1)^2,\ 2^{2(d+2a)}-1\right]\cap\mathbb N . \qquad (1)
```

A single high-degree vertex will force the lower endpoint. Two votes per level will force the upper endpoint. Only the first singleton, equality and adjacency are visible. The degree cap is an external restriction on candidate graphs.

## Recovering the same active graph at every start

Write $`N_S(x)`$ for having a neighbor in a unary set $S$. Define $U$ as all vertices with a neighbor. Test that $C$ is a singleton, where

```math
 C(x)=U(x)\land \forall y\,(U(y)\to (x=y\lor E(x,y))).
```

Write $`P=U\setminus C`$ and $`w=|P|`$. Call the point of $C$ the hub. All remaining vertices outside $P$ are the hub and isolates. The hub has degree $w$ and no other vertex has greater degree. In particular

```math
 w^2\le n. \qquad (2)
```

The predicate $C$ is independent of $F$. Two universal nonisolated vertices fail the singleton test. A vertex seeing only a proper part of $U$ cannot serve, even if another component would otherwise give a second interpretation of the layout. If a different point is the unique qualifying hub, the proof simply uses that point. Isolates are excluded from $C$ even on an edgeless graph.

Require $F$ in $P$. Perform **all** remaining tests on the induced graph on $P$ by restricting every quantified variable to $P$. These formulas use just $`x,y`$. For example $`U(y)`$ in the displayed test can quantify $x$ within its own scope, and the test that $C$ is a singleton uses nonemptiness and $`\forall x\forall y\,((C(x)\land C(y))\to x=y)`$. Every substitution of a unary formula at $x$ may locally rebind $y$, and conversely. Relativization is essential. In the ambient graph the hub shortens all distances between active vertices to at most two.

## The inner construction and the two votes

Use the binary case of [the prefix layout](../logic-path-radix/levels.md) and [the grid](../logic-path-radix/grid.md) at `cfad8bd783934af14f5aa207414ef4dde196b6a7`. This is the population argument used in [the polylogarithmic construction](../logic-path-polylog/votes.md) at `1001cc0365e164386b9ddb4fb2073653e04c7c7d`. We change the voting rule on that layout. Here are the precise features needed.

1. With $q$ the larger of two and the number of tiles, put $`c=2^{d-1}`$, $`g=1+\lceil\log_2(q(c+3)+2^d)\rceil`$. Choose $`d\ge3`$ by increasing search until $`c\ge8`$ and $`1+\sum_{j=3}^{g+4}j\le2^d-1`$. Search terminates by exponential growth. Exactly $`2^d-1`$ fixed vertices pay for the inner center, arms of lengths $`3,\ldots,g+4`$ and uniquely coded fillers. Every data point, including fillers, attaches to the first site and reads a code from the remaining sites. The last two arms have no external attachments. From any active start the farthest tip identifies one of these two guides, hence the common inner center. Arms are read inward from their prescribed tips and the whole layout is checked. One successful parse forces the same slots, roles and tags at every active start. A graph with no successful parse has no votes.
2. The selector role $I$ is required nonempty. A selector is **good** if it passes every old local and grid test with itself as the singleton. Goodness is defined before the new voting rule. A good selector has a nonempty column neighborhood strictly comparable by inclusion with that of every other selector. It has a unique adjacent marker in role $M$ adjacent to no other selector. A word is at that level by adjacency to the marker and then has no other marker.
3. The fixed votes now come from the **first two steps** of the first $d$ arms, giving $2d$ votes. If $B$ is the old first-step bonus set and $V$ is the union of all data roles including fillers, the new second steps are
   $`N_B\setminus(V\cup\mathrm{Every}(B))`$,
   where $`\mathrm{Every}(B)`$ requires adjacency to every member of $B$. Among the neighbors of $B$, the inner center sees all of $B$, each second step sees just its own site, and all remaining neighbors are data. The hub is already outside the induced graph.
4. For a variable vote use the unary set $`J=I\cap(F\cup N_{F\cap M})`$. Require $J$ a singleton and perform the old local and grid checks at $J$. At a selector this tests itself. At a marker it tests its only selector neighbor. No other role gives nonempty $J$. Use the already parsed role formulas and substitute $J$ for the selector singleton just within the tests. This is the [singleton substitution](../logic-path-polylog/checks.md#which-singleton-is-in-scope) with only one selected row. A good selector and its private marker both pass. A voting marker must be the unique marker of a good selector. Thus for $m$ good selectors,

```math
 b=2(d+m). \qquad (3)
```

This equality needs no promise about the other selectors. A duplicate marker either cannot identify a good selector or causes the selector's own uniqueness test to fail. The hub, isolates, other word copies and the remaining fixed positions have no votes.

## Counting with missing or failed rows

Order the $m$ good selectors by inclusion and put $`e=|I|-m`$. The structural roles cost at least $`3m+e`$ for selectors, private markers and distinct column positions required by strictly nested nonempty sets. At the $j$-th good selector, both primary roles and every full copy role need at least $`2^j`$ words. Indeed all first bits occur. Every earlier primary word must extend by either bit to the new level. At all previous good levels the checks preserve the bits across those extension edges, then across the required back-copy edge. This works over intervening failures. Distinct prefixes cannot share a vertex, and markers separate levels. Each of three sparse copy roles needs at least $`2^j-1`$ words, since each nonzero prefix forces its own copy. With $`t=d+m`$ we get

```math
 \begin{aligned}
 w&\ge 2^d-1+3m+e+\sum_{j=1}^m(c\,2^j-3)\\[0pt]
  &=2^t-1+e .
 \end{aligned}\qquad (4)
```

Now (2), (3) and the true-start requirement give

```math
 (2^t-1+e)^2\le w^2\le n\lt 2^b=2^{2t}.
```

Consequently $`w=2^t-1`$, $`e=0`$, and every lower bound in (4) is tight. This also excludes $`m=0`$ since $I$ is nonempty. One extra active vertex would bring the left side of (2) up to at least $`2^{2t}`$. Even a single lost vote would fail at the minimum allowed size, since $`(2^t-1)^2\ge2^{2t-1}`$ for $`t\ge3`$. All integers between the two endpoints in (1) have $`\lfloor\sqrt n\rfloor=2^t-1`$ and $`L(n)=2t`$.

With every selector passing, the alternating axes begin with position and end with time, so $`m=2a`$ with $`a\ge1`$. Tightness leaves one copy per top address per required role. The two bitwise successor checks give the horizontal and vertical neighbors in a square of side $`2^a`$. Horizontal triples agree on their overlaps, including the complete outgoing instruction of a head. The initial row contains a single head on a blank tape. Local vertical updates preserve that unique head, and the final head must accept. This yields the stated time bound.

## Realization throughout each interval

Conversely, an accepting branch through $`2^a-1`$ steps uses only positions zero through $`2^a-1`$. Pad by stationary accepting loops and form the indicated binary prefix graph with these tiles. The inner graph has $`w=2^t-1`$ vertices. It has no universal vertex, since the distance between the two guide tips exceeds two. Join one new hub to all $w$ points. Add exactly $`n-w-1`$ isolates, nonnegative since $`n\ge w^2`$ and $`t\ge3`$. The resulting graph has a unique hub and maximum degree exactly $w$. Relativization recovers the original graph at every active start. As $`2t\lt2^t-1`$ for $`t\ge3`$, we have $`n\ge w^2\ge4t`$. Hence the $2t$ true and $`n-2t`$ false starts suffice. Arbitrary bijective labelling works. This proves (1).

## Numerical verification

[Cap.lean](Cap.lean) proves saturation even assuming just $`b\le2t`$, the lower bit bound, the filler and false-start inequalities, failure of the square-root vote threshold, holes at $`2^{2s}`$ for $`s\ge1`$, the obstruction to the fixed-degree size test and the squared cost bound. Lean 4.19.0 reports `propext` and `Quot.sound`, with `Classical.choice` also for `fill`. The input inequalities and graph semantics are hand proofs. [bands.py](bands.py) checked 352,500 sizes with multiplicity, exhausting the small ranges through $`t=9`$ and probing boundaries up to $`t=128`$. It verified both endpoint directions and failure for a surplus active point or a lost vote.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-cap
python3 -B "$p/bands.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Cap.lean")
```
