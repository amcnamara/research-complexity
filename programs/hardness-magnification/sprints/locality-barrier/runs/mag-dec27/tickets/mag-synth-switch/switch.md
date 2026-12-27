# Identifying every block-sparse input with a menu of physical wires

**Cost candidate.** Work at the exact square threshold $`s=n^2`$, with $`N=2^n=BL`$, $`B=\Theta(n^4\log n)`$, $`t=\lfloor n^2/32\rfloor`$. Partition the $N$ truth-table positions into $L$ blocks of size $B$. Let $`\mathcal X`$ consist of all inputs with at most $t$ ones in each block. This product is a test family for an observation map. A general member need not be a positive instance of the decision problem.

Consider one acyclic circuit of $S$ Boolean gates of fan-in at most two, including constants. Inputs, fan-out and output designation are free. In particular this allows paid De Morgan circuits. Fix up to $`2^a`$ ordered lists, each of at most $`d=o(N)`$ observations of raw inputs or gate outputs in the circuit. Given $`x\in\mathcal X`$, choose any index $`j(x)`$, even with full knowledge of $x$. Require the index together with the values on the chosen list to identify $x$. The selector and decoding cost nothing. The union of the lists can include every vertex.

For every fixed $`0\lt\delta\le1`$ there are constants $`c_\delta,A_\delta>0`$ such that, for sufficiently large $n$, identification is impossible if

```math
S\le (3-\delta)N,\qquad
a\le J=c_\delta\frac{tL}{\log n}\,n^{-A_\delta d/N}.
\qquad (1)
```

In particular $`S\ge(3-o(1))N`$ at $`a=o(nL)`$, and even at $`a\le n^{2-\varepsilon}L`$ for any fixed $`\varepsilon>0`$. The proof allows a different set of gate truth functions at each index on the same directed topology. Index-specific computations using extra edges or hidden bypasses require their own accounting.

## A common face suffices

We exhibit a set $I$ of inputs with at most $t$ per block. For every index, a cut of size at most $`|I|-2J`$ meets every directed path from $I$ to that index's taps. The cut can contain inputs and taps, and may depend on the index. Paths include both endpoints. On any fixed complement the cut values determine the observations for that index. Otherwise trace a difference back through differing predecessors to obtain a path avoiding the cut. Setting the complement to zero gives a face contained in $`\mathcal X`$. The number of available pairs of index and values there is at most

```math
2^{a+|I|-2J}\le 2^{|I|-J}\lt 2^{|I|}.
\qquad (2)
```

There is no restriction on which inputs on that face may select a particular index. The same count bounds the fraction identified by a decoder returning up to $q$ candidates by $`q\,2^{a-2J}`$ on the uniform face. The face is chosen after the circuit and menu.

