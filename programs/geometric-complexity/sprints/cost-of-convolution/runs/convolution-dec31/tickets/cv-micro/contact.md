# What a linear microsupport test sees at a tie

**MICRO · author argument for [faces](../../../../../../OBLIGATIONS.md).** At a maximizing price, the linear local cohomology test on the source of the difference map selects the **closed** positive maximizing face and the **relative interior** of the negative maximizing face. This includes a shift by the latter face's dimension. After pushforward the test sees exactly the target face. Merely combining the two microsupports would give an excess set, sometimes strictly larger even at a nonzero covector.

This is a geometric necessity for one pair fixed over all signed real prices, with ties. There is no approximation, randomness or genericity assumption in the calculation. The sheaf calculation uses bounded lifts. The last section explains which statements apply to arbitrary fibers at the original inequality cost.

## Conventions and inputs

Let $A,B$ be nonempty compact real polytopes, $U,W$ affine maps to $V$, a finite dimensional real vector space, and $`f(a,b)=U(a)-W(b)`$. Set $`R=U(A)`$, $`Q=W(B)`$, $`d=\dim B`$. For a polytope $P$ use $`P^\circ=\mathrm{relint}(P)`$, $`h_P(u)=\max_{x\in P}u(x)`$, $`P^u=\{x\in P:u(x)=h_P(u)\}`$. Write $`A_u=U^{-1}(R^u)\cap A`$, $`B_u=W^{-1}(Q^u)\cap B`$, $`d_u=\dim B_u`$. On the source take

```math
 \mathcal K=k_A\boxtimes k_{B^\circ}[d].
```

Use a field $k$ of characteristic zero, bounded real constructible complexes, extension by zero for locally closed sets, and the cohomological shift, so $`k[d]`$ has cohomology in degree $-d$. Choose orientations when identifying orientation lines with $k$. Affine translations preserve the base points in the formulas. Only linear parts enter cotangent pullbacks.

