# The explicit sparse family fits in linear size

**Result for the sprint.** For every fixed factor $`\alpha\ge1`$, use the deterministic graphs in the **construction** part of Pelleriti and Pokutta, Theorem B.1 on p. 41. For each sufficiently large order $N$ the graph, one integral homology 3-sphere and its disjoint simple edge loops can be produced together in deterministic polynomial time. They have $`\Theta(N)`$ tetrahedra and $`\Theta(N)`$ marks, bounded vertex stars and bounded loop length. The bounds may depend on the fixed factor. All simultaneous connected five-sheet responses are exactly the sparse Boolean quadric vectors after an invertible change of coordinates. One face projects to the stable-set polytope.

The geometric argument below uses **only the layout** specified in that construction. It works even with arbitrary fixed local tables of the same dimensions and arbitrary cloud rotations of the stated form. The exponential formulation claim uses a separate external theorem. The quantifier on graphs matters since the construction uses more information than their maximum degree.

## The layout to preserve

Source S1 is [N. Pelleriti and S. Pokutta, *Exponential lower bounds for linear and semidefinite formulations and their approximations via bounded independence*, arXiv:2612.35578v1, 21 December 2026](https://arxiv.org/abs/2612.35578v1). The following gives the incidence details needed from [Appendix E, pp. 61–62](https://arxiv.org/pdf/2612.35578v1#page=61) and [Definition B.6 and proof of Theorem B.1, pp. 39–41](https://arxiv.org/pdf/2612.35578v1#page=39). Use $`k\ge4\alpha`$ a fixed integer. Denote their constant local parameter $n$ of Appendix E by $a$ to distinguish it from graph order.

1. Let $`R_t`$ be the constant-degree rotation graph **before** the final fixed number $j$ of squarings in Lemma E.1. Its vertex set $`X_t`$ has size $`g^t`$ with $`g\gt1`$ constant, starting from one vertex. Each vertex has $g$ children. The construction squares $`R_t`$, then performs one zig-zag product. Project a child to the parent indexing its cloud. The two cloud moves project to stays and the middle step projects to a two-step walk in $`R_t`$. Thus the parents of adjacent children are at distance at most two. Keep the port tables while tracing walks. For the auxiliary simple graphs alone, delete loops and merge parallel edges, which does not increase this distance.
2. On the final level $`X_i`$, a powered edge and all its port repetitions project to walks of length at most $`p=2^j`$ in the simple version of $`R_i`$. The source takes left and right copies of $`X_i`$, with $6ka$ ports at each vertex. Each row reads three variables at its left endpoint and three at its right endpoint. The sets of variables at all side-vertex pairs are separate. A block consists of $k$ ports at **one left vertex**, with $6a$ blocks per left vertex. Its assignment vertices thus number at most $`2^{6k}`$ per block. Project each such vertex to the left vertex of its block.
3. An edge of the conflict graph requires a disagreement on a shared variable. A shared left variable gives equal projections. A shared right variable gives a common right endpoint, hence a walk of length at most $2p$ between projections, going out on one row and back on the other. This accounts also for conflicts inside one block. The degree is bounded, for example by $`(6k)^2 2^{6k}`$ since each variable occurs in at most $6k$ rows. No list of pairwise paths in a spanning tree of the expander is used.
4. With $`A=6a\,2^{6k}`$ choose the largest $i$ with $`A g^i\le N`$ as on p. 41. The graph has at most $A$ assignment vertices per projection. Assign the isolated padding vertices round-robin to $`X_i`$. Since $`N\lt Ag|X_i|`$, every fiber has size at most $A+Ag$. These are genuine singleton bits. They are distinct from the **one extra parity cap** in the [routing construction](routing.md), which gets no mark.

## From that layout to disjoint edge loops

Take disjoint levels $`X_0,\ldots,X_i`$ with simple horizontal edges from the unpowered $`R_t`$. Add one more vertex for each of the $N$ graph vertices, including isolates, and put the conflict edges there. Join each new vertex to its projection and each nonroot cloud vertex to its parent. Those vertical edges alone form a spanning tree. Order the horizontal edges by increasing level, putting conflicts last.

A cloud edge closes a walk using two vertical edges and at most two earlier horizontal edges. A conflict edge closes a walk using two vertical edges and at most $2p$ earlier horizontal edges. Erasing returns gives the required paths. The resulting $H$ has

```math
s=N+\sum_{t=0}^{i}g^t\le N+\frac{g}{g-1}|X_i|=O(N),
\qquad L=\max(4,2+2p).
```

Its maximum degree is at most the maximum horizontal degree plus $1+g+A+Ag$. In particular neither the length nor the number of crossings through any one cylinder grows with the number of levels. The closing paths are taken in the actual earlier graph. Recursively expanding them down to the root would destroy the cost estimate. The [routing proof](routing.md) now applies with the conflict graph as $G$. Its local subdivisions and fillings are included in the linear bound.

For uniformity, choose the constants and finite tables of Appendix E once for the fixed $k$ by its finite constructions. The existence of the small tables used in the specified hard family is part of S1. The bounds are asymptotic and the constants in that source are very large. The level tables are computed recursively. To recover the required parent paths retain the two ports of each squared step, or search the bounded-radius balls for the stated short paths. Construct assignment vertices and conflicts by the local rule. Even testing every pair for a conflict is polynomial. There is no need to compute the shift of Lemma B.5, any hard weight vector, a cover, or an optimal stable set. The inputs for the family are the order in unary and the fixed construction choices. Literal lists use $`O(N\log(2N))`$ bits. The linear bound counts tetrahedra.

## Face and signed scores

For any graph to which the construction applies, write $`d_v,d_{vw}`$ for the normalized moved-sheet readings in [the claim](routing.md). Set

```math
x_v=d_v,\qquad z_{vw}=\frac{d_v+d_w-d_{vw}}2,\qquad
d_{vw}=x_v+x_w-2z_{vw}.
```

At a response $`z_{vw}=x_vx_w`$. Conversely every binary $x$ occurs. Hence the change identifies the response hull with the convex hull of these graph-restricted product vectors. Ordinary permutation traces give the same result by $`d=(5-\mathrm{tr})/4`$. These affine identifications preserve the full maximizing sets for every linear score, ties included.

The maximum of $`-\sum_{vw\in E(G)}z_{vw}`$ is zero, achieved for example by the padding-only active cover. Each summand before negation is nonnegative. A convex combination attains zero exactly if every positive-weight response in it has independent support. Thus the exposed face is precisely

```math
\{(x,0): x\in\mathrm{STAB}(G)\}.
```

This includes the edgeless case, allowing the whole hull as a face. Equations and affine projections cost no inequalities or semidefinite order in S1. An exact extension of the response hull therefore gives an exact extension of $`\mathrm{STAB}(G)`$ by imposing one equation and projecting to singles. The cut/quadric change is classical ([De Simone, 1990](https://doi.org/10.1016/0012-365X%2890%2990056-N)). The graph face is already in [PROBES.md](../../../../../../PROBES.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`.

**A direct transfer beyond the exact face.** For each binary weight set $`W\subseteq V(G)`$ use just the following signed score on the uncut response hull.

```math
f_W=\sum_{v\in W}x_v-\sum_{vw\in E(G)}z_{vw}
=\frac12\left(\sum_v(2\,\mathbf1_{v\in W}-\deg_G v)d_v+\sum_{vw\in E(G)}d_{vw}\right).
```

On support $U$ this is $`|U\cap W|-|E(G[U])|`$. Deleting one endpoint per induced edge leaves an independent subset of $U$ losing at most $`|E(G[U])|`$ weighted vertices. Therefore the maximum equals $`b_G(W)=\max_{I\text{ independent}}|I\cap W|`$, attained on an independent support. For $`W=\varnothing`$ the maximum is zero, so impose the literal upper bound zero. Doubling clears the denominator and all coefficients remain bounded in terms of the degree. When using traces retain the affine offset. Dropping an offset need not preserve an approximation ratio.

Suppose one LP or SDP region contains one fixed representative per response with exact score there for every $W$, and its affine score for $W$ is bounded above everywhere by $`\alpha\max f_W`$. Keep only the representatives for independent supports. On them the scores are exactly $`|I\cap W|`$. The common region with these points and objectives meets [S1, equation (B.1)](https://arxiv.org/pdf/2612.35578v1#page=38), even if the region has extra points. This transfer uses the specific signed penalties. The proof leaves approximate faces and rounded values at representatives untreated.

## Precise external implication

**EXTERNAL-PREPRINT S1.** Use Theorem B.1 with its deterministic construction on p. 41, including Lemma 5.3, Appendix E and Proposition B.8. For every fixed $`\alpha\ge1`$ this construction gives bounded-degree graphs at all sufficiently large orders $N$ for which every formulation in (B.1) has LP inequality count or real SDP order at least $`\exp(c_\alpha N)`$ for some $`c_\alpha\gt0`$. At factor one compare also Theorem B.3(i). A bare existence statement about some bounded-degree graph would not identify a graph with the layout used here. The authors label the bound Lean-verified except for running time. This ticket does not audit their proof or formalization.

**Conditional consequence.** With that premise the signed-score models above require $`\exp(\Omega_\alpha(N))`$ size. In particular the ordinary exact LP and SDP extension complexities of the response hull are exponential in the number of tetrahedra, and also in the number of marks, for the factor-one construction. A simplex on the $`2^N`$ responses gives the matching exponential scale. No such bound is inferred for differences of formulations, computational time, or arbitrary graph sequences. The topology and exact face statements do not depend on the formulation lower bound. This is an author derivation awaiting independent review.
