# Sharp coverage on the graph weights

**BAND · sim-band-cones · [partition](../../../../../../OBLIGATIONS.md)**

A first yes in the [parent rank argument](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#necessity-on-comparable-words) gives a positive answer below it. A last no gives one above it. First ignore the rank requirement and allow **every** yes and no in a fixed graph interval to be a center. Even this relaxation often misses a whole class of inputs. The two thresholds below are exact in the stated range.

## Geometry before any circuit choices

Use the [direct graph or the smaller data graph](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#statement-and-scales) with its other positions fixed. On $u$ vertices set

```math
b=\lceil u/2\rceil,\quad N=\binom u2,\quad
W=\binom b2,\quad T=N-(2u-3b+3).
```

The predicate requires a clique of order $b$. The mixed weights are $`[W,T]`$. Here $T$ is the balanced $`(b-1)`$-partite extremum, also proved below. Write $`G\le J`$ for inclusion of the edge sets.

Let $a$ be a mixed weight. Give an integer reserve $`r\ge0`$ with $`3r+3\le b`$. Assume the needed layers are available in the direction being tested. Then

```math
\begin{aligned}
\text{every no at }a\text{ lies below a yes of weight at most }a+r
 &\iff T-a\lt 3r,\qquad &(1)\\[0pt]
\text{every yes at }a\text{ lies above a no of weight at least }a-r
 &\iff a\lt\binom{b+r}2. &(2)
\end{aligned}
```

One may require the center **exactly** at the indicated end weight when that weight exists, by adding or deleting more edges. Thus allowing more placements or vertex permutations inside the same native interval never removes the failures in (1) and (2). If the containing instance can change extra coordinates, the distance must instead be examined in that instance.

### Full bands, including the quantifier over incomparable inputs

In a mixed interval $`[A,Z]`$ of width at most $`\lfloor b/3\rfloor`$, use reserve $`Z-a`$ for (1) and $`a-A`$ for (2). The left inequality of interest, $`T-a\lt3(Z-a)`$, gets harder by two units at every upward step. The slack in (2) increases by $`b+a-A-1`$ per step. Hence for any subinterval $`[l,j]`$ inside it,

* complete down-set coverage of every no throughout the subinterval holds exactly when $`T-j\lt3(Z-j)`$,
* complete up-set coverage of every yes holds exactly when $`l\lt\binom{b+l-A}2`$.

This applies in particular to the lower no or upper yes layers required in the parent's proposal. For width $`d=o(u)`$ in the middle third of $N$, **neither direction covers even one layer** eventually. The first needs proximity within $`3d`$ of $T$. The second needs proximity within $`O(ud)`$ of $W$. At the two ends there really are growing examples. In $`[T-d+1,T]`$ the lower $`d-1`$ layers pass (1), and in $`[W,W+d-1]`$ the upper $`d-1`$ pass (2), for growing $`d=o(u)`$.

## Proof of the down-set threshold

This direction is a specialization of Dirac's 1963 extension of Turán's theorem, as stated in [Sun v3, (2.6), p. 4](https://arxiv.org/pdf/1101.0334v3#page=4). In that notation use $`p=u`$, $`n=b`$ and $`k-1=b-r-1`$. Here is a direct proof for the required parameters.

A no graph outside the union would have at least $`r+1`$ missing edges in every $b$-set. Put $`q=b-r-1`$. For $`b\le t\le u`$ the balanced complete $q$-partite graph on $t$ vertices has

```math
D_q(t)=\max(t-q,2t-3q)
```

missing edges, since $`q\lt b\le 2q`$ and $`u\le3q`$. The two terms count parts of sizes one and two, or two and three, respectively. At $`t=b`$ this gives $`r+1`$.

Induct on $t$. If every $b$-set has at least $`r+1`$ missing edges, every $t$-set has at least $`D_q(t)`$. To see the step remove a vertex of maximum degree in the graph of missing pairs on the $t$-set. Write $m$ for the number of missing pairs and $e$ for that maximum degree. By induction $`m-e\ge D_q(t-1)\ge1`$, so $`e\ge1`$. This proves the first term. For the second we only need to check $`t\gt2q`$. Then $`m\ge2t-3q-1`$ gives $`2m\gt t`$, so $`e\ge2`$ and the second term follows.

The balanced example attains this bound, since distributing $b$ vertices among $q$ parts requires at least $`b-q=r+1`$ internal pairs. Any subgraph still works. With $`r=0`$ this proves the value of $T$. In general the largest weight missed is exactly

```math
N-D_q(u)=T-3r.
```

This proves (1) including equality on the failing side.

## Proof of the up-set threshold

At $`a\ge\binom{b+r}2`$ keep a complete graph on $`b+r`$ vertices and fill arbitrarily to weight $a$. Removing at most $r$ edges still leaves a clique of size $b$, by discarding one endpoint per removed edge in that complete graph.

In the other direction take a yes graph with $`a\lt\binom{b+r}2`$. Restrict to the $z$ vertices occurring in at least one $b$-clique. Each has induced degree at least $`b-1`$. Consequently

```math
z(b-1)\le 2a\lt(b+r)(b+r-1)\le(2b-1)(b-1).
```

The last inequality follows from $`r\le b/3-1`$ by expansion. Thus $`z\le2b-2`$. Let $k$ be the chromatic number of this induced graph. A proper coloring with the fewest classes has at least one edge across every pair of classes or they could be merged. Hence $`\binom k2\le a`$ and $`b\le k\le b+r-1`$.

There are at least $`2k-z\ge 2(k-b+1)`$ singleton classes. Pair $`2(k-b+1)`$ of them, remove the edge in each such pair and merge those two classes. This uses $`k-b+1\le r`$ deletions to leave a coloring with $`b-1`$ classes. No new clique through discarded vertices can arise under deletion. This proves (2). The argument counts existence only. No coloring or choice of edits is supplied to a circuit.

## Verification and scope

[Radius.lean](Radius.lean) verifies the induction step using the two maximum-degree implications, the base and distance arithmetic, singleton count and band directions. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph and coloring arguments are hand proofs.

[radius.py](radius.py) enumerated 2,130,944 graph words at three small orders with a one-edge reserve and explicit clique thresholds. Those controls use the actual balanced multipartite numbers, since the thresholds can exceed half in the small cases. It also checked 21,754 native parameter pairs through 512 vertices against the independent recurrence obtained by summing all single-vertex deletions. Neither control assumes a signed representation.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones
python3 -B "$dir/radius.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Radius.lean")
node graph/github_math.cjs "$dir/radius.md"
```
