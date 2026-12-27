# The omitted ports can be anywhere

**ESCAPE · circuit · strongest observation condition.** On the same fixed [two-address host](groups.md#model-constants-and-dependencies) with the [specified constants](zones.md), take **any set of $r$ distinct physical ports**, $`1\le r\le P=16v`$, with $r$ tending to infinity. It may be chosen by the circuit and concentrated entirely in the core, the filler or any part of the guest. Here is a sufficient restriction on the actual input bits of the $k$ NOT gates in a size $s$ separator. They must agree on any two promised words on which the following observations agree.

* All $`P-r`$ remaining labelled port values, separately.
* Total weight and each count in a fixed bounded number of lists of bounded-arity Boolean tests. Across the lists there are at most $`C r`$ occurrences of the omitted ports for a fixed $C$. The other occurrences are unrestricted.
* For **every** partition of the host into sets of at most $`\lfloor N/2\rfloor`$ vertices, the sum of affine dimensions of the feasible boundary lists, with empty lists scored zero. Here $`N=\lfloor v/(10A)\rfloor`$ is the original skeleton order.

The gate and promise rules are unchanged. This condition only compares values on promised inputs. It allows arbitrary serial dependencies and arbitrary other answers. All producer and test gates used in the separator are charged. At the same time $`P-r`$ labelled bits may be used without any symmetry restriction. For fixed host constants and observation bounds there is $`c\gt0`$ independent of the omitted positions such that, for all sufficiently large orders and $r$,

```math
n^2/\log_2(2n)\le c v/\log_2^2 v,\qquad n\le c r,\qquad
(2^k-1)(d-1)\lt c r
\quad\Longrightarrow\quad H(n,d)\le s-k .
\qquad (1)
```

As in [the first joint result](observations.md), $H$ counts monotone binary gates for worst-case one-column binary span on an interval of at most $d$ consecutive weights. The sparse version uses $`n+M`$ for a presentation with $M$ nonzeros. The optional minor theorem allows replacing $`\log_2^2 v`$ by $`\log_2 v`$. This strengthens [prescribed locations](locations.md) by disposing of both the type and the distribution of the omitted positions.

## Find separate routes to the original guest

Retain just one omitted port at each vertex having any, leaving at least $`r/16`$ choices. At least $`r/32`$ of them are in the original guest $`H_0`$ or at least that many outside. Here $`H_0`$ is the tuple and tree construction before all filler and completion. Its order is at least $`N=\Omega(v)`$. In the first case use paths of length zero to the guest. In the second case let $U$ be the outside choices and find vertex-disjoint paths from $U$ to $`H_0`$, ending at the first guest vertex encountered.

There are $`\Omega(r)`$ such paths, uniformly in the chosen positions. In fact let $W$ meet all paths, with either endpoint allowed in $W$. The vertices reachable from $`U\setminus W`$ after removing $W$ form a set of size at least $`|U|-|W|`$ disjoint from $`H_0`$. Every edge of its boundary goes to $W$. For expansion $`\alpha\gt0`$ of the fixed four-regular host this gives
```math
4|W|\ge \alpha \min(|U|-|W|,|H_0|),
\qquad
|W|\ge \frac{\alpha}{4+\alpha}\min(|U|,|H_0|).
```
To obtain the paths split each vertex into an entrance and exit with capacity one between them. Give every other arc, including the arcs from a source into $U$ and from $`H_0`$ to a sink, capacity $`v+1`$. A minimum cut uses only split vertices as deleting all vertices costs $v$. Augmenting by integer units until there is no residual path gives a flow of cut value, by taking the reachable residual set. Decompose into paths and discard cycles. This proves the assertion.

The endpoints lie in [zones](zones.md#a-local-realization-on-the-existing-socket-cycles) of bounded size. Keep one path per endpoint zone and then keep a subset whose zones are pairwise at skeleton distance at least three and whose original omitted vertices are pairwise nonadjacent in the physical graph. This still leaves $`\Omega(r)`$ choices by the fixed degree bounds. Keep the paths themselves, including long paths. Add the exterior vertices of each retained path to its endpoint zone. Other exterior vertices have constant pinned addresses. Any physical group still touches at most as many enlarged zones as it has vertices. **There is no bound needed on the lengths of these paths.**

## Reach a chosen vertex inside a zone

Use the [first-terminal flow](locations.md#route-the-switch-to-the-requested-location) for these zones. This supplies one local bit per selected zone, with its own variable index, sourced at a different owned position for every destination. The following modifications keep the indexed copy and equation tuples of [the socket realization](zones.md#a-local-realization-on-the-existing-socket-cycles). Use one extra tuple leaf in the endpoint zone with the variable index on the preceding cycle edge and an unused index on the following one. It reads the bit from the preceding variable tree.

1. **A tuple is the endpoint.** Choose the indicated tuple itself by the index permutations in [the location proof](locations.md#route-the-switch-to-the-requested-location). It can occur at any socket. The outgoing index is reserved for this purpose, with link entry unused if present.
2. **An interior of a cycle cell tree is the endpoint.** Use the socket where this cell is on the following cycle edge. Reserve this cell index as unused on that edge, consistently at both sockets. Use the extra tuple leaf just described with this following index. Pass its incoming bit into the chosen tree along the unique path to the endpoint.
3. **An interior of a link cell tree is the endpoint.** Its zone is the end owning that interior. Reserve the given cell label as unused on the link. At the socket in this zone take the extra tuple with this link entry. Carry the bit along the path in that cell tree from this leaf to the endpoint. Every interior on it is in the assigned zone. No edge to the opposite end is used.
4. **A unit tree interior or anchor is the endpoint.** Use the reserved socket and pass the bit from its extra tuple along the unit tree path to the endpoint.

For cases 2 through 4 use equality between the incoming bit and the first path edge at the extra tuple. In all cases pass the bit onward to the designated physical vertex by equality on the exterior path when present, starting with the previously unused request edge at the endpoint. If the path has length zero the endpoint is itself the designated vertex. Use the optional row **only at the designated vertex**. This row always permits zero, and permits its one incoming unit exactly when enabled. All incidences outside the specified uses stay at zero before translation.

There is room for all these reservations since the budgets for the two flows, the networks and the check indices are strictly below $`q-2`$ per relevant edge. The additional path inside a zone uses an otherwise unused tree, or no tree at all. Setting the extra tuple's outgoing label aside prevents a collision with a copy or check tuple. A reserved link label is kept free consistently, including at the other socket. The separation of zones excludes competing local requests. The translation sending each optional port to its prescribed physical label is well-defined because the designated physical vertices are nonadjacent. All route choices, label reservations and translations are fixed before choosing the later data attachments.

## Why the same projection still works

With open permissions the exterior paths simply copy a bit already available in their zone. In a set of at most $`N/2`$ whole enlarged zones, freedom of the requested bits follows by restricting a global primal assignment, carrying the values along the first-terminal routes and the added paths, and applying the local dual freedom as in [the simultaneous proof](simultaneous.md#why-every-small-boundary-sees-exactly-one-unit-per-switch). For two assignments with the same boundary, the primal difference vanishes by extension by zero. Following an added path backwards gives the difference at the local bit. Its first-terminal path ends at a zero owner difference or meets a zero boundary difference. Thus every controlled difference vanishes. On arbitrary physical subsets restrict for freedom and extend differences by zero for determination as before. The exact rank change per opened bit follows, even in groups cutting a new path many times.

Every other port, including every omitted port we did not use, is constant across the projected cube. Exterior path rows are fixed before the span data are routed. Apply [the marked-set argument](locations.md#keep-a-linear-fraction-of-the-specified-positions) to the $`\Omega(r)`$ remaining candidates. There are still at most $`C r`$ occurrences to pay for. Discard high-occurrence positions, thin owners and avoid shared tests as there. Mark both ends of each first-terminal route and all zones read by a test involving its optional port. The wiring on any fixed exterior path stays unchanged, even if its zone is removed for the purpose of further routing. The same bounded number of marked zones per candidate and disjoint copy trees leave $`\Omega(r)`$ positions with one common count increment. Decrease $c$ in (1) so $n$ uses at most half of them, leaving $`\Omega(r)`$ padding bits. All conditions of the [window extraction](simultaneous.md#extracting-the-interval-without-charging-for-any-hypothetical-answer) hold. This proves (1).

## What an unrestricted solution would still have to do

With $`r=\Omega(v)`$ the [all-orders and subsequence exponents](simultaneous.md#consequence) are unchanged. At $`P^8`$ the direct direction gives $`O(n^{16}\log^8 n)`$ on a growing window from a growing saving. At fixed $a$ use $`O(n^{2a}\log^a n)`$. As before the reverse comparison from a window exponent $b$ uses any $`a\gt\max(b,2)`$ via singleton ranks. Thus there is equivalence of the existence questions over some fixed exponents for this observation class.

For example, let $r$ count all input ports outside the union of the input cones of the NOTs. The hypothesis holds with no counts needed, without any restriction on the part of the circuit using those ports after the last NOT. If $`r=\Omega(v)`$, an all-orders diverging saving forces the common polynomial degree for growing span windows. Even $`r=o(v)`$ suffices if $`r/2^k\to\infty`$ and $r$ is at least a fixed positive multiple of $`\sqrt{v/\log_2 v}`$. In the second case use $v$ of order $`n^2\log_2(2n)`$ with a sufficiently large constant.

Under the **additional unresolved** assumption that for each fixed exponent some fixed window width eventually defeats that exponent on every input order, a quantitative consequence is
```math
r=O_a(2^k+1)
```
for every size-$`P^a`$ separator, with fixed observation bounds. Otherwise take a subsequence with $`r/(2^k+1)\to\infty`$ and put $`n=\lfloor c'\min(r,\sqrt{v/\log_2 v})\rfloor`$. If $r$ is subpolynomial this choice alone would give no fixed power comparison in $n$. Here use the [three-premise lower bound](groups.md#model-constants-and-dependencies), which forces $`2^k=\Omega_a(v/\log_2 v)`$, so $n$ is of order $`\sqrt{v/\log_2 v}`$. A fixed window defeating an exponent strictly above $`2a`$ then contradicts (1). This last conclusion thus also uses the three lower inputs. With $`r=\Omega(v)`$ the three lower inputs are unnecessary for the implication to windows.

This provides a test for incomplete dependence on locations. It leaves open arbitrary dependence on essentially every port and does not establish a window lower bound or a diverging saving.
