# A gate bound for compatible representatives and a cost for splitting

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** Fix one finite acyclic circuit of additions and binary maxima, with $g$ physical maxima. Inputs are coordinate prices and zero. The first bound allows any fixed linear inputs. It holds at unrestricted depth with repeated slots and shared gates. There is no randomness in the circuit. The later grid is a counting device.

1. Any $L$ pairwise adjacent **actual vertices** of the output polytope require $`g\ge L-1`$. Adjacency can be witnessed at different prices and the edge lengths can be arbitrary.
2. For $`P=C_n+2Q`$ with unrestricted lattice $Q$, at most $`O(n(g+1)\sqrt{m+1})`$ words can each have at most $m$ distinct lines of internal slope change. The count is local to each word and uses physical output changes only. The sharper necessary condition (5) retains ranks and locations.

Consequently if $g$ is polynomial then all but $`o(2^n)`$ words separately require at least $`4^n/\mathrm{poly}(n)`$ different **internal even directions**. This is a condition on a hypothetical cheap graph. It does not give a superpolynomial gate lower bound. [The previous examples](loops.md) separate actual endpoints from abstract differences.

## 1. A clique of actual output vertices

Write $R$ for the output polytope. Addition is Minkowski sum and maximum is convex hull of a union. Take a set $X$ of pairwise adjacent vertices of $R$. For each $`v\in X`$ fix a generic price exposing it and trace one maximizing choice at each maximum and both inputs at every addition. Choices may differ between vertices. A wire $i$ reached at $v$ supplies a point $`f_i(v)`$ of its own polytope, with one value even at repeated uses. Let $`X_i`$ be the set of these vertices.

**Substitution at one occurrence.** Expand the fixed choices only for the proof. Replacing one occurrence of $`f_i(v)`$ by any point of its polytope gives another point of $R$. This follows up the path by membership in the same hull or sum. The substituted occurrence need not agree with another copy, since this is a polytope containment, with no claim of a simultaneously executable choice. Thus every price maximizing at $v$ also maximizes at the selected wire point.

For distinct $`v,w\in X_i`$ expose their edge. Both $`f_i(v)`$ and $`f_i(w)`$ maximize there. Substituting the second in the first occurrence produces a point on that same edge. Hence

```math
           f_i(w)-f_i(v)=\lambda_{vw}(w-v),\qquad 0\le\lambda_{vw}\le1.       \qquad (4)
```

A wire is either constant or injective on $`X_i`$. If two images agree, a third image can differ from them only by a vector parallel to both secants from that third vertex. No three distinct vertices are collinear. This handles all set sizes, classifying empty and singleton restrictions as constant.

**Counting shared gates.** Assume $`|X|\ge2`$ and retain the output, which is nonconstant. At each retained sum select just one child nonconstant on the parent's set. Such a child exists by the sum equation and is then nonconstant on its own set. Use this same selection at every visit. At each retained maximum keep both slots. Retain every nonconstant child so reached. At a slot leading to a constant child, stop. At most one label in the parent's set can select this slot because the parent is injective. A slot with no selecting label is harmless. An input is always constant.

Each label can be followed from the root using the selected sum arcs and its own maximum choices until it meets a terminal slot. The label stays in the reached set throughout. If there are $M$ retained maxima and $S$ retained sums, at least $`M+S-1`$ of the $`2M+S`$ outgoing slots must lead to other retained nodes, one incoming arc for each apart from the root. Thus $`|X|\le M+1\le g+1`$. This argument counts **physical nodes once**, even when the traversals merge. A simplex from a binary maximum tree attains equality.

In particular a simultaneous assignment on even a subset of the words, with actual adjacent endpoints on every pair of that subset, costs its cardinality minus one. The matching control passes this test. The three vertices of the perfect matching triangle of $K_4$ need two maxima. A product of these triangles has small cliques since an edge varies only one factor.

## 2. When internal changes are absent from a face

Use $`N=2^n`$, $`a_x=p(x)`$, $`C=C_n`$ as in [the loop calculation](loops.md) at `40d12e06629791bd3d170fb2f43b9eeea364ee46`. An internal line at $x$ is the unoriented direction of an edge of $P$ exposed where $x$ wins strictly on $C$. Let $`\mathcal D_x`$ be the set of these lines and $`m_x=|\mathcal D_x|`$. Every such edge is an even change coming from $2Q$. Neither the number of its copies nor any inactive comparison counts.

