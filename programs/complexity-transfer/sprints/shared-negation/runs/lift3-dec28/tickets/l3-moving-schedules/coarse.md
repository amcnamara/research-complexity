# One short scalar for all route counts under a local rank condition

**SPREAD · candidate for reuse.** Keep the [fixed comparison and costs](fusion.md) and the [installation](../l3-observation-height/installation.md) at `8c2d4153be33dd8b698a969d387994443207328f`. Use the same geometric **physical pieces** as in [the two sweeps](../l3-many-levels/switches.md) through `0079027df0c55f4d355b505175fe9be5f99a1d14`. Keep a uniform fixed upper bound on route lengths, as supplied by the constant cluster sizes and fixed walk length. Take minimum scale at least $`\lceil\ell^2\rceil`$. Allow the logical graphs, numbers of representatives, number of logical coordinates, switch sites, label assignments and nonswitch weights to change **after** the scalar is given.

Write $s_v$ for the number of logical binary coordinates incident to a representative $v$, and $r_v$ for the rank of the checks on its contribution vector. Thus $r_v$ is the codimension of the span of the local draws and pins. First assume

```math
 r_v=s_v/2+4 . \qquad (12)
```

This includes arbitrary independent local draws needing no extra pins, and all the mixed optional edges in [the interval construction](adaptive.md) at `90a92f6166142d2f3a39a16ea56bbc23b6a66f43` when the initial draws are independent. It allows unrestricted matrices at these ranks with the required dual distance and switch independence.

For $`h=\ell`$ or $`h=\sqrt\ell`$, **one** scalar of positive chain height $`\Theta(P/h)`$ and joint positive price $`O(P^5/h)`$ gives, on every such schedule,

```math
 \sum_{q\lt T}\Delta_q\ge T-O(P/h),\qquad F_0-F=0 . \qquad (13)
```

The joint decision at the seven-rank selector fits $P^8$. The discrepancy bound holds also in the pinned residual. Thus even **all** counts and independently chosen optional subsets in (10) can fail to find a low-discrepancy schedule. The actual zero loss concerns the full closures. Neither the scalar alone nor its changes are required to decide the full promise.

## Marks with bounded neighborhoods

Use the [positive certificates for terminals](terminals.md) at `42ea8f9a312b4af6f84649055a5d811c31f06d78`. A base variable is a switch if its copy pattern designates a permission leaf, even when closed. Every other base variable is a contribution. Each contribution has **one** terminal among its coefficients. Require a positive certificate for that terminal. All its other coefficients are now known to belong to local checks, since there is no second terminal for this contribution. Thus its complete column in the matrix of local checks is available, with rows indexed by possible private parity trees. This is a homogeneous column, independent of translations. A switch can join an existing terminal without changing this column.

Connect the two terminals of each coordinate along the certified route, as in the positive path test, enumerating paths of the given bounded length. A mark names the two terminals, route, two contribution identities, and both full local columns. Keep one canonical orientation, for instance by terminal index. Exclude any optional switch and all translation bits from the name. There is exactly one marked name per active logical binary coordinate. Multiple certificates of a name are ORed. A switch at this coordinate, including its identity, has its own positive flag attached to the name. Both marks and these flags are independent of the permission setting in all tests.

Let $I$ be the set of candidate names, $X$ the subset marked on the actual input and $`n=|X|`$. There are $O(P)$ names. Adjacency by sharing a representative socket has bounded degree, even on *candidate* names, since all names incident to a socket have bounded physical neighborhoods. At each socket use the finite catalogue of allowed **stars**, meaning sets of incident names with their columns. For an unoccupied socket this is empty and has rank zero. For a representative the column rank is $r_v$. The proof works more generally if at each socket the catalogue satisfies

```math
 q_v(S)=2\mathop{\rm rank}(S)-|S|,\qquad
 q_v(\varnothing)=0,\qquad
 q_v(S)\gt0\ \ (S\ne\varnothing),\qquad
 q_v(S)\le q_v(S')\ \ (S\subseteq S'). \qquad (14)
```

Here rank is taken on the columns of the star at that socket. Under (12) the nonempty value is eight. Each catalogue is part of the construction, independent of the layout ultimately selected. There is no condition on comparable raw words outside the installations.

Choose $`d=\lfloor c\ell\rfloor`$ with a sufficiently small fixed positive $c$. Work one bin at a time,

```math
 a\le n\le u=a+d-1 .
```

The positive constructions inside it need have the stated meanings only there. Use all bins starting at multiples of $d$. We will recover the signs needed for a projected switch test even though $n$ remains unknown.

