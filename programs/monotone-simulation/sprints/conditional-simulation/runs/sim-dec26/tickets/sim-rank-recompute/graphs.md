# A graph in which a surviving deletion forces the entire graph to survive

The [previous examples](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md) could lose almost all their helpers in one filtering round. Here fresh deletion endpoints have **minimum closed counts at every full-degree threshold**. The rest of the construction has to realize that minimum on moving matching positions as well.

## Sizes and motion

Let $`n=\binom v2`$, $`h=\lceil v/2\rceil`$, and use the following parameters. All slot and list indices start at zero.

```math
\begin{aligned}
d&=24\lfloor v/(24\cdot 16384)\rfloor\ge48,\quad H=66d,\quad s=h-H,\\[0pt]
r_0&=d/4,\quad r_1=7d/24,\quad I=[3d/8,5d/12),\quad
J=[15d/24,17d/24),\\[0pt]
B&=256d,\quad W=d+1+2r,\quad D=B+86d+3+17r,\quad M=B+116d .
\end{aligned}
\qquad (1)
```

Intervals designate integers. There is a joined clique $S$ of size $s$ and an active set of $`3304d`$ vertices. All edges between them are present. At least $`4954d`$ other labels are isolated, since $`v\ge 16384d`$. Residual degrees count neighbors in the active set. Full degrees of active vertices are residual degrees plus $s$.

Use blocks $`r_0\le r\le r_1`$, with a synchronization at the start of each and once more at $`r_1+1`$. There are three independent lists of advances in each block, one for each of the two main sides and one for matching. A list can advance each of its $d$ slots once in the block. For positive integers $b,T$ with $`bT\le d/48`$ use $T$ steps, choosing $b$ fresh centers from $I$ per list per step. Choosing $t$ uses the three slots

```math
t-r,\quad t,\quad t+r .
\qquad (2)
```

These triples are disjoint within a list. Only the center is in $I$. In the matching list slot $p$ advances both $`P_p`$ and $`Q_{p+r\bmod d}`$. The three resulting indices on the $Q$ side are $`t,t+r,t+2r`$, with middle index in $J$. All indices in the two triples lie strictly between zero and $d$. At completion advance every remaining slot, including zero. Before step $j$ write $`m=bj`$. Exactly $`3m`$ positions on each of the four endpoint sides have advanced.

## Core component

