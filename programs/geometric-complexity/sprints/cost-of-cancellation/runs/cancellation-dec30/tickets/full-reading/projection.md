# Reserving work for a projected face

**QUERY · candidate extension of [strict comparisons](strict.md).** Select a linear projection of the target. Different fibers can leave different residual costs. Even a scalar answer pays a weighted sum bound, with weights exponential in those costs. A [six-price matching example](#a-square-with-a-star-at-one-vertex) attains the resulting integer bound. A [counting limit](#a-limit-on-iterating-these-bounds) applies to lower bounds built by iterating these tests.

## Weighted count

Let $P$ be a nonempty polytope and $`T=\pi P`$ its affine image. Choose coordinates so $T$ has full dimension $p$ and discard the known translation in scores. For a nonempty face $F$ of $T$ let $`P_F`$ be its full preimage **within** $P$. Use any one of $`B\in\{S,G,S^+,G^+\}`$ from [the graph model](strict.md) throughout. For any nonempty list of distinct $q$-dimensional faces of $T$, put $`L=\min_F B(P_F)`$. Then

```math
\sum_F 2^{B(P_F)}
\ \le\ 2^{B(P)}\binom{B(P)-L+q}{q}.                              \qquad (7)
```

In particular, for the projected vertices the binomial factor is one. All the preimage faces may belong to one polytope with no assumed product structure. The designer may change the whole graph or couple all prices in the summand for $`B=S^+`$ or $`G^+`$.

**Proof.** Fix a minimizing homogeneous graph $A$ for the selected budget. This graph computes $`h_P`$, or $`h_{P+Q}`$ for one chosen summand $Q$. On projected prices $u$ feed the graph $`\pi^\top u`$ using the linear part of $`\pi`$. On each previous comparison branch, the next test is a linear form in $u$. Consider all such forms over finitely many branches.

For each selected $F$, take $`u_F`$ exposing just $F$ and generic in the subspace of prices constant on $F$. That is, avoid the zeros of all the listed forms whose restrictions to this subspace are nonzero. The subspace has dimension $p-q$ and the exposing prices are relatively open in it. At this input let $`s_F`$ count strict tests. Equation (1) at $`\pi^\top u_F`$ leaves support of $`P_F`$ in arbitrary original directions, with an allowed added face of $Q$ in the $+$ versions. For $S$ and $`S^+`$ use a sufficiently small perturbation after choosing the direction to maximize the remaining strict count. For $G$ and $`G^+`$ delete the strict gates as in (1). In each case

```math
s_F+B(P_F)\le B(P).                                                 \qquad (8)
```

Encode the comparison record in topological order. Maintain the subspace of $u$ satisfying the tie equations seen so far, initially all of price space. A test vanishing identically on this subspace is reconstructed for free as a tie. Otherwise encode a strict sign or record a tie and intersect with this new kernel. At a tie use a fixed one of the equal inputs in subsequent substitutions. An encoded tie reduces dimension by one. Exactly $q$ ties are encoded.

Indeed, by genericity all tie equations vanish on the prices constant on $F$, so at most $q$ are encoded. Conversely, the final record holds on a relatively open set in the final subspace around $`u_F`$, since all the strict signs persist there. The target face is constant there. To see this, the graph is linear there and the target support, plus any added support, is a maximum of finitely many linear forms on these prices. A form attaining the maximum at a relative interior point agrees everywhere nearby, by nonnegativity of its affine slack. In the addition case use all pairs of vertices and project the maximizing pairs onto their first components. This fixes the exposed face of $T$ itself. All prices in the neighborhood must therefore be constant on $F$, giving the reverse dimension bound. This argument also distinguishes the records of different faces, since the whole set of prices realizing a fixed record is relatively open and convex in its final subspace.

The shortened words have $q$ encoded ties and $`s_F`$ signs. By (8) the tie positions form a subset of size $q$ in the first $B(P)-L+q$ positions. **For fixed tie positions the sign strings are prefix-free.** Replaying a shorter string determines every forced tie and every encoded tie, hence reaches the end of the same graph before an extension could consume any further sign. Identical strings would identify the same face. Padding all strings in this group to a common length in all possible ways thus gives $`\sum_F 2^{-s_F}\le1`$ within the group. Use (8) and sum over position sets to obtain (7). This reasoning charges the original comparison indices. The projected record is an analytic device, with no request to output a face or to run the graph again.

## A square with a star at one vertex

Fix $`t=2^k`$ for $`k\ge1`$. Glue **one leaf** of a star with $t$ edges to a vertex of a four-cycle. Edge $t$ is incident to the glued vertex. Give the square independent cyclic prices $`w_1,\ldots,w_4`$ so edges one and four meet edge $t$. Give star edge $i$ price $`ia+i^2 b`$ for $`1\le i\le t`$. Allow any matching, including empty. The scalar has only six real arguments $(a,b,w)$. Let $P$ be its support polytope, the image recording the two star coordinates and the four square indicators. The six dimensions are genuine by the empty word, singleton square edges and star edges one and two.

**Claim.** All four costs equal $k+6$ for this one scalar over all real prices. Arbitrary finite uniform absolute error is allowed. This is a projected matching polytope with nonbinary star coordinates.

Project to the star coordinates $`v_i=(i,i^2)`$ for $`0\le i\le t`$, where zero denotes no star edge. Price $(2i,-1)$ uniquely exposes $`v_i`$ since the loss at $j$ is $`(i-j)^2`$. The $t$ preimage faces with $`i\lt t`$ are copies of the ordinary square polytope. Their cost is five by [the cycle argument](matching.md). At $i=t$ the two remaining adjacent square edges give a triangle of cost two by dimension and two comparisons. Equation (7) gives

```math
2^{B(P)}\ge 32t+4\gt 2^{k+5}.
```

All $7t+3$ projected matching words are vertices, since each is a vertex in its own exposed preimage. Merely taking the ceiling of the binary log of that number gives at most $k+4$. The whole graph on **independently priced** edges would instead require at least $t+5$ comparisons by (5). Here the two star prices are supplied directly. It would be incorrect to charge the explicit edge-price list as additional input.

**Attainment.** Write $`H_l(a,b)=\max_{0\le i\lt l}(ia+i^2 b)`$ over integers $i$. Use the earlier [parabolic reflection](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, here with an even number of choices. At $l=2m$ put $c=2m-1$ and $`z=(a+cb)_+`$. Comparing $`i\lt m`$ with $c-i$ gives difference $(c-2i)(a+cb)$ in favor of the latter. Therefore

```math
H_1=0,\qquad H_{2m}(a,b)=cz+H_m(a-2z,b).
```

The ordinary reflection and logarithmic lift precedents are [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Reflecting or retaining each winner, with both allowed at equality, accounts for the entire tied set. Computing $`H_t`$ costs $k$ maxima. Set $`d=(ta+t^2 b-H_t)_+`$. The answer is

```math
H_t+d+h_{\mathrm{square}}(w_1-d,w_2,w_3,w_4-d).                     \qquad (9)
```

A square matching using edge one or four uses only one of them. It pays the subtraction once and admits just the regular star choices $`i\lt t`$. Otherwise it permits all choices, gaining $d$. Compare the exceptional score with $`H_t`$ to recover either or both types of winner when permitted. Thus (9) accounts for all ties, including all $7t+3$ choices at zero. No witness or label list is required from the scalar graph.

One additional maximum for $d$ and five for the square suffice. This is an acyclic graph with $O(k)$ affine operations and wires, maximum depth at most $k+3$ and coefficients of $O(k)$ bits. For integer inputs of $`b_0`$ bits each fold updates the first price either by keeping it or by sending it to $-a-2cb$ in current coordinates. The successive $c$ sum to less than $2t$, so intermediate first prices have magnitude $`O(t2^{b_0})`$ and offsets in total have magnitude $`O(t^2 2^{b_0})`$. Thus $`O(b_0+k)`$ bits suffice. The explicit graph underlying the matching has $t+4$ edges. The displayed scalar graph and its dyadic coefficients can be printed with polynomial cost in $k$. This logarithmic dependence on the star size does not give a superlinear lower bound in the size of an explicitly priced graph.

## A limit on iterating these bounds

Consider **forward** lower-bound deductions starting from dimension, the facet obstruction of [the matching argument](matching.md), the ordinary logarithmic face count or a weaker estimate, using the following operations.

* Pass a lower bound on an affine image back to its source.
* Charge codimension plus a lower bound on one face, or add lower bounds on independent product factors. In (2) use one physical-size estimate plus strict estimates on the other factors.
* Apply (7) to lower bounds on the preimages, using their minimum for $L$. Choose any image and any fixed dimension at each step. Maximize over such deductions.

These deductions alone cannot yield $`\omega(D\log D)`$ for **any** binary polytope in $D$ coordinates, even with adaptive choices of images. Here is an integer upper bound on what can be **certified this way**. It is not a graph construction or an upper bound on actual support complexity.

Let $`\phi(P)`$ count complete flags of nonempty faces from a vertex through $P$, one per dimension, including one flag for a point. Write

```math
W(P)=\dim P+\lfloor\log_2\phi(P)\rfloor .
```

A chain of faces extends to a complete flag. The flags of a proper face extend to at least as many flags of the parent. An image flag pulls back to a chain, and different image flags have incomparable preimages at some common image rank. Thus they extend to disjoint collections of parent flags. Product flags include all pairs of flags by advancing first in one factor and then in the other. These facts give monotonicity for projections, the codimension rule and superadditivity for products, including integer rounding. The dimension-plus-one seed for a facet obstruction is below $W$ since positive-dimensional polytopes have at least two flags. Each rank has at most $`\phi(P)`$ faces. For dimension $`d\ge1`$, the count of nonempty faces is in fact at most $`d\phi(P)+1`$, with the final one for $P$. In particular the ceiling of its logarithm is at most $W(P)$ for $`d\ge3`$ since $`d+1\le2^{d-1}`$. For a segment check three faces and two flags. A polygon with $v$ vertices has $2v+1$ nonempty faces and $2v$ flags, so the bound also holds there.

For (7) the preimages of distinct same-rank faces are incomparable. If they are proper, their flag extensions are disjoint. In particular

```math
\sum_F 2^{W(P_F)}
\le 2^{d-1}\sum_F\phi(P_F)
\le 2^{d-1}\phi(P)\le 2^{W(P)}.
```

If the whole image is used alone the deduction is tautological. Thus $W(P)$ passes (7) with room for the binomial factor, even when prior lower bounds for the children are replaced by their ceilings $`W(P_F)`$. This proves the assertion by induction on deductions. No reverse use of a product equality, gate incidence constraints across different probes, or external cost seed above $W$ is covered.

Finally a $d$-dimensional binary hull has $`\phi(P)\le d!(d+1)!`$. Project to $d$ independent original coordinates, preserving the face lattice. Triangulate using only the vertices, for instance by pulling the first vertex in a fixed order and coning the triangulated opposite facets, recursively using the same order on all faces. This restricts to a triangulation on every face. Each top simplex has volume at least $1/d!$ by its nonzero integer determinant. There are at most $d!$ inside the unit cube. Each face flag lifts to a simplex flag by successively extending the chosen simplex inside the next face's triangulation to a simplex of that face's dimension. Existence follows by purity, and the minimal original face containing each chosen simplex recovers that flag level. A top simplex has $(d+1)!$ flags. This proves the claimed bound, also trivial for a point. Arbitrary nonbinary intermediate projections cause no issue since only the initial hull needs this volume estimate. The next step beyond the ceiling needs information other than these forward rules, for example restrictions on what one fixed list of signed rows can realize in several fibers.
