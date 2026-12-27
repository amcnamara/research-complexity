# Cubic expanders with a positive density of zero charges

**Claim.** Fix $`\eta\gt0`$. With probability tending to one, a uniform labelled simple cubic graph on $N$ vertices has the following property **simultaneously for all odd charges with at least $`\eta N`$ zeros**. There is a one-defect assignment whose zero edges contain a linear-size expander. Consequently the [residual transfer](positive.md) gives $`\log_2 s=\Omega_\eta(N/\log N)`$ for full-product one-bit AND search with just a defective vertex required. Use the same effective-charge convention for a relabelled or complemented product. Only the host is random. The protocol is exact and counts all physical nodes.

This places the residual criterion of [regular.md](regular.md) at a sharp qualitative threshold for typical cubic hosts. With $o(N)$ zero charges **no** cubic host can have such a residual expander. Indeed in every one-defect assignment the residual graph has degree at most two off the zero charges and at most one further vertex. Delete these $o(N)$ vertices from any linear-size subgraph, take whole path or cycle components and a segment of at most one more to make a shore of half the original size rounded down. Its old cut has size at most $o(N)+2$. This necessity is for a linear residual expander only. See [reference.md](reference.md) for a separate method limitation on full Index when the number of zeros is $`o(N/\log N)`$.

## Deterministic assumptions

Take a family of simple cubic graphs with fixed edge expansion at least $`0\lt h\le1`$. Assume that for each fixed radius all but $o(N)$ vertices have a tree as their induced ball, and for each fixed $`\rho\gt0`$ there is $`\alpha\gt0`$ such that sets of $`j\le\alpha N`$ vertices span at most $`(1+\rho)j`$ edges. Only one fixed radius and one sufficiently small $`\rho`$ are needed below. These assumptions imply three-edge connectivity for sufficiently large $N$. A smaller shore of a cut of size at most two has bounded size by expansion. A singleton costs three edges, a pair at least four, and for three or more vertices this cut costs at least $`(1-2\rho)j\gt2`$ when $`\rho\lt1/6`$.

