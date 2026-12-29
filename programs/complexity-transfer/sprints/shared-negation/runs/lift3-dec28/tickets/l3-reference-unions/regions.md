# Joint choice with an idle boundary

**PRIOR · compare · candidate.** One positive circuit accepts exponentially many possible exterior assignments together with all small changes anywhere. It allows unresolved cycles and links, arbitrary extra permissions and a varying collection of separated regions. At sublogarithmic change budget the price is $`P^{1+o(1)}`$. It rejects the whole physical negative closure. Its positive duty is restricted, even at one weight.

## Fixed installation

Keep the [ordered experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) with the graph, labelled matching, cell trees, requests, constants and singleton charge at the first core vertex fixed. On $P=16v$ raw ports accept all of $U$ above coherent binary address rows and reject all of $V$ below common two-entry edge tables with prescribed vertex parities. Other answers are free. Count each physical binary AND and OR and unary NOT once, including input complements. Depth, constants, wires, inputs and fan-out are free. Circuits are nonuniform and exact. The cap is $P^8$. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

As in [the previous placement](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer/placement.md#the-promise-and-the-charge), take the one all-owner [direct cube](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#direct-words-and-the-two-local-tests) $Q$. With $`c_0=\Delta+1`$ sockets per owner cycle,

```math
 q=2^{32784},\quad N=c_0\left\lfloor v/(10(4c_0+2)q^3)\right\rfloor,\quad m_u=q^{d_u},\quad M=\sum_u m_u .
```

There are $N$ sockets of degrees $`d_u\in\{2,3\}`$, $M$ independent tuple permissions using one physical port each and $D$ pinned ones. For the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) write $`Z=\{F_-=0,F_+=1\}`$. Here $`F_+`$ tests feasibility with free boundary in every region and $`F_-`$ requires a zero-boundary response for each vertex in some containing region. Each region sees at most $`H\ell`$ ports for fixed $H$. Eventually $`F_-=0`$ throughout $Q$ by the anchor argument in the direct cube proof. All positives of $Q$ lie in $Z$.