The fixed-output comparison is [CHARGE (5)](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/cost.md), [independently checked for that statement](https://github.com/amcnamara/research-complexity/blob/ea153363ac3a2d9434405ecfdfe2cf52a7269195/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-cap/review.md). Applying it to each list separately could give a different face each time. Here we adapt the graph of [Zhang v1, Lemma 4.2 and Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8) and use a [common set of edges](walks.md). We include the reduction because taps can interrupt the paths used by the fixed-output proof.

## Make short stretches with bounded congestion

Fix a large integer $h$, for instance $`h=\lceil 1000/\delta\rceil`$. A terminal is a formal sink with one incoming arc from a designated vertex. Extra terminals in this proof serve only to analyze the graph.

1. Start with the empty set of vertices. While a raw or gate vertex has at least $h$ ancestors outside the current set, including itself in its ancestors, attach a terminal there and include its full ancestor set. The resulting part $P$ is closed under predecessors. This used at most $`(N+S)/h`$ terminals. Every outside tap is determined, for its index, by the raw inputs and first vertices in $P$ encountered by tracing backward from it and stopping on entry to $P$. There are fewer than $h$ outside vertices in this search, each with at most two predecessors. Replace each list by this enlarged list of at most $`(3h+1)d`$ vertices, retaining taps already in $P$. Paths to the old taps from any raw input pass through the enlarged list, including a length-zero path to an outside raw input when needed. Repeated taps present no problem.
2. In $P$ count only its arcs and the terminal arcs, including parallel arcs. Every retained vertex has an exit. Call a raw input or gate with at least two exits a fork. Process nonterminals in topological order. At each vertex with just one exit, count itself and its upstream nonfork vertices reachable backwards without crossing a fork. If the count is at least $h$, attach a new terminal there, turning that vertex into a fork. The counted sets that trigger this operation are disjoint. Every vertex in such a set follows unique exits to the new fork, where any later backwards search stops. Thus for the final number $D$ of terminals we have

```math
D\le 2(N+S)/h\le 8N/h .
\qquad (3)
```

Keep forks and terminals for purposes of describing paths. From every raw input in $P$ follow unique exits to its first kept vertex, its **owner**, possibly itself. From each exit of a fork follow the same rule starting just after the fork, up to its next kept vertex. These are the two types of stretches we use. Any kept vertex has at most two incoming pins and each incoming nonfork branch now contains fewer than $h$ nonfork vertices. Thus at most $`O(h)`$ stretches end there, counting raw starts and incoming fork exits. For example, count up to $`2h`$ nonfork raw starts, at most $`4h+2`$ incoming fork arcs, and a possible raw owner of itself. Nonfork vertices occur only in stretches with a single common endpoint. An endpoint can have arbitrarily many exits. We only use outgoing stretches from forks with exactly two exits.

## Two direct cases

Put $`\lambda=\delta/40`$. If at least $`\lambda N`$ raw inputs are outside $P$, use these as disjoint singleton batches. In the other case group the inputs in $P$ by owner. If the total of group sizes minus one per group is at least $`\lambda N`$, form disjoint pairs within the groups, obtaining at least $`\lambda N/2`$ pairs. For either case, a singleton saves one cut vertex when absent from the enlarged list. A pair saves one when neither of its initial stretches contains a tap before the owner, since cutting that owner suffices. Each enlarged list spoils $`O_h(d)=o(N)`$ batches by the stretch bound.

To justify the common cap in these two cases, independently select each batch with probability $`t/(8B)`$. A block has at most $B$ incident batches, each contributing at most two positions. With probability $`1-\exp(-\Omega(t))`$ it has at most $`t/2`$ selected incident batches. For each index the number of selected unspoiled batches has expectation $`\Omega_\delta(tL)`$, so except with probability $`\exp(-\Omega_\delta(tL))`$ it is at least half this expectation. These are binomial tail estimates. A union bound works for all blocks and all lists since $`t\gg n`$ and $`a=o(tL)`$ in (1). Take $I$ to be the union of the selected batches. Cut all spoiled positions at their sources. The net saving exceeds $`2J`$ eventually.

## Compress to an undirected graph

In the remaining case choose one input per distinct owner, giving $`A\ge(1-2\lambda)N`$ representatives. Suppose $z$ of their owners are terminals and $`b=A-z`$ are forks. Let $r$ count all other forks and $E$ count total exits above two at forks. Each of the $`S'`$ gates in $P$ and each representative needs one exit, and every fork needs its additional exits. Comparing with the available pins gives

```math
A+S'+b+r+E\le 2S'+D,\qquad b+r+E\le S+D-A .
```

Make one undirected edge for each representative whose owner is a fork with exactly two exits. Its endpoints are the next kept vertices on those exits, replacing any endpoint among the $b$ owner forks by a common dummy. All $r$ other forks and $D$ terminals remain explicit. Keep loops and parallel edges. With $e$ edges and $v$ vertices, $`e\le N`$ and

```math
e-v\ge b-E-r-D-1\ge 3A-S-4D-1\ge \delta N/2 .
\qquad (4)
```

Here $`z\le D`$ and we used (3). Split any high-degree vertex into copies, grouping its incident darts in batches of at most $h$, keeping edge identities. This adds at most $`2N/h`$ vertices and can only increase the number of endpoints charged for an edge set. Peel vertices of degree at most one. The remaining graph has degrees between two and $h$ and excess at least $`\delta N/4`$.

For each surviving edge $f$, record a set $`A_f`$ of at most three raw positions. Include its own representative and the representative of **each actual successor that is an owner fork**, before replacement by the dummy. Use their block names as labels with multiplicity. A representative occurs in $`O(h)`$ recorded sets, since as a successor its owner receives just $`O(h)`$ stretches. Thus any block name occurs $`O(hB)`$ times.

For a list delete an edge if one of the following happens in the enlarged list.

* A tap lies on an initial stretch of any member of $`A_f`$, including its owner.
* A tap lies on either outgoing stretch of the edge's owner before the next kept vertex.

These tests include all raw and internal taps that could be reached before the proposed cut. For a tap on an initial stretch there are $`O(h)`$ possible representatives and each belongs to $`O(h)`$ records. For a tap strictly inside an outgoing stretch there are only $`O(h)`$ stretches ending at the unique next kept vertex. A tap at the departing fork is already handled by the initial test. Consequently at most $`C_\delta d=o(N)`$ edges are deleted per list for a fixed constant $`C_\delta`$. This bound holds separately even for disjoint lists.

## Lift the surviving excess

Use [the graph lemma (1)](walks.md) with these deletion sets, decreasing $`c_\delta`$ and increasing $`A_\delta`$ in (1) as needed. Let $F$ be its common set of edges and $`I=\bigcup_{f\in F} A_f`$. The label caps guarantee the input caps.

For one index take its surviving subset of excess at least $`2J`$. Let $U$ be the set of its distinct owner forks, one per edge. Among the actual next kept vertices let $Q$ be those that were explicit before splitting and $W$ the owner forks outside $U$. Since the number of vertices incident to these edges after splitting upper bounds $`|Q|`$,

```math
|U|-|Q|\ge 2J .
```

The representatives of $`U\cup W`$ all belong to $I$. Cut these inputs' paths at $`Q\cup W`$. Indeed, a path starting from one of these representatives cannot reach a tap before its owner. At $W$ it is cut. In $U$ it can only follow an outgoing stretch to $Q$, $W$ or another member of $U$ without an intervening tap. Acyclicity prevents staying in $U$ indefinitely, and the path cannot end at a tap in $U$. Thus every path to an enlarged tap is cut. This argument takes place in $P$, which contains every predecessor of an inside tap. An outside raw tap is unreachable from these representatives. Cut the remaining inputs of $I$ at their sources. The total number of vertices is at most

```math
|I|-|U|-|W|+|Q|+|W|\le |I|-2J .
```

This proves (2) on a common face. The two uses of binary fan-in were the local bounds in the terminal construction and the pin inequality before (4). Gates on different paths, in different blocks or used for different indices have only been counted once. The graph reduction and the asymptotic result are candidate hand proofs. The additional step from exact decision to the identification premise remains open.