These conditions at the required constants hold with high probability in the uniform simple cubic model. Use [Bordenave v4, Theorem 1](https://arxiv.org/pdf/1502.04482v4#page=2) for expansion. The switching and small-set calculation in [regular.md](regular.md) works verbatim for degree three. In particular the probability of any specified $l$ edges for fixed $l$ is at most $`(6/N)^l`$ for large enough $N$. Thus the expected number of cycles of any fixed length $l$ is bounded by $`6^l`$. If a radius-$d$ ball fails to be a tree it meets a cycle of length at most $2d+1$, by taking an extra edge in a breadth-first tree. Each such cycle affects only a bounded number of centers for fixed $d$. Markov's inequality suffices. The named [WIDTH graph](../lift-width/width.md) has eight-cycles throughout, so this application does not extend its [singleton-charge conclusion](receivers.md) to all charges.

## Parity correction and the cost that matters

Pick a charged vertex $r$. Require boundary $`c\oplus\delta_r`$, writing $T$ for the set of vertices marked one by this even vector, $Z$ for its complement and $`k=|Z|\ge\eta N`$. A $T$-join $F$ is an edge set with odd vertices precisely $T$. Its complementary graph $R$ gives the zero edges. Give each edge weight $`w_e`$ equal to the number of its endpoints in $Z$.

Remove isolated vertices of $R$ to get $`R_0`$. Then

```math
|E(R_0)|-|V(R_0)|=\frac{k-w(F)}{2}.
```

Indeed each vertex of $T$ has residual degree two or zero. Each vertex of $Z$ has residual degree three or one, contributing respectively one or minus one to twice the surplus. Its degree in $F$ is respectively zero or two. This explains the choice of cost.

Use [Edmonds and Johnson (1973), as stated in Traub and Vygen, Theorem 2.19, p. 33](https://www.dm.uni-bonn.de/tspbook/book.pdf#page=45). With nonnegative edge weights, any nonnegative vector assigning total at least one to every cut with an odd number of marked vertices on one side upper bounds the minimum join cost by its weighted sum. Here constant $`x_e=1/3`$ satisfies the cut condition and has cost exactly $k$. To obtain a **positive** surplus we will either reduce the cost or force isolated path components at no increase in cost. The theorem will be applied only after removing vertices whose incident edges have been fixed.

## Local changes

Set $`d=\lceil100/h\rceil`$. Among $Z$ choose $`p=\Omega_{h,\eta}(N)`$ centers at mutual distance greater than $4d$, each with tree ball of radius $d$. This follows by greedy packing since at least $`\eta N-o(N)`$ eligible centers exist and a fixed-radius ball has bounded size. Start with $`x_e=1/3`$. Independently at each center make one of the following changes.

1. If the radius-four ball contains an edge inside $Z$, decrease that entry to $1/4$. This saves $1/6$ in cost.
2. Otherwise if it contains a path with successive types $Z,T,T$, lower the first edge to $1/4$ and raise the second to $5/12$. This saves $1/12$ and keeps the sum at every vertex of $T$ at least one.
3. Otherwise the radius-four ball alternates types. Indeed on any path outward from its central $Z$, a first failure of alternation gives one of the preceding configurations. Use the construction below.

In the third case take a neighbor $`t\in T`$ of the center. Name its three neighbors $`z_1,z_2,z_3`$ in $Z$, taking $`z_1`$ to be the center. Let $U$ contain $`t,z_1,z_2`$ and the four further neighbors of $`z_1,z_2`$. These last four vertices belong to $T$. The tree property gives seven vertices and nine boundary edges. **Fix** all edges incident to $U$ as follows.

* In $F$ put $`tz_3`$ and the four edges joining $`z_1,z_2`$ to their further neighbors.
* Outside $F$ put every other edge incident to $U$.

Each vertex of $U$ now has its required parity. In the residual graph $`z_1,t,z_2`$ form an isolated path in that order. Remove $U$ for the purpose of completing the join. The only outside parity that changes is at $`z_3`$, which becomes marked. On its two surviving edges set $`x_e=1/2`$. At each of the other ends of these two edges set both further entries to $1/4$. All changes, including the fixed entries at zero or one, are on edges between $T$ and $Z$ in the original alternating ball. The sum on each affected original $T$ star is still one. Thus the total cost including the fixed edges is unchanged.

## Checking all the cuts

Let $G'$ be the graph after removing all sets $U$, and $T'$ the required odd vertices in $G'$ after updating the boundary. Their number is even, since each removal accounts for five old marked vertices and toggles one outside. Every remaining entry is at least $1/4$, so only cuts with at most three edges require checking. For a $T'$-odd cut take the smaller shore and then one of its connected components having odd mark count. Its crossing edges are a subset of the original crossing edges. Thus take a connected set $S$ of at most $N/2$ vertices with at most three edges out in $G'$ and odd mark count.

Let $b$ be the number of removed sets adjacent to $S$. Original expansion gives

```math
h|S|\le3+9b .
```

If $`b\ge2`$, choose one neighbor in $S$ per such set. These neighbors are at distance greater than $4d-8$ from one another, since every removed set lies within three of its chosen center. In the connected graph on $S$ each such neighbor has at least $d$ vertices within distance $d$ by following a path toward another. These balls are disjoint, giving $`|S|\ge bd`$, a contradiction.

* If $b=0$ the cut has at least three edges in the original graph. With no modified crossing entries this suffices. If an entry changed, $`|S|\le3/h`$ and connectedness put $S$ within the relevant tree ball. A connected cubic tree subset with no deleted neighbor has $`|S|+2`$ edges out, forcing a singleton. Every marked vertex with no deleted neighbor has incident sum at least one by construction.
* If $b=1$ we have $`|S|\le12/h`$. The whole set and adjacent removed tree lie inside the same tree ball. There is exactly one edge between them since both are connected there. Thus the cut in $G'$ has $`|S|+1`$ edges, so $S$ has one or two vertices. Exactly one vertex of $S$ lost an edge. Of the nine vertices losing an edge, only $`z_3`$ is marked, and its two remaining entries sum to one. This settles the singleton case. A pair containing $`z_3`$ has **two** marks since its neighbor is in $T$. For the other pairs all three outgoing entries are $1/3$. Indeed a deficient vertex other than $`z_3`$ is at distance four from $`z_3`$ through the removed tree, while modified remaining edges touch only vertices within two of $`z_3`$ and each has an endpoint within one of $`z_3`$. There is no shortcut inside the tree ball and other centers are far away.

This verifies every required inequality. This check also covers a disconnected remaining graph.

## Surplus and the search bound

Suppose $a$ of the $p$ centers used the first two cases. Apply the cited join theorem on $G'$ and restore the fixed edges, giving $`w(F)\le k-a/12`$. Thus $`R_0`$ has surplus at least $a/24$. Removing the other $p-a$ isolated paths raises this by one per path. The final surplus is at least $`p/24\ge\gamma N`$ for a fixed $`\gamma\gt0`$ independent of the charge.

Use the [small-set splitting proof](regular.md) with $`\rho\lt\gamma`$ and the corresponding fixed $`\alpha`$. Splitting every part larger than $`\alpha N`$ at cuts of expansion below $`\beta`$ loses at most $`\beta(1+\lceil\log_2(1/\alpha)\rceil)N`$ edges. Choose this less than $`(\gamma-\rho)N`$. If all final parts had size at most $`\alpha N`$, their combined surplus would be at most $`\rho N`$, impossible. Some linear-size expander therefore survives among the zero edges. The [one-defect routing argument](positive.md) now applies. It deletes one logical edge after placing the network, charges the endpoint, and pulls every node back once with fixed vertex decoding and no new nodes. The external embedding and Index degree premises are unchanged.

The local changes and combination above are hand deductions without independent review. Priority for this combination is open. Run `python3 -B joins.py` here. [The check](joins.py) verifies the surplus identity on all 4,096 edge subsets of the cube graph and tests the three choices of isolated path at the center of a finite alternating tree. In each choice it checks all 57 connected small cuts on interior vertices of sizes one through three with at most three crossing edges after removal, including 43 odd cuts. This is a local check. The separation argument and asymptotics use the proof above.

For comparison, [Wu and Ye, arXiv v1, Theorem 2.2](https://arxiv.org/pdf/1803.03696v1#page=3) bound the **number of edges** in a minimum join by half the edge count on a bridgeless graph. Here this permits $3N/4$ edges. Even the stronger $N/2$ immediate from the constant vector with unit costs leaves only $N$ residual edges guaranteed. The argument here prices incidence at $Z$ and arranges specified tree components before extracting expansion.