* [Kashiwara and Schapira, *Piecewise linear sheaves*, v3, 2 June 2019, pp. 5–7](https://arxiv.org/pdf/1805.00349v3#page=7), [IMRN 2021](https://doi.org/10.1093/imrn/rnz145). Theorem 2.5 characterizes the PL objects among bounded real constructible complexes by closed conic PL Lagrangian microsupport, equivalently containment in a closed conic PL isotropic set. Corollaries 2.6 and 2.7 give stability under linear direct images and convolution by addition with proper supports. Finite face stratifications here give PL inputs. These results supply neither a number of pieces nor persistence of a particular covector.
* [Guillermou, Kashiwara and Schapira, v4, 22 June 2011, Definition 1.1, Example 1.2 and Theorem 1.5](https://arxiv.org/pdf/1005.1517v4#page=5) give the local test, halfspace signs and proper direct image estimate. [Asano and Ike, v3, 4 August 2020, Proposition 2.6](https://arxiv.org/pdf/1712.06847v3#page=7) states the tensor estimate from Kashiwara and Schapira, *Sheaves on Manifolds*, Proposition 5.4.14. These are established inputs. We use ordinary Verdier duality, proper base change and composition for derived images with proper supports over locally compact polyhedral spaces. No classification of invertible sheaves is needed.

## The source test, before taking an image

First allow independent linear prices $`\lambda,\mu`$ on the two ambient spaces. Write $`A'=A^\lambda`$, $`B'=B^\mu`$, $`d'=\dim B'`$, and define deficits and the supporting test by

```math
 \alpha(a)=h_A(\lambda)-\lambda(a),\qquad
 \beta(b)=h_B(\mu)-\mu(b),\qquad
 S=\{\alpha\ge\beta\},\quad H=\{\alpha=\beta\}.
```

For the covector $`(-\lambda,+\mu)`$, take sections supported where $`\alpha-\beta\ge0`$, then restrict to its zero level. On $H$ there is an isomorphism

```math
 (R\Gamma_S\mathcal K)|_H
   \simeq (k_{A'}\boxtimes k_{(B')^\circ}[d'])|_H .                 \qquad (1)
```

Here $`R\Gamma_S`$ denotes the **sheaf** of derived sections with support. In particular, the right side has zero stalk at a point of the relative boundary of $B'$.

**Upper bound on the possible support.** For a closed polytope $P$ at $p$, the possible covectors are the negatives of the outward maximizing normals. For its relative interior they are the outward normals, based on the closure. To see the upper bounds, work first in the affine hull and intersect the facet halfspaces, all closed or all open. The halfspace signs follow from the local test convention above. At each common boundary point a vector toward a relative interior point pairs strictly with all active inward normals. No nontrivial positive combination of them vanishes. This verifies the nonopposition hypothesis of the tensor estimate at each intersection, including nonsimple corners. A closed embedding of the affine hull adds arbitrary annihilators of its direction space by the proper direct image bound. This also covers a point. The tensor estimate on the two separate coordinates applies because the pulled back covectors belong to complementary spaces. It gives

```math
 ((a,b),(-\lambda,\mu))\in SS(\mathcal K)
          \ \Longrightarrow\ (a,b)\in A'\times B'.                \qquad (2)
```

Consequently the left side of (1) vanishes off $`A'\times B'`$ on $H$ by the definition of microsupport.

**Lower calculation.** The closed inclusion $`A\times B'\subseteq S`$ induces a morphism from sections with this smaller support to sections with support in $S$. At a contact $`(a_0,b_0)\in A'\times B'`$ it induces an isomorphism on stalks. Indeed, take arbitrarily small products of convex open balls about the contact. Within $`A\times B`$ in these balls the two open complements are respectively

```math
 \{\beta>0\},\qquad \{\beta>\alpha\}.
```

Ordinary derived sections on either complement are computed by cohomology of the pair with its part on $`A\times\partial_{\rm rel}B`$, shifted by $d$. This follows from the open–closed triangle for the relative interior, using the closed inclusion of $`A\times B`$. All pairs here are locally contractible polyhedral pairs. In both complements, straight contraction of $a$ toward $`a_0`$ decreases $`\alpha`$ weakly and preserves that boundary part. Both pairs retract to the same pair over $`a_0`$. Thus restriction between the complements induces an isomorphism. The triangles for sections with support prove the stalk assertion.

It remains to identify the smaller support object. Write $`\mathbb D`$ for Verdier duality. On the negative space $`\mathbb D k_B\simeq k_{B^\circ}[d]`$. Indeed the dual stalks use compactly supported cohomology in small relative neighborhoods, that of an open ball in the interior and zero at the boundary by the local half-ball model. The orientation on the interior gives the indicated extension by zero. For the closed inclusion $i$ of $B'$,

```math
 R\Gamma_{B'}\mathbb D k_B
   =i_*i^!\mathbb D k_B
   \simeq i_*\mathbb D_{B'}(i^{-1}k_B)
   \simeq k_{(B')^\circ}[d'] .
```

Taking the exterior product with $`k_A`$ gives $`R\Gamma_{A\times B'}\mathcal K`$ by the product formula, also seen on product balls by contracting the first factor. On $H$ the part of $`A\times B'`$ that remains is $`A'\times B'`$. Restriction of the support morphism is now an isomorphism everywhere on $H$, proving (1).

At every point of $`A'\times (B')^\circ`$ this linear test has a nonzero stalk. Closedness of microsupport gives the reverse implication in (2) on **all** of $`A'\times B'`$. This explains the distinction between (1) and (2). The argument includes zero covectors and constant prices on either affine hull. In particular for the closed sheaf alone,

```math
 (z,-u)\in SS(k_P)\quad\Longleftrightarrow\quad z\in P^u.           \qquad (3)
```

The lower inclusion here also follows immediately since the closed testing halfspace at a maximizer contains the whole support.

## Through projection and convolution

Assume $`R=C+Q`$ with $C$ a nonempty polytope. Then $`Rf_!\mathcal K\simeq k_C`$. Here is a short justification of the object identity, extending the calculation in [the launch note, D](../../../../TRANSFER.md#d-separate-proposal-on-the-full-cohomology) at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. Proper pushforward of the closed factors gives $`k_R,k_Q`$ by the constant-to-fiber map on compact convex fibers. It commutes with Verdier duality. Thus the reflected open factor pushes to $`k_{-Q^\circ}[\dim Q]`$. Closed convolution gives $`k_R\simeq k_C\star k_Q`$ by the same fiber argument. In $`k_Q\star k_{-Q^\circ}[\dim Q]`$, for a nonzero displacement $t$, slice $`\{q\in Q^\circ:q+t\in Q\}`$ along $t$. Outside the direction space there are no points. Otherwise every nonempty slice is a bounded half-open interval with zero compactly supported cohomology. Composition of images with proper supports gives zero. At zero the normalized stalk is $k$, giving the point unit. Associativity finishes the claim. For the exact Euler formulation the sum hypothesis follows already by the same slice computation with Euler integration and convolution by $`I_Q`$, as in [A](../../../../TRANSFER.md#a-exact-cancellation).

Set $`\lambda=U_{\rm lin}^*u`$, $`\mu=W_{\rm lin}^*u`$. The covector above the target test $`(z,-u)`$ is $`(-\lambda,+\mu)`$. Now $`\alpha-\beta=h_C(u)-u(f(a,b))`$. Put $`H_u=\{z:u(z)=h_C(u)\}`$. Sections with closed support commute with the proper image here by the open–closed triangle and restriction to the open complement. Restricting to $`H_u`$ uses proper base change. Properness on support holds on the full compact closure $`A\times B`$. Thus (1) gives on $`H_u`$

```math
 R(f|_{f^{-1}H_u})_!
     (k_{A_u}\boxtimes k_{B_u^\circ}[d_u])
     \simeq k_{C^u}.                                                 \qquad (4)
```

The right side uses the closed testing halfspace containing $C$. Equivalently, $`R^u=C^u+Q^u`$ by addition of nonnegative deficits, so the same convex convolution identity applies directly to the exposed pair. At $`z\in C^u`$, for **every** $`b\in B_u^\circ`$ the entire nonempty positive fiber over $`z+W(b)`$ lies in $`A_u`$. The nonzero class in (4) integrates a closed convex fiber over this whole relative interior. It does not require picking one source point to carry the class.

In contrast, the direct image upper estimate obtained using (2) permits this set of base points at covector $-u$.

```math
 R^u+(-Q^u)=C^u+(Q^u-Q^u).                                         \qquad (5)
```

Its intersection with $C$ equals $`C^u`$ since it lies in $`H_u`$. It equals $`C^u`$ without intersection exactly when $`Q^u`$ is a point, by boundedness. For example take $`C=Q=[0,1]^2`$, $`R=[0,2]^2`$, identity lifts and $`u=(0,1)`$. At height one, (5) allows the interval $`[-1,2]`$, while (4) gives $`[0,1]`$. At horizontal coordinate $`3/2`$ the negative coordinate ranges over $`(0,1/2]`$ in (4), giving zero. These are eight displayed inequalities. For a single closed projection there is no such excess. Maximizers in the source are exactly the preimage of the maximizing image face, and (3) on each side gives equality of the based relations.

## What survives the cost model

The singularity at $`(z,-u)`$ requires a whole translated contact for every maximizing $`q\in Q^u`$, with the boundary included in microsupport. More precisely for $`z\in C`$, $`q\in Q`$,

```math
 z+q\in R^u\quad\Longleftrightarrow\quad
 z\in C^u\ \text{and}\ q\in Q^u.                                  \qquad (6)
```

This follows from the two nonnegative deficits. All maximizing preimages in the original two lifts are determined by their tight inequalities. Free equations and lineality are harmless for this statement. No proper direct image assertion on an unbounded fiber is needed. If desired for (1)–(4), one may quotient lift lineality inside its affine hull, choose one preimage per image vertex, then cap the sum of row slacks at a finite value covering those points. Every remaining nonzero recession direction increases that sum strictly, giving a bounded lift at one extra row per side. The quotient loses no image since both images are bounded. This is only real row accounting. All tests using (6) charge the original lifts without caps.

A hidden interval on the negative side adds two rows and raises $d$ and every $`d_u`$ by one. Its open interval contributes a compensating cohomological degree. A duplicate row changes neither face nor degree. A common added body adds its exposed face to each visible factor, enlarging (5) at its ties while preserving (4) and (6) for the resulting pair. The equality in (6) specifies the base points. It gives no distinct row per singularity.

**Verification.** Hand argument only. Prior exposure, timing and first adverse test were recorded before the brief. The finite checks in the [sprint controls](../../../../controls.py) at the revision above passed with 2,166 planar and 1,125 interval comparisons, and distinct chord counts through seven bits. They concern Euler signs and chords only. No Lean verification of sheaf theory or independent verdict is claimed. The references above are used at their cited preprint editions. I compared the [authors' PL text](https://webusers.imj-prg.fr/~pierre.schapira/ResPapers/PLshv.pdf#page=7), program evidence and public semantic search. Offline checks on 1 January 2027 UTC used arXiv 316 through 29 December, S2AG CS of 10 November 2026 with citing year at least 2020 and July 2026 Crossref links. For the three arXiv IDs and their journal DOIs (also `10.1215/00127094-1507367` and `10.4310/JSG.2020.v18.n3.a1`) the CS slice resolved no citation IDs. Crossref returned two, two and five preprint matches respectively. I did not reconcile all editions or audit corrections comprehensively. Priority remains open.
