# Short routes through a small set of records

The [large tours](repeated.md) exhibit full occupancy and
[strong branching](saturation.md). Their short routes give
a separate obstruction to using them as a clock. This note
gives a sufficient logarithmic lower bound that can use
**any actual shortcuts**, including paths through other modes
or through requests. It works with directed graphs.

## A distance bound independent of the gaps between visits

In any directed graph with a fixed start let $d(v)$ be the
shortest distance to a reachable vertex $v$. Select a set $H$
of $k$ vertices called hubs. Each hub $a$ has two nonnegative
integer radii $`R_a,S_a`$, for paths entering and leaving it.
Put an arc $`b\to a`$ in a graph on the hubs whenever there is
a path of length at most $`S_b+1+R_a`$ from $b$ to $a$ in the
original graph.

Call a vertex $x$ covered if there are hubs $`a,b`$ with

```math
a\xrightarrow{\le S_a}x\xrightarrow{\le R_b}b
```

and a path from $b$ back to $a$ in the graph on the hubs.
The hubs may be equal. Different vertices can use different
return paths, with no bound needed on the number of arcs.

**Claim.** On a shortest path the number of covered vertices
visited is at most

```math
\sum_{c\in H}(R_c+S_c+1). \qquad (1)
```

To see this take a covered cut at time $t$, so $`t=d(x)`$.
The first hub $b$ on the return has $`d(b)\le t+R_b`$.
All hubs along that return are reachable. The last one $a$
has $`d(a)\ge t-S_a`$. Take the first $c$ along the return
with $`d(c)\ge t-S_c`$. If $`c=b`$ it already has the first
upper bound. Otherwise its predecessor $p$ satisfies

```math
d(c)\le d(p)+S_p+1+R_c\le t+R_c.
```

Thus $t$ is in the integer interval
$`[d(c)-R_c,d(c)+S_c]`$. The union of these intervals satisfies
(1). This counts even visits separated by arbitrarily long
uncovered portions. The statement also applies to a ray whose
prefixes are shortest.

For sharpness with common radii $`R,S\ge1`$, use a directed
path of $k(R+S+1)$ vertices in $k$ consecutive equal blocks.
Put the hub at zero-based index $R$ in each block.
Add edges from the hub to every earlier vertex of its block,
and from every later vertex of its block to the hub. Each
vertex is covered using the same hub in both directions.
Every new edge goes back, so the entire path is shortest.

## Application to one order at a time

Use the relative bit graph of
[the three-head analysis](../logic-syntax-three/windows.md)
at `d68e9910d951af4f923ad27930edfe81718a9a8e`. All shortcuts
must be legal paths in that graph, so they preserve the full
closed interval and named offsets at the target. Independent
choices at heads on old positions would be invalid. There
is no restriction on the number of requests used by a
shortcut. A shortest prefix was chosen by instruction count
over all inputs, and the span and request bounds already
apply to every input.

For a component and nonpositive order as in
[walks.md](walks.md), consider all its reachable bit records
at span $g$. For each $g$ make the following two assumptions.

* All but $`O_A(2^g)`$ of these records can be covered.
* The sum in (1) for the chosen hubs is $`O_A(2^g)`$.

Then the total number of visits to the specified records on
a shortest ray is $`O_A(2^g)`$ by (1) and simplicity. This even
works with a different cover at each span. On a stretch
starting at time $s$ any cut of this order has
$`g\le\lceil\log_2(s+2)\rceil+b+8q`$. Summing the geometric
bound costs $`O_A(s+1)`$. Hence the hypothesis can again
replace condition 2 of [walks.md](walks.md) for that order.
If the tests cover all cases, unbounded span requires
$`\Omega_A(\log m)`$ requests.

## Permutations of the middle positions

Here is one way to produce the covering routes. Suppose a
finite strongly connected directed base graph describes part
of a mode. Above each base vertex there are $k$ possible
records, for instance a choice of middle position with
its corresponding saved data. Each directed base edge
has a realization as a permutation between these two sets
of $k$ records. Assume a concrete realization of each edge
takes at most $c$ instructions. This can be a subgraph of
the actual possibilities. There may be additional exits
or additional paths that do not act by permutations.

Choose a base vertex $o$ such that every base vertex can
reach $o$ in $r$ or fewer edges and can be reached from $o$
in $s$ or fewer edges. Use the records over $o$ as the hubs,
with common radii $`R=cr`$ and $`S=cs`$. For any record $x$
lift an outgoing and an incoming route through $o$ to get
$`a\to x\to b`$ within the radii. For the first route use the
inverse **permutation** to choose $a$. The route itself is
taken in the forward direction.

The concatenated base loop induces a permutation of the
hubs sending $a$ to $b$. Iterating that same loop from $b$
eventually gives $a$ again. Each iteration fits the arc
bound in (1). Thus every record is covered, even when the
lift has several components. Any shortest path uses at most

```math
k\big(c(r+s)+1\big) \qquad (2)
```

of these records. For example a pure permutation lift with
one edge per step has directed distance at most
$k(r+s+1)-1$ between any two mutually reachable lifted
vertices. Use (1) with the source as the graph start and
count also the last vertex.

In a mode with several base components one can apply (2)
within each and sum, using separate sets of hubs. If $`k=O(g)`$
and $c$ is bounded, even a sum of base radii plus component
counts of order $`O(2^g/g)`$ suffices at positive span $g$.
A bounded number of extra bit instructions per tick costs
a constant factor when every such portion belongs to a
sequence of complete ticks, with partial ends counted
separately.

For the [returning tours](repeated.md) take the stored word
and phase as the base and the offset as the extra coordinate.
One must account for the current leader letter too. Use a
base vertex consisting of a word, phase **and chosen outgoing
bit**, so a base step takes that edge and chooses the next
one. The old data determine the corresponding offset
permutation, independent of the next choice. At the valid
tick starts all the extra remembered bits are prescribed by
these data and the offset. The first and last parts of the
connectivity proof, omitting adjustment of the offset, give
base radii $O(d)$ even with a prescribed current edge. A
tick costs at most four instructions. There are $d+1$ offsets,
so (2) gives $`O(d^2)`$ valid tick starts on **any shortest
prefix**, even with interruptions. The full set at span $2d$
contains $`\Theta(d4^d)`$ possible tick starts.

The argument is a sufficient obstruction. There is no bound
here of the required size on the directed radii of arbitrary
finite-control window graphs.
