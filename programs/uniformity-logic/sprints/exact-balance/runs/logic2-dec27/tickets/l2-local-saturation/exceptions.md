# Counting exceptions to the common ordinary type

LOCAL · [joint replacement](regular.md) · [exact half](balance.md) · [checks](exceptions.py)

Evaluate each live component in the specified isolate stratum with at least 23 live vertices, padding by disjoint edges as needed. Let $H$ be the ordinary rank-four singleton theory at a vertex of a long cycle in that environment. A live vertex is **exceptional** if its ordinary theory differs from $H$. Write $k$ for the number of exceptions in a live component, and $`s,f,p,q`$ for the success and failure counts for the fourth-layer test among its **nonexceptional** cubic and then degree-two vertices. There are no nonexceptional leaves.

**Joint conclusions.** Replace components separately and finally relabel by the joint types, including degree. The actual graph with fewer than 23 live vertices can simply be kept.

1. **No exceptions.** Every graph with only the common ordinary theory on its live vertices has an effective joint replacement, with no girth restriction. In particular there can be arbitrarily many overlapping squares.
2. A computable bound $`51\cdot10^9(k+1)`$ suffices for a component if it meets **either** test $`f\ge1242k`$ or $`s+f\le 2\cdot10^9(k+1)`$. The first allows arbitrary interactions near the exceptions and applies automatically when there are none.
3. For any fixed bound on exceptions per component, some finite joint bound exists unconditionally. The proof of this last statement does not compute the dependence on that bound. The case left by the effective tests has few cubic failures relative to the exceptions and many cubic successes.

All replacements preserve degrees, all ordinary rank-four votes and $`\phi_{8s}`$ simultaneously on the original vertices. We do not require the original connected components to stay connected.

## Recognizing the common theory

At a live root write $A,B,C$ for the first three exact layers. The following conditions together are equivalent to theory $H$.

* There are at least two members of $A$. Both $A$ and $B$ are independent sets.
* Every member of $A$ touches and misses $B$. Every member of $B$ touches and misses $A$ and has a neighbour in $C$.
* Every member of $C$ misses some of $B$ and has a neighbour outside $B$.

