# Stability with a smaller loss budget

Use [the stable digit paths](../l3-joint-operands/network.md) and [the positive parity decoder](../l3-joint-operands/decoder.md) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. We give the constants and the composition argument because a small constant fraction of losses **per** change would accumulate over a growing route. Use [the current scales](section.md#setting) with $p$ vertices, indexed by $H$ binary digits.

## A deterministic graph lemma

Set
```math
   a=\left\lfloor\frac{s}{10^5(H+1)}\right\rfloor,\qquad
   b=\left\lfloor\frac{as}{1000p(H+1)}\right\rfloor,\qquad
   K=\text{least odd integer at least }8p/b .                           \qquad (3)
```
In particular $`b=\Theta(s/u^2)`$ and $`K=O(u^2)`$ for sufficiently large orders. The absolute constants are independent of any desired NOT saving.

For each vertex fix $K$ incoming sources so that for every set $X$ of size at most $`s/4`$, fewer than $b$ vertices have at least $`K/8`$ sources in $X$. Independent uniform choices with replacement work. At one vertex this event has probability at most $`2^K(s/(4p))^{K/8}\le2^{-K}`$. Union over $X$ and $b$ vertices costs at most $`2^{2p-Kb}`$. Use the same lists every time. These will carry only the common data needed to switch.

Use the ordinary binary butterfly on the same vertices. The designated path from $x$ to $y$ replaces digits by those of $y$ from left to right. It has $H$ edges, allowing stays. At a fixed level each vertex lies on exactly $p$ ordered paths by counting free digits, and each edge on at most $p$. For one source at each vertex in each layer there is at most one designated incoming edge, independent of any computation on the data. A common change on an edge may carry many separately identified fields.

Allow at most $b$ structurally bad vertices and at most $b$ bad directed edges between structurally good endpoints. All such failures can be unions over a time sequence of systems and all relevant indices. We identify occurrences of an edge by its position in the fixed graph. A structural defect is a failed mathematical guarantee on the system or change, not an arbitrary guess about its actual answer.

Suppose $I$ is an additional set of vertices with damaged input, $`|I|\le s/8`$. It may be chosen after seeing all failures. For any $X$ of size at most $`s/4`$ containing $I$ and all structurally bad vertices, declare unavailable the structurally bad vertices, vertices with at least $`K/8`$ sources in $X$ and vertices receiving any bad list edge from good endpoints. There are at most $`3b`$. Mark every butterfly route touching one of them, or using a bad butterfly edge. There are at most
```math
                  (3b(H+1)+b)p\le4b(H+1)p
```
marked pairs. Thus the set $`D(X)`$ of destinations with at least $`s/4`$ marked paths has size at most $`16b(H+1)p/s\le16a/1000`$. The map sending $X$ to the union of $I$, the structurally bad vertices and $`D(X)`$ is increasing and preserves the $`s/4`$ bound. Iterate from $I$ and the structurally bad vertices to obtain one fixed set $`X_*`$ with
```math
       |X_*\setminus I|\le b+16a/1000\le a,\qquad
       |X_*|\le s/4.                                                     \qquad (4)
```
At each destination outside $`X_*`$, counting all sources in $`X_*`$ and all marked routes loses at most $`s/2`$ sources. Neither the chosen set nor any indicator of success is an input to the circuit. The **same** set handles arbitrarily many uses with the prescribed union of failures. In particular (4) is an additive bound on further losses.

## Transport inside a group

Suppose each vertex holds the tables of [the local interface](section.md#setting) in its own projection. At this use all projections contain a common $D$ and observe the same local frame $J$, in the sense of [the change lemma](section.md#a-common-block-of-rows). The common fields at good maps consist of presence, $`JZ,z`$ and the indices. The separate fields of a reliable source are linear observations of $Z$ fixed at the given indices. Each receiver wants these observations evaluated on **its own pairs** at the same name and slot. Before using the shared selectors take the [protected index vote](section.md#price). Missing candidates give silence. At correct indices all sources outside $`X_*`$ are active.

1. Send only the common data of the current tables on all list edges. At each destination vote over the $K$ incoming flags separately, also requiring both index flags and matching slots. Outside the unavailable vertices strictly more than half the operands for this vote come through good changes from reliable sources. Each asserted common flag there is valid on a good map and every required common flag is exact at the true indices. The rank vote can only suppress other slots. In particular a vertex in $`X_*`$ may have reliable rebuilt data despite a damaged local table.
2. At every butterfly vertex use these **rebuilt** common fields. Attach the designated traveling flags from the preceding level, or from the local source at the first level, at matching list, name, map, label and indices. Gate each by complete common presence, and send it separately on the outgoing changes. The [one-pair property](section.md#implement-one-change) implies reliability by induction along each unmarked path from a reliable source. A corrupt separate observation cannot inhibit or validate any other. In particular we do not use the original locally damaged fields as a switch. There is no dependence on the messages being rebuilt.
3. At a protected destination attach the replies at each complete original row of a good map. By (4), at most $`s/2`$ sources are lost in the guarantee for that row. This is a bound for every destination outside $`X_*`$ separately. It suffices for parallel recovery of arbitrarily many messages provided every message has one position at each vertex of this group. Each message concerns the **one** pair at the receiving label.

For a message of $s$ bits we use a fixed linear code with $p$ positions from [the check decoder](../l3-joint-operands/decoder.md#correct-two-flags). Each position has 64 parity checks. For every set of at most $`2s`$ positions there are at least 60 times as many neighboring checks. With at most $s$ faulty positions and otherwise only true or absent flags, taking at least 33 supporting predictions from other coordinates of the checks gives only true or absent flags outside a new exceptional set at most a third as large. With exact correct positions the result is exact there. To recall the count, for an old bad set $E$ take up to $`|E|`$ positions each with at least 32 checks touching another member of $E$. On their union with $E$ at most eight times the union size incidences are at multiply touched checks. Thus there are at most $`|E|/3`$ such positions. Repeating to exhaustion gives safe flags on every bit, exact when the original good flags were exact. Cost for one message is $`O(p\log_2(2s))`$ including binary thresholds. The same code can be used on both axes of an $s$ by $s$ message. For at most $`s^2`$ faulty positions in its $p$ by $p$ encoding, fewer than $s$ lines have more than $s$ faults. Decode those lines' axis first, then the other axis. Total cost is $`O(p^2\log_2(2s))`$. No independence of observed errors is needed.

A local exchange with a constant number of messages of length $s$ needs $`O(p)`$ separate fields on any edge. Equation (2) charges $`\Pi O(ns^3)`$ over the group, including extraction, votes and decoding, since $`p=\Theta(s)`$ and there are $`p(K+2H)`$ directed edges. With $`O(s)`$ messages or $`O(S)`$ separate fields **in total across sources**, the charge is $`\Pi O(ns^4)`$. This latter price also covers gathering the entire $p$ by $p$ array at each receiver. We will pay it only a constant number of times per long change or large block. In both cases the extra gates for decoding at $`O(n)`$ names and $`2^q`$ labels per receiver are included.
