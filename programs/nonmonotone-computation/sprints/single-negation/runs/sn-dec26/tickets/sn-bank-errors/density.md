# A sharp uniform fraction of retained pairs

For every edge $e$ of a subgraph $C$ of the original simple graph $L$, consider **all pairs of port words at its opposite endpoints reporting different bits on $e$**. The density on $e$ is the fraction of these pairs with the high-cofactor error in the question, with bank witnesses contained in one common $T$. No within-vertex tests are required.

* If every edge of $C$ has density at least $`2/3`$, the proposed bound on $`\mathrm{cw}(C)`$ holds for arbitrary seeds and arbitrary redesigns.
* For every fixed $`\eta\lt 2/3`$ there are bounded-degree counterexamples with every edge of $`C=L`$ of density at least $`\eta`$, $`\mathrm{cw}(C)=\Omega_\eta(m)`$, $`B_*=O_\eta(m^2)`$ and $`w_*=\alpha=|T|=1`$.

The degree bound in the second statement can depend on $`\eta`$. This is the threshold over all fixed degree caps taken together. No optimal constant is asserted separately for each cap.

## A path cannot change from one constant color to the other

Use the [graph on individual port names](names.md) $J$ for the retained opposite-endpoint pairs. Consider a simple path in $C$. Assign a sign to each port at its vertices so that the two ports of each retained pair along this path have the same sign. We claim that if every port at the start has sign $+1$, then **some** port at the end has sign $+1$.

At each vertex write $f$ for its sign as a function of a uniform incident bit word, using independent signs $`Z_e`$ for the bits. Write $`x=\mathbb E f`$ and $`r_e=\mathbb E fZ_e`$. The following are local bounds for distinct incident edges $e,g$.

```math
|x|+|r_e|\le1,\qquad |r_e|+|r_g|\le1. \qquad (11)
```

For the first, the two conditional means given $`Z_e`$ are $`x\pm r_e`$. For the second, choose signs to make the two terms add with their absolute values. The mean absolute value of the corresponding sum of two independent uniform signs is one.

Across an edge take a **uniform inconsistent pair**. The two bits on that edge are opposite and all other bits independent. If the means are $x,y$ and the signed coefficients for this edge are $r,s$, the mean product of the colors is $`xy-rs`$. It exceeds $`1/3`$ because agreement has probability at least the density, which is strictly above $`2/3`$. Indeed the number of opposite pairs is a power of two, so equality to $`2/3`$ is impossible. Put $`b=|r|`$ for the outgoing coefficient on the left and $`a=|s|`$ for the incoming one on the right. Consequently

```math
xy+ba\gt 1/3. \qquad (12)
```

The invariant on the current mean and outgoing absolute coefficient is

```math
x\gt-1/3,\qquad 2b\le1+x . \qquad (13)
```

It starts at $`(1,0)`$. If $`y\le-1/3`$, (11) gives $`a\le1+y`$. Hence

```math
xy+ba\le xy+(1+x)(1+y)/2
=1/3+(1+3x)(1+3y)/6\le1/3,
```

contradicting (12). Let $c$ be the next outgoing absolute coefficient, zero at the end. For $`y\ge1/3`$, $`c\le1-y\le(1+y)/2`$. For $`-1/3\lt y\lt1/3`$, suppose $`2a\le1-y`$. There are two cases.

* If $`x\le1/3`$, then $`xy+ba\le xy+(1+x)(1-y)/4\le1/3`$. The middle expression increases with $x$ and equals $`1/3`$ at $`x=1/3`$.
* If $`x\ge1/3`$, then $`xy+ba\le xy+(1-x)(1-y)/2\le1/3`$. This time the middle expression decreases with $x$.

Thus $`2a\gt1-y`$, and $`a+c\le1`$ gives $`2c\lt1+y`$. This proves (13) at the next vertex. In particular the last mean cannot be $-1$.

Equivalently, along any such path the retained pairs link **some** port of the first vertex to **some** port of the last, using edges of the name graph over this path. Otherwise color the components meeting the first vertex positive and all others negative. The linking walk need not visit the original vertices in order. The proof uses only the fraction of tests on each edge.

## Recovering carving width

Let $`k=\mathrm{cw}(J)`$, $`l=2^\Delta`$ and $`K=32l^2(k+1)`$. We show

```math
\mathrm{cw}(C)=O_\Delta(1+k). \qquad (14)
```

For any set $W$ of $`s\ge K`$ original vertices give each of their port leaves weight one in an optimal binary carving tree of $J$, all other leaves weight zero. Total weight is at most $ls$. Partition the tree into connected pieces of weight at most $`s/(4l)`$, using at most $`16l^2`$ tree cuts. To see this, process from leaves to root, detaching each remaining subtree upon reaching weight $`h=\lfloor s/(8l)\rfloor`$. A detached piece has weight at most $`2h`$, since each remaining child has weight below $h$. The root remnant can be kept as one piece. The cut count is at most $`ls/h\le16l^2`$.

