# Contact flags in one positive lift

**Setting for the author bounds.** Use [the continuous wall test (17)–(19)](../dense-mixtures/walls.md) at `663628d156324a360a8616f0441af114a80999f9`. Take one split into $t$ selectors and a complete bipartite payload with left and right sizes $p,q\ge2$, $m=p+q$, $n=t+m$ and $D=n(n+1)/2$. Take any bounded closed box of strictly positive, independently variable real weights with nonempty interior. It may shrink with $n$. For each selector split every edge between its ends independently in arbitrary nonnegative amounts. Only the common matrix $X$ of edge weights and the totals $b_i$ at the payload labels are observed.

Work with homogeneous prices in the linear space $U$ of triples $(\lambda,X,b)$ with $b_i(V)=\sum_e X_e$ at every selector, $V$ the payload set. The penalty is $P\lambda$ with $P$ above the largest total at unit scale, as in [the score](../dense-mixtures/variation.md). Let $K$ be the price cone. Besides $\lambda\ge0$ and scaled box bounds it is defined by

```math
 L_{i,S}(w)=b_i(S)-X(E(S))\ge0,\qquad
 \varnothing\ne S\subsetneq V .                                      \qquad (1)
```

Here $E(S)$ consists of internal edges. Indeed any assignment pays the internal edges and a nonnegative part of the crossing edges. Conversely, order the vertices by any linear objective on totals. Paying the later end attains every prefix lower bound. Summing the prefix bounds times consecutive gaps and using the fixed total proves the correct support in every direction. Separation gives sufficiency, with no choice required at ties. Both shores connected, allowing singletons, suffices for the facets as in the parent proof.

## Faces and projected directions

Use faces $F$ of $K$ meeting the positive scale and strict box bounds. Call these contacts, including $K$ itself. Set

```math
 V_F=\mathrm{span}\{L_{i,S}: L_{i,S}|_F=0\}\subseteq U^*,
 \qquad W_F=V_F^\perp=\mathrm{span}\,F\subseteq U .
```

The equality follows by taking a relative interior point and using strictness of all inactive inequalities. One class of contacts is obtained by ordering blocks at each selector, each block connected, paying the later block on crossings, with all internal payments still free. The prefix cuts force these crossing payments by (1), and the remaining degrees of freedom at fixed weights span the zero-sum space in each block. A spanning tree of the block supplies a basis of endpoint differences, with small changes possible in both directions at strict splits. Thus the codimension is the sum over selectors of the number of blocks minus one per selector. Ties from non-prefix subsets are retained. Splitting a block into two connected blocks increases codimension by one.

Let $T$ be any polytope in $`U^*`$ whose support bends on every open connected cut wall. By bending we mean a positive-dimensional optimal face. At generic prices of an open wall this face contains a segment parallel to its cut form. Exclude the finitely many vertex tie hyperplanes not containing the wall. At each remaining point every tying difference is parallel to the form. Taking a limit with the same pair of vertices proves existence of such a segment at **every** point in the closure of the wall. Hence the direction space of the optimal face at every point of $F$ contains $V_F$.

We also allow an unbounded projected polyhedron if support is finite and attained at the prices used and its optimal directions contain $V_F$ on each contact. This covers both of the following cases, without adding any box inequalities.

* A lift of the actual sum of the binary singles and pair products hull $C_n$ and an arbitrary nonempty polytope $Q$, projected onto prices in $U$ by restriction.
* A common nonnegative factorization of the table $P-w\cdot p(x)+h_Q(w)-w\cdot z$ at unit scale for every binary word and **all** $z\in Q$. Every column vector is fixed across rows. With $f(w)$ the row vector, use the outer lift with nonnegative variables $y$ and equations $w\cdot x'+f(w)^\top y=P+h_Q(w)$ for all tested unit prices. A finite basis of affine equations suffices. The column vectors give containment of $C_n+Q$, and the support is exact. Homogeneity gives the same exposed faces at positive scales.

In either case, at a tested price choose any winning translation $z$. The empty payload at a single selector and the payload $S$ at that selector both win when (1) is tight. Subtract the two **fixed** columns with this same $z$ to obtain the direction in $`U^*`$ up to sign. This uses containment and support equality, even if additional points also win. No negative lift budget is assumed.

## A simultaneous choice through a flag

Write a positive lift of $T$ in its own affine hull with translation space $E$, $b$ inequality normals $`a_1,\ldots,a_b\in E^*`$, and linear projection part $`\pi:E\to U^*`$. The scalar $b$ counts inequalities and is distinct from the totals $b_i$. The fibers can be unbounded. For a projected exposed face $f$ write $\widetilde f$ for the **whole** preimage in the lift and $I_f$ for the rows tight throughout $\widetilde f$.

Call $f$ a patch over $F$ if it is the optimal face on a relatively open subset of $F$. For generic prices of $F$ all exposed faces are patches. Indeed finitely many faces occur and those whose exposure regions in $F$ have lower dimension can be excluded by finitely many proper subspaces. For each patch,

```math
 \mathrm{dir}\,f=V_F,\qquad
 \{w\in U:\pi^*w\in\mathrm{span}(a_\ell:\ell\in I_f)\}=W_F.          \qquad (2)
```

For the reverse direction inclusion, differences in $f$ annihilate an open subset of $F$, hence its span. In the lift $`\mathrm{dir}\,\widetilde f`$ is exactly the common kernel of the tight rows, by strictness of the others at a relative interior point. Project and take annihilators. This proves (2) even when the projection has deficient rank. Optimal dual multipliers are supported on $I_f$. In fact at a price exposing exactly $f$ there exist multipliers positive on every row in $I_f$, since the pulled-back price is in the relative interior of the lifted normal cone generated by those rows. One can subtract a sufficiently small positive multiple of their sum and remain in the cone.

For **any** nested sequence $F_0\supset F_1\supset\cdots\supset F_s$ and any terminal patch $f_s$, choose patches with

```math
 f_0\subset f_1\subset\cdots\subset f_s,\qquad
 I_{f_0}\supset I_{f_1}\supset\cdots\supset I_{f_s}.                  \qquad (3)
```

Proceed backwards, approaching a price exposing the already chosen face by generic prices of the preceding contact. Along a subsequence one optimal face repeats, and optimality passes to the limit. The construction tolerates arbitrary subdivision. It need not work forward from a prescribed first patch.

For any patch $f$ over $F$ express a tangent price $u\in W_F$ by

```math
 \pi^*u=\sum_{\ell\in I_f} c_\ell(u)a_\ell .                         \qquad (4)
```

Signed coefficients are allowed. They can be obtained by interpolating actual dual multipliers on a spanning list of prices exposing $f$, including the supplied factor rows in the outer lift. No regularity of the factor functions is needed. If $G\subset F$, $g$ is **any** patch over $G$ and a new tight form $L\in V_G$ has $L(u)\ne0$, then some nonzero coefficient in (4) belongs to $I_f\setminus I_g$, by (2). This test does not even require $f\subset g$. Along a compatible flag the successive differences of tight sets are disjoint. This last fact allows a statement about physical rows rather than a count which silently charges the same row at every refinement.
