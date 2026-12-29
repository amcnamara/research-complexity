# Charging the recovered rank even with a nonzero kernel

**PRIOR · compare · candidate.** Combine [counting by fibers](count.md) with [compressed states](states.md). This removes the requirement $`\ker B\cap H=0`$ from the sufficient guard in that construction. It works on a tree whose actual number of crossing edges can be linear. The cut hypothesis concerns the **surviving** states and is needed only on inputs to be accepted. The circuit still rejects every physical negative in the interval.

## Improved guard

Use the bounded cells and all notation of [the state theorem](states.md#charged-dimensions). Set $`D=\sum_i d_i`$ in this calculation, $`R_H=\dim B(H)`$ and $`m=\dim H`$. Let $Y$ be a fixed linear space of edge assignments in the primal system and let $`h_Y`$ be the dimension of the words in $Y$ satisfying every local direction condition. Taking $`Y=0`$ always works and costs nothing. The new sufficient positive condition besides pins, compatibility, nonempty lists and $`r_*\le r`$ is

```math
 |x|-D+h_Y+R_H\ge T-s .                                     \qquad (1)
```

Indeed the transpose of $B$ sends local directions to edge discrepancies. Its kernel is isomorphic to the matched direction assignments on all edges. Hence

```math
 s_*=\dim\mathop{\mathrm{im}} B-R_H\le D-h_Y-R_H.
```

Equality holds when $Y$ contains all matched directions. The last bound need only be small enough on guarded failures. If $`|x|=a`$ one needs $`D-h_Y-R_H\le s-w+1`$ for (1). No extra bit is spent for each nonzero kernel coordinate.

The term $`|x|-D`$ already has positive unary tables. For $`h_Y`$ one may use the positive count on [a fixed bounded-cut realization](count.md#charging-a-projection-of-the-external-values) of the restrictions defining $Y$ together with the local directions. Read the common value at both ends of an edge, with equality copies for auxiliary tests, and subtract the dimension of fixed auxiliary choices at zero. This costs $`O(P^2+P4^t)`$ at joint cut size $t$ and a linear number of bounded-degree sites. One can also use any positive lower estimate of $`h_Y`$, weakening (1) accordingly.

We construct a positive **lower** estimate of $`R_H`$, exact on all inputs with $`r_*\le r`$. Thus the circuit testing (1) is sound on every word of the band even if arbitrary ranks occur on the negatives. [Image.lean](Image.lean) checks the guard inequality and the extremal image count below.

## Count the homogeneous words in a cut

Work temporarily on absence bits with zero shift and no activity or parity flags. Compute the [compressed tables](states.md#small-tables-even-on-large-cuts) for the surviving homogeneous states. They contain every true record on all masks. At small dimension they give the exact entrywise unions on every map.

Let $`q_S=\dim(H[S]\cap\ker B_S)`$. The leaf numbers are zero since internal edges of cells have already been eliminated. For children $A,C$ let $J$ be the set of legal pairs of their surviving states sending the parent state to zero. This is a linear space. Then

```math
 q_S=q_A+q_C+\log_2|J| .                                   \qquad (2)
```

In fact the image of $`H[S]\cap\ker B_S`$ under the two child state maps is exactly $J$. Given such a pair, [exact gluing](states.md#exact-merge) gives a realizing word of $H$ satisfying the two interior conditions. The parent state is zero, so subtract its summand supported outside $S$. Both child states and all incidences inside are preserved. The kernel of the pair reading splits into words supported inside the children by the shortening identity of that same merge. Each obeys the corresponding interior conditions. This proves (2).

## Intersect before counting, maximize after counting

At a merge use one family of common child indices as before. For every **destination** index ask which ordered pairs of its short values are images of $J$. For each such pair use an AND over **source** indices of the following tests.

For one source index try all pairs of its occupied entries. Using their long-coordinate possibilities, test that the legal-pair equations, the zero parent equations and the prescribed two destination values are individually possible. OR over the tried entries. These are exactly the positive linear tests on sets of bits used for computing parent digits. Independent tests of many equations can overestimate a simultaneous test.

Each source preserves every true destination pair. At small dimension a common injective source makes all occupied entries singletons. Its calculation is exact for **every** destination. Thus after the AND the resulting pair table at each destination is precisely the image there, even when that destination collides. Count the occupied pairs separately in each destination table. OR the count thresholds over destinations. Every true image has size at most $`|J|`$ and an injective destination on both child spaces attains equality. Reading thresholds at powers of two gives exactly the correction in (2). A single chosen destination or the minimum of these counts can understate the correction. [The finite control](intersect.py) includes both collision effects.

For larger dimensions add a conservative test. Besides injectivity at small ranks, arrange that at every node of rank greater than $r$ at least one map has more than $`2^r`$ occupied values. Indeed on each such mask fix any subspace of dimension $`r+1`$ of its true surviving state. A random map to $`r+3`$ bits fails injectivity on this subspace with probability at most one quarter. The same union bound over masks and nodes gives $`O(P)`$ indices simultaneously for both requirements. Test occupancy on the **computed** tables, which never omit true records. If any count exceeds $`2^r`$, set every unary cut of the final kernel dimension through $m$ high by OR. At small rank exactness excludes this overflow. Otherwise the root receives the whole allowed upper bound $m$. This needs no negation of an overflow signal.

Thus the result on absence bits upper-bounds $`\dim(H\cap\ker B)`$ everywhere, with equality at small rank. Dualize and reverse the cuts in $`[0,m]`$ to get the promised positive lower estimate for $`R_H`$. This proof uses a direction of approximation appropriate to the exterior charge. An underestimate of the kernel could let a negative pass.

## Price and scope

At each merge the number of source and destination index pairs is $`O(P^2)`$. For each, $`O(4^r)`$ source entry pairs use $`O(P^2)`$ gates apiece for all fixed equations and short output digits. Send each to $`O(4^r)`$ destination pairs at $`O(r+1)`$ additional cost per possible destination. Include OR and intersection gates. Counting by unary tables costs $`O(P^2 16^r)`$ over all nodes and indices. Adding all the exponent corrections can use ranges $`O(r+1)`$ per merge, costing $`O(P^2(r+1)^2)`$ gates in total. The full extra price including the homogeneous pass is bounded by

```math
 O(P^5 4^r + P^3(r+1)16^r + P^2(r+1)^2).
```

For $`r\le\ell`$ this fits within $`O(P^6 2^{2r+s})`$ including the original shifts and decision. Add the cost of the chosen primal lower estimate once. In particular $`2r+s\le3\ell/2`$ and $`t\le3\ell`$ fit $`O(P^{15/2})`$. The original whole-space version without any guard remains cheaper for its stated duty.

For instance take all sockets separately, with each owner's cycle contiguous in a sequential order. Besides links between owners, distinguish the cycle edges. On every cycle edge force the same bit at both ends. Give each link a fixed bit at its later end and both choices at its earlier end independently of all other incident links. Take the interval near half of all tuple permissions above the pins, with sufficiently small fixed margins. Each socket has at least the square of the fixed alphabet size in positions and at most eight binary tuples. Thus nonbinary padding alone realizes the bottom weight. Use $H$ containing every edge coordinate except one forced cycle edge. Its kernel on the remaining cycle edges has linear dimension. At every prefix cut, the only surviving crossing slopes are on at most two edges of a partially traversed cycle. A single leaf has at most three. Indeed a crossing link has a freely varying earlier end and hence slope zero. The state is the crossing word since $H$ is a coordinate subspace. Here $`D=R_H`$ and $`Y=0`$ suffices. At bottom width allowance $`s=w-1`$ the new guard passes even though the earlier injectivity guard always fails. Use zeros for the forced bits to get a short-path row, or any compatible choice with the desired short paths. This example tests the change to that guard. It also admits other simple decisions.

For the [adverse layouts](switch.md) the exterior loss itself obeys the large-cut lower bound when added to the surviving rank. Improving its upper estimate therefore leaves that obstruction intact. Global restriction by a different verified space as in [the paid decision](kernel.md) escapes it.
