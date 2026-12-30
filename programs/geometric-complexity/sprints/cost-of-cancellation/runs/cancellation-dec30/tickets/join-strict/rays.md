# Charging a factor while both modes still win

**QUERY · [transfer](../../../../../../OBLIGATIONS.md) · candidate.** Starting revision `bd35f2206199c96d4af925470c20409b7a681876`. Let $J(P,B)$ be the convex hull of $(P,0,0)$ and $(0,B,1)$ for nonempty polytopes in separate spaces. Its support on all independent prices is

```math
h_J(u,v,t)=\max\{h_P(u),t+h_B(v)\}.
```

For ordinary matching on a square let $X$ be the hull of **all** matching indicators, including zero. For every nonempty $P$ and $`k\ge0`$,

```math
\begin{aligned}
S(J(P,X^k))&=S(P)+5k+1,\\[0pt]
G(J(P,X^k))&=G(P)+5k+1,\\[0pt]
C(J(P,X^k))&\ge C(P)+5k+1\qquad(C=S^+,G^+).
\end{aligned}                                                       \qquad (1)
```

The superscript on $X$ is a Cartesian power, with the zeroth power a point. In particular for $`P=X^\ell`$ **all four minima equal $`5(k+\ell)+1`$**, in dimension $`4(k+\ell)+1`$. The gain over dimension is additive across the two modes. Restricting to either mode separately and adding codimension would yield only the larger of the two gains.

## Graph model and the common input

