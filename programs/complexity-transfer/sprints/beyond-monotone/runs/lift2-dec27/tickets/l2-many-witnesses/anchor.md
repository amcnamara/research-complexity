# A binary test with the base chosen after the menu

**Claim.** Fix $`D\ge3`$ and $`\eta\gt0`$. Let $G$ be a simple graph of order $n$ with degree at most $D$, edge expansion at least $`\eta`$ and any odd charge. The actual inputs to $G$ are always one address bit and two table bits per edge. Either Alice or Bob may be the joint player. The following is an internal test of the full product of these inputs, using the [expander minor theorem](https://arxiv.org/pdf/1901.09349v2#page=3).

Take $`Q=2^{8192}`$ and a multiple $t$ of six with $`t\ge 516`$ and $`t\le c(D,\eta)n/\log_2 n`$, for sufficiently small fixed $`c(D,\eta)\gt0`$ and sufficiently large $n$. One may fix a joint input map from

```math
Y=[Q]^{3t/2}
```

and disjoint sets of potential defect locations $`L_u\subseteq V(G)`$ indexed by $t$ logical vertices $u$. This is done **before** choosing a nonempty set $`A\subseteq Y`$, a base $`a\in A`$, or nonnegative weights $`\mu(v)`$ on the physical vertices of $G$. Put $`\delta=\log_2(|Y|/|A|)`$.

After these choices there is a separate input map on an independent table domain and a distinguished logical vertex $z$ with the following properties.

1. On all pairs, defects occur only in the named sets and each such defect determines a true logical defect by its set label.
2. At the base $a$ the only defect is one fixed vertex of $`L_z`$, independent of the private tables. The total weight of $`L_z`$ is at most $`2\sum_v\mu(v)/t`$.
3. Any exact deterministic communication tree returning a logical defect for joint inputs from $A$ and all retained separate inputs has depth at least $`t-\delta`$. It suffices to return a logical vertex.

The two directions of the menu will use the **same** test. Choosing a preassigned charge vertex and only then arguing density would risk a set of words agreeing with the base on its whole star.

## One fixed binary realization

Use the [two cycles with a matching](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales) on $t$ vertices, with every shore of size between $t/3$ and $2t/3$ crossing more than $t/256$ edges. Call it $F$. A logical address word is $`y\in Y`$. The other player has entries $`x_{e,j}`$ for every edge and letter. The target logical defect vector is

```math
\mathbf 1_z+\partial_F (x_{e,y_e})_e.
\qquad (4)
```

Here and below all boundary sums are binary. Modify the [earlier path layout](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#layout) so **each** logical vertex can receive the singleton. For every incident triple of letters at $u$ create a path on four vertices, with one exterior link per site. The first three links have labels $(e,j)$ given by the corresponding edge and letter. The last has label $u$. For every label attach its links to the leaves of one fresh rooted binary tree, one per leaf. Call a tree for $u$ a unit tree. Make one further rooted top tree with $t$ leaves and link each to a different unit root. Let $o$ be its root.

This guest is simple and subcubic. With $`W=4tQ^3`$ path sites, data and unit trees together have $W$ leaves and fewer than $2W$ vertices. The top tree has fewer than $2t$ vertices. Hence order plus edge count is at most $13W$. By [Chuzhoy and Nimavat, v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/1901.09349v2#page=3), it is a minor of $G$ when $`52tQ^3\le\gamma n/\log_2 n`$, where $`\gamma`$ depends on $D$ and $`\min(\eta,1/2)`$. In each connected branch set join the at most three attachments by a tree, using their median as representative, or either attachment for degree two. Repeated attachments force their common point as median. This gives a subdivision. Let $`L_u`$ be the representatives of the first sites of all tuple paths at $u$.

Define two binary factors on the guest edges. Each factor is computed by one party alone.

* The **joint** player selects the tuple at each vertex given by $y$. Put one on all its path edges and exterior links and zero on those of unselected tuples. Inside each data tree with two selected links, put one along the path between their leaves. Other data edges are zero. Inside each unit tree take the path from its unique selected leaf to its root. Set every top edge and every link to the unit roots to one.
* The **separate** player puts $`x_{e,j}`$ on every edge and exterior link of data tree $(e,j)$. On the unit trees and their tuple links put one exactly for $z$. On top edges and root links take just the path from $o$ to the unit root of $z$. Within a tuple path, if the four exterior factors of this player are $`b_1,\dots,b_4`$, put $`\sum_{\ell\gt j} b_\ell`$ on path edge $j$ between sites $j$ and $j+1$.

Multiply the two factors edgewise. At data trees the selected path transmits the selected bit. The top path carries one from $o$ through the unit tree of $z$ to its selected tuple. Every other unit tree carries zero. On a selected tuple path the four exterior bits are summed at its first site by the suffix rule, with zero at each later site. Unselected tuple paths have zero products. Thus with singleton charge at $o$ the defects are exactly the selected first sites for the logical defects (4).

Repeat both factors along each subdivision path, using zero elsewhere. Realize the products by letting Alice's factor be the selector and Bob's factor the slope. For the actual fixed charge $`\sigma`$ of $G$ choose once an edge mask $p$ with $`\partial_G p=\sigma+\mathbf 1_o`$, possible by evenness on a connected graph. Bob uses tables $`(p_e,p_e+\text{his factor})`$. This works in both orientations. In OR Bob is joint, so even his mask is fixed before $z$ is chosen. In AND Alice is joint. All inputs are legal raw binary witnesses. Their sizes are those of $G$ and no new circuit wires are supplied for this restriction.

## Removing agreements cheaply

For $`\delta\ge t`$ the depth claim is vacuous. Choose a lightest $`L_z`$ and require the separate table entries at $`a_e`$ to be zero on every edge. This suffices for the other claims. Suppose $`\delta\lt t`$. Under uniform $y$ the probability of agreement with $a$ on at least $t/1024$ coordinates is at most

```math
2^{3t/2} Q^{-t/1024}=2^{-13t/2}.
```

Indeed each fixed set of that many or more coordinates costs at least this many equalities, and one can sum over all subsets. This probability is less than half the density of $A$. Among the remaining words of $A$ take one largest class with the **same exact set** $S$ of agreements. This class has at least $`Q^{3t/2}2^{-\delta-1-3t/2}`$ words and $`|S|\lt t/1024`$.

Delete the edges in $S$ from $F$. Some component $J$ has more than $2t/3$ vertices. Otherwise a component in the middle third or a union first reaching $t/3$ by adding smaller components would have had too few crossing edges in $F$. Write $`k=\lfloor |V(J)|/2\rfloor`$. Since $t$ is a multiple of six, a shore of size $k$ in $J$ was a middle-third shore in $F$. At least $t/512$ edges of $J$ still cross. Choose $`z\in V(J)`$ minimizing the weight of $`L_z`$. Its weight is at most $`3\sum_v\mu(v)/(2t)`$ by disjointness.

On every edge require $`x_{e,a_e}=0`$. Off $J$ set the whole table to zero, including the deleted edges. Keep all other entries independent. At $a$ this gives the claimed unique defect. Any logical defect anywhere on the retained domain belongs to $J$. Project the chosen class onto the $`m=|E(J)|`$ surviving edge coordinates and fix one extension for each projected word. There are at least

```math
Q^m 2^{-\delta-1-3t/2}
\qquad (5)
```

distinct projected words, all avoiding the frozen cell at every surviving edge. The separate player does not have to know which extension was used.

## Rank survives the row restriction

Apply the [small-shore rank argument](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/rank.md#rank-on-an-auxiliary-full-index-product) on $J$. Here $`|V(J)|`$ can be odd and only (5) rows are available. On these rows and the retained table columns use the real matrix

```math
M(y,x)=\sum_{\substack{U\subseteq V(J)\\[0pt]|U|\le k}}
 (-1)^{\mathbf 1_{z\in U}+\sum_{e\in E(J)\setminus\delta_J U} x_{e,y_e}} .
```

Every row has its own top character on the independent table bits. The empty shore contributes that character with coefficient one, and by connectivity every other shore omits a coordinate. No selected cell on these rows is frozen. Orthogonality gives row rank at least (5).

On a leaf rectangle with a common defect $w$, pair every shore missing $w$ of size below $k$ with its union with $`\{w\}`$. They have opposite signs throughout this rectangle by the defect. Remaining shores have size $k$ and miss $w$. Each term now needs only addresses off its cut, hence has rank at most $`Q^{m-t/512}`$ on the rectangle. The restricted rank is at most $`2^t Q^{m-t/512}`$. The leaves of a deterministic tree partition the matrix. Adding their zero-extended submatrices gives depth at least

```math
(t/512)\log_2 Q-t-\delta-1-3t/2\ \ge\ t-\delta.
```

This proves the claim. It invokes neither a lifting theorem for arbitrary rectangle DAGs nor a conjecture about binary search hardness. Partition is used only on the small communication tree built after splitting.