The first $`116d`$ active labels use the [original core and helper incidences](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#core-and-helpers), with support edges replaced below. The clique $C$ consists of $d$ main slots per side and four remainder groups of $`16d`$ each. There are $`32d`$ prefix helpers. For each side and each group use a left and a right list of $`2d`$ each. Each list is a clique. Join all prefixes of opposite sides in the same group. There are no other edges between these lists. Each side also has nine cyclic lists of $d$ helpers, the list with index $i$ assigned to group $`i\bmod4`$. All cyclic helpers together are independent and see every prefix. Each helper sees all remainder groups except its own.

At synchronization, main $p$ sees all opposite prefixes and in every own group the two initial segments of lengths

```math
L_p=d-p+r,\qquad R_p=1+p+r,\qquad L_p+R_p=W .
\qquad (3)
```

It also sees indices $`p,\ldots,p+r-1`$ modulo $d$ in each own cyclic list. An advance increases the level $r$ in its row by one. This adds eight prefix boundaries and nine cyclic helpers, all distinct across advances of the block. A possible deletion removes the edge between one chosen main center on either side only after the additions of a step. Restore it before continuing.

## Matching component

Use another $`116d`$ active labels, initially separate from the core.

* A set $Z$ consists of $`64d`$ stationary labels grouped as in the remainder and two sides of dummy slots $`1,\ldots,d-1`$. Thus $`|Z|=H-2`$. Make $Z$ complete except for the edge between the two dummy slots $`d-2,d-1`$ on the first side. Neither of these two slots is spent in (2).
* Take actual endpoints $`P_p,Q_q`$ for $`0\le p,q\lt d`$, each seeing all of $Z$. Each side is independent. At synchronization $`P_p`$ sees partners $`Q_{p+i\bmod d}`$ for $`0\le i\lt r`$. The advance at $p$ adds the next partner edge.
* Make a new copy of the prefix lists, with the same list cliques, opposite joins and stationary group incidences as in the core. Give actual endpoints and dummy slots the same prefix rows (3) as mains, including all opposite prefixes. The first side is $P$, the second $Q$. When an actual endpoint advances, advance its corresponding dummy if it exists. Thus each new prefix boundary gains one or two incident edges.
* Modify the edges between prefixes in two ways. In each group omit every edge from a right list to the first member of the opposite left list. Between the left lists of groups zero and one on the first side, install the first $`8r+9`$ edges in lexicographic order between their first $`d/4`$ positions. There is room even at final synchronization since $`(d/4)^2\ge8(r_1+1)+9`$. Add the next eight edges **at completion** of a block. All the specified leading positions already belong to every corresponding row. No leading position is promoted during a step.
* Give each side eight private cyclic lists of length $d$ and a single further private vertex. The latter sees all actual endpoints of that side. The cyclic lists use the same moving intervals as in the core for actual endpoints of that side only. No other edges meet these private vertices except degree supplies below and the edges to $S$.

This replaces the ordered common bank whose future positions could be below the minimum degree. The two corrections to the prefix joins are for [the induced counts](profiles.md#matching-the-reference-pairs).

## Additional neighbors and degrees

There are four endpoint sides, namely the two main sides, $P$ and $Q$. Call slots in $I$ eligible on the first three sides, and slots in $J$ eligible on $Q$. Give each side a private low set of $B$ vertices and a private high set of $B$ vertices. Each eligible endpoint sees the entire low set of its side and each ineligible endpoint the entire high set instead. Only for the two main sides, divide the low set into four equal parts. Each member of part $g$ also sees both prefix lists in group $g$ of the **opposite** core side. These eight sets are independent with no edges between them.

Finally use two sets of $`512d`$ vertices each, with the complete bipartite graph between them. These supply degrees. Actual endpoints have no such edges. Each prefix helper in either component takes neighbors from the first supply set. Every other label requiring supply takes them from the second set. Use an initial segment for each and only extend it. There are no further edges. This uses $`2\cdot116d+8B+1024d=3304d`$ active labels.

At synchronization actual main and matching degrees before their $B$ private neighbors are respectively

```math
H-1+16d+4W+9r,\qquad
H-2+r+16d+4W+8r+1 .
\qquad (4)
```

Both equal $`D-B`$. Actual endpoints gain 17 edges on advancing. Remainder labels, stationary labels and the four high sets receive fixed residual degree $M$. Give every other nonsupply label besides actual endpoints residual degree $D$. During a block bring promoted helpers and advanced dummy slots to $`D+17`$ as soon as they advance. At completion bring all the remaining degree-$D$ labels to $`D+17`$, including all four low sets and the two single private vertices. Supply vertices require no adjustment.

Here are the capacity checks.

1. Before supply, a label that needs it sees at most the $`116d`$ labels of one component plus at most $`B/4`$ additional neighbors if a prefix. A private low or high set member sees at most $`d+4d`$. These upper bounds are at most $`180d`$. As $`346d\le D\le M=372d`$, there is room and each such label has at least $`166d`$ supply neighbors. Supply vertices have degree at least $`512d`$.
2. A prefix boundary gains at most two edges during a block. The eight completion edges use only leading vertices, disjoint from the boundaries. A cyclic helper gains once and a dummy gains eight times at its own advance. There are no unscheduled increases to already filled rows. The additions fit the 17 units of available degree. The corrections between the leading vertices do not change any reference profile mid-block through a degree increase.

## Clique and weight checks

A clique meeting a supply set has no actual endpoint. Each nonsupply member sees only one supply side, so at most one supply member can accompany any nonsupply labels. A clique using a private low or high set has at most one such label, and besides supply it sees at most $`5d`$ possible companions. The two single private vertices and private cyclic lists in the matching component have only actual endpoint neighbors besides supply.

With a helper in the core or a prefix in the matching component, a clique misses a stationary or remainder group of $`16d`$. The prefixes of such a clique occupy at most two groups, hence at most $`8d`$ vertices since only the leading correction connects different groups. There is at most one further core cyclic helper. Even adding all $`2d`$ actual matching endpoints and a supply vertex in this estimate gives fewer than $H$ labels. Without helpers the matching component allows at most $`H-3`$ labels of $Z$ and at most two actual endpoints, or a supply vertex instead of those endpoints. In the core a supply vertex misses all mains. Thus the only possible clique of size $H$ inside the active set is $C$. This proves that $`S\cup C`$ is the unique half-clique and every temporary deletion produces a no.

Let $`w_r`$ be the total edge count at synchronization. The initial weight is fixed by the rules above. Then

```math
\begin{aligned}
w_{r+1}-w_r&=19093d+8,\\[0pt]
(\text{yes weight},\text{no weight})&=(w_r+3423bj,\ w_r+3423b(j+1)-1).
\end{aligned}
\qquad (5)
```

Indeed a main advance costs $`17^2`$ since each new helper gains 17. A matching advance during the steps has both dummies. Count one partner edge. Per endpoint the sixteen helpers gain $`16\cdot17`$ and the dummy gains 17. Subtract the eight doubly counted dummy-to-prefix edges. This gives $`1+2(17^2-8)=563`$ per matching advance. Thus $`6\cdot17^2+3\cdot563=3423`$ per unit. In a whole block the core helpers cost $`50d\cdot17`$. The matching component also has $`50d`$ such targets including the dummies and single private vertices. Subtract $`8(2d-2)`$ dummy incidences and eight leading joins, then add the $d$ partner edges. The four low sets cost $`4B\cdot17`$ more. This proves (5) for every possible history.
