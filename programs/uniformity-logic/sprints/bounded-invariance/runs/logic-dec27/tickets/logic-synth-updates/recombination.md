# A common seed and many separate witnesses

This lemma extends the [single-graph path argument](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/mixing.md). A direct application there would charge the whole immutable word against **each** individual witness. Here an accepting computation may first choose one of many different programs. The choice is fixed throughout that computation. Its cost will enter the bound only **once across the graphs**. All probes, including repeated negative answers, are allowed.

## Statement

Let $`s,m,k`$ be positive integers with $`k\ge2`$, and $`R,w,d`$ nonnegative integers. Put $`K=2^{3s}`$ and $`T=2^d`$. A row consists of $m$ separate $k$-partite graphs with $K$ possible vertices per part. In a planted row choose one independent uniform label for each of the $mk$ parts and put in exactly the edges among the chosen vertices **within** each graph.

Take the union of at most $`2^R`$ nondeterministic layered programs. Each has $T$ transitions on a path, a common start and accepting sink within that program, and at most $`2^w`$ states per layer. Each transition is unconditional or tests one specified edge bit for a specified value. All probes on a path must agree with one row. Hardwired information and the transition table can vary arbitrarily with the initial program choice.

Suppose the union rejects **every** row in which at least one graph has no clique of size $k$. If

```math
s\ge 2d+5,\qquad m s k \gt R+3s + m(w+3s),
```

the probability it accepts a planted row is **less than** $1/K$. Only this finite combinatorial assertion is needed. No efficiency of finding paths, cliques or the restrictions in the proof is assumed.

## First pay for the common choice

Suppose acceptance is at least $1/K$. One fixed program accepts a set $S$ of at least $`K^{mk}/2^{R+3s}`$ label arrays. Select one accepting path for each such array. In $S$ prescribe values on any subset of coordinates, possibly empty. Among these restrictions take one maximizing

```math
|B|\,2^{2sG},
```

where $B$ is the surviving set and $G$ the number prescribed. Then

```math
|S|\le |B|2^{2sG}\le K^{mk-G}2^{2sG},\qquad sG\le R+3s .
```

Furthermore prescribing **any** additional $f$ coordinates leaves at most $`|B|2^{-2sf}`$ arrays by maximality. This projection bound is important. Individual frequencies alone would permit many coordinates always to be identical. This step uses the density restriction principle of [Göös, Pitassi and Watson, §3.3, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=6). Here both scores and the deficit calculation are given explicitly.

## Repartition at every cut

At each cut independently partition the **same set** $B$ by the selected path's state there. Inside each state class let $U$ be its remainder. While $`|U|\ge |B|2^{-w-s}`$, prescribe extra coordinates from among the globally free ones, maximizing $`|C|2^{sf}`$ on $U$ for the new block $C$ and number $f$ prescribed. Save $C$ and remove it from the remainder. Include the empty choice. Then

```math
 |B|2^{-w-s}\le |U|\le |C|2^{sf}
 \le |B|2^{-sf},\qquad sf\le w+s.
```

This uses the first projection bound even when earlier blocks have already been removed. In $C$ each still free coordinate takes any given value with probability at most $`2^{-s}`$ by this second maximality. Label $C$ with the global and new prescribed vertices. Leftovers become exceptional singleton blocks labelled with **all** their selected vertices. Their total mass at this cut is at most $`2^{-s}`$ under the uniform law on $B$.

## Join the answers

Use the [reversible resampling argument](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/mixing.md#a-path-with-compatible-answers). Start with $`X^0`$ uniform on $B$. At cut $i$ between steps $i-1$ and $i$, draw $`X^i`$ uniformly from the block containing $`X^{i-1}`$. Take step $i$ from the original path of $`X^i`$, for $`0\le i\lt T`$. The states match. The kernel is symmetric inside a block and zero across blocks. Each marginal remains uniform. Every supported trajectory has probability

```math
 \frac1{|B|}\prod_{i=1}^{T-1}\frac1{|C_i|},
```

where $`C_i`$ is the common block at cut $i$. The formula is identical in reverse order. Conditioned on the entire trajectory on one side of an internal cut, the adjacent array on the other side is uniform in that cut's known block.

Discard any trajectory touching an exceptional block. For each ordered pair of distinct steps $i,j$ and each endpoint mentioned by the probe at $j$, discard if the array at $i$ selects that vertex but the block at the cut adjacent to $i$ toward $j$ does not prescribe it. Condition on the whole side containing $j$ to bound this event by $`2^{-s}`$, including for a negative probe. All probabilities are taken **before** discarding. The total cost is at most

```math
 (T+1+2T(T-1))2^{-s}\lt1.
```

Fix a surviving trajectory. If step $i$ selects a vertex mentioned at $j$, every intervening cut prescribes it and step $j$ selects it too. Indeed the adjacent cut toward $j$ must prescribe it and the next array therefore selects it. Repeat, retaining the distant mention. This works in either direction. Form the row from precisely the positively probed edges. If such an edge also received a negative answer, propagation of both endpoints would force that answer's own planted row to contain the edge. That is impossible. Thus this row really accepts.

## Count the required fixed vertices

In graph $h$ let $`g_h`$ count the globally prescribed vertices. If the constructed row has a full clique in this graph, choose a clique vertex whose first positive appearance is latest, at step $j$. Every other clique vertex either occurs among the two endpoints at $j$ or occurs earlier and is paired later with this vertex. In the latter case the cut just before $j$ prescribes it by propagation. If $j=0$ there are no earlier vertices. Thus for some local count $`f_h`$ with $`sf_h\le w+s`$,

```math
 k\le g_h+f_h+2 .
```

The count can use a different cut for each graph. If every graph has a full clique, summing gives

```math
 msk\le sG+m(w+3s)\le R+3s+m(w+3s),
```

contrary to hypothesis. A graph must therefore lack a full clique, contradicting rejection of every such row.

## Checks and dependencies

[Deficit.lean](Deficit.lean) proves the two cost inequalities, the residual bound from score maximality and the final sum. The choice of maxima over finite sets, walk law and event bound are hand proofs. The original [Mixing.lean](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/Mixing.lean) was rerun at the pinned bytes. Its propagation and latest-occurrence arguments explain the last two steps. To count just one graph, restrict the vertex domain to that graph, ignore other probes in its lists, and use the global count there plus the maximum local count. The deduction above supplies the full argument without assuming the old numerical bound for one graph.

[deficit.py](deficit.py) verifies 132 small partitions and 381 extracted blocks, including a correlation control. It enumerates 77 paths of a four-step walk with unequal block sizes, checks 93 forward and reverse conditional laws, and checks sign consistency on the 400 surviving cases among 4,096 probe histories. These are tests of the intermediate claims at small sizes.
