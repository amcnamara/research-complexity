# A distance bound for repeated binary choices

Let a bipartite graph have $h$ vertices on each shore and at most $`3h`$ edges. Delete low pins. Keep high pins and all the marked edges, each marked by exactly one name. There are $`m\ge1`$ groups, with names $`x_i,y_i`$ and at most $a$ edges per name. Ends of an edge mean **both** endpoints. Distances are undirected in this available graph, allowing zero for a shared vertex and infinity across components. Suppose that for every setting of the names, the enabled graph has a perfect matching exactly when

```math
\bigwedge_{i=1}^m(x_i\lor y_i)
```

holds. If in every group the distance between the two sets of ends is at least the positive integer $D$, then

```math
mD\le 8ah\log_2\!\left(16(1+3h/m)\right).
\qquad (1)
```

In particular the logarithm uses the physical side **per group**. We never require one occurrence of a name to work on all inputs. A witness may have to use several of them.

## A cut for each group

Deleting both names of group $i$ leaves a graph without a perfect matching. By Hall's theorem choose a deficient left set and put it together with all its remaining neighbors to form $`U_i`$. To see existence directly, from all unmatched left vertices of a maximum matching follow unmatched edges to the right and matched ones back. Every reached right vertex must be matched by maximality of the size, since otherwise there is an augmenting path. The reached left set therefore exceeds its entire neighborhood in size.

Orient edges from left to right. The left count minus the right count in $`U_i`$ is some $`\delta_i\gt0`$. Every edge leaving $`U_i`$ is marked by group $i$. For any binary word, enable exactly its chosen name in each group and fix one perfect matching on that word. Across $`U_i`$ that matching has at most $a$ outgoing edges, and the number of incoming edges is smaller by $`\delta_i`$. Consequently at most $`2a`$ of its edges cross this cut in either direction combined. This uses the one-choice words for the upper bound and the tests with **neither** choice for the existence of the cuts.

## A common partition and a decodable record

Start with one block of all vertices. Split a block by any $`U_i`$ whenever each side within that block has at least $D$ vertices. Continue until impossible. This is done once, independently of the word. There are at most $`2h/D`$ splits, also when none is possible. Every used edge between final blocks was separated at some split. Thus recording just the set $P$ of such matching edges costs at most $`4ah/D`$ edge identities.

Suppose two words have the same record and differ at group $i$. No edge of $P$ bears either name of that group. Remove all endpoints of $P$. Both residual matchings are internal to the same residual blocks. The left excess in the remaining part of $`U_i`$ is still positive. Indeed no recorded edge leaves $`U_i`$, so removing their endpoints can only increase this excess or leave it unchanged.

Some residual block $B$ therefore has positive left excess on $`B\cap U_i`$. Because $B$ has an internal perfect matching, it has the same positive **right** excess on $`B\setminus U_i`$. One of those two sides has fewer than $D$ vertices by termination, even before the recorded endpoints were removed. On that small side take a connected component with positive excess of the indicated sign, using all available edges induced there.

In each of the two residual matchings this component must send a surplus left vertex out of $`U_i`$ or receive a match at a surplus right vertex from $`U_i`$, respectively. In both cases the matched edge leaves $`U_i`$. Thus this **one component** contains an endpoint of each of the two different names. Its size gives a path of length less than $D$, a contradiction. This proves injectivity even though the two witnesses can have entirely different internal edges. The connecting path can use edges outside their union.

## Counting

Put $`X=16(1+3h/m)`$ and $`q=\lfloor4ah/D\rfloor`$. Weight a record of size $j$ by $`X^{-j}`$. Using injectivity and then the binomial theorem gives

```math
2^m\le\sum_{j=0}^{q}\binom{3h}{j}
\le X^q(1+1/X)^{3h}.
```

Use zero coefficients for $`j\gt3h`$. The last factor has binary logarithm at most $`6h/X\le m/8`$. Thus even the weaker inequality $`m/2\le q\log_2 X`$ suffices for (1).

The record is only a counting device. This argument extracts a distance bound, with no assertion of disjoint routes or routes in a fixed pair of witnesses. In particular it accommodates the [two complementary witnesses with a common bottleneck](https://github.com/amcnamara/research-complexity/blob/e943af2ca6c07ad03144c3f62a8c663ca797d3dc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-exchanges/lanes.md). The [local price argument](https://github.com/amcnamara/research-complexity/blob/e7d73e9664c9c843c3d8e98da8fd77b95be6cf20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-exchanges/exchange.md) motivates encoding sparse exceptions. Here the prices are individual Hall cuts, and we count the edges crossing their block splits over **all** one-choice witnesses, without a near-saturation hypothesis on their lists.