Use either local model from the placement. With alphabet $A=q$ use one permitted tuple per socket. With $`A=2^{q-1}`$ use an odd subset of permitted tuples and take the vector of label counts modulo two on each incidence. The direct test in this latter model is exact. Oddness propagates from the mark by connectivity. In either model success requires matching symbols at both ends of every edge and implies membership in $U$. Let $`H_0`$ be the gate cost of all local string tables. It is zero in the first model. In the second it is at most $`2M2^{3q}`$ by [the subset recurrence](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer/placement.md#general-positive-gate-construction). Every vector addition there is on indices at design time.

## Which choices share the circuit?

Partition the sockets in advance into $n$ cells of at most $b$ sockets each. Their adjacency graph has maximum degree at most $`D_0=3b`$. Keep every crossing edge even if several induce the same adjacency. Fix one default symbol on each crossing, for instance zero or its unit vector. All edges internal to a cell are always free. A reference may further use arbitrary symbols inside any number of connected sets of at most $d$ cells each, called patches. Distinct patches must be at graph distance greater than $`r=\max(1,d-1)`$. All other crossings use their defaults. Both the patches and their values can vary with the input.

Require acceptance whenever all pinned ones are present and some compatible choice differs from some reference only on edges with both ends inside a set of at most $h$ cells. The reference itself need not be feasible. There is no limit on extra permissions or on enables at pinned zeros. This covers changes costing at most $W$ in the previous units $`m_u-1`$ per changed socket by taking $`h=\lfloor W/(q^2-1)\rfloor`$. It also covers arbitrary free choices on any $h$ cells with default exterior. No witness is supplied or returned.

For example, group the endpoints of each fixed switch of the [independent matching](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer/placement.md#a-list-of-references-can-be-exponentially-wasteful) together, even if different pairs are adjacent. Already $h=0$ admits every switch pattern. For $t$ switches the previous explicit list needs at least $`2^t/\sum_{i\le h}\binom ti`$ entries, since a forced endpoint determines its switch and at most $h$ endpoints can disagree. At interior weights $t$ can be linear. Another partition uses one whole cycle per cell. Each cycle can be solved jointly and a moving patch can also choose all links inside it. Even with singleton cells, a linear number of mutually distant edges can switch independently by bounded degree for fixed $d\ge 2$.

## Circuit and proof

Set $`B=(1+D_0)^r`$, an upper bound on the size of a closed radius-$r$ ball. For any nonempty set $C$ of at most $s$ cells, test all compatible choices on its internal edges with defaults on crossings out of $C$. Require the local string tests only inside $C$. An OR of ANDs costs at most $`F(s)=bsA^{3bs}`$ gates. Call the singleton test at a cell its **idle** bit. Guard the test of $C$ by requiring idle bits on every outside cell within distance $r$ of $C$, at most $sB$ further gates. At cell $u$ form the OR of its idle bit and the guarded tests of all possible patches containing $u$. Call this bit $`T_u`$. There are at most $`2^B`$ such patches.

When $h=0$, AND all $`T_u`$. Otherwise put

```math
 K=\min\{n,h(1+dB)\},\qquad J=\left\lceil 2^{BK}\big(1+K\ln(n+1)\big)\right\rceil .
```

Take $J$ fixed red and green colorings isolating every set of at most $K$ cells, in the sense that for some coloring that set is green with its exterior radius-$r$ neighborhood red. Independent fair colors succeed for a given set with probability at least $`2^{-BK}`$. There are at most $`(n+1)^K`$ sets. A union bound gives existence. No randomness is used at evaluation. This is [random separation](https://www.cse.cuhk.edu.hk/~lcai/papers/rndspr.pdf#page=4) in the graph joining cells at distance at most $r$.

For each coloring take the green components in that graph. On each component $C$ of size at most $K$, offer the OR of its guarded test and $`\bigwedge_{u\in C} T_u`$. Require $`T_u`$ everywhere else. AND those requirements and component answers. OR over colorings. In both cases also require all $D$ pinned ones.

**Completeness.** Absorb into the exceptional set every reference patch within distance $r$ of it. At most $hB$ patches are absorbed, so the union has size at most $K$. Outside the union each remaining patch is farther than $r$ from it and from every other remaining patch. Isolate the union. Its components have default crossings and every guard is idle, by the witnessing assignment. Use the guarded test on each such component. All remaining cells have idle or guarded small witnesses. This also proves the empty exceptional set case.

**Soundness.** First merge disjoint green components paid for by their guarded tests. Disjoint witnesses glue, since every edge joining them uses the default from both ends. While an uncovered cell $u$ fails its idle test, choose a guarded small witness giving $`T_u`$. If it met the chosen region, $u$ would be within distance $r$ of that region, where the guard requires it to be idle. Thus the new region is disjoint. Stop by finiteness and use idle choices everywhere else. The resulting direct positive lies below the input thanks to the pinned ones. This excludes **every** physical negative, even outside $Q$ or $Z$. The algorithm can accept additional positives.

**Total physical price.** There are zero NOTs. Including the final AND, for $`h\ge1`$ an upper bound is

```math
 D+H_0+n\big(F(1)+2^B(F(d)+dB+1)+1\big)+J\big(1+n(F(K)+KB+4)\big).
```

The last summand covers all component alternatives, trial conjunctions and the final disjunction. Drop it for $h=0$. At fixed $q,b,d$ this is

```math
 O\left(P\log(P+1)(h+1)^2 2^{Ch}\right),\qquad C=(1+dB)(B+3b\log_2 A).
```

In particular it is near-linear for $`h=o(\ell)`$ and below $P^8$ eventually for $`h\le c\ell`$ with fixed $`Cc\lt7`$. One circuit covers all the indicated words across all weights. There is no separate selection cost for a word, patch family or weight. The change budget and the number of weights in an interval are different parameters.

## Two failure tests

* Dropping guards permits incompatible local choices. In a three-socket path force the two endpoint bits to one and allow just $01$ and $10$ at the middle. Each pair works with the other crossing zero. No coherent assignment works, even with odd subsets at the middle. Put zero on other incidences at these sockets and enable the zero tuple everywhere else. The direct word is in $V$. This falsifies unguarded soundness on the full negative closure.
* Even with guards, coverage of the whole residual fails. Use zero defaults. Choose a connected set of $`t=\Theta(P)`$ sockets, with a sufficiently small fixed multiplier, and give the edges of a spanning tree on it label one. Put zero elsewhere. At the chosen sockets allow just the induced tuples. Enable the row elsewhere and add arbitrary permissions away from those sockets to reach any specified weight $`a\in[D+N+\eta P,D+M-\eta P]`$ for fixed feasible $`\eta\gt0`$. At most $`(q^3-1)t\le\eta P`$ positions need be forbidden. The word is in $`U\cap Q\cap Z`$. Even the marginal model forces every tree edge to be nondefault. But every accepted witness from the construction splits into disjoint pieces of at most $`b\max(1,d,K)`$ sockets with default crossings, taking $K=0$ when $h=0$. This is impossible for $`h=O(\ell)`$. This example concerns this circuit only.

## Checks

[Guard.lean](Guard.lean) proves disjoint gluing, extension by an arbitrary small witness and final soundness for arbitrary local predicates, given the component and small certificates. Use Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` on the import path. All three axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The isolation, placement, price and physical implications are hand proofs.

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions
python3 -B "$ticket/patches.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Guard.lean")
```

[patches.py](patches.py) uses two labels, truth columns and counted positive gates, with every small absorbed set available as its own green set. It checks the required and allowed outputs by global enumeration. All 256 path words and 65,536 square words passed, the latter at both budgets zero and two. With no exceptions, removing guards gave two and 484 false positives respectively. Samples of 4,096 words each also passed on a seven-cycle and on two and three linked groups of cycles. These test local gates and gluing independently of routing and physical pins.
