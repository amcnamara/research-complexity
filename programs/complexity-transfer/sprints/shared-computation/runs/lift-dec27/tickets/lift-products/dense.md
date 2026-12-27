# Free choice on almost all vertices of any expander

This generalizes the [explicit WIDTH grid](grid.md). The grid gives simple coordinates for the allowed charges. Here the set depends on the host graph and uses an additional external sparsification theorem.

## Order of choices

Fix degree bound $D$, edge expansion $`h\gt0`$ and any $`0\lt\varepsilon\lt1`$. There exist constants $`\delta,\gamma,\beta\gt0`$ depending only on these parameters such that for every sufficiently large simple $N$-vertex graph $H$ with those bounds, **one can choose** a set $A$ with $`|A|\ge(1-\varepsilon)N`$ satisfying the following.

For **every** charge vector $c$ of odd sum whose restriction to $`V(H)\setminus A`$ has weight at most $`\delta N`$, there is an edge subset $F$ satisfying all but one parity check, with $H-F$ containing a subgraph of at least $`\gamma N`$ vertices and expansion at least $`\beta`$. The bits on $A$ are unrestricted apart from the total parity. In particular this covers at least $`2^{|A|-1}`$ different prescribed charges for each such host. This count alone gives no positive constant probability under uniform odd charge.

By [the residual construction](positive.md), for all these charges on one-bit product we have

```math
\log_2 s=\Omega_{D,h,\varepsilon}(N/\log N)
```

even for vertex answers, one preimage per physical node and no new search nodes. The same applies to a relabelled product restriction at the corresponding effective charge. No claim is made about how the constant behaves as $`\varepsilon`$ tends to zero.

## A small expanding subgraph

We first show that for every fixed $`\xi\gt0`$ there is a subgraph $K$ with $`aN\le|V(K)|\le\xi N`$ and expansion at least $b$, for positive $a,b$ depending just on $`D,h,\xi`$. Here and below expansion is crossing edge count divided by the smaller number of vertices.

**Make connected blocks.** Choose a large fixed integer $r$. Take a maximal collection of centers at pairwise distance greater than $2r$. Assign each vertex to its closest center, breaking ties by a single fixed order of centers. Every assigned vertex lies within distance $2r$ by maximality. A shortest path toward its center stays in its block. A strictly closer or preferred equally close center at any point along the path would also win at the start. Each block contains the full radius-$r$ ball around its center. A ball of size at most $N/2$ grows by a factor of at least $1+h/D$ per step since each external neighbor accounts for at most $D$ crossing edges. With

```math
L=(1+h/D)^r,\qquad B=\sum_{i=0}^{2r} D^i,
```

for $`N\gt 2B`$ the block sizes are between $L$ and $B$. The number $m$ of blocks is between $N/B$ and $N/L$.

**Retain few links.** Form the loopless quotient with one weighted edge per adjacent block pair, weighted by the number of original links. It has weighted degree at most $DB$. A cut with smaller block count $u$ has weight at least $hLu$, since both sides contain at least $Lu$ original vertices.

Apply [Batson, Spielman and Srivastava, Twice-Ramanujan Sparsifiers, v3, Theorem 1.1, p. 2](https://arxiv.org/pdf/0808.0163v3#page=2) to this weighted graph with parameter four. At most $4(m-1)$ edges with new nonnegative weights suffice to keep the Laplacian quadratic form between one and nine times its old value. Cut indicators therefore give at least the old cut weights. Singleton indicators imply that **each retained weight** is at most $9DB$. Discard zero weights and now forget all weights. The simple support graph on the blocks has maximum degree at most $DB$ and edge expansion at least

```math
b_0=\frac{hL}{9DB}.
```

The weights are used only to select the support. No weighted communication edges or extra letters enter the lift.

**Connect the retained links.** For each support edge use one actual crossing link and paths from its endpoints to their respective centers in their own blocks. Include all centers. Their union $K$ has connected intersections with the blocks, each of order at most $B$. Also

```math
N/B\le m\le |V(K)|\le m+4r\cdot4(m-1)
\le (1+16r)N/L .
```

Indeed each of the two paths adds at most $2r$ vertices beyond the center. Choose $r$ large enough that $`(1+16r)/L\le\xi`$. This is possible because $L$ grows exponentially in $r$. For a cut of $K$ with $j$ crossing edges, at most $j$ blocks split by connectedness. At most $(1+DB)j$ support edges cross the corresponding cut of centers, counting all links incident to split blocks. The side with fewer centers contains at most $`B((1+DB)j/b_0+j)`$ vertices. Thus we may take

```math
a=1/B,\qquad b=\frac{1}{B(1+(1+DB)/b_0)} .
```

The proof needs only the cited sparsifier theorem and the original graph hypotheses.

## Reserving the charge locations

Choose $`\xi`$ so small that $`(1+D/h)\xi\le\min(\varepsilon,1/4)`$. Remove all vertices of $K$. Every component of the remainder having at most $N/2$ vertices has boundary at least $h$ times its size, and all those edges go to $K$. The combined size of those components is at most $`D|V(K)|/h`$. Hence a component larger than $N/2$ exists and its vertex set $A$ has the required size. These choices are independent of the charge.

Pair charged sites in $A$ along paths inside that component, leaving at most one unpaired there. Let $`F_0`$ be their path sum modulo two. It uses no edge of $K$. The remaining vector $`c\oplus\partial F_0`$ has odd weight $`k\le\delta N+1`$. By the [sparse correction proof](positive.md) using the **original** $H$, there is $`F_1`$ of size $`O_{D,h}(k\log(2N/k))`$ realizing this residual up to one defect. Take $`\delta`$ sufficiently small and $N$ sufficiently large so that $`|F_1|\le baN/4`$. For $`F=F_0\mathbin{\triangle}F_1`$, at most $`b|V(K)|/4`$ edges of $K$ are lost. The few-deletions argument inside $K$ gives expansion at least $b/8$ on more than half its vertices. Take $`\gamma=a/2`$ and $`\beta=b/8`$. Unlike the first paths, the last paths may touch the retained subgraph.

A further consequence is that for each fixed $`\theta\in(0,1)`$ every such host permits **some** prescribed odd charge of any requested odd weight at most $`\theta N`$ with this bound, by taking $`\varepsilon\lt1-\theta`$ and choosing the support in $A$. The earlier singleton and small-weight result permits **every** support of those sparse weights.

## Why the order matters

One cannot replace the chosen set by every set of the same high density in this residual assertion. Subdivide a cubic expander once, charge every insertion one, and set all old charges zero except possibly one to make the total odd. Include the insertions and the possibly charged old vertex in the proposed free set. Add enough other old vertices to achieve any requested density close to one. All outside charges are zero. In any one-defect assignment the two wires at each insertion have opposite values with at most one exception. A zero component can therefore meet at most two old vertices and has bounded size. This defeats the residual condition. [The fixed-label obstruction](obstruction.md) is stronger for the full Index method on this family. Neither gives an upper bound on unrestricted host search.

**Verification and attribution.** This is a hand argument. The spectral input is the cited theorem on a weighted quotient. [Krivelevich, v2, Theorem 1](https://arxiv.org/pdf/1704.00465v2#page=3) extracts an expander given local sparsity and excess density, as in [the regular host test](regular.md). The present deduction requires no small-set sparsity and imposes an upper as well as a lower bound on the order of $K$. Priority for the graph observation and application is unresolved. No independent review is claimed.
