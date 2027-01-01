# A facet test for completing the physical body

**Supervisor · mixtures-jan01 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** Structural audit at `0e31204e9d32d161028aa29e6b99758e558603cc`. The [abstract witness](2027-01-01-exposed-list.md) controls all open-region winners using one cheap outer body. The remaining price has a finite description even when the outer body and the entire dictionary can change. **Shrink just the facets which some word translation can cross.** The minimum sum of outer lift size and the nonnegative rank after this shrink lies in $`[B,B+2]`$. The order of this price also has a test using only intersections of finite sets.

This applies only to [the direct common-winner mixtures](../../../MODEL.md). The equivalence below is independent of the external preprint. Its application to the proposed comparison body uses that input. It leaves the value of the minimum open.

## Definitions

For $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$ and $`d=\binom k2`$ use pair coordinates. A mixture $`\lambda`$ has pair frequencies $w$. Each word $x$ has a fixed vector $a_x$ with $`G_\lambda(x)=w^\top a_x`$. In these coordinates the physical translate by a word is $`-a_x`$. The zero word gives zero and the pair words include all unit vectors as losses. Every ambient point has a linear image giving its readings on all mixtures because pair frequencies determine mass and singles. Conversely take a linear section by negating the corresponding label-pair slots. Pure frequency vectors span the pair space by the [exchange calculation](../tickets/om-check-local/review.md#coordinates-and-the-two-small-layers). These maps preserve all support deficits on the test. No extra price rows are used.

Let $P$ be a full-dimensional polytope in pair space, with $`p=\mathrm{xc}(P)`$, and let $Z$ be the vertices winning on relatively open subsets of the mixture simplex. Then $Z$ is nonempty and supplies the support throughout. Distinct vertices give distinct readings, so strict winners on the complement of finitely many proper hyperplanes suffice by continuity. Also every compact convex subset of $P$ with the same mixture support contains $Z$. At a strict win it has to attain the unique point.

For each facet $F$ choose a defining inequality $`n_F^\top y\le b_F`$. Mark $F$ if **some** word has $`n_F^\top a_x\lt0`$. This concerns only the signs of the given word translations against the walls of $P$. Let $m_F$ be the mark bit. Require

```math
                S_{Fz}=b_F-n_F^\top z\gt0
                \quad\text{whenever }m_F=1,\ z\in Z.                     \qquad (1)
```

Call such a polytope admissible. A single zero on a marked row precludes this outer body at every common dilation, since at that point an outward word immediately leaves it. The [comparison body](2027-01-01-exposed-list.md#precise-result) is admissible by containment (1) there. The same containment and the unit word vectors imply full dimension.

Define
```math
 \rho(P)=\min_{\epsilon\gt0}
       \mathrm{rank}_+\big[(S_{Fz}-\epsilon m_F)_{F,z}\big],
 \qquad
 B\le\min_P\big(p+\rho(P)\big)\le B+2.                                  \qquad (2)
```

Use only nonnegative matrices in the minimum, and admissible polytopes with their chosen facet scalings. Any fixed finite choice of positive scalings per body works for these inequalities. Both directions allow arbitrarily small strictly positive margins. The numerical rank at zero cannot be substituted.

## From a shifted matrix to every physical column

Take a minimizing shift and a nonnegative factorization $`S-\epsilon m\mathbf1^\top=UV`$ of width $s$. Use the projected polyhedron

```math
    Q=\{y:\exists t\ge0,\quad
         (b_F-\epsilon m_F-n_F^\top y)_F=Ut\}.
```

Its cost is at most $s$. It contains $Z$ by the columns of $V$ and lies in $P$, so its image is bounded and it has exactly the same mixture support. Every point has slack at least $`\epsilon`$ at each marked facet. Choose one $`\gamma\ge1`$ so that $`-n_F^\top a_x\le\gamma\epsilon`$ for all marked facets and words. Finiteness suffices. Then

```math
              \gamma y-a_x\in\gamma P
              \qquad (y\in Q,\ \text{every }x).
```

Indeed at each unmarked facet the word moves weakly inward. At each marked facet the available scaled margin pays the outward movement.

Use $`\gamma Q`$ as negative body. Fix a lift preimage in $`\gamma P`$ for every required sum, once and for all prices. The supporting multipliers at $w$ paired with the corresponding slacks give exactly $`G_\lambda(x)+\gamma(h_Q(w)-w^\top y)`$, because the support values of $Q,P$ agree. This includes all extra vertices, losses and ties. Equations are free and unbounded fibers are harmless since the support is finite and attained. Thus $`B\le p+s`$. This is the geometric use of [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7), with the intermediate set chosen after shrinking the marked facets.

## From any successful table to a shifted matrix

Conversely suppose a physical negative body and joint factors cost $a,b$. Project the body to pair space and denote its image by $Q$. Its cost is at most $a$. For each image vertex take a fixed preimage and interpolate the original columns if needed. Let $`c_\lambda`$ be the supplied nonnegative row factors. Use the image in $y$ of

```math
 t\ge0,\quad \mathbf1^\top t\le K,\qquad
 w^\top y+c_\lambda^\top t=h_Q(w)\quad\text{for all mixtures}.
```

Only a basis of the augmented equations is required. Choose the cap $K$ to keep a witness for each vertex and word. This variant of [OUTER's projection](../tickets/om-outer/outer.md) gives a polytope $P$ of price at most $b+1$. The cap bounds $t$ and pure readings bound $y$ by spanning. All $`q-a_x`$ for $`q\in Q`$ lie in $P$, by convexity. In particular $`Q\subseteq P`$ and the word units give full dimension. The equations force the opposite support inequality on mixtures, so the supports agree and $`Z\subseteq Q`$. This step uses no regularity or sign convention for kernel corrections beyond nonnegativity of the final factors.

At a marked facet choose a witnessing word. Every $`q\in Q`$ has slack at least $`-n_F^\top a_x\gt0`$, since its translated point lies in $P$. Take the minimum of these positive margins, or one if none are needed. This proves admissibility and one simultaneous positive shrink valid on $Q$. Evaluate all the resulting valid inequalities at $Z$ using fixed preimages in the negative lift. By supporting multipliers each slack is a nonnegative combination of lift slacks plus a nonnegative constant for any excess at the optimum. Thus $`\rho(P)\le a+1`$, proving (2). Both additive units are explicit, one cap and one constant.

## How much depends on the supports alone?

For a strictly positive matrix $A$ put $`s(A)=\min_{\epsilon\gt0}\mathrm{rank}_+(A-\epsilon\mathbf1\mathbf1^\top)`$ over nonnegative remainders. Use zero on no rows. This is the rank-one subtraction parameter related to strict rank in [Hrubeš, Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18). Write $A$ for $S$ on the marked rows alone. Then

```math
                     s(A)\le\rho(P)\le s(A)+p.                          \qquad (3)
```

The lower bound restricts rows. For the upper bound pay the unmarked rows, unchanged, by the $p$ slacks of an outer lift. All original facets are tight somewhere on $P$, so these supporting certificates require no extra constant.

Fix **any** nonnegative factorization $`A_{Fz}=u_F^\top v_z`$ of width $p$, for example those supporting certificates and preimages. Take $`I_F,J_z`$ to be the respective positive supports and form

```math
        M_{Fz}=|I_F\cap J_z|,\qquad |s(A)-s(M)|\le 2p.                   \qquad (4)
```

Here $M$ is positive by (1). To prove the upper estimate choose a common $`t\gt0`$ small enough that $`u_F\ge t\,1_{I_F}`$ and $`v_z\ge t\,1_{J_z}`$ coordinatewise. Abbreviate $u,v,1_I,1_J$ by $u,v,i,j$ for an entry. Then

```math
 u^\top v-t^2 i^\top j
         =(u-ti)^\top v+(ti)^\top(v-tj).
```

This takes at most $2p$ nonnegative products simultaneously. Add $`t^2`$ times the shifted factorization of $M$ to get a strictly positive subtraction from $A$. Conversely choose a possibly different $t$ so the two indicator vectors dominate $t$ times their old factors. The same argument reverses the estimate. This is the support replacement used for a [sufficient residual test](2027-01-01-residual.md#2-a-sufficient-condition-using-supports-alone), now in both directions for the optimized body problem.

In particular, if $W$ is the minimum of $`p+s(M)`$ over admissible $P$ using any such choices, then

```math
                       W/3-2\le B\le4W .                               \qquad (5)
```

Indeed $`p+s(M)\le3p+\rho(P)`$ and $`p+\rho(P)\le4p+s(M)`$. Thus the order question has a version using just the price of the outer lift and a **single** shifted intersection table. It is essential to mark the right facets and retain the vertices selected on open sets. An arbitrary family of intersecting supports need not arise this way. The result gives neither an efficient enumeration nor a general upper bound on the shifted rank.

## Adverse check and limits

On the two-label control $`P=[-1,0]^{15}+[0,e_1-e_2]`$, the open winners are $0,e_1-e_2$. Each lower coordinate bound and the lower sum bound on coordinates one and two are marked. All their slacks on the list are at least one. Take $`Q=[-1/2,0]^{15}+[0,e_1-e_2]`$ with many additional vertices. The marked slack is at least $1/2$ on $Q$. Dilation six pays each coordinate loss of at most three, also the sum bound since its margin is at least one. This uses the actual individual margins. A common margin of $1/2$ alone would justify dilation twelve. The original omitted vertex $`-e_3`$ of $P$ itself fails the translation test at every scale on the third pair word. Shrinking unmarked facets as well could discard both retained points.

[Exact arithmetic](mixture_facets.py) covers the 32 facets, 16 marks, 16,384 scaled inequality checks and 64 support replacements in both directions with unequal scalings. [MixtureFacets.lean](MixtureFacets.lean) checks five scalar and finite sum steps, including both signs of movement and the subtraction identities. Lean at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. The geometric equivalences and quantifiers are supervisor proofs by hand. The [fixed-function minimum rows](2027-01-01-minimum-rows.md) instead prescribe the old mixture factors and support. The present minimum optimizes over the outer body as well. No independent verdict, priority claim, or unrestricted rate increase. The next target is (4) on the comparison body or a lower bound surviving **all** admissible bodies. The incidence count at zero shift does not suffice.
