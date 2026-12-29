# Splitting either tail among many destinations

**Candidate · circuit.** The [direct obstruction](transport.md) has a stronger form at the [reviewed NOT budgets](scale.md#all-sufficiently-large-orders-and-the-reviewed-subsequence). Each of the two implementations (18) separately admits the following test. A list of $`2^{o(P)}`$ maps cannot transport **even by covering one sign in pieces** unless some target has length $`\Omega(P)`$. This holds on all sufficiently large orders at $`k\le\lceil\ell\rceil-17`$ and separately on the stated subsequence at $`k\le\lceil\ell\rceil-18`$. The respective gate costs $`O(P^6)`$ and $`O(P^7)`$ fit the literal $`P^8`$. For the [implementation with reversals](ranks.md#the-actual-six-additional-comparisons) the conclusion holds for lists of $`o(\sqrt P)`$ maps. Each experiment fixes one physical decision for every map, interval, source and test.

## Cover promises and scope

Use [the original residual, physical model and demands](activation.md#physical-comparison). Take any [intact source](order.md#source-and-transport) with $`F\le a\lt z\le N`$. Only the required answers in the band are needed. In particular two consecutive **ranks** suffice. Let $E$ denote the required successes and $D$ the required failures. For map $i$ set

```math
           A_i=X_{p\ge l_i},\qquad B_i=Y_{p\le h_i},
           \qquad 0\le l_i\le h_i\lt 2^k .
```

The maps $`\phi_i`$ from the same source to physical words can have entirely different destinations. Choose one of two requirements for the list.

* For a positive cover require $`\phi_i(D)\subseteq B_i`$ for **every** map. Each success must reach $`A_i`$ under **some** map.
* For a negative cover require $`\phi_i(E)\subseteq A_i`$ for **every** map. Each failure must reach $`B_i`$ under **some** map.

The unrequired images can be arbitrary. The covering map can depend on the word. The entire list, including its circuits and target intervals, is fixed before testing the words. There is no common location, group, label, count or rank condition. Allow constants and raw wires, arbitrary fan-out and up to $cP$ gates per map, for a sufficiently small absolute $`c\gt0`$. Even arbitrary binary functions as paid gates satisfy the obstruction. A free wire carries its input unchanged.

For positive maps these promises justify substitution by OR or AND of positive tests of the respective tails. A single wire map to one target preserves $`S=P^8`$. In general charge every physical gate of preprocessing, the substituted tests and the combining circuit, counting identical shared producers once. Even several calls at the same target can overspend $S$. We impose no resource condition at all on a potential separator of each target in proving the geometric obstruction.

In particular if each proposed hard interval is separately justified by a cover with the indicated list size and that one target, the entire disjoint packing has size $O(1)$. The source and the choice of sign can change between intervals. The constants are uniform over the allowed sources. Here $`2^k=O(P)`$, and each such target must consume a fixed positive fraction of $P$. An arbitrary interval certified by some other argument is untested.

## A common distribution and its neighbors

Select one free large task as the decision, with the [other tasks pinned as in (1)](activation.md#one-installation-many-permissions). Choose a connected set of a small fixed positive fraction of its owners by growing along links. This is possible by connectivity and the fixed cycle replacement. Include their whole socket cycles and all links between them to form a connected graph $G$. Both the number of owners in $G$ and the number outside it in the task are $`\Theta(P)`$. Each owner has [one reserved socket of degree two](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). For the following descriptions use two symbols $0,1$ out of $`q_*=2^{32784}`$.

* In $G$ allow every tuple with binary symbols on its edges, symbol zero on all other incidences, and local parity $`x_u`$ at socket $u$. Give the reserved sockets parity zero and use $`n=\Theta(P)`$ independent bits at the other sockets. Outside $G$ in the task enable only the zero tuple at every socket.
* Permute the names of the $`q_*`$ symbols on each of the two cycle edges at every reserved socket, using the same permutation at the other end of the edge. Use independent uniform permutations. No two reserved sockets use the same edge. All symbol descriptions refer to names **before** permutation. This changes only the permissions, leaving the physical host fixed.
* For a positive cover use the $s$ reserved sockets **outside** $G$ in this task. For a negative cover use the $s$ reserved sockets **inside** $G$. In either case $`s=\Theta(P)`$. At each of these sites allow additional permissions for pairs whose two symbols are both outside $`\{0,1\}`$. Call the representatives with none and with all enabled low and high respectively.

Any subset of those additions has zero effect on feasibility and on every old group projection. In a feasible local coefficient assignment the neighbors use neither of the extra symbols on the respective edges. Thus the extra coefficients sum to zero for each row and column of their array. Their total is zero, including at a socket with a unit tree. They can all be erased simultaneously with no change of any boundary bit, since the two cycle cells and tuple vertices stay within one owner. Conversely extend by zeros. **Individual coefficients can be nonzero** on a rectangle.

As in the [tree calculation](order.md#one-opposite-profile-contains-a-parity-cube), label-one sums on $G$ are consistent bits at demand one. The sign is success exactly at even parity of $x$. For sufficiency solve the parity equations on a spanning tree, using zeros on the other edges. For necessity sum over $G$, since unused symbols can be removed and unused incidences are pinned. This also proves the same assertion after changing one prescribed charge on $G$. Here the charge is only a condition on permitted tuples, distinct from the fixed singleton charge of the host.

The zero-padding rank $`R_0\le F`$ is common to all choices. The cycle relabellings are internal to one owner, preserving the projections by the cell equations. To toggle one bit in a group follow a path in $G$ to its first exit from that group, which exists since $G$ grows and groups are bounded. After deleting extras swap the two symbol names on the path as in the tree calculation. This permutes boundary coordinates and preserves every local demand. In particular a reserved intermediate socket has both incidences toggled. Use one identical prefix length $j$ throughout each test.

1. For positive covers set $`j=a+1-R_0`$. Sample uniform even $x$ at the low representative. At **each** of the $s$ sites deleting the sole allowed tuple changes success to failure. No unit propagates through an empty socket.
2. For negative covers set $`j=a-R_0`$. Sample uniform odd $x$ at the high representative. At **each** of the $s$ sites adding the permission for $(0,1)$ changes failure to success. Indeed change the local parity there to one and solve on $G$. The desired tuple is either $(0,1)$ or $(1,0)$. In the latter case use the sum of the three coefficients on $(0,0),(1,1),(0,1)$, giving the same two marginals and total over the binary field.

The [one-permission estimate](transport.md#every-permission-must-be-read) puts every one of these neighbors in $[a,a+1]$ at the **same** prefix. All opposite representatives, including partial extra settings, also stay in the band. In particular every required sign and every sensitive neighbor is in the original residual. Each direction uses one fixed law for the entire list. These are proof distributions only. No circuit sees a choice of relabelling or receives a conditional answer.

## One map on the common law

Consider a single map sound on the entire opposite sign. Call a permission read if it goes to a gate input directly or to a direct output. If the map covers the sampled word, every one of the $s$ sensitive coordinates above must be read. Otherwise it maps an opposite neighbor to the same word, contradicting $`X\cap Y=\varnothing`$. At each site the sensitive coordinate is uniform among all $`q_*^2`$ pairs, independently across sites and independently of $x$. If there are $`m_u`$ unread positions at site $u$, the coverage probability is at most

```math
              \prod_u (1-m_u/q_*^2)
                      \le \exp(-\textstyle\sum_u m_u/q_*^2).
```

If at least a quarter of the $`s q_*^2`$ positions are unread this is exponentially small. In the other case, **for every choice** of permutations at least

```math
                s(q_*-2)^2-sq_*^2/4-2cP\ge\epsilon P                \qquad (19)
```

extra permissions are read and have no direct use at any paid gate. Fix $`\epsilon\gt0`$ uniformly by taking $c$ small. Each of these permissions appears directly at a distinct output position.

For a positive cover keep the sampled low settings at $u(x)$ and turn on only these extras to make $v(x)$. For a negative cover keep the sampled high settings at $v(x)$ and turn off just these extras to make $u(x)$. Extend the definitions to **all** $x$. Conditional on the permutations the switched set is fixed before seeing $x$. Thus (17) holds for this map with $`d\ge\epsilon P`$, simultaneously at all $x$. Every gate of the map has identical value between representatives. The auxiliary representative can depend on the map since the map is sound on every input of the opposite sign.

Fix the at most $2cP$ bits of $x$ directly entering gates via permission literals. The remaining cube has $`n'=\Omega(P)`$ bits by choice of $c$. At each representative the physical inputs to the order computation are now constants and literals. The conditional distribution is uniform on the specified parity of the remaining cube, possibly flipped by the fixed bits. This calculation holds for every fixing, with no conditioning loss.

## The two floors allow one threshold

For (18) put $`d'=\lfloor d/B\rfloor`$ and $`T=R/u+(|x_{\rm phys}|+b_1)/B`$ on a physical word, where $u$ in this formula is the window width. Abbreviate the endpoint labels to $l,h$. Write $`p_L,p_H`$ and $`T_L,T_H`$ for the actual order and the score on the two images. Then

```math
              p_H\ge p_L+d',\qquad p_L\le T_L\lt p_L+2,
                          \qquad p_H\le T_H\lt p_H+2 .
```

Suppose $`h-l\le d'-2`$. For a positive cover $`[T_H\ge h+2]`$ accepts every covered even point by $`p_L\ge l`$. It accepts no odd point by $`p_H\le h`$. For a negative cover $`[T_L\lt l]`$ accepts every covered odd point by $`p_H\le h`$. It accepts no even point by $`p_L\ge l`$. Both arguments use soundness at the other representative. Neither requires that the original sign be determined at the uncovered points by the target labels.

Each indicator is a single threshold of a sum of bounded-support functions with $O(P)$ interacting pairs, by [the raw-input comparison](transport.md#why-this-comparison-fails). Its interaction graph has an independent set of size $`r=\Omega(P)`$. Indeed in a random ordering take vertices earlier than all neighbors. Their expected number is $`\sum_i1/(1+\deg i)\ge (n')^2/(n'+2|E_{\rm graph}|)`$ by Cauchy–Schwarz. Fix the other variables arbitrarily. The resulting threshold is linear in these $r$ bits, since each summand now sees at most one of them.

A linear threshold accepting points of only one parity accepts **at most one point**. Orient each bit in the direction of increasing acceptance, choosing either orientation for zero weight. The accepted set is increasing. Any accepted vertex other than its top has an accepted neighbor of opposite parity. Thus even conditional on the prescribed parity the covered fraction is at most $`2^{1-r}`$. Average back over the fixed bits and permutations.

Consequently for some absolute $`\delta,\gamma\gt0`$ and all large $P$, every map sound on the opposite sign with $`h-l\lt\delta P`$ covers at most $`2^{-\gamma P}`$ of its test law. Take for example $`\delta=\epsilon/(2B)`$. This includes the many-unread case. A union bound proves that **at least $`2^{\gamma P}`$ maps** would be needed if all intervals were this short. No independence of maps is used.

The [conditional leading weight experiment](scale.md#what-if-a-growing-saving-is-found) works as well, with $`\eta`$ chosen below $`\epsilon/2`$ from (19). For endpoints in one prefix $`c_1`$, use $`[t_H\ge c_1+1]`$ for the positive test and $`[t_L\lt c_1]`$ for the negative test. Both are single linear thresholds after the stated fixing. Therefore the same exponential lower bound holds if every interval avoids the bounded set of cuts, with the additive physical prices and slack conditions in that experiment. This covers any hypothetical saving independently of its rate.

## Retaining the reversals

On the single implementation (5)–(7) with the [six dimension comparisons](ranks.md#the-actual-six-additional-comparisons), use $`[p_H\gt h]`$ and $`[p_L\lt l]`$ respectively for $`h-l\lt d`$. They again contain the covered points and avoid the opposite parity. Each is a Boolean combination of a bounded number of the sparse score thresholds. By [the edge estimate (14)](ranks.md#the-edge-calculation-with-overlapping-inputs) they change on at most an $`O(P^{-1/2})`$ fraction of edges. Every accepted point has all $n'$ incident edges changing and no two accepted points share an edge. Dividing by $`n'2^{n'-1}`$ bounds the accepted fraction of the specified parity by that same estimate. Thus lists of size $`\Omega(\sqrt P)`$ are necessary if all targets are short.

These statements concern transports of whole canonical bands. In particular they leave open maps with substantial processing of the permissions, circuits combining calls without either soundness condition, and hard restrictions selected after seeing the physical decision. The three lower premises supply no initial band at price $S$. No stronger unrestricted NOT bound follows from these exclusions.

[Cover.lean](Cover.lean) checks the opposite-neighbor constraint, the two rounding implications given the score comparisons, and the singleton bound on each oriented cube. [cover.py](cover.py) checks every subset of a small blocked rectangle, both neighboring moves on three owner cycles, ordinal gaps for two scaled denominators and linear thresholds on six bits. The sampling, interaction graph and physical implementation arguments are by hand.
