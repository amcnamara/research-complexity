# Ordered graph tests limit the source bits to a quarter of the edge count

**Claim.** In [the graph problem (1)](compare.md), let $J$ test for a $K$-clique among $w$ vertices with $`Q=\binom w2`$ physical edges and $`K=\lceil w/2\rceil`$. Here $m$ is polylogarithmic in $n$ and $`w=\Theta(\sqrt n)`$. Give each edge any increasing function of the $`bm`$ bits with the following property. There is a total order of the positions such that moving a one to an earlier vacant position can never turn acceptance into rejection. Then

```math
bm\le Q/4+o(Q). \qquad (8)
```

Orders may differ by edge, with arbitrary overlaps, dummy positions and ties broken once. For a threshold of any subset put the subset first. For arbitrary nonnegative weights use decreasing order, including zero weights at the end. Thus (8) has no support bound. These are conditions on the realized edge functions. All positive circuit costs in (1) still apply.

For a nonconstant increasing function the property is completeness of the desirability relation in the terminology of [complete simple games](https://www.sciencedirect.com/science/article/pii/0165489696008153), also given in [equation (1) and Definition 4](https://arxiv.org/pdf/1605.05114#page=5). It includes, for example, acceptance on both of two privileged bits or on any four of six bits. Put the two first. The winning pair and the winning set of the other four can be repartitioned into two losing triples with one privileged bit each. Summing weights would give a contradiction for any threshold representation.

## Which physical edges can matter?

Suppose $`bm\ge(1/4+\delta)Q`$ along a subsequence for a fixed $`\delta\gt0`$. Use $p$ from [the comparison](compare.md). In every order mark the first $`L=\lceil 4k/p\rceil`$ positions, which exist for large $n$. Set aside an edge if it accepts **any** set of at most $k$ ones wholly outside its marked positions. This includes constant-one edges. Whenever the negative probe $N$ has at least $k$ marked hits, such an edge passes there. Move each one of the witnessing set into a distinct marked hit by successive allowed swaps, then use monotonicity.

For any fixed choice of word $i$, simultaneously for all edges and all affine maps, $`R^\phi`$ has at least $k$ hits on the corresponding marked positions except with probability $`o(1)`$. Indeed the binomial mean is at least $`4k`$ and $`Qm^2\exp(-\Omega(k))=o(1)`$. The probe $N$ contains $`R^\phi`$. We will choose $i$ before sampling the mask. This leaves only edges which, whenever on at a sparse positive of size at most $k$, must use a marked hit.

Call a word good if it meets the marked sets of at most $`m^3`$ physical edges. The number of coordinates in all other words is at most $`m Q L/m^3=o(Q)`$ by incidence counting. These other coordinates remain in the orders and in the random mask. A **usable** edge is one that was not set aside and belongs to a passing $K$-clique on some input supported within a single good word with at most $k$ ones. On such an input at most $`m^3`$ usable edges can be on, since they all need a marked hit there.

## Bounding the usable set

For each usable edge $e$ fix one such witnessing clique. For every other usable edge contained in it, delete one endpoint different from both endpoints of $e$. Use the union of the deletions. This costs at most $`m^3`$ vertices. The complement $`B_e`$ of the remaining vertices is disjoint from $e$, meets every other usable edge and has size at most $`w-K+m^3`$. In a uniform vertex permutation the event that both endpoints of $e$ precede all of $`B_e`$ has probability $`1/\binom{2+|B_e|}2`$. Two distinct such events cannot occur together, as a point of each edge would have to precede a point of the other and vice versa, using the two cross intersections. This is the [Bollobás set-pair argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#what-the-graph-must-supply). Thus the usable set $`\mathcal E`$ satisfies

```math
|\mathcal E|\le\binom{w-K+m^3+2}{2}=(1/4+o(1))Q .
```

No bound on the number of set-aside edges in these cliques is needed. The sparse positive and the dense negative play distinct roles in the argument.

## Choosing one lost coordinate

Discard from consideration the first position in the order of each usable edge. At least $`\delta Q-o(Q)`$ positions in good words remain. For each such position and each usable edge, take $T$ to be the set of all positions earlier than this one in that edge's order. All these sets are nonempty. For one edge there is at most one position for every size $`t=|T|`$. In particular the sum over positions of the first cost in [condition (3)](compensation.md) for that edge is bounded by

```math
\sum_{t=1}^\infty -\ln(1-(1-p)^t)
\le \sum_{t=1}^\infty (1-p)^t/p \lt\infty.
```

The two incidence counts summed over positions cost at most $u$ and $v$ per edge respectively. Divide the latter counts by $u$ and $v$ and add to the first cost. Their combined total is $`O_p(Q)`$, so some fixed position $`(i,j)`$ satisfies all three bounds (3). Its word $i$ is good.

Take the [simultaneous gains (4)](compensation.md#joint-choice) for this position, demanding also the high probability marked-hit event above. By (2), $P$ has a passing $K$-clique. Every edge in it that was set aside passes on $N$. Every other edge in it is usable because $P$ has at most $k$ ones in one good word. For each usable edge, the only loss $`(i,j)`$ can be moved to a gained position in its own earlier set $T$ by (4). The result is contained in $N$, so that edge also passes. These individual comparisons refer to the **same** two inputs. The very same clique therefore passes on $N$, contradicting (2) and proving (8).

The order hypothesis is substantive. For $`(x_1\land x_2)\lor(x_3\land x_4)`$, moving a one between positions $1$ and $3$ can destroy a winning pair in either direction. Generally, allowing an edge to choose its useful order separately on different inputs removes the incidence count used to choose $`(i,j)`$.
