# Compact supports and the boundary nerve

**Decision.** Section D of [TRANSFER.md](../../../../TRANSFER.md) at `7c990686a1fd97d7e9d01037c810354f34c901fd` holds. This is a hand audit by the COHOMOLOGY author, separate from the opening review of A–C. Its hypotheses include the sum equality itself. The calculation gives no new inequality lower bound.

The starting checkout was `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. Prior exposure before the first checkpoint was the addressed assignment and workflow, with no reading of D or the opening review. The first tests were a hidden interval versus a point, a half-open section and duplicate labels. The protected investigation covers D and crossing maps through the 04:34:31 UTC route review on 1 January 2027 unless decided, invalidated or blocked earlier.

## Exact statement

Take nonempty compact real polytopes $A,B,C$ and affine maps $U,W$ from the two lifts to the same Euclidean space. Let $`R=U(A)=C+Q`$, $`Q=W(B)`$, $`d=\dim B`$ and $`q=\dim Q`$, using affine dimensions throughout. Let $`f(a,b)=U(a)-W(b)`$, $`D_x=f^{-1}(x)\cap(A\times B)`$ and $`F_x=D_x\cap(A\times\mathrm{relint}(B))`$. Over the stated characteristic-zero field $k$, with orientation lines trivialized once, one has

```math
 Rf_! k_{A\times\mathrm{relint}(B)}\simeq k_C[-d].
```

In particular $`H_c^j(F_x;k)`$ is $k$ exactly for $`x\in C`$ and $`j=d`$, and is zero otherwise. This includes the boundary of $C$. No generic direction or restriction on ties enters. The argument works over a field of arbitrary characteristic.

## Proof with maps

Use extension by zero for locally closed supports. The spaces are locally compact Hausdorff, the maps continuous, and the bounded polyhedral supports have compact closure. We use the ordinary derived functors on these spaces. In particular, taking a stalk of a direct image with proper supports computes compactly supported cohomology of the fiber. We use composition, base change and the projection formula, hence also the product formula for exterior products by factoring a product map into two changes of one coordinate. The same rules identify the two associations of a triple convolution with direct image under three-term addition. See Schapira, [An Introduction to Sheaves on Grothendieck Topologies](https://webusers.imj-prg.fr/~pierre.schapira/LectNotes/SHV.pdf#page=94), 1 December 2026, (4.3.2), Theorems 4.4.3 and 4.5.4, and Section 5.1 on orientation. All complexes used here are bounded by finite-dimensional fiber calculations.

1. Factor $U$ on $A$ through $R$. The unit from the constant sheaf on $R$ to the derived ordinary direct image is an isomorphism. The map is proper and on each stalk the unit gives the constants on a nonempty compact convex fiber. Extension along the closed inclusion gives $`RU_!k_A\simeq k_R`$. The identical argument on the compact addition map gives $`k_C\star k_Q\simeq k_R`$.
2. Restrict $W$ to the affine hull of $B$. Its linear part has kernel $K$ in the direction space of this hull. Put $`h=\dim K=d-q`$. An affine splitting puts $`O=\mathrm{relint}(B)`$ in $`Y\times K`$ with $`Y=\mathrm{relint}(Q)`$. Projection is open and onto $Y$ on $O$. Indeed, from the image of any interior point extend a segment a little beyond the desired relative interior point, then lift by convex combination with positive weight on the interior point. Equal endpoints require no extension.
3. For the open inclusion $`j\colon O\to Y\times K`$ and projection $p$ use the single morphism

```math
 Rp_!j_! k_O\longrightarrow Rp_!k_{Y\times K}
 \simeq k_Y\otimes R\Gamma_c(K;k).
```

On every stalk this extends by zero from a nonempty open convex subset of $K$ into $K$. Both spaces have just one compactly supported class in degree $h$. The map identifies the classes by orientation, equivalently it is dual under manifold duality to restriction of constants. This includes $`h=0`$. A fixed orientation of $K$ gives $`k_Y[-h]`$. Compose with the locally closed inclusion of $Y$ by its proper-support functor. This specifies the open extension at the boundary and avoids inferring gluing from ranks. Reflect to get $`k_{-Y}[-h]`$ for the negative factor.

4. At displacement $t$ the stalk of $`k_Q\star k_{-Y}`$ is the compactly supported complex of $`\{v\in Y:v+t\in Q\}`$. At zero this is $`k[-q]`$ after choosing the orientation of the direction space of $Q$. For $t$ outside that space the fiber is empty. Otherwise, for nonzero $t$, project along $t$ to a complement. On a line meeting $Y$ write its closed chord as $`[\ell,r]`$ in coordinates where $t$ advances one. The section is $`(\ell,r-1]`$ if $`r-1\gt\ell`$ and empty otherwise. A half-open interval has zero compactly supported complex by the relative pair of a closed interval and its missing endpoint. Thus the intermediate proper-support image vanishes on every stalk and hence vanishes. Composition gives vanishing at $t$. If $`q=0`$ only the point case occurs.
5. For this convolution, restriction away from the origin is zero. The open-closed triangle therefore identifies it with the pushforward from the closed point of its stalk there. Combining the preceding isomorphisms gives

```math
 k_R\star k_{-Y}[-h]
 \simeq k_C\star k_{\{0\}}[-q-h]\simeq k_C[-d].