## The rank calculation on extra coordinates

Take a nonempty connected set $J$ of at most $d$ candidate names. For a proposed active star pattern $Y$ around $J$, require all of $J$ active. Use the full stars at every endpoint of $J$, including all neighboring names. Write $J_v$ for its incident subset. Put

```math
 b_v=\mathop{\rm rank}(Y_v)-\mathop{\rm rank}(Y_v\setminus J_v).
```

The local check space contains exactly $b_v$ independent checks supported entirely on $J_v$, by taking the kernel of restriction to the other columns. Embed those checks at each end into the coordinate space on $J$. Require that these spaces at different sockets sum directly. This condition is automatic for a true installation. A dependence gives equal values on the two ends of every edge of $J$, hence a nonzero vector of the global dual supported there. Each participating check is local, and a nontrivial dependence uses a nonzero local vector. The distance bound exceeds $d$ for all pieces eventually. In particular

```math
 \sum_v b_v\le |J| . \qquad (15)
```

Suppose $J$ is disjoint from $X$ and the proposed stars agree with $X$ on all neighboring names outside $J$. Now $`X_v=Y_v\setminus J_v`$. By (14),

```math
 2\sum_v b_v
 =2|J|+\sum_v(q_v(Y_v)-q_v(X_v))\ge2|J| . \qquad (16)
```

All differences must vanish. In particular no new representative occurs, and the pure checks span the full space on $J$. If no coordinate of $J$ has a switch, any homogeneous variation satisfying just the local checks at the endpoints and equality of contributions across $J$ vanishes on **every** coordinate of $J$. Indeed the common edge values are orthogonal to the pure checks. Outside contributions need not be known. The same argument permits arbitrary shifts in the inhomogeneous equations since it applies to differences.

## A positive search for missing names

For a fixed root name $i$, start at $`J=\{i\}`$. All nodes are connected sets containing $i$ of size at most $d$. The search uses a table of proposed star patterns as above, with extra requirements specified for each application below. At each node take the OR of the following two tests.

1. The marked count **outside** $J$, plus $`|J|`$, exceeds $u$.
2. If $`|J|\lt d`$, for **every** proposed pattern, either an actual positive mark on these stars is absent from the pattern, or **some** name of the pattern outside $J$ gives a successful child on adjoining that name to $J$. Additional conflicts with already recovered signed data may also be used.

The second test is false at size $d$. Membership in a proposed pattern is a hardwired index test. No missing raw mark is queried. Each child is adjacent to $J$. Reuse a node for each rooted set regardless of the order of adjoining names.

* **Soundness.** If the root is real and the actual stars pass the extra requirements at every $`J\subseteq X`$ visited along real names, then the search fails. The first count cannot exceed $u$. The actual pattern has no conflict and each child it offers remains inside $X$. Use descending induction on size.
* **Completeness for absence.** Suppose the root is absent. Stay on $J$ disjoint from $X$. At size $d$ the outside count suffices. Earlier, if every nonconflicting proposed pattern must include a further name absent from $X$, choose it in that pattern's OR. This proves success by descending induction. To justify this condition it suffices to rule out a pattern agreeing with $X$ everywhere in its stars outside $J$, precisely the case of (16).

