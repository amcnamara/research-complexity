# A smaller exceptional set using sparse stable-set faces

The independent row switches can charge **one external pair per vertex** of a hard sparse graph. This strengthens the ordinary-lift case of [the compressed dimension bound](span.md). The correlation argument remains useful for removing shallow negative terms and for its matching comparison.

## Finite claim

Let $G$ be a simple graph on $r\ge2$ vertices, with degrees $`d_i`$, and put

```math
 \ell_i=\max(1,d_i-1),\qquad a=\sum_i\ell_i,\qquad h=s-2(r-1).
```

Use the same underlying row and exit data and notation as in [the statement](statement.md). Suppose $k\ge a+2r$. Keep the bits, the first $w$ designated products per bit individually and one sum of the others on $T$. Allow $w=0,1,2$. For $w=0$ use the enlarged normal bound $14$ as in [the one-scalar case](availability.md). In all cases the sum has coefficient four. Let $W$ sum the intersections of aligned maximizing direction spaces at those bounded integral normals. In any fixed $P+Q=R$ with $R$ lifted by $b$ inequalities,

```math
 b\lt\mathrm{xc}(\mathrm{STAB}(G))
 \quad\Longrightarrow\quad
 \dim Q\ge\dim W\ge\binom h2+h(m-1)-(r-1).
```

Here $\mathrm{STAB}(G)$ is the convex hull of stable-set indicators. The exceptional-row conclusion for disjoint contrasts also holds with $r$ in place of $q$. The proof concerns a fixed hull and its faces. No input-dependent change to the observation list is needed.

## One switch per vertex

Take any $r$ disjoint external pairs $`A_i,B_i`$ with prescribed exits to $`\alpha_i,\beta_i`$. Their port owners are excluded from active use, costing at most $2r$ labels. Give vertex $i$ a path of $`\ell_i`$ active labels in $T$, binding both ports of each path link by equality of the bits to their own exit flags. Paths have $`\ell_i+2`$ free ports, enough for the $`d_i`$ graph incidences and one gate. For $`\ell_i=1`$ there is just one copy with three free ports. Set each leftover port to its own exit. Take one private center row per graph edge, outside the active and external rows. This fits since $`3a\ge 2|E(G)|+r`$ and $s\ge9(a+2r)/2$.

For an ordered graph edge $ij$ permit the center to pair with one of the two assigned ports. Each port can use just this pair or its own exit. Forbid a center exit. Bind the first port to its copy bit and impose the implication from the second copy bit to its port flag. That is, for any own flag $y$ and its bit $x$, charge the following nonnegative penalties on binary configurations.

| Port | Penalty |
|---|---|
| Bound, including gates | $x+y-2xy$ |
| Implication, also used on leftover ports | $2x-2xy$ |

On allowed rows the first flag is $f$ and the other is $1-f$. Thus the sum for this edge is $`X_i+f-2X_i f+2X_j f`$, where $X$ is the vector of the equal path bits. This vanishes exactly at $`X_i+X_j\le1`$ and $`f=X_i`$. Each valid vector determines all center choices including when both endpoints vanish. This combines the [partial pin criterion](../local-classes/deletion.md) at `4077c1a1d75378371816397348ff9ea2666a2e4e` with the copy paths.

Bind the gate port of vertex $i$ and allow its own exit or its pair with $`A_i`$. At switch zero allow both external fallback exits and forbid the pair $`A_i B_i`$. At switch one forbid the fallback of $`A_i`$ and allow that pair and the fallback at $`B_i`$. The external triple is exactly

```math
 (\epsilon_i X_i,\ X_i-\epsilon_i X_i,\ 1-\epsilon_i X_i).
```

In particular the change occurs in the **linear column** of $`X_i`$, without needing a copy of its product with a root. All remaining rows have one fixed exit.