```

The shift is cohomological, so $`k[-d]`$ has its class in degree $d$. Choices of orientation change generators by units. Reflection changes the support and requires no further degree shift.

## Removed part

Write $`L_x=D_x\setminus F_x`$. A relative boundary point of $B$ makes some row tight that is not tight throughout. Otherwise a neighborhood in the affine hull is feasible by strictness of finitely many inequalities. Conversely each such equality excludes relative interior. Thus $`L_x`$ is a finite union of compact convex sets in the original product space. The pair is compact and triangulable and $`R\Gamma_c(F_x;k)`$ computes its relative cohomology.

For $`x\notin C`$ with $`D_x\ne\varnothing`$, restriction from $`D_x`$ to $`L_x`$ is an isomorphism in every degree. Since $`D_x`$ is nonempty convex, $`L_x`$ is nonempty and has zero reduced cohomology. Use [Bauer, Kerber, Roll and Rolle, v6, Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23) on the closed convex cover of **its union**. Drop empty sets and retain duplicates as distinct indices. All nonempty intersections are convex. The natural maps from the blowup to the union and to the nerve are homotopy equivalences. The resulting nerve is precisely $`N_x`$ in C of the note. This comparison needs no points chosen compatibly as in their separate Theorem 3.11. The cohomology calculation alone yields acyclicity.

If $`D_x=\varnothing`$ both parts and the nerve are empty. If $`d=0`$, the boundary is empty and $`D_x`$ exists exactly on $C$. For $`x\in C`$ every $b$ is available because $`x+Q\subseteq R`$. In positive dimension the nerve is the full boundary nerve, homotopy equivalent to $`S^{d-1}`$ by the same theorem on $`\partial B`$.

## Controls and attribution

Run `python3 -B programs/geometric-complexity/sprints/cost-of-convolution/controls.py` at the revision above. The published script passed 2,166 planar comparisons and 1,125 interval comparisons with hidden cubes. These are Euler tests. For a negative lift enlarged by an invisible interval, each open fiber gains a product with $`(0,1)`$, shifting its complex by $`[-1]`$. Duplicating an endpoint inequality enlarges a nerve vertex to an edge with the same link and preserves the union. A negative lift consisting of a point has no such endpoint labels.

For the published diamond at $`x=(3/2,3/2)`$ the larger square imposes $`v_1,v_2\le1/2`$ on the diamond. The surviving boundary has the negative-side arc and the isolated point $`(1/2,1/2)`$. Thus the relative pair has one class in degree one and raw Euler value $-1$. For the true sum, $`v_1+v_2\le0`$ removes the isolated point while keeping the arc. The relative complex vanishes. The bad pair violates the sum hypothesis.

* [Kashiwara and Schapira, Piecewise linear sheaves, v3, Corollary 2.7](https://arxiv.org/pdf/1805.00349v3#page=7) gives closure of PL sheaves under convolution. Their earlier [Persistent homology and microlocal sheaf theory, Section 2, (2.2)–(2.3)](https://arxiv.org/pdf/1705.00955#page=15) already treats the signed ball kernels.
* [Benchoufi v3, Theorem 4.8](https://arxiv.org/pdf/2604.23872v3#page=13) identifies the inverse of an **invertible** compactly supported real-constructible object by duality and reflection. [Theorem 5.3](https://arxiv.org/pdf/2604.23872v3#page=15) treats nonempty compact subanalytic sets. The introduction names real or complex coefficients. Section 2 specifies a characteristic-zero field. The direct proof here uses neither theorem. There is no preprint premise or priority claim.
* This is a structural check for bounded lifts. It does not apply properness to unbounded fibers. For the virtual model one can use the real slack cap argument of B on each side first, costing at most two extra rows in total. No inference about uniform descriptions or bit lengths is used. There is no Lean verification of the sheaf calculation.