At most $`16l^2 k`$ retained pairs join different pieces. Mark the original vertices of both ports of each such pair, at most $`32l^2 k`$ vertices. In a connected component of $C$ after deleting marked vertices, take any reference vertex. Its ports occupy at most $l$ pieces. Every other vertex of that component has a port in one of those pieces. Indeed color exactly these pieces positive and follow any simple path in the component from the reference. No retained pair on the path can cross pieces, so the path claim applies. Thus this component contains at most $`l\cdot s/(4l)=s/4`$ members of $W$.

Combine whole components and individual marked vertices until at least $`s/3`$ members of $W$ have been taken. There are at most $`s/3+s/4`$ of them on that side. Every crossing edge touches a marked vertex. The cut costs at most $`\Delta K`$. The [boundary recursion](names.md#turning-the-cuts-into-a-single-tree) with $`\rho=1/3`$ now gives (14). Together with (6) this proves the first assertion, without assuming that true splices retain occupancy.

## Approaching two thirds from below

Start from the bounded-degree two-path union on $r$ vertices with carving width at least $`r/20`$ in [the graph construction](counterexample.md#the-graph). Call its vertices anchors. Replace each edge $uv$ by a three-edge path $`u,i,j,v`$ with private interior vertices. Attach $b$ private leaves to **each** of $i,j$. The new graph $L$ has maximum degree at most $`\max(4,b+2)`$ and $`m\le(5+4b)r`$. The original edges route along edge-disjoint paths. Restricting any carving tree to the anchors therefore gives $`\mathrm{cw}(L)\ge r/20`$.

Give each port a color named by one anchor. An anchor port has its own color. Leaves at $i$ have color $u$ and leaves at $j$ have color $v$. At each of $i,j$ use the following rule on the individual port word.

1. Take a set of $`\lfloor2^b/3\rfloor`$ assignments to the leaf bits and put $`p=\lfloor2^b/3\rfloor/2^b`$.
2. If the report on $ij$ is one, or the leaf bits belong to that set, use the nearer anchor's color. Otherwise use the other anchor's color.

Prescribe exactly the inconsistent opposite-endpoint pairs of equal color. On an outer path edge or a leaf edge the endpoint with constant color matches with probability $`(1+p)/2`$ under a uniform inconsistent pair. Each port marginal is uniform. On the central edge exactly one endpoint reports one, choosing its nearer anchor. The endpoint reporting zero matches this choice exactly when its leaf assignment is outside the set. Thus these densities are

```math
(1+p)/2,\qquad 1-p. \qquad (15)
```

Both tend to $`2/3`$. Choose $b$ once for the required $`\eta`$. Every component of the graph of retained port names is inside one color. That color can occur only at its anchor and in the at most four incident paths with their leaves, hence on a bounded number of port names for fixed $b$. Join trees for the components to obtain bounded carving width of $J$. Apply [(10)](names.md#attaining-the-dependence-on-the-graph-of-names) with the actual three-input seed and the singleton marker. It realizes these precise error pairs on the full bank. The colors do not require any additional input or truth-table advice beyond the priced list of pairs.

## Verification of the threshold

[Density.lean](Density.lean) uses a common integer denominator for all means and absolute coefficients, possible since they are dyadic. It proves initialization, preservation of (13) from the relevant inequalities in (11)–(12), and impossibility of the negative constant endpoint. The extraction of local moments, the decomposition into tree pieces and the counterexample family are by hand.

[density.py](density.py) exhausts attainable triples of mean, absolute incoming coefficient and absolute outgoing coefficient at degrees two through six by grouping incident words into the four cells of the two bits. Each cell independently takes every possible sign sum. At degree six there are 4,777 triples, 308 distinct source states satisfying (13) and 92,011 transitions satisfying the strict test (12) from those states. All preserve (13).

The same audit replaces the edges of a four-clique by the indicated paths. It enumerates the port words and counts all opposite pairs by report and color. Some exact densities are below.

| Leaves per interior vertex | Port names | Outer and leaf edges | Central edges |
|---:|---:|---:|---:|
| 1 | 152 | $`1/2`$ | $1$ |
| 2 | 272 | $`5/8`$ | $`3/4`$ |
| 4 | 896 | $`21/32`$ | $`11/16`$ |
| 6 | 3,248 | $`85/128`$ | $`43/64`$ |
| 8 | 12,512 | $`341/512`$ | $`171/256`$ |
| 10 | 49,424 | $`1365/2048`$ | $`683/1024`$ |

The finite counts check the local densities. The proof uses the growing two-path graphs for the unbounded widths.