First recover representatives. For a socket $v$ take the AND of the searches on **all** possible names touching $v$, imposing (15) with directness and no other extra requirement. For an actual representative one real incident name defeats the AND. At an absent socket a pattern agreeing outside $J$ would introduce the new representative $v$, impossible by (16). The AND therefore gives the negative sign of representative presence. The positive sign uses an incident mark. Count the representatives in both signs to get the number $m$ of switches. As in [the terminal count argument](terminals.md#recovering-the-invisible-counts), at exactly $m$ marked switch identities on named coordinates, an omitted count supplies every opposite switch flag. In particular we can test both presence and absence of a switch on any name positively.

Next, for each root $i$ require in addition that the pattern respect the recovered switch data on the incident names, and allow a homogeneous variation nonzero on at least one contribution of $i$. Impose the local check equations at the endpoints of $J$ and the coordinate equations on $J$, with switches free where installed. Use arbitrary exterior contributions in those stars. All these are finite tables on the proposed stars and switch patterns. For $J$ disjoint from $X$, no name in $J$ has a switch under the signed data. Hence a pattern agreeing outside $J$ is impossible by the vanishing conclusion of (16). This second search certifies every absent name. It can also succeed on present names which have already been forced locally. The next step handles that ambiguity.

## Both signs of all remaining coordinates

Define a decreasing iteration on active sets, initially $X$. For a provisional set $S$, retain a name $i$ of $S$ if for **every** connected candidate set $J$ containing $i$ of size at most $d$, the homogeneous test just described can vary some contribution at $i$ using only names of $S$. More explicitly, allow values on each potential contribution in the endpoint stars, set the values outside $S$ to zero, sum columns there, and require equal endpoint values on each name of $J$ except where a free switch permits a difference. Ignore equations at other sockets and use zero on absent names. Including candidate sets with missing names is harmless. Every actual global homogeneous solution satisfies all these local equations by restriction.

The resulting map $f$ is increasing as a function of the allowed set and $`f(S)\subseteq S`$. Implement it positively by listing the supports of admissible variations, testing membership in $S$ for their nonzero entries. Use the known switch signs. The greatest fixed point $L$ below $X$ is reached within $`|I|`$ rounds. Every global homogeneous solution has support in $L$ by induction. At any $`i\in L`$, the actual stars pass the second search's variation requirement at every real node by the fixed point property, so that search fails.

Let $Y$ be the set on which the second search fails. We have positive signals for its **complement** and know

```math
 L\subseteq Y\subseteq X,\qquad f^{|I|}(Y)=L .
```

The equality follows by monotonicity and $f(L)=L$. Compute the complement of this second iteration by dualizing gates, interchanging AND with OR and the two signs on known constants and switch flags. Consequently both signs of $L$ are available with **positive gates only**, despite not having both signs of $X$.

## Recovering actual fixed values

The projection calculation needs the forced incidence values on removed coordinates. These are available without guessing their original presence. Use only the same tuple leaves and tree interiors as the [tree detector](trees.md#reading-the-tuple-leaves). Positively open both values at each recognized permission, keeping all other incidences there unchanged. This is done by adding the port with the designated bit toggled, gated by the permission mark and the original port. Keep a separate copy of the raw permission lists. The opened system has a solution in both trial laws including after deletion.

On these opened lists iterate the following operation for $`|I|`$ rounds. At each vertex and for every connected physical set of at most $K d$ vertices containing it, require a locally agreeing assignment using its proposed tuple, with the other tuples taken from the previous lists. The boundary is free. Intersect all these tests with the previous list. A disjunction of local assignments and conjunction of the required ports implements each test positively. Choose the fixed constant $K$ to include all the following wiring for any $J$ used in a single step.

* The local checks at its endpoint representatives, their variable copies and all their leaf tuples.
* The terminal equations at those sockets and complete channels for coordinates of $J$, with the relevant switches, bridges and shifts.

All these have size $`O(|J|)`$ by bounded socket capacity, fixed cells and bounded routes. If the union is disconnected, use each component separately. Two assignments differing on a particular incidence of one component can be extended to this union using the same global solution elsewhere.

Every global solution survives. Inductively, after step $k$ each actual coordinate removed through step $k$ of $f$ has both its contributions fixed at their participating leaves. Its switch value, if any, is also fixed. Indeed for a newly removed coordinate take a failing set $J$. Any two local assignments on its wiring have difference obeying the homogeneous equations on the stars and on the coordinates of $J$. Previously removed contributions there cannot differ. Thus a difference on either contribution would have passed the failed test. The switch is determined by the two contributions and the parameter equation. Equality copies propagate these conclusions to the required leaves. This proves the induction, including the case of a name in $J$ absent from the actual wiring, where its formal values were zero.

For $`i\in L`$ read its exact pattern and translation information by positive matching, with a default selected by the now known absent sign for $L$. For each check meeting such a contribution, all its other coefficients outside $L$ and unused leaves give fixed incidence values. Either value is obtained by OR of the corresponding ports in the iterated lists. For the retained terminals use the exact channel and shift tests, including the switch coefficient when present. Include all reduced local checks and terminal equations on the retained coordinates. Discard rows with no retained variable. For a switch on a removed name, read its forced address directly at its opened permission by the same iterated lists.

This reduction is exact. Every global solution supplies the fixed values. Conversely fix one such solution for the omitted part and substitute any reduced solution in the retained variables. The fixed values shared with the omitted part agree by construction, the mixed checks hold, and the copy paths and parity interiors extend by the individual equalities and parity sums. This gives an opened solution. Hence the unique required switch vector follows by the [projection argument](trees.md#reading-the-tuple-leaves), with both signs computed by binary elimination on the reduced data. Check each required bit against its **raw** permission list. The resulting flag changes on every moving deletion in this bin and no fixed deletion. Obtaining the forced values before elimination matters. Arbitrarily discarding the added coefficients in (8) can change the old right sides.

## One scalar, price and exact loss

Clip each bin's flag $J_a$ by

```math
 [n\ge a+d]\ \lor\ ([n\ge a]\land J_a).
```

The count is unchanged on deletion. The flags are monotone even away from the installations because every actual gate is positive. Use the sum of all such flags over all pieces and bins plus $`\lfloor R/\lceil h\rceil\rfloor`$ for the exact old group rank $R$. The union of piece sizes is $O(P)$, so there are $`O(P/d+\log P)=O(P/h)`$ terms. All thresholds are shared. The full range and the positive release sweep give height $`\Theta(P/h)`$.

There are at most $`O(P C^d)`$ rooted connected sets in each search or propagation table, for a fixed $C$, by walking a spanning tree. This also holds for sets of size $Kd$ on the physical graph after increasing $C$. All local patterns, checks, child lookups and assignment tables together add just another constant to the exponential base. An outside count costs $O(P^2)$ even built separately for each set. There are $O(P)$ propagation rounds. The other omitted counts, selection tables and signed elimination cost $O(P^3)$ together per bin. Thus $`O(P^3 C^d)`$ per bin suffices for a common fixed $C$. Choose $c$ so $`C^d\le P`$ eventually. Counting the flags and rank thresholds quadratically gives the claimed $`O(P^5/h)`$ joint price. The same constants work on every sufficiently large order independently of any desired saving. The fixed host constants can be large.

At every assigned time a flag changes on the moving trial. The whole fixed change sum is $O(H)$ by the two coupled positive chains, including overlapping reads. This proves the first part of (13). As in [the tree detector](trees.md#all-covered-times-for-one-producer), no flag reads the core, including in the physical local checks. Use the unread crossing core conflict and release sweep of that proof. The rank summand agrees at every paired rank, giving $F=F_0$ even with optional exact rank. The joint grid price is $`O(P^7)`$ with the decoder. For a fixed translated trial in [the optional family](adaptive.md), every subset has a changing flag, including when a different bin is responsible. The density of common cuts follows there from (9)–(10) and the height bound alone.

## Existence and failure of the local rank condition

The rank hypothesis is feasible at every sufficiently large scale. In the [conditional avoidance proof](adaptive.md#varying-a-linear-number-of-routes-in-place), add one bad event per representative that its draws are dependent. At degree with $s_v$ incident coordinates the probability is at most $`2^{-s_v/2-4}`$ by exposing the rows in order. Since $`s_v\ge 2^{12}`$, one more event of bound $`2^{-100}`$ per vertex still leaves the neighbor sum below $j/4$ and the same induction applies. In (8) the newly assigned halves give independent new rows, keeping (12) throughout.

**A genuine failure of (16) for allowed draws.** On the first graph pick one optional edge with endpoints $v,w$. Choose full-rank old draws as just described, also avoiding short dual words after dropping the last draw of $v$. It suffices to test the latter dual, where each connected-set probability is at most twice the old one. In the smaller layout replace that last draw by a duplicate. Thus $q_v$ is ten instead of eight. Choose the switch units independent modulo the **full** old sum space.

In the larger layout keep the reduced old span. Add the usual $`b_0/2`$ new freedoms at each end. At $v$ also allow **one** extra free coordinate on the half assigned to $w$, restoring the normal number of independent draws. Both ends can now vary on that coordinate. Keep it independent of all old variables. All local columns on old coordinates and all switch positions persist. Equivalently the new sum space is the reduced old sum space times the full new coordinate space, so the distance and switch assumptions persist. No short-word pins are needed. The small closed addition of $b_0$ coordinates has only $b_0-1$ independent pure checks. One genuine homogeneous variation survives, even if the identical old data are available. Since $d$ grows, both layouts can fit one interval of length $d$ eventually. This example defeats the new vanishing argument. The fact that its extra freedom can be ignored by a circuit tailored to these two layouts is why it does not decide the unrestricted problem.

[Coarse.lean](Coarse.lean) checks both bounded search inductions, the two iterations from nested starts and the rank comparison arithmetic. In the search lemmas the table may be restricted to rooted reachable sets by giving irrelevant nodes arbitrary witnesses for soundness or no proposals for completeness. [coarse.py](coarse.py) tests 2,156 extension clauses, 225 seed labels and 1,643 pairs of starting sets, with 122 upper starts needing repeated propagation. Its small two-end systems use a common local row space of minimum weight four, translated into checks on two optional pairs, and include a rank failure. It starts after physical recognition. The graph, directness and wiring proofs, cost and interpretation on the closures remain hand arguments.