Here touching and missing require existence of a neighbour and a non-neighbour respectively. The [rank-four rule](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#what-a-fourth-quantifier-can-observe) uses the set of types attained after three refinements. It is also necessary for the full theory. A level-zero unary type tests the mark. Each next type has a characteristic unary formula specifying the old type and all existential neighbour and distinct non-neighbour tests for old types, positively or negatively. These use two names by shadowing. Existence of a specified third type is an ordinary rank-four sentence.

For necessity compare with the cycle. All of $A$ have the nonleaf neighbour type at level one and see another member of $A$ as a non-neighbour. No two are adjacent. At level two, $B$ is the class of live points outside the first ball meeting $A$, with the unique cycle type there. Each misses a member of $A$ and has an edge out of $A$. The other exterior live type at this level has no contact with $A$. At level three read the $A$ to $B$ tests, nonadjacency within $B$, and the spare edges from $B$ into this exterior type. Exterior points touching $B$ must miss some of it and have a spare edge in turn. This is just the list above. Conversely these tests give all the cycle types by the same three refinements. In particular $B$ has at least two members by the touch and miss condition. There is a distinct non-neighbour of the exterior live type whenever required, since at least 13 live points are outside the two-ball. There are live points in $C$ and beyond. The isolate tests are fixed.

An $H$ root therefore has no witness at distances one, two or three, and no triangle or five-cycle passes through it. For a five-cycle either there is an edge in $A$ or its two middle points give an edge in $B$.

## An induced selection and its completion

Let $X$ be the exceptional set in the component and $R$ the union of closed four-balls about $X$. Thus $`|R|\le46k`$. Retain the **induced** graph on any set of vertices containing $R$. Restore all degrees by attaching separate copies of the [negative cap](regular.md#finite-pieces) by bridges. An alternative is to use the positive cap, the order-31 graph `mixed(True)` from the same list, bridging to its only degree-two point, site 30. Allow further raises from degree two to three by the same rule only outside $R$. We claim the following.

* Points of $X$ retain their ordinary theory and saturation bit. Their four-balls with ambient degrees are unchanged. Every attachment is at an old vertex at distance at least four from $X$.
* Retained $H$ points remain of theory $H$. No success can be created there.
* Every added point is an $H$ cubic vertex. Its bit agrees with the sign of its cap, success for positive and failure for negative.

For the ordinary theory at an old $H$ point, consider first the retained old points that are now in layers one through three. They belong to the same old layers. At layer two a missing shortcut edge is impossible by inducement. At layer three a shorter path of length one is excluded in the same way. If the middle of a shorter two-step path were either internal point of the new path, both edges would be retained. Otherwise the two paths make a five-cycle through this root.

The first two layers stay independent. Each surviving first neighbour had a next step, and a missing such step is replaced by a fresh edge into a cap. The same applies to a surviving second neighbour. A missed first neighbour is still missed, using a fresh neighbour of the root if the old one was removed. For a required miss in $B$, follow an old two-step route to a missed point. If the route is broken, take the first replacement bridge and continue inside that cap to distance two. No retained old point requiring this miss can be adjacent to that new point. Indeed the only possible old neighbour is the attachment itself, which in the second-step case was adjacent to the formerly missed point. Every old point now in $C$ keeps its spare edge or a replacement, since no retained point newly enters $B$ from another old layer. New points in these layers lie on outward branches through single bridges. They have further steps inside the cap. A new first neighbour misses the second layer in another branch. A new second neighbour misses another first neighbour. A new third neighbour cannot cover $B$, by the single entrance and girth at least six inside each cap, with at least two second neighbours in total. Indeed the part of the route inside a new cap has length at most two. This gives all the ordinary tests.

For a root inside a cap, all its internal layers and edges are unchanged. The cap alone has theory $H$ at every mark. The bridge leads to an old attachment $h$ of type $H$ in the original. A crossing route uses at most two further steps after $h$ within this radius. The neighbours of $h$ are independent nonleaves, and a point at distance two from $h$ has an edge out of its first layer, as just proved for retained roots. Hence any third-layer point reached over the bridge has a spare edge. The first and second layers remain independent, every needed next step exists, and misses for the new points are supplied in internal branches. Old misses persist and no contact among old points has changed. This proves the cap theory, including at its own bridge end.

A fourth-layer witness across a bridge would have to be a witness at distance one, two or three from the far attachment, or be that attachment itself. The former is impossible by the ordinary tests at both ends, and in the latter case the attachment has a neighbour farther away. A witness on the same side cannot use a bridge on a shortest path. Inside the negative cap there were no such successes and an extra edge at a possible endpoint can only disqualify it. In the positive cap each of the 31 marks has at least one witness other than site 30, checked directly in [the replay](exceptions.py). It survives the attachment. At an old $H$ root a witnessing old endpoint must retain every original incident edge, since a new incidence would lead farther away. Each penultimate vertex still has old distance three by the layer argument. The endpoint thus had old distance four, since any shorter positive distance would give a closer predecessor. This proves the claims. Any retained complete certificate still works if its endpoint degree is unchanged. In particular extra raises can only destroy successes.

The induced condition has a purpose even for a single $H$ mark. On an eight-cycle add chord $`(0,3)`$ and cap sites $`1,2,5,6,7`$ to degree three, leaving site four at degree two. Deleting the chord and supplying two replacement caps changes the bit at zero from failure to success with endpoint four. The ordinary theory at zero is $H$ both times. The old chord made a penultimate point too close. This example tests the individual shortcut argument, without the protection of $R$.

## Paying for the retained set

Suppose $`f\ge10^9(k+1)`$. Select all successes in $R$. Start a budget $`h=46(k+1)`$. Of the two classes counted by $s,p$, whenever an untreated class has size at most $`27h+2100`$, select all successes of that class, add its size to $h$ and mark it treated. Repeat until neither is eligible. There are at most two increases, so

```math
 h\le 28^2\cdot46(k+1)+29\cdot2100\le100000(k+1).
```

Retain $R$ and one complete [certificate](torus.md#one-witness-including-overlaps) of at most 13 vertices for each selected root. For each successful degree-two endpoint **outside** $R$ of these certificates retain one additional certificate for it. At most $`27h`$ sites are retained, counting $R$. Induce and complete as above using negative caps. While some retained vertex outside $R$ now has degree two and has lost its success, raise it to three with a fresh cap.

No selected success is lost. As in [the two-step argument](regular.md#many-cubic-failures-and-few-cubic-successes), a successful degree-two endpoint outside $R$ of the first round has its own second-round certificate. That root has only $H$ neighbours, so its two edges are both used. Otherwise the used neighbour would have a third-layer witness. Thus its own endpoint, if of degree two, also succeeds by reversal. Neither could be the first of the two to be raised. Originally unsuccessful endpoints, cubic endpoints and points of $R$ are never raised. This reasoning also holds if the paths have shared internal points.

Every remaining degree-two vertex now has its original vote. Every raised vertex is a cubic failure. The exceptional counts agree exactly, and none of the four common populations has been exceeded. In fact the total retained and added order is at most

```math
 166\cdot27h\le448200000(k+1),
```

using at most three 55-vertex caps per retained point. Thus there are more than enough cubic failures remaining for the constructions below. The remaining cubic population is even since there are no remaining leaves to supply and the original and completed graphs both have an even number of odd-degree vertices.

For each of $s,p$ the remainder is zero if treated, and larger than 2,100 otherwise, since cap sites are failures. If cubic successes remain, use the [large-success construction](regular.md#sufficiently-many-cubic-successes) on all the remaining counts. Otherwise supply degree-two successes in pairs and triples and by eight-cycles, and degree-two failures by unattached caps and nine-cycles. These [residue adjustments](regular.md#many-cubic-failures-and-few-cubic-successes) cost at most $`4\cdot453+8\cdot55`$ additional cubic failures. The remaining even number of at least 1,026 is a sum of 40 and 54. This completes the abundant-failure case.

## Many cubic successes

Suppose now $`f\lt10^9(k+1)`$ and $`s+f\gt2\cdot10^9(k+1)`$, so $`s\gt10^9(k+1)`$. Select just the successes in $R$. Make the same two rounds of certificates and the same raises, now using **positive** caps throughout. There are at most $`46k(1+26)=1242k`$ retained points. The same proof keeps all the protected votes and prevents any overspend of either degree-two population. The order including all caps is at most $`94\cdot1242k`$, leaving more than 2,100 cubic successes to supply. Every cubic failure is a retained point. So if $`f\ge1242k`$, the four remainders are nonnegative, the remaining cubic population is even as before and the large-success construction supplies them all. This is where a cap still successful after using its only spare degree matters.

The same argument works with fewer failures whenever the actual completed selection has at most $f$ nonexceptional cubic failures. I do not know how to ensure this even at $f=0$ for arbitrary exceptional regions. Positively capping a boundary vertex does not supply it with a missing witness across the new bridge.

## Few cubic sites and the case without exceptions

If $`s+f\le2\cdot10^9(k+1)`$, there are at most $`2\cdot10^9(k+1)+k`$ vertices of degree one or three. Shorten degree-two chains of length at least nine to lengths nine through seventeen modulo nine and use nine-cycles for the removed vertices. On each changed chain keep the first and last four internal points in order. Through length four the walks from retained sites see the same degrees. All route comparisons through length eight agree, since a closed walk traversing the changed chain after removing backtracks would require at least nine edges. The internal sites more than four steps from both ends, including those removed, have $H$ and fail. This proves the claim even in the presence of leaves, short cycles elsewhere, repeated chains or a loop in the suppressed multigraph. Whole cycles of length at least nine are treated by the same rule. There are at most three halves as many chains as vertices of degree one or three, with at most sixteen internal vertices each. The resulting order off the pure cycles is at most

```math
 25(2\cdot10^9(k+1)+k)\le51\cdot10^9(k+1).
```

When $k=0$, the positive-cap case starts with an empty selection. The four totals can then be supplied directly by the large-success construction. Its use is justified by the common theory alone. Together the three cases prove the zero-exception assertion without excluding any pattern of squares.

## What finiteness alone gives

For components with at most $K$ exceptions, group them by the isolate stratum, the counts of exceptional joint types and the residues of $`s,f,p,q`$ modulo $`30,40,8,9`$ respectively. There are finitely many groups. In each take the coordinatewise minimal attainable quadruples, finitely many by Dickson's lemma. Choose a connected example for each minimum. Every component dominates such a minimum in its own group. The remainders are nonnegative multiples of the four moduli. Use the four pure components of those orders from [the construction](regular.md#finite-pieces). This gives the claimed finite bound by the maximum chosen order and 40. In contrast with the [linear block equations](balance.md#the-projection-with-one-extra-test), we have no test that a list of these **attainable** minima is complete. This distinction prevents a uniform computability inference here.

For **one balanced witness**, even a much weaker restriction on exceptions gives an effective conclusion for any fixed combination. After the easy alternatives of the [sign argument](balance.md#the-common-answer-and-a-bounded-strict-majority), all $H$ marks score $+1$ and the required live score is at most two. Suppose a computable threshold $D$ is given such that for each accepted size some balanced input has

```math
 |C|-2k(C)\gt2
```

for every live component $C$ larger than $D$. For each remaining isolate stratum check all live components through $D$ for negative score. One such component gives the arithmetic replacement in that stratum. If none exists, every large component of the promised witness has score above two and all smaller components have nonnegative score. Balance therefore precludes a large component. In particular a bound $K$ on the exceptions per component in one witness suffices with $`D=2K+2`$. The condition is only sufficient. The case left by this route concerns large components in which at least half the vertices, up to one, differ from $H$.

## Replay

Run `python3 -B exceptions.py`. It compares the local conditions with the full three-round supports on 4,125 padded marks in labelled graphs up to order five and on all sites of seven larger examples, and checks the shortcut example. It tests both cap choices on each of 56 reproducible selections, including a circular ladder and one with a leaf on a subdivided rung. In the latter case there are eight exceptions and 24 protected points. Across these selections it checks 1,898 retained vertices, 61,215 attached negative-cap vertices and 34,503 attached positive-cap vertices. These tests concern the local implications. They do not enumerate the large bounds.
