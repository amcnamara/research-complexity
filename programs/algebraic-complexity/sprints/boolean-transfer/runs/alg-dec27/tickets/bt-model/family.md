# Explicit addressed DNFs at every sufficiently large word length

The original four-clique family gives the depth-four bound on a sequence of word lengths. A balanced partition of **one collision term** fills the gaps without changing the coefficient count. There is also a simple cubic option using eight ports per cell. These are applications of the [checked estimate](https://github.com/amcnamara/research-complexity/blob/94cf36abc3a769dc627c79c87a39021da181020c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-two/review.md). That review excluded the explicit graph construction.

**Conclusion.** Under the spectral statement below, for every sufficiently large $K$ there is a polynomial-time printable tautological DNF on exactly $K$ occurring bits. At every actual shift $`2^{-b\sqrt K}\le\delta\le1`$ the required nonnegative arithmetic certificate has size $`2^{\Omega(\sqrt K)}`$ at ordinary depth at most four, with either output gate and unbounded fan-in. One can use $`b=1/105000`$ for the original family and $`b=1/9000`$ for the cubic option. The rates apply to formula leaves and to operation gates or wires with sharing. These constants are sufficient, with no optimality claim.

## What comes from the graph-conditional check

Take a nontrivial finite simple graph on $n$ vertices with $m$ edges, maximum degree $`\Delta\le D`$, edge connectivity at least three, and $`|\partial U|\ge h|U|`$ for $`|U|\le n/2`$, with $`hn\gt2\Delta`$. Use one odd vertex and all other charges zero. Define

```math
N=2^{\lceil\log_2(2m^2)\rceil},\qquad
\ell=\log_2 N,\qquad K_0=N+m\ell.
```

Use $N$ Boolean data bits and one $`\ell`$-bit address per edge. Use the following DNF from [DEPTH's pin](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md#model-and-the-family).

* For every unordered pair of roles and every location, one term fixes both addresses there.
* For every vertex and every injection of its incident roles into the data locations, one term per violating bit pattern fixes the indicated addresses and data.

Write $c(x)$ for the number of true terms. A collision suffices for truth. Without a collision every edge is counted at both ends, so at least one vertex violates its charge. Injective addresses and zero data give $c=1$, so no shift larger than one is possible. The target is nonzero even at unit shift. For instance, setting all addresses equal gives at least $`\binom m2`$ collision terms.

The exact formal polynomial has coefficient $`c(x)-\delta`$ on the monomial choosing the indicated literal variable from each pair, and zero on all other monomials. The reviewed implication for formulas with $S$ leaf occurrences at the specified depth is

```math
8S^2 \ge \frac{\delta}{n-\delta}\,2^{hn/6}\qquad(0\lt\delta\le1).
\qquad (1)
```

Only this estimate is used. It comes from a common restriction of every product in the formula to the same edge tensor and a separate estimate on that tensor. No girth or regularity assumption enters (1).

## The precise spectral input

**MGG · ESTABLISHED external theorem, no build replayed.** Use [Hoory, Linial and Wigderson, 2006, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65), specifically the maps in §8. For every integer $`t\ge3`$ use cells $`(x,y)\in(\mathbb Z/t\mathbb Z)^2`$. Order the four forward permutations as

```math
(x+2y,y),\quad (x,y+2x),\quad (x+2y+1,y),\quad (x,y+2x+1).
```

Include their **inverses** in the same order. Pair each forward port with the corresponding inverse port at its destination. Count all eight ports in the adjacency matrix $A$, including both ports of a loop. The precise premise needed is

```math
f\perp\mathbf 1\quad\Longrightarrow\quad
 f^{\mathsf T} A f\le(73/10) f^{\mathsf T} f .
```

The survey states $`5\sqrt2`$ and flags that the written calculation on pp. 507–508 gives the weaker constant. For a separate source of the sharper statement see [Karayel, *Expander Graphs*, AFP](https://isa-afp.org/entries/Expander_Graphs.html), [release of 26 October 2026](https://isa-afp.org/release/afp-Expander_Graphs-2026-10-26.tar.gz), file `Expander_Graphs_MGG.thy`, SHA-256 `c1ffd2637417927a9c4a214091f7f62aa2c735e8f4902ea2274e4bbca9a1963f`. The definitions `mgg_graph_step` and `mgg_graph` use these labeled moves. The locale `margulis_gaber_galil` assumes a positive modulus. Its `mgg_numerical_radius` bounds the normalized radius by `MGG_bound`, defined as $`5\sqrt2/8`$. This is a source and normalization check. The graph application and padding below are separate deductions.

Apply the premise to the indicator of a set $B$ minus its mean. Let $`b_0=\min(|B|,|B^c|)`$. Its squared norm is at least $`b_0/2`$. Its quadratic form for $8I-A$ counts crossing port pairs once each. Thus

```math
|\partial B|\ge (7/20)b_0 .
\qquad (2)
```

Loops have zero contribution. We can take $h=1/50$ in both applications.

## Original four-clique construction

First drop loops and merge parallel edges. This costs at most a factor eight in (2), since there are only eight ports at an endpoint. The resulting graph is simple, connected, and has expansion at least $`7/160`$. Replace each cell by a clique on four vertices. For every surviving edge join its two cliques completely. Then $`n=4t^2`$, $`D=35`$. Every nontrivial cut splitting a clique crosses at least three internal edges. Every other nontrivial cut crosses at least sixteen edges.

For a shore $U$ with $`u=|U|\le n/2`$, round to the cliques with at least two vertices in $U$. Let $B$ index them and $r$ count changed vertices. Then $`u\le4b_0+r`$ by comparing both sides with their rounded sizes. At least $r$ internal edges cross. Every simple base edge leaving $B$ supplies at least four crossing edges even before rounding. Thus

```math
|\partial U|\ge r+4(7/160)b_0\ge u/50 .
```

In particular $`t\ge30`$ suffices for $`hn\gt 2D`$. This checks the graph step in [the original construction](https://github.com/amcnamara/research-complexity/blob/c89e257aa0511b5294e99b12158df450b0cb0e93/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-depth/depth.md#base-estimate-and-conclusion) even with the weaker premise. Using $`5\sqrt2`$ recovers the stated expansion $`(8-5\sqrt2)/16`$ there.

## Cubic variant with the original multiplicities

In each cell put an eight-cycle in port order, first the four forward ports, then the inverse ports. Keep the matching of paired ports. Every vertex has two cycle neighbors and one mate. Intercell parallel edges now have distinct endpoints. Each loop becomes a chord between antipodes. Thus the graph is simple and cubic with $`n=8t^2`$, $`m=12t^2`$. The order matters. Placing a forward port next to its inverse at a fixed point would duplicate a cycle edge and leave a cut of size two around that pair.

**Connectivity.** Each row is connected because its two horizontal steps differ by one. The same holds for columns. After deleting any one cell, the unaffected rows and columns still cover all surviving cells and form a connected union. For a nonconstant two-coloring of the cells, at least two lines among rows and columns are split. Indeed, if only one row split then all columns would be constant and every row would split. The column case is symmetric. Every split line costs at least two crossing edges counted with multiplicity, since each generator on that line is a permutation and sends as much mass out of either color as into it. Hence cuts keeping cycles intact cost at least four.

Each split cycle costs at least two internal edges. For just one split cycle, it remains to consider a cut with zero crossing matching edges. The intact cells must all have the same color by connectivity after deleting the split cell. In that cell, the two ports of each forward and inverse pair either both lead outside, or are matched to one another. In both cases their colors agree. This makes the cycle a repeated nonconstant four-bit pattern, hence it cuts at least four times. All nontrivial cuts therefore cost at least three.

**Expansion.** Round each cycle to its majority, with a fixed tie rule. Let $B$ be the cells rounded in, let $p$ count split cycles, $r$ changed vertices, $q$ crossing matching edges before rounding, and $`c_0`$ after. Each edited vertex changes at most one matching edge. For $`u=|U|\le n/2`$ and $`a=|\partial U|`$,

```math
\begin{aligned}
r&\le4p,\qquad q+2p\le a,\\[0pt]
(7/20)b_0&\le c_0\le q+r\le a+2p\le2a,\\[0pt]
u&\le 8b_0+r\le (320/7+2)a\le50a .
\end{aligned}
```

Here $`t\ge7`$ suffices for $`hn\gt2D`$. The supervisor also obtained this rounding comparison with the sharper spectral input.

The replacement by cycles is classical [HLW §9.3, p. 510](https://doi.org/10.1090/S0273-0979-06-01126-8). A [local precursor](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/large-local-metric-splits.md#L31-L35) first simplified the graph and added torus edges before using variable cycles. [RobustWire.lean](https://github.com/amcnamara/research-complexity/blob/c073122b662e73dfc66055f73fb361423e84e4c1/lean/RobustWire.lean) used majority rounding with a different local graph. The role of the ordering here is to handle the original loops and certify the single split while keeping the exact quadratic order.

## All word lengths

For either construction $`K_0(t)\to\infty`$ since $`m\ge3n/2`$. We have $`2m^2\le N\lt4m^2`$ and $`\ell\le2m`$ since $`2m^2\le4^m`$. Consequently $`K_0(t)\lt6m^2`$. Given sufficiently large $K$, use the **largest** $`t\ge3`$ with $`K_0(t)\le K`$. This can be found in polynomial time by enumerating all candidates allowed by the lower bound on $m$. It tends to infinity with $K$. Monotonicity of the simplified edge count is unnecessary. The next side has order $`n'\le4n`$ and $`m'\le Dn'/2\le2Dn`$. Thus

```math
n\le\sqrt{K_0(t)}\le\sqrt K,\qquad
K\lt K_0(t+1)\lt6(m')^2\le24D^2 n^2\lt(5Dn)^2 .
\qquad (3)
```

Just knowing that good orders are unbounded would fail this test. With sides thinned to $`t_{j+1}=2^{t_j^4}`$, immediately below the next word length the last available $n$ would be only $`O(\sqrt{\log K})`$. An exponential lower estimate in that $n$ alone would no longer imply superpolynomial growth in $K$.

Let $`P=K-K_0(t)`$. Use an ordered binary tree with internal nodes numbered $1$ through $P$ in heap order, with children $2i$ and $2i+1$ at node $i$. The root is a leaf if $P=0$. Query a distinct fresh bit at each internal node. Each leaf gives the conjunction of tests along its path. Exactly one of these $P+1$ guards is true on each padding word $y$. Replace **one** collision term $T$ by its conjunction with each guard as separate terms. Every new bit occurs, the width increases by at most $`\lceil\log_2(P+1)\rceil`$, and

```math
c_{\mathrm{pad}}(x,y)=c(x),\qquad
H_{\mathrm{pad},\delta}
= H_{\mathrm{old},\delta}\prod_{j=1}^P (z_j^0+z_j^1).
```

Here $H$ is the shifted formal target and $`z_j^0,z_j^1`$ are distinct variables. Setting one variable to one and the other to zero in each new pair recovers the old target with the **same** shift, without increasing depth, fan-in or leaf count. The multiplication displayed above is a polynomial identity. The lower bound uses only the restriction direction.

Take $`b=h/(60D)`$. If $`2^{-b\sqrt K}\le\delta\le1`$, then (3) gives $`\delta\ge2^{-hn/12}`$. By (1),

```math
S\ge\frac{2^{hn/24}}{\sqrt{8n}}
\ge\frac{2^{h\sqrt K/(120D)}}{\sqrt{8\sqrt K}} .
```

A depth-four shared circuit with $W$ wires unfolds to at most $`\max(1,W)^4`$ leaves. With $g$ operation gates, after merging parallel sums, folding constants and excluding repeated nonconstant product inputs it unfolds to at most $`(g+2K+1)^4`$ leaves, as in the review. Either conversion preserves the rate.

## Printed length and verification

Let $`(N)_j=N(N-1)\cdots(N-j+1)`$. There are exactly

```math
M=\binom m2 N+\sum_v (N)_{\deg v}\,2^{\deg v-1}+P
```

terms. They are distinct since the incident role sets of different vertices are distinct in these simple graphs. Collision terms fix no data bits. Guards distinguish the replacements. The width is $`O(D\log K)`$. With signed binary literal indices and delimiters, the printed length $L$ is $`O(K^{D+1/2}(\log K)^2)`$ since $`m,n=O(\sqrt K)`$ and $`N\le K`$. Also $`L\ge K`$. The bound is superpolynomial even in $L$. For the cubic family it is at least $`2^{\Omega((L/(\log L)^2)^{1/7})}`$. No compressed input convention is required.

[family.py](family.py) implements both constructions, including the streaming term generator `dnf`. From this directory run `python3 -B family.py`. Checks cover every nontrivial cell cut up to complement for sides three and four, both graph constructions and every possible single split with constant exterior for sides three through fourteen, and the faulty adjacent pairing. The word lengths around the four-clique side 30 and cubic side 7 include a jump from 527,839 padding bits to none in the cubic case. All guard assignments through ten extra bits pass. A two-edge path tests the encoding only. On all 65,536 words with two extra bits the printed terms agree with a direct count, including collisions. Counts one, two and three occur 43,008, 8,192 and 14,336 times.

[Transfer.lean](Transfer.lean) uses `Std` under Lean 4.19.0. From `lean/` run `lean --trust=0 -t0 -DwarningAsError=true ../programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-model/Transfer.lean`. In namespace `ModelTransfer`, `port_cut` checks the local cycle inequalities without axioms. `round_cut`, `next_length` and `leaf_count` use `propext` and `Quot.sound`. `partition` checks the guard sum for arbitrary term weight and uses `propext`. These are the reported `#print axioms` dependencies. The graph hypotheses, construction of the guards, passage to coefficients, analytic estimates and circuit application are hand arguments. No external proof assistant build or independent verdict on these additions is asserted.