Pay two per permitted pair and one per permitted exit, subtracting the listed penalties. Their product coefficients are identical. Include the individual products with coefficient two when active and add twice the aggregate. Subtract one for each selected inactive bit outside $T$ and $2(3-w)+1$ inside $T$. As in [the paired proof](paired.md#permissions-and-scores), the latter includes enough to dominate inactive product rewards on all possible fallbacks. Every active copy has at least one bound port, by a link or its sole path's gate. Its bit price has magnitude at most five. Double the whole score. The maximum is $2s$, the coefficient of the aggregate is four and the magnitude bound is ten for $w=1,2$ or fourteen for $w=0$.

Each stable vector gives exactly one winning configuration. Every displayed coordinate is fixed or affine in that vector, since all active products equal their bits and all inactive products vanish. The aggregate is $`(3-w)\sum_i\ell_i X_i`$. Selecting the path bits gives the inverse, hence the face is an affine copy. Secondary scores and all tied classes pass by transposition as in [the paired comparison](paired.md#inverse-and-price-accounting). In particular integer prices have a unit or larger exposure gap. The row and copy wiring, sparse integer mask and inverse require $O(m\log(2m))$ indexed bits per placement. The dense mask takes $O(D)$ bits. The original full mixed pullback can have nonaffine products on nonadjacent inputs, so no inverse on that larger list is asserted. If $i,j$ are a nonedge, $`X_i X_j`$ already fails affinity on their four stable subpatterns.

The empty and singleton vectors prove full dimension $r$. All nonexternal columns stay fixed under toggling. Apply [the general column exchange and quotient argument](span.md#from-independent-columns-to-a-prohibited-lift) with $K=\mathrm{STAB}(G)$. This gives the finite claim with ordinary positive lifts, regardless of the cost and presentation of $Q$.

## Quantitative regimes

Take any fixed exponent $p$ and $`b\le m^p`$, with $m$ sufficiently large.

* **Published input.** There are absolute constants for which $`k\ge C_p\log(2m)\log\log(4m)`$ suffices for
  $`D-\dim W=O_p(m\log(2m)\log\log(4m))`$.
  Use [Göös, Jain and Watson, Theorem 1, p. 3](https://arxiv.org/pdf/1604.07062#page=3) and [§4.4](https://arxiv.org/pdf/1604.07062#page=10). Their independent-set graphs have bounded degree and extension complexity exponential in the vertex count divided by its logarithm. The constant $`C_p`$ only needs to be sufficiently large. All labels in the sum can be fixed in advance.
* **Conditional input S1.** [Pelleriti and Pokutta, v1, Theorem B.3(i)](https://arxiv.org/pdf/2612.35578v1#page=38) would give $`k\ge C'_p\log(2m)`$ and deficit $`O_p(m\log(2m))`$. Use their bounded-degree graph on a sufficiently large constant times $\log(2m)$ vertices. This relies on the December preprint, treated as an assumption as in [the program survey](../../../../../../SECOND-LOOK.md). No claim about its formalization is needed.

Here is the size choice for the published input to make explicit that a sparse sequence of graph orders does not cause a gap. For every integer $t\ge2$ there is a bounded-degree graph of $O(t\log t)$ edges with $2t+1$ terminals such that every partial pairing routes by edge-disjoint paths. Take a power of two $l$ in $[2t+1,4t+2]$. A permutation network on $l$ inputs and outputs takes $O(l\log l)$ vertices and edges of bounded degree. For completeness, pair adjacent inputs and adjacent outputs into switches. Between the two banks put two disjoint networks of half the order, joining one wire of each switch into each network. Any requested permutation gives a degree-two bipartite multigraph on the input and output switches. Alternate colors around its even cycles to route one wire of each color at every switch, and apply induction to the two permutations. A single switch suffices at order two. Subdivide wires if necessary to distinguish parallel edges and use separate degree-one terminals. Pair successive output terminals by fresh edges. Any input pairing can be sent to disjoint output pairs by a permutation, then joined there. Remove cycles from trails if needed.

This supplies the hypothesis of [Göös, Jain and Watson, Theorem 3 and Corollary 4](https://arxiv.org/pdf/1604.07062#page=8) at parameter $t$. Their §4 reductions give bounded-degree graphs on $r=O(t\log t)$ vertices with $\log\mathrm{xc}=\Omega(t)$, absorbing the logarithmic restriction loss there. Choose $t$ a sufficiently large constant times $\log(2m)$. Then $`a+2r=O_p(\log(2m)\log\log(4m))`$ and the ordinary price exceeds $b$. The finite bound loses at most $O(mr)$ dimensions from $D$. The same size calculation gives the conditional rate using S1. Both statements are existence bounds. No printing time for identifying a hard graph is assumed. Given a graph the faces have the explicit size above.

## Variant keeping rows and just the XOR sum

In [the sheared XOR chart](availability.md#how-the-primary-prices-differ), with all $m$ labels in the sum, take distinct groups at all external endpoints. Retain the same paths and singleton gates. All active ports must now be bound, using the same XOR price. The following replacement avoids charging the two kinds of graph port differently.

For each edge $ij$ take two private bridge rows, one for each port. As in [the complementary reader](availability.md#a-forced-product-in-the-matching-coordinates), a bridge must match the port or its own private output row. Thus the outputs at $i,j$ are available exactly at $`1-X_i,1-X_j`$. One center must match an available output. The first output has no fallback, the second has one non-own fallback. If the center indicators are $l,r'$ and the second fallback is $z$, the equations are

```math
 l=1-X_i,\qquad l+r'=1,\qquad r'+z=1-X_j.
```

They require $`X_i+X_j\le1`$ and give exactly $`l=1-X_i,r'=X_i,z=1-X_i-X_j`$. Give each leftover active port one private row that can match it or take a non-own fallback. This respects its binding for both bit values. All additional rows are outside active and external ports. Sufficient capacity is

```math
 m\ge a+2r,\qquad
 s\ge3a+2r+5|E(G)|+\sum_i(\ell_i+2-d_i-1).
```

Use the XOR primary price with **no** root bonus. All private and unused fallbacks are non-own. The grouping ensures at most one legal own flag per inactive label. Thus the proof of the inactive penalty still applies. The switched reader is now a path gate's own exit. Its flag equals $`X_i`$. The aggregate $`K=-3\sum_i\ell_i X_i`$ is independent of the word. Double the price for the same $-2$ pivot. The maximum is $6s$ and coefficients have magnitude at most fourteen. Use [the grouped count](availability.md#independent-switching-inverse-and-controls) with $r$ in place of $q$. Both displayed asymptotic deficits hold since $r=o(m)$ and the degrees are bounded. In this version the sum uses all $m$ labels, so the smaller active-set budget for the raw-bit version is not claimed here.

## Verification and boundary

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/sparse.py`. The [script](sparse.py) checks the pinned, switched and complemented local tables, then the raw-bit display on $7328$ routed configurations including a degree-five center, isolated vertices and two different external fallback lists. It verifies the affine columns at all switch words in those cases. The XOR variant's global wiring is a hand argument.

[Sparse.lean](Sparse.lean) checks the incidence, center and external gate equations. The first theorem needs no axioms, the other two use `propext`, `Classical.choice` and `Quot.sound` under the [same Lean invocation](paired.md#adverse-tests) with `Sparse.lean`. The external complexity lower bounds, full graph construction and simultaneous dimension argument remain outside these checks. The [linear-size common addition](span.md#a-linear-size-adverse-addition) still supplies all the required aligned spaces. There is no conclusion about unrestricted cancellation size.