At a price $w$ exposing a set $T$ of words on $C$, say that $`x\in T`$ is unsplit there if exactly one vertex of the face $`F_P(w)`$ has word $x$. A vertex has a unique summand decomposition, by taking a price uniquely exposing it. Every word in $T$ has at least one vertex, by perturbing to select that word and then breaking remaining ties.

* If $x$ is split there, the face contains an edge internal at $x$. In the space of perturbations choosing $x$ strictly among $T$, take directions selecting two different such vertices of the face. The space is open and convex. A generic segment between the directions crosses one or more facets of the face's normal fan, avoiding cells of codimension two or greater. The crossed edges are edges of $P$, exposed after a sufficiently small perturbation with $x$ strict.
* Unsplit words in $T$ give pairwise adjacent vertices of $P$. For each pair perturb within the face toward a price exposing just the pair on $C$. Such a price exists by pair exposure. The resulting face of $P$ has both labels and no others. It has just two vertices, so is an edge.

Consequently at most $g+1$ words can be unsplit at one face. This conclusion uses only the given positive graph for $P$. Nothing is charged for a description of $Q$.

## 3. A grid of simultaneous price tests

Let $`B\ge1`$ be integral. Fix a vector $`a\in\{1,\ldots,B\}^n`$ and separate the cube into at most $`nB+1`$ levels $`a\cdot z=b`$. On each nonempty level take $`L(z)=a\cdot z-b`$ and the prices from the quadratic

```math
                        -L(z)^2+L(z)H(z)
```

where $H$ ranges over sufficiently small affine functions. Reduce squared bits to bits and discard constants. These prices expose exactly the level since every nonzero $L$ on the cube has absolute value at least one. Choose the coefficients of $H$ generically in this open set. If an edge is exposed in the resulting face, its direction annihilates the coefficient vector of $`L(z)H'(z)`$ for **every** affine $`H'`$. Otherwise even equality of its endpoints excludes all but a proper hyperplane of parameters. This is a finite avoidance argument. It applies to each level of the same graph.

For any $x$ on that level change coordinates to $`u_i=z_i`$ if $`x_i=0`$ and $`u_i=1-z_i`$ otherwise. This induces an invertible affine map on singles and pairs. Transport a line $`d\in\mathcal D_x`$ by its linear part, write $s$ for the resulting singles and $R$ for the symmetric matrix with these singles on the diagonal and the pair entries off diagonal. Define

```math
     A_x(d)=\begin{pmatrix}s^\top\\ R\end{pmatrix},\qquad
     r_x(d)=\mathrm{rank}_{\mathbb R} A_x(d),\qquad
     a'_i=(1-2x_i)a_i .
```

Any nonzero representative of the line works. Since $`L=a'\cdot u`$, the tests against $1$ and each $`u_i`$ say exactly $`A_x(d)a'=0`$.

**Rank at least two.** If all two-row minors vanish then for every $i,j$,

```math
 R_{ij}^2=s_i s_j,\qquad s_i R_{ij}=s_i s_j.
```

Every nonzero single forces its row to equal $`s^\top`$. Every zero single forces its row zero. Symmetry makes all nonzero singles equal. The direction must be a nonzero scalar multiple of $`p(y)`$ in the changed coordinates, for the indicator $y$ of the nonzero singles. This is the direction from $x$ to another word in the original display. A price annihilating it cannot select $x$ strictly. This is why counting changes on the outer walls themselves would invalidate the estimate.

For uniform $a$ in the grid, fixing the nonpivot coordinates of $`a'`$ leaves at most one choice of the $`r_x(d)`$ pivot coordinates. For any set of words $U$, count its unsplit members over the levels and bound each split event by the union of its possible lines. This proves

```math
 |U|\ \le\ (nB+1)(g+1)+
 \sum_{x\in U}\min\left\{1,\sum_{d\in\mathcal D_x}B^{-r_x(d)}\right\}.
                                                                    \qquad (5)
```

There is a stronger version **before the union bound**. For each fixed $a$, all but at most $`(nB+1)(g+1)`$ words must have a line of an actual internal edge in the respective exposed face, surviving the whole infinitesimal family of tests in the sense of the annihilator equation. At a generic parameter, the face is locally constant, so its exposed edges persist on a neighborhood in that family. No single edge is asserted to work for all parameters. For several simultaneous levels one can use a sum of negative squares and separate affine perturbations of their factors. For $t$ independent grid rows the first term becomes $`(nB+1)^t(g+1)`$ and the line weight becomes $`B^{-t r_x(d)}`$, since one edge has to pass all tests.