Use [the strict model, equations (1)–(4)](../full-reading/strict.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`. One deterministic, entirely redesigned finite acyclic graph uses signed real affine gates and binary maxima, with all prices known, arbitrary depth, bypass, cancellation and reuse. For a graph $A$, count all physical maxima once in $G(A)$, and only those with unequal inputs at $w$ in $`s_A(w)`$. Either winner counts. Minimize the latter's **maximum over one price** to obtain $S$, and minimize physical count separately for $G$. For $`S^+,G^+`$ also minimize over all added polytopes $Q$ in the same space, computing $`h_{J+Q}`$ with one $Q$ fixed before the prices. A scalar difference equal to $`h_J`$ uses the ordinary costs. No extra term is supplied as a free oracle.

Finite uniform absolute error over the entire real space gives the same minima. Scale all prices along rays and divide by the positive scale. The gatewise limit deletes biases and gives the exact support. All strict signs in the limit occur simultaneously in the original graph at large enough scale. Tie claims for the graph concern this homogeneous limit. The target always retains its entire exposed face.

Here are the two facts used from the strict argument, with proofs for clarity. For any nonempty target $T$ and its face $F$ at price $a$, each strict test can be replaced by its winning wire in the directional graph at $a$. Keep every tied maximum on the two directional inputs. For a fixed direction $b$, induction gives each original wire at $`a+\epsilon b`$ as its value at $a$ plus $`\epsilon`$ times its directional value for all sufficiently small $`\epsilon\gt0`$. All strict signs persist and each new strict sign comes from a **different original index** tied at $a$. The derivative target is $`h_F`$, with $`h_{F_Q(a)}`$ added in the positive versions, by the finite list of vertices. Consequently the budget of this particular graph is at least

```math
s_A(a)+C(F), \qquad C\in\{S,G,S^+,G^+\},                           \qquad (2)
```

using the corresponding worst strict or physical budget and target convention. For strict costs take a direction maximizing the directional strict count. For physical costs the directional graph has at most $`G(A)-s_A(a)`$ slots. Iteration realizes all strict charges on one input by successively small steps, without expanding a shared wire.

One can always work in the affine hull. Restricting prices projects the added polytope, and an embedding back needs only linear maps and an output correction. In full dimension write each test in topological order as

```math
z_i(w)=u_i\cdot w+\sum_{j\lt i}a_{ij}(z_j(w))_+,\qquad x_+=\max(0,x).
```

This preserves the actual comparison differences. The raw rows $`u_i`$ span, since along a common kernel line the graph would be linear and a full-dimensional support has positive width even after addition. On any linear subspace $W$ the restricted rows therefore span its dual. Choose each row increasing the preceding restricted span. On any earlier sign branch its test has nonzero slope on $W$, since the earlier contributions lie in the preceding span. Avoiding a finite union of proper hyperplanes makes all $`\dim W`$ selected tests strict. Take $W$ to be the prices constant on $F$, where exposing exactly $F$ is a nonempty relatively open condition. Equation (2) gives

```math
 C(T)\ge\dim T-\dim F+C(F).                                        \qquad (3)
```

The residual cost in (2) or (3) always allows the **whole** exposed addition in the positive versions, including any dependence between modes. The join dimension is the sum of the two dimensions plus one by the independent directions on each side and the offset.

## Two strict tests on a tied facet

Suppose a factor $Y$ of dimension $`d\ge1`$ occurs in the second mode, so the target is $`J(P,Y\times B)`$. Choose any finite family of distinct facets of $Y$, and in coordinates of its affine hull choose outward prices $`v_i`$ for them. In the $d+1$ prices of $Y$ and the offset form the rays

```math
r_i=(v_i,-h_Y(v_i)).
```

Assume that **every nonzero linear form** on this space is strictly positive on two of these representatives or strictly negative on two. Only positive rescalings matter. Then for each of the four costs,

```math
 C(J(P,Y\times B))\ge d+1+C(J(P,B)).                                \qquad (4)
```

To prove this, restrict the comparison vector $z$ to those $d+1$ price variables, setting all other prices to zero. This vector is injective. Its entries recover every raw reading by subtracting earlier positive parts, and the restricted raw rows span. It is positively homogeneous. Its first nonzero raw row gives a comparison equal to a nonzero linear form on the restriction, all earlier tests being identically tied there.

Select two rays with the same strict sign there. If each had just one strict test, their comparison vectors would be positive multiples of the same coordinate vector with the same orientation. Injectivity and homogeneity would force the rays to coincide. Thus at **one** representative at least two tests are strict. No sum over the two samples is being charged.

At that input the two modes tie and expose exactly $`J(P,F_i\times B)`$, with $`F_i`$ the chosen facet of $Y$. Apply (2) at this price. Further expose one vertex of $`F_i`$ while retaining all of $P$ and $B$, using a price in its coordinates and compensating its support by the offset. This is a copy of $J(P,B)$ of codimension $d-1$ within the first face. Equation (3) gives $2+(d-1)=d+1$ additional tests, proving (4). The offset remains an independent input of the residual graph. The normal prices used in the proof describe **where** the computation is charged. Their construction costs the graph nothing. Swapping the modes is an invertible price change with a linear correction.

## Why cycles meet the hypothesis

Take ordinary matching on a cycle of length $`d\ge4`$, with edges indexed cyclically. Singletons and the empty matching give full dimension. The following $2d$ representatives expose distinct facets, in edge prices followed by the offset.

```math
 L_i=(-e_i,0),\qquad U_i=(e_i+e_{i+1},-1).
```

For $`L_i`$ take the empty matching and all other singletons. For $`U_i`$ take the two indicated singletons. Each other edge can be added to at least one of them, giving all remaining unit directions in the tight affine hull along with the difference of the two singletons. For a triangle the last step fails.

The rays span and $`L_i+L_{i+1}+U_i=(0,-1)`$ is constant. Suppose a nonzero form has at most one positive and at most one negative entry on the rays. A positive constant would require the same positive entry in every triple, impossible as each entry occurs at most twice. The same holds for a negative constant. With constant zero, nonvanishing and the triple sums force one entry of each sign and **identical** sets of triples containing them. Yet the $`U_i`$ each occur in a different singleton set, and the $`L_i`$ in distinct adjacent pairs. This proves the hypothesis.

More generally, in arbitrary simple matching graphs on the two sides let the total number of edges be $m$ and take $p$ cycles of length at least four in total, vertex-disjoint within each side. Expose just their edges by negative prices elsewhere, zero on the cycles and offset zero. The face is the join of the products of cycle polytopes, with any chords excluded. Apply (3), then (4) to each cycle, then the dimension bound for the segment joining the two remaining points. This yields at least $m+p+1$ even for $`S^+`$. One can likewise keep an arbitrary untreated first mode and charge a packing in the second.

## Sharpness and adverse cases

Apply (4) repeatedly for squares. The final pyramid $`J(P,\mathrm{point})`$ costs at least $C(P)+1$ by (3). For the ordinary upper bounds, feed any minimizing graph for $P$ and the independently priced squares to a final maximum after adding the offset. Each square value in cyclic prices is

```math
\max\{(w_1)_++(w_3)_+,(w_2)_++(w_4)_+\}.
```

This costs five maxima. Every matching lies in one of the opposite pairs. Within a winning pair zero edges are optional, and equal scores take the union, with the empty matching included only once. At a mode tie the two winning lists carry different mode labels. Thus at zero there are $`7^k+7^\ell`$ winning vertices. This is a scalar graph with no requirement to decode the list. For $`P=X^\ell`$, (4) applies symmetrically on both sides down to the final segment, and taking $Q$ to be a point meets the bound for both positive costs. For arbitrary $P$, simply joining a cheaper $`P+Q_P`$ to a second mode need not equal a common addition to the original join. Equation (1) states only the lower bound for that case.

For the two square products the direct graph uses $`O(k+\ell+1)`$ affine operations and wires with binary additions, constant-bit coefficients and maximum depth at most three counting only maxima. Balanced sums give logarithmic total depth. Integer inputs of $b$ bits require $`O(b+\log(k+\ell+2))`$ bits for intermediate values. The upper graph can be printed in time polynomial in the number of edges. The lower bounds allow arbitrary real data, without bit or uniformity restrictions.

* **Identified modes.** Setting the two price tuples equal when $`k=\ell`$ gives one sum plus $`(t)_+`$, of cost $5k+1$ by the product argument in [the earlier proof](../full-reading/strict.md) and [square cost](../full-reading/matching.md). The saving is unbounded. Prices in (1) must be independent.
* **Insufficient ray family.** For a cube take the usual opposite coordinate facets. The form reading the first price sees just one positive and one negative ray. The join of cubes already attains dimension by separate sums of positive parts and one final maximum, as in [the earlier example](../merged-fan/join.md) at the starting revision. A claim of a universal extra test per factor would fail there.

The proof yields an extra comparison per eligible factor. It does not equate general join costs to the sum of both optima. [Tiwary's free-join theorem, PDF pp. 34–37](https://kam.mff.cuni.cz/~tancer/Rynartice/hans_raj_tiwary.pdf#page=34) gives additivity for **ordinary extension complexity** by a slack-matrix argument. Physical signed comparisons have no such block-diagonal factorization supplied. The proof here uses strictness of the same comparison on rays and a derivative at one tied price.
