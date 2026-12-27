# A diameter bound independent of the count

There is a stronger witness consequence of the [distance argument](decision.md#how-far-can-a-singleton-distinguish-points). Let $d$ be the quantifier depth of $`\theta`$ and $`r=2d+1`$. The projection and coverage bounds in that argument work with this $r$ because the full word is known at depth $d$.

**Proposition.** Suppose for each positive $k$ some finite connected graph has at least $k$ true and $k$ false singleton starts. Then for each $k$ and **every** $`n\ge H(k)`$ there is such a connected graph of size exactly $n$ and diameter at most
```math
 24r+4=48d+28.
```
Here $`H(k)`$ is the [explicit size bound](construction.md#sufficiency-and-sizes). The dependence on depth is necessary up to constant factors. The construction can change the graph. No diameter bound on the original realizations is assumed.

## Selecting starts

Take sufficiently many paired starts, also requiring more than $`D=(2k)^2g^2`$ vertices for the final count $k$. On each pair of distinct positions in increasing order record four bits. Each bit says whether the distance from a start at the first position to a start at the second is at most $`2r`$, one bit for each pair of signs. By finite Ramsey obtain $`2k`$ positions with constant record. Retain the positive starts of the **first** $k$ and the negative starts of the **last** $k$ and pair them in order. All graph vertices remain. This separation makes the cross-sign answer uniform even at the newly paired positions.

Form a graph $L$ on the selected roots with an edge for distance at most $`2r`$ in the original graph. If the cross-sign answer is yes, every two roots are at most two steps apart in $L$. If it is no, each sign is a clique or an independent set by its own homogeneous bit. In that case every component is a clique, possibly a singleton. These alternatives persist under retaining any nonempty sublist of the new pairs.

## One word for all long connections

Use the [graph of links](construction.md#the-additional-test) $J$ with the actual words and rows. If $L$ has all cross edges then root distances in $J$ are at most $`4r`$ by path projection.

Otherwise take any component $B$ of $L$. The complement among the roots is nonempty. Choose a shortest path in the original graph from $B$ to any other root outside $B$, minimizing over both endpoints. Its length is at least $`2r+1`$. At indices $r$ and $`r+1`$ from the first endpoint, both vertices have distance at least $r$ to **all** selected roots. A shorter prefix from $B$ or shorter suffix to a root outside $B$ would shorten the chosen path. By the far-vertex lemma the two vertices have the same full word. They are distinct, so this word is ordinary. They are adjacent, so the word is active even with itself. It is the very same word for all components.

Projection of the first $r$ steps gives a walk of length at most $r$ in $J$ from one root of $B$ to that common word. Every root in $B$ can reach that root within $`2r`$ by projection since $B$ is a clique. Thus root distances in $J$ are at most $`6r`$. In both cases every vertex of $J$ lies within $r$ of a root by the [projection bound](decision.md#projection-of-a-realization). Hence the diameter of $J$ is at most $`8r`$.

## Returning to the actual graph

Choose a representative copy of each active word in the [three-group construction](construction.md#sufficiency-and-sizes) and use the actual named vertices. Any two copies of the same active word are within distance two through a positive partner in a third group. Each link costs at most three edges between representatives.

* Between named points use the fixed edge or one simultaneous bridge, at cost at most two.
* From a named point to an active word use the dedicated copy and then at most two edges to the representative.
* Between active words use a copy of the second word in a group different from that of the first representative. This costs one edge, and at most two more reach the second representative.

All remaining vertices are within distance two of a representative, including those outside the active set that attach directly to a named point. The support is nonempty by the initial size choice. This proves the stated diameter bound with padding at every requested size. In particular the positive tail in [the decision theorem](decision.md#an-effective-constant-tail) admits the same diameter restriction.

[Wiring.lean](Wiring.lean) checks the connectivity implication underlying this lift. An edge-invariant cut gives the same side to all copies of an active word by the third group argument. It therefore descends to the graph of links. Each named bridge uses a common neighbor. Every vertex outside the represented classes is covered by a named neighbor. This verifies the implication from connected links to a connected assembly assuming the copies, cross-group edges, link witnesses and coverage specified in the construction. The quantitative distances here are proved by hand.

## Another positive search

For the sentence alone one may even replace both bounded tests by the requirement that $J$ have diameter at most $`8r`$. This is a fixed list of quantified tracks for two endpoints and a short walk. For necessity start with arbitrarily long lists as in the selection above, then select homogeneous actual table entries by the second finite Ramsey argument in [the decision](decision.md#deciding-the-sentence). The root distance pattern is preserved. A single table rule occurs at unbounded lengths and hence at every smaller length with this pattern. The special realizations used for the pattern need not be computed.

Take the regular union of ordinary words from all connected realizations of this rule as before. At every length, coverage within $r$ follows by the projection argument applied to each realization. One realization with the selected pattern suffices for the root distances. Its projected links are available with compressed rows and activity relative to the union. Thus the diameter test passes. A certified diameter implies connectedness, so this positive search can be alternated directly with tests for a failed count. This variant selects a suitable rule for the sentence. The earlier cut argument gives a separate decision for each fixed rule.

## Depth cannot be omitted

For any $`m\ge3`$ define
```math
 B_0(x)=F(x),\qquad B_{j+1}(x)=F(x)\lor\exists y\,(E(x,y)\land B_j(y)),\qquad
 \theta_m=\exists x\,\neg B_{m-1}(x).
```
Alternate the two variable names at each expansion. By induction $`B_j`$ is the ball of radius $j$ around the start. The sentence has depth $m$ and a true start forces diameter at least $m$ in a connected graph. For every $k$ take $`m+1`$ consecutive independent layers of $k$ vertices, with every possible edge between consecutive layers and no others. Vertices in different layers have distance the difference of their indices, and distinct vertices in one layer have distance two. The first layer is true and the second false since $`2\le m-1`$. This yields both counts at diameter exactly $m$. No sharp leading constant is claimed.
