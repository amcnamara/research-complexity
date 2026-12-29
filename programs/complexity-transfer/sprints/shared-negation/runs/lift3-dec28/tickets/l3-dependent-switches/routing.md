# Many available permission positions with small internal edge density

This auxiliary construction keeps the fixed socket graph. Its purpose is to place a dependent system at **linearly many of the independent positions** of [the original installation](../l3-observation-height/installation.md) at `128979c9f3766ebd265e26e2909f9d77a3f79d3b`. No switch is charged to a new physical port outside the template. Constants here serve only to check that the routing uses fewer than the fixed cell labels. Every length and load bound independent of $P$ below stays fixed as the order grows.

Reserve one independent unit direction for the negative law. Mark receivers of the remaining independent unit positions on the base socket graph of order $`N=\Theta(P)`$, keeping just one position per receiver. The base construction has $`R=\Theta(P)`$ positions and at most $`2^{40}2^{12}`$ incident coordinates per representative. Thus a fixed positive fraction of the sockets are marked, with one available unit per mark.

We will obtain a bipartite multigraph on $n$ vertices in each part, $`n=\Theta(P)`$, of fixed degree $`2^{12000}\lt b\lt 2^{13200}`$ divisible by sixteen. Both copies of a vertex can use one common location. Each location has at least $`16b`$ distinct available positions. Its links and connections to those positions can all be carried simultaneously on the socket graph with fewer than $`2^{13300}`$ bit routes through each socket. Every nonempty set of at most $`2^{-17}n`$ vertices in the multigraph has internal average degree less than $`2^{-14}b`$.

## Equal numbers of marks per part

Write $`D=2^{20}`$. Let $p_0$ be a fixed positive lower bound on **half** the marked density. Use the symmetric lazy walk with neighbor probability $`1/6`$ and remaining mass on stays. Choose a fixed length $l$ giving mean-zero norm at most $`10^{-6}p_0`$ by expansion, as in [the marked walk proof](../../../../../shared-computation/runs/lift-dec27/tickets/lift-linear/walks.md#lazy-walks-with-endpoints-among-the-marks) at `b5f6c28f16704a6ab23c3c4fcc9ca8603337ffdf`. Choose a fixed integer $`B\ge 2^{14000}`$ so large that

```math
 4D(l+1)^2/(Bp_0^4)\lt10^{-4}.
```

Traverse a spanning tree in depth-first order, returning on each edge. Group consecutive first visits of marks into groups of $B$, dropping a final remainder. Use the segments from first to last of these visits as connected routing regions, taking the first mark as representative. Regions can overlap but any socket is visited at most four times on the whole traversal. With $r$ groups the retained marked density $`p=rB/N`$ is at least $p_0$ eventually.

Draw $`Dr/2`$ independent stationary walks of length $l$ conditioned on both endpoints being retained marks. Each gives an undirected edge between groups. For any two subsets of retained marks of relative sizes $a,c$ among them, the joint unconditioned endpoint probability differs from $`acp^2`$ by at most $`10^{-6}p^2\sqrt{ac}`$, by the norm bound. The conditioning probability is at least $`(1-10^{-6})p^2`$. Thus the endpoint distribution on groups differs from uniform in total variation by at most $`4\cdot10^{-6}`$. For a group cut with smaller fraction $`1/10\le a\le1/2`$ the conditional crossing probability is at least $`1.98a(1-a)`$, using both directions. Its expected crossing count is at least $`0.495Dar`$. The binomial lower tail for fewer than $`0.47Dar`$ crossings is at most $`\exp(-10r)`$, so all these bounds hold simultaneously with probability tending to one.

Remove both walks in every pair meeting at a socket. A conditional marginal at any time is at most $`2/(Np^2)`$ per socket by stationarity before conditioning. The expected removals are bounded by $`4(Dr)^2(l+1)^2/(Np^4)\lt 10^{-4}Dr`$. Also trim the degree of every group to $`d=\lfloor1.1D\rfloor`$ by removing edges as needed, counting loops twice. If $X_i$ counts the original endpoint incidences at group $i$, the removals cost at most $`\sum_i (X_i-d)_+`$. Its expectation is at most

```math
 4\cdot10^{-6}Dr + r\sqrt{2D}.
```

Indeed the sum of positive mean deviations from $D$ is bounded by total variation times $Dr$. Each walk contributes zero, one or two at a group, so the sum of the variances is at most $`2Dr`$. Use Cauchy–Schwarz on the centered deviations. Markov's inequality thus permits fewer than $`0.003Dr`$ removals together with all cut bounds. Discard loops. Every cut in the indicated range still has at least $`0.44Dar`$ edges crossing it.

Complete each retained route to the representatives within the two traversal segments. Erase loops on each route. At most $`4d+1`$ such paths visit any socket. This uses disjointness of the retained middle walks and the degree bound at each of at most four segments.

## Expansion and powering

While possible, remove a nonempty subset of at most half the current order with current boundary less than $`0.34D`$ times its size. If the total removed first reached $`r/10`$, it would be at most $`0.55r`$. Its original boundary would be below $`0.34D`$ times its size, by summing deletion boundaries. This is impossible since $`0.34\cdot0.55\lt0.44\cdot0.45`$ and the retained cut bound applies throughout that range. We have $`n\gt0.9r`$ representatives of maximum degree at most $d$ with edge expansion at least $`0.34D`$.

Use neighbor probabilities $`1/(2d)`$ per incident edge and stays for all remaining probability. The same median expansion argument as at the cited walk lemma gives spectral gap at least $`(0.34D)^2/(4d^2)\gt0.023`$ and nonnegative spectrum. Hence after 600 steps the mean-zero norm is below $`2^{-18}`$. Take every walk of 600 steps, counting stays with the corresponding integer multiplicity, as one edge from the left copy of its start to the right copy of its end. Its degree $`b=(2d)^{600}`$ has the claimed bounds.

For sets of $x$ left and $y$ right vertices the number of edges between them is at most

```math
 b\left(xy/n+2^{-18}\sqrt{xy}\right).
```

Twice this number divided by $`x+y`$ is at most $`b((x+y)/(2n)+2^{-18})`$. This proves the internal degree bound. At each time of the walk exactly $b$ walks are at a given vertex by symmetry and regularity with stays. Over one retained route at most $`2b`$ traverse the corresponding edge per step. Thus fewer than $`600(4d+1)2b+601b`$ visits per socket suffice, before erasing repeated visits. Use disjoint segments of the **list of mark indices** at each representative to allocate up to $`16b`$ base coordinates there. Their paths inside the original traversal segments cost at most $`64b`$ more visits per socket. These bounds are below the stated load. No degree or edge of the physical graph has changed.