Take $`U=\{x:m_x\le m\}`$ and $`B=\max(1,\lceil\sqrt{2m}\rceil)`$ to obtain

```math
             |U|\le2(nB+1)(g+1).                                     \qquad (6)
```

For example, if $g$ is polynomial, take $`B=\lfloor N/(n^2(g+1))\rfloor`$ at sufficiently large lengths and $`m=\lfloor B^2/2\rfloor`$. At most $`2N/n+2(g+1)`$ words have at most $m$ lines. For a zonotope with $m$ generators the same $m$ bounds every $`m_x`$, so (6) with all words gives an exponential gate cost for polynomially many generators. This last restricted exclusion was already available by other arguments. The local conclusion (5) allows arbitrary refinements.

## 4. Why the numerical bound alone cannot finish the proof

Take $`n\ge4`$. Use only the pair prices in a star at label one. Call two of them $u,b$ and the remaining $`n-3`$ prices $`v_i`$. The following even term has linear cost, counting the final doubling and reusing multiples.

```math
             2\max\left(0,b+\sum_i\sum_{j=1}^7\max(j u,v_i)\right).
```

For each $`t_i\in\{0,\ldots,7\}`$ set $u=1$, $`v_i=t_i+1/2`$ and choose $b$ for equality. All comparison inputs below the last maximum have fixed strict order locally. The jump divided by two has $b$ coordinate one and $`v_i`$ coordinates $`t_i`$. Thus one gate gives $`8^{n-3}`$ lines. Large signed singles force **any** desired word strictly. Adding the term to any supplied graph preserves these internal lines, since along a generic part of a wall the other exposed face is a point or parallel segment and convex bends add.

These lines have rank two at every word. In original coordinates each has zero singles and pair matrix supported on a star, of rank two. The flipped singles remain zero and the pair block is conjugated by the diagonal signs, preserving rank. All annihilation tests fail on the positive grid, since the $b$ leaf forces the pivot coefficient $`a_1`$ to vanish. Hence the raw rank sum can exceed what (5) demands at every relevant scale while all these lines miss the locations. The varying-direction control from the brief has the same counting hazard. This example does not assert easy computation of $P$.

In the [second hypersimplex example](loops.md) the lines inside $x$ include all differences of two other words. A small perturbation from a triple makes $x$ strict and the two others tied for second. This accounts for the quadratic scale of possible directions. It does not evade the clique bound. The $N-1$ vertices over $x$ are pairwise adjacent by these very perturbations.

## Evidence and comparison

* The [Sidon-inside theorem A of Jukna](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) uses uniqueness of sums against the whole formal set and gives half the subset size. See also [the published Sidon work](https://doi.org/10.1137/16M1064738) and [Schnorr, Section 2](https://web.vu.lt/mif/s.jukna/tropical/schnorr.pdf#page=4) on separated monomials. A primitive lattice edge already forces pair-sum uniqueness by exposure. A nonprimitive edge can have two intermediate formal points summing to its endpoints, as for three copies of a simplex on the same inputs. The clique argument only needs collinearity after substitution. The invisible middle terms from the brief are permitted.
* At revision `c691460ccd4b460f8770211cf61912e67aab2ca0` compare [the earlier squared register](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md) and [its visible direction bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/consequences.md#a-necessary-number-of-projected-edge-directions). Those compare a projected target and a positive lift. Here all levels are used, no projected correlation copy is required, and the lines are internal at specified words. [The comparison on one wall](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) already forces many witnesses under a small lift premise. It counts points over an edge. The [order argument](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-transition/order.md) assumes local affinity of the intermediate readings for its exponential charge. Our clique lemma assumes adjacency at the output and positivity of the operations. Neither argument licenses the assumption of one simultaneous clique in every refinement.

The claims are author deductions with open priority and no independent verdict. No algorithmic transfer or compiler assumption is used.

**Checks.** [Clique.lean](Clique.lean) verifies the constant-or-injective alternative given the secant property, the terminal count given decreasing transitions and incoming arcs, and the implication from the two families of minors to the binary form. It leaves the construction of those data from the graph, the price geometry and the grid count to the proof above. The pinned Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for each theorem. [slices.py](slices.py) checks shared simplex examples on 3 through 20 vertices, 59,778 ternary matrices in dimensions three and four, signed grids in dimension three and 36,528 internal annihilations in the hypersimplex example.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue
python3 -B "$d/slices.py"
node graph/github_math.cjs "$d/slices.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Clique.lean"
)
```
