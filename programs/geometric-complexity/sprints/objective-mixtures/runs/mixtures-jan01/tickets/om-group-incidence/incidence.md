# Cheap incidence and expensive sign menus on the same three-mask blends

**GROUP · [slack](../../../../../../OBLIGATIONS.md) · author result, pending review.** The answer is **yes** for the entire [three-addition union (2)](blends.md) at every fixed stage count $L$ and all sufficiently large sizes. The pair from [the construction](blends.md#4-one-body-for-all-trials-and-all-choices) costs $`O_L(D\log D)`$. The same order pays for one outer lift and one indicator polytope for all the marked facets and all the selected points. An arbitrarily small common zonotope addition preserves this price and forces **every** sign menu in the sense of [SWITCH (1)](../om-switch-outer/menu.md) to cost $`2^{\Omega(r)}`$. This is a barrier to charging the sign menu in a lower bound on incidence.

The earlier evidence from this run is pinned at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Use the [direct prices and fixed-order scope](blends.md#1-price-and-scope). In particular $`r=\lfloor n/12\rfloor`$, $k=3r$, $`d=\binom k2`$, $`D=n(n+1)/2`$. A word with loss $`w^\top a_x`$ contributes $`-a_x`$. The known zero target wins on every mixture. Only the stated union is used for the positive control.

## 1. The single shift and the indicator lift

Write $`p,q`$ for the costs of the chosen lifts of $`P,Q`$. Keep **one** vertex of $Q$ maximizing at each required price and let $Z$ be this finite set of points. One may just use every vertex of $Q$. Every chosen point works against every mark, and every column is fixed after selection. The maximizing point may change with the price. Nothing requires an open winning region in the full simplex.

A facet $F$ of $P$ has inequality $`y_F^\top z\le b_F`$. Set $`S_{Fz}=b_F-y_F^\top z`$ and mark the facet when $`y_F^\top a_x\lt0`$ for some word. From [containment (1)](blends.md), for every point of $Q$ the slack at such a facet is at least $`-y_F^\top a_x\gt0`$. Take a witness at each mark and the minimum of these finitely many positive numbers. This gives **one** $`\eta\gt0`$ valid simultaneously even with unrelated choices of facet scalings. The empty marked set imposes no condition. By lift duality, with one possible nonnegative constant slot,

```math
            \mathrm{rank}_+\big((S_{Fz}-\eta m_F)_{F,z}\big)\le q+1,        \qquad (1)
```

where $`m_F`$ is the mark bit. Indeed these inequalities after shifting hold throughout $Q$, and preimages in its lift are fixed per point. This is the [facet-shrink argument](../../reports/2027-01-01-facet-shrink.md) on our selected list.

**Replacing values by supports.** For a positive matrix $A$ write $s(A)$ for the least nonnegative rank of $`A-\theta\mathbf1\mathbf1^\top`$ over strictly positive common shifts with nonnegative remainder. Use zero for no rows. For $A$ the marked rows of $S$, the minimum width in (1) over shifts lies in $`[s(A),s(A)+p]`$. Restrict to the marks for one inequality. For the other use the outer lift slacks for the unmarked rows, with no constant because its facet inequalities are tight.

For every mark take any supporting certificate in the outer lift. Its nonnegative multipliers $`u_F`$ and the inequality slacks $`v_z`$ of **one** chosen outer preimage per point satisfy $`A_{Fz}=u_F^\top v_z`$. Let $`I_F,J_z`$ be their positive supports with indicators $i,j$, respectively. Then $`M_{Fz}=i^\top j=|I_F\cap J_z|`$ is positive. As in [facet-shrink (3)–(4)](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone),

```math
                   |s(A)-s(M)|\le 2p .                                \qquad (2)
```

For example take a common $`t\gt0`$ small enough for $`i\ge tu`$ and $`j\ge tv`$ entrywise. Then

```math
          i^\top j-t^2u^\top v
                =(i-tu)^\top j+(tu)^\top(j-tv)
```

costs at most $2p$ nonnegative products on the whole table. Adding $`t^2`$ times a shifted factorization of $A$ subtracts a strictly positive constant from $M$. Interchanging the roles gives the other bound using a possibly different $t$. Finiteness ensures existence, with no quantitative assumption on gaps.

**One polytope.** Suppose $`M-\theta\mathbf1\mathbf1^\top=UV`$ with nonnegative factors of width $s(M)$. The image in $a$ of

```math
        0\le a\le1,\qquad h\ge0,\qquad
        \sum_{i\in I_F}a_i=\theta+(Uh)_F
                  \quad\text{for every marked }F                         \qquad (3)
```

contains every $`1_{J_z}`$ by using the corresponding column of $V$. It avoids all the prescribed coordinate faces at once, and costs $`2p+s(M)`$. Conversely any one such polytope has a strictly positive minimum of those sums by compactness and finiteness. Subtract that common number and apply duality with one possible constant to see $`s(M)\le\mathrm{xc}(\text{polytope})+1`$. The assertion with no marks uses the cube directly.

Thus the outer lift plus (3) costs at most $`5p+q+1`$. In fact the upper bound still works if one retains all of $Q$ and chooses any fixed outer preimages. Use a representative of each of the finitely many distinct supports $`J_z`$ before (2), so no uniform bound on an infinite collection of lift coordinates is needed. Only the forward bound uses this observation. The equivalences above use finite lists. An arbitrary intersection pattern without an outer body or a retained support witness cannot justify this charge.

## 2. The common addition

Put $`C=\binom r2`$. Use a bank of $2r$ labels, $`u=\lfloor r/2\rfloor`$, and any $u$-set $V$ in the bank. Let $`w_V^j`$ be the mean pair vector of bank masks with exactly $j$ hits in $V$. As in [dominance (6) and section 5](../../reports/2027-01-01-dominance.md#3-necessary-differences-at-actual-winning-columns) take

```math
 y_V=(4w_V^1-w_V^0)/3,\qquad
 \eta_1=\frac{4(r-1)}{3u(2r-u)},\qquad
 \eta_0=\frac{(r-1)(3r-8)}{3(2r-u)(2r-u-1)} .
```

Pairs within the bank with two, one and zero endpoints in $V$ respectively have entries $`0,\eta_1,\eta_0`$, by averaging their counts. All outside entries are zero. The entries sum to $C$. The mode $01$ word selecting $V$ loses zero on layer one and one on layer zero, so $`y_V^\top a_{01,V}=-1/3`$. These normals serve only as geometric certificates.

Use the same zonotope for every $V$,

```math
 U=[0,\mathbf1]+\sum_{i=1}^{d}\sum_{\eta\in\{0,\eta_1,\eta_0\}}
                   [0,e_i-\eta\mathbf1/C] .
```

Add $`\lambda U`$ to **both** $P$ and $Q$ for any $`\lambda\gt0`$. The product lifts add $`O(d)`$ inequalities and all support equalities on the union persist. Every word translation still fits by using the identical zonotope point in the outer sum. Thus section 1 applies afresh to all facets and vertices of the new pair, even if their incidences change. For the joint table fix one decomposition of each sum vertex, interpolate the old column if needed and add the zonotope's own deficit via its lift slacks. This also costs only $`O(d)`$.

For each $V$ the generators using $`\eta=(y_V)_i`$ are precisely the images of the basis under projection along $`\mathbf1`$ onto $`y_V^\perp`$. They span that hyperplane and their segments lie parallel to the exposed face. Hence the exposed face of the outer sum has dimension $d-1$. Each $`y_V`$ is a marked facet normal, with slack at least $1/3$ throughout the inner sum by the word above. This includes arbitrarily small common additions.

## 3. Why the sign menu is exponentially expensive

Here is the specialization of [dominance, sections 4–5](../../reports/2027-01-01-dominance.md#4-why-the-difference-costs-exponentially-much) needed for the same pair. Suppose a polyhedron of directions $H$ has a lift with $c$ inequalities, is nonnegative on every pure mask reading and contains, for every marked facet normal $y$, some point $v$ with $`y^\top v\lt0`$. Every pure mask is in the required union. Choose one such point per $`y_V`$, take its evaluations at all bank masks, and scale its column by the positive factor making its $`y_V`$ pairing $-1$. The scaled point need not belong to $H$. The nonnegative evaluation matrix has width at most $c+1$ by affine Farkas applied before scaling, fixing one lift per chosen point. No boundedness or common negative margin is required.

In column $V$ the means on layers of zero and one hits obey $`4m_1-m_0=-3`$. Divide by $`m_0\ge3`$ in that column. The new means are one and at most $1/4$. Every entry on either layer is at most $d$. Indeed restrictions of pair-linear functions to this layer form a space of dimension at most $d$. Its Euclidean projector has constant diagonal by permutations preserving $V$ acting transitively on the layer. Cauchy–Schwarz on a projected coordinate gives $`\max f^2\le d\,\mathrm{mean}(f^2)`$. For nonnegative $f$, cancel its maximum if positive to get $`\max f\le d\,\mathrm{mean}(f)`$. This bound applies to the normalized column and bounds each of its nonnegative factor contributions as well.

Write $`l=\lfloor r/4\rfloor`$. Take a core of $4l-1$ positions and disjoint private pads of sizes $r-l$ and $u-l$, fitting since $`r+u+2l-1\le2r`$. Under a uniform injection into the bank, append the respective pads to two $l$-sets of the core. For each nonnegative factor product $X$, the induced functions on core sets extend by zero off the size layer. Apply [Braun, Fiorini, Pokutta and Steurer, Lemma 4 (5), version 3](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $1/2$. After averaging over injections the conditional distribution is uniform on the desired bank layer by symmetry. The norm is needed only on the two layers. Thus

```math
             \tfrac12\mathbb E_0 X-\mathbb E_1 X
                     \le d\,2^{-l/(64\ln 2)+O(\log l)} .
```

The sum of the left sides is at least $1/4$, proving $`c+1\ge2^{\Omega(r)}`$. There was no use of support equality at the layer averages. The argument only uses the pure rows and the signs at the exposed normals. This explains why this exponential obstruction coexists with (3). It concerns the directional requirement on the new outer body. The fixed comparison body in SWITCH has separate hypotheses.

## 4. Comparison and limits

The fixed-scale calculation of [contacts (4)–(5)](../../reports/2027-01-01-contacts.md#3-why-the-free-scale-question-tests-the-original-price) also applies **on the union**. For either of our pairs let $`\tau\gt1`$, $`a=1/\tau`$ and $`P'=aQ+(1-a)P`$. Choose one decomposition $`z'=az+(1-a)p'`$ of each new vertex with $`z\in Q`$, $`p'\in P`$. Writing $`T_X(w,v)=h_X(w)-w^\top v`$, the equality of supports there gives

```math
                \tau T_{P'}(w,z')-T_Q(w,z)
                       =(\tau-1)T_P(w,p') .
```

The right side is paid by outer slacks with fixed preimages. The new outer lift costs at most $p+q$ and the word translations fit at scale $1-a$. This is a free-scale comparison without a unit domination assumption. Neither that identity nor the support pattern supplies the full-simplex hypothesis of the unrestricted comparison. In particular the pure masks in (2) do not imply equality of two support functions on all their convex combinations.

**What changed.** The [two-mask proof](../om-outer-blends/blend.md) and [flag controls](../om-outer/blocks.md) still leave three independent additions untreated. A fourth private probe, bounded-error [eight-level argument](levels.md) and the larger triple reserve give a single physical table for them. The [facet shift](../../reports/2027-01-01-facet-shrink.md) and common zonotope obstruction are prior results. Here the strengthened physical input makes both apply at once on the larger union. Retire a necessary sign-menu charge at this scale. A stronger lower test must constrain one common shifted table after arbitrary redesign, or use rows outside (2). The present reserve and level count have only been proved for three additions. The result leaves the full mixture price open.

**Checks.** [The replay and finite counts](blends.md#6-verification-boundary) include the local Lean and exact checks for the new input. The [same script](checks.py) also compares 600 pair entries for the bank means at $`r=4,5,6,8`$, the generator orthogonality identities and the signed word pairing. Its 36 margin checks use explicit nonnegative extra slacks. They do not enumerate facets. The lift equivalence on the selected list, the projection argument and the two-layer proof are by hand.

**Attribution and coverage.** The external cost uses [Goemans, Theorem 3, author copy](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with the [AKS size theorem](https://doi.org/10.1145/800061.808726) as stated there. The layer estimate above uses the exact conditional layers and absolute exponent of [Lemma 4 (5)](https://arxiv.org/pdf/1204.0957v3#page=10). [Hrubeš, Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) compares strict rank and subtraction of a positive rank-one matrix. It is context for $s(A)$, with (2) proved here directly.

I compared the program, local and public semantic indexes for shifted nonnegative rank, slack supports, order hulls and bounded patterns. I checked references and citing records under `10.1007/s10107-014-0757-1`, `10.1145/800061.808726`, `10.1007/s00037-020-00196-6`, `arXiv:1204.0957` and `10.1287/moor.2014.0694`. The partial S2AG CS snapshot is dated 2026-11-10 with citing years from 2020, Crossref to arXiv 2026-07, arXiv metadata version 316 with updates through 2026-12-29 and selected OpenAlex links dated 2026-12-30. The local history index was stale. Two broader abstract queries hit the local temporary-storage limit and were rerun as title queries. Several reference lists were empty. Unmatched editions, priority and independent review remain open.
