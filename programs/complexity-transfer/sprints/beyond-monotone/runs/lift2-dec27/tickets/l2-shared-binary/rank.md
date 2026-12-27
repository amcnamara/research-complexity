# A tree lower bound inside a binary block

For each fixed degree bound $`D\ge3`$ and edge expansion $`\eta\gt0`$, every sufficiently large simple $n$-vertex graph $G$ with these bounds has the following property. For **any** singleton charge the full product relation with edge values $`x_e y_e`$ needs exact deterministic two-party depth

```math
\Omega_{D,\eta}(n/\log_2 n). \qquad (9)
```

It suffices to output a defective vertex, with a common output at each leaf. The bound carries over to two-address tables at **every** odd charge by the column substitution in [the AND test](witness.md#making-the-idle-comparisons-local). This proof needs the graph minor theorem below. It uses neither a proposed linear two-address theorem nor a lifting assertion for DAGs. Earlier work [already gives the stronger DAG consequence under additional inputs](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md). The purpose here is to isolate the much smaller premise needed to obstruct sharing.

## Rank on an auxiliary full Index product

Let $F$ be connected of even order $`t\ge 4`$, with $m$ edges and every half-size cut of size at least $b$. The public charge $`\tau`$ has odd sum. Alice selects one of $Q$ letters on every edge, Bob has a whole $Q$-bit table on every edge, and $z$ is the resulting word. On their full product consider the following real matrix. For $`S\subseteq V(F)`$ write $`\delta S`$ for the crossing edges and $`\tau(S)`$ for the sum on $S$.

```math
A(x,y)=\sum_{|S|\le t/2}
    (-1)^{\tau(S)+\sum_{e\in E(F)\setminus\delta S}z_e}.
\qquad (10)
```

The rank is $`Q^m`$. Indeed for each Alice word $x$ take the character of Bob's tables that uses exactly the cell indexed by $x$ on every edge. In row $x$ its Fourier coefficient is one from the empty shore. Every other permitted shore has nonempty cut by connectivity, so cannot contribute a character touching every edge. The full characters for the rows are distinct. Orthogonality under uniform independent table bits gives a right inverse up to normalization.

Consider any rectangle with a fixed defective vertex $w$. For each shore missing $w$ of size less than $t/2$, pair it with the shore obtained by inserting $w$. This toggles precisely the edges incident with $w$ in the exponent as well as adding $`\tau_w`$. The two terms therefore cancel pointwise on the rectangle. Only half-size shores missing $w$ remain. Each term has rank at most $`Q^{m-b}`$ since the row needs addresses only on edges outside the cut. Restriction cannot raise rank. Thus the rank on this rectangle is at most $`2^t Q^{m-b}`$.

The leaves of an exact deterministic tree **partition** all pairs into such rectangles. Extend each leaf submatrix by zeros and add. Rank subadditivity gives at least $`Q^b/2^t`$ leaves and depth at least

```math
b\log_2 Q-t. \qquad (11)
```

Overlap at a covering node would invalidate the addition step. We only apply (11) to an actual tree. The argument specializes the rank and algebraic-gap method of [Pitassi and Robere, STOC 2017, sections 4–5, especially Theorem 7 and Lemmas 8–9](https://www.cs.utoronto.ca/~toni/Papers/rp-stoc17.pdf#page=6). Here ordinary Index tables give the independent top characters directly, and the sum of small shores gives the cancellation without going through the formula or span-program reductions.

## Entering at an arbitrary singleton

We give the details to keep (9) uniform over a charge chosen **after** the host map. Use the [two cycles and matching](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales). For each multiple $t$ of six at least $512$ there is a simple cubic graph $L$ on $t$ vertices with two cycles of length $t/2$ and a perfect matching across them, and every half-size cut has more than $t/256$ crossing edges. For completeness, in a putative small cut there are at most $t/256$ cyclic transitions. There are at most $4N$ choices, where

```math
N=\sum_{j\le t/256}\binom tj
\le 256^{t/256}(1+1/256)^t\le 2^{5t/128}.
```

If the shore counts on the cycles differ by more than $t/256$, the matching alone precludes the cut. Otherwise the chosen count $a$ on the first cycle and its complement there are both at least $t/8$. Its uniform matched image has at least $`\binom{t/2}{a}\ge2^{t/8}`$ possibilities by choosing one member of each of $`\min(a,t/2-a)`$ disjoint pairs, taking complements as needed. At most $N$ images have small symmetric difference from the specified second subset. A union bound gives $`4N^2 2^{-t/8}\lt1`$. Deleting any one edge keeps the graph connected and leaves all half-size cuts at least $t/512$.

Take $`Q=2^{1024}`$, a constant. Make a tuple vertex for every possible incident letter triple at every vertex of $L$. For each edge $e$ and letter $j$ connect all tuples at its two endpoints with that entry by a tree with exactly those tuples as leaves and fresh cubic interiors. These trees have disjoint edges and can meet only at tuple vertices. The graph is simple and subcubic. There are $`T=tQ^3`$ tuple vertices and $3T$ leaf incidences. Each tree on $a$ leaves uses $a-2$ interiors and $2a-3$ edges, so vertices plus edges are at most $`10tQ^3`$.

By [Chuzhoy and Nimavat, Large Minors in Expanders, v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/1901.09349v2#page=3), every such guest fits in $G$ as a minor when $`10tQ^3\le \gamma n/\log_2 n`$, where $`\gamma\gt0`$ depends only on $`\min(\eta,1/2)`$ and $D$. Use the largest such multiple of six. It has order $`\Theta_{D,\eta}(n/\log_2 n)`$ eventually. In each branch set take a tree through the attachment points and their median, using any attachment if fewer than three. Repeated points force the common point as median when it occurs twice. The arms thus have disjoint interiors and can have length zero. The connecting edges and arms give a subdivision of the guest.

Now use the [first-contact argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#the-construction-with-one-residual-defect). From the given singleton $`z_0`$ in $G$ take a path to its first hit $p$ of the subdivision. It may have length zero. Put constant product one on this path. It uses no subdivision edge. Choose one tree $(e,j)$ containing $p$, including at a shared tuple. Let $F=L-e$ with singleton charge at one endpoint $u$ of $e$. Give the missing edge letter $j$ at both ends. A row of the Index game on $F$ now selects one tuple at every vertex of $L$.

* In tree $(e,j)$ Alice uses ones just on the path from $p$ to the selected tuple at $u$. Bob uses ones throughout that tree. This moves the singleton to that tuple, including the case of a zero-length path.
* For every edge of $F$ Alice uses ones exactly on the path joining the two selected endpoint tuples in the tree of its selected letter. Bob fills **each** tree for this edge with the corresponding cell. All unused edge products are zero.

Each edge of $G$ carries just one product of two bits from separate inputs. Interior path contributions cancel in pairs. The defective vertices are exactly the selected tuples of defective vertices of $F$. Every answer decodes by its fixed tuple label. Composing the local maps with a tree on $G$ gives a tree for $F$ at the same depth. By (11) this is at least $`(t/512)\cdot1024-t=t`$, proving (9).

The alphabet $Q$ governs only this internal lower-bound proof on a graph of order $`\Theta(n/\log n)`$. No $Q$-letter comparison of order proportional to $n$ is assumed. The maps under test have **two** addresses at input and output. This is also where the logarithm of the block order enters the final estimate.
