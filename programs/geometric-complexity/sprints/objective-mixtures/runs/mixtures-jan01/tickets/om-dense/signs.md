# Counting facets from independent choices of complementary pairs

DENSE · [faces](../../../../../../OBLIGATIONS.md) · [fixed mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` · Author argument, pending review.

Let $Q$ be **any** added polytope. Map it to its list of negative readings $`(-u_A(q))_A`$ on the pure masks. Write $f$ for the number of facets of this image relative to its affine hull. If $b$ is the joint nonnegative width over all mixtures, then

```math
 r=O\left(\log_2(f+2)\,\log_2^8(2b)\,(\log_2\log_2(4b))^2\right).
 \qquad (1)
```

Thus polynomial $b$ forces at least $`2^{\Omega(n/(\log^8 n\,(\log\log n)^2))}`$ facets, even after redesign. The same holds on each of the large exposed faces specified below. This charges the size of a direct description in the space of readings. Many facets can occur in an inexpensive projection. **The unrestricted cost of a lift remains open.**

The proof tests one block of mask labels per price. Many different lists of prices share the same finite list of available inequality normals. An error can affect every coordinate in a block, so summing rank losses over coordinates is wasteful. Independent choices of comparisons let us discard whole exceptional blocks before picking the normals to count.

## Inputs and the finite statement

Use $M,P,H$ from [the width test, equation (2)](directions.md#what-counts-as-hidden) at `839bf9d0ffee6cdb042a145ee883d67cd28ac92b`. The negative deficits are $`d_\lambda^\top j(z)`$ with nonnegative factors of length $a$, independent of the joint factors. The space $`M\subseteq\mathbb R^a`$ contains the changes of the columns $j$. On $M$ the row $`d_\lambda^\top`$ is evaluation of $P$ at mixture $\lambda$, where $P$ takes values in the quadratic functions of the mask. Write $`H=\ker P`$. In particular, one can take slack changes of a lift. No bound on fibers or on changes of maximizing face is needed. We prove

```math
 r=O\big((E+h)\log_2(a+2)\big),\qquad
 E=1+\left\lceil 2^{146}\log_2^8(2b)\,(\log_2\log_2(4b))^2\right\rceil,\qquad
 h=\dim H .
 \qquad (2)
```

Use either the original size-$r$ layer on $3r$ labels, or all subsets of $r$ labels with the full mixture simplex. In both cases we use the joint factors only on words whose target loss is $`\alpha g(|A\cap V|)`$ for $`g(j)=(j-1)(j-2)/2`$ and a fixed $`\alpha\gt0`$. The negative deficits have minimum zero and quadratic differences at pure masks, affine on mixtures. There is a fixed finite list of negative columns. Losing columns and tied winners are included. The original table supplies these hypotheses with $`(s,t)=(0,1)`$ and $`\alpha=1`$. The zero word supplies the negative table if a separate one is needed.

**Rank input.** [DESCENT](../om-descent/descent.md#finite-alternative) at `ab5e9809d14d79fbc5b38b1864cd241adcded81f`, [reviewed for rank](../om-check-rank/review.md#claim-and-scope) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec`, gives codimension at most $E$ in all multilinear quadratics on a full subset cube. Indeed its signed coordinates are a linear image with dimension $`\binom{u+1}2`$ on $u$ bits. The extra one allows for the constant. Only this rank assertion is used.

Apply [the tied cube argument](slices.md#putting-the-cube-inside-one-negative-face) at `a4924be07c4d0befe6fe2b622407ff9c2311602f` with that allowance. Use a pin equal to one, at least one complementary pair, some free bits and zero fillers. A mask is tight if it hits each such word once or twice. For a generic positive average of **all** tight masks let $F'$ be its entire negative winning list. Then

```math
 P M_{F'} \ \subseteq\ W,\qquad
 \dim W-\dim P M_{F'}\le E,\qquad
 M_{F'}=\mathop{\mathrm{span}}\nolimits\{j(z)-j(z'):z,z'\in F'\}.
 \qquad (3)
```

Here $W$ consists of readings vanishing on the tight masks. The generic average avoids accidental ties and can be arbitrarily close to a given mixture supported there. The layer argument uses at least $`r+2`$ fillers, with at most $r$ independent bits. For all subsets no padding is needed. The pin, complementary pair and zero-position identities in [the cube proof](slices.md#full-subset-cube-lemma) give the same identification of $W$ with the entire quadratic space on the independent bits. The values on subsets of the independent positions determine all other coefficients. The target functions span by taking words of weights zero, one and two on those positions.

For (3) move one sufficiently small common fraction from the average toward each of these subset prices, padded in the layer case. Strict gaps against a fixed original winner keep all outside columns from winning on the new hull. Retain **all** of $F'$. Their deficits are exactly the restricted deficits scaled by that fraction, even when the optimizer changes. The same fraction multiplies the incoming target scale. The factors restrict to the full hull with fixed columns. The quadratic differences are precisely the scaled evaluations on the independent bits, by the identification of $W$. These are the hypotheses of the reviewed rank input.

## One fixed list of rows

Let $`p,m\ge 2`$ be integers with $`4mp\le r`$ and put $`N=mp`$. Divide $N$ positions into $p$ blocks of size $m$. Each position $i$ has two labels $`i^+,i^-`$. Keep a separate tester label $q$, a pin and two spare labels. Write $`a_l(A)=\mathbf1_{\{l\in A\}}`$, and define an injection by

```math
 R(x)=a_q\sum_{i=1}^N x_i(a_{i^+}-a_{i^-}),\qquad x\in\mathbb R^N .
```

Test with $q$ and a single label, padded when needed. Before choosing any signs, take a linear map $`B:\mathbb R^N\to M`$ with $`PBx=R(x)`$ whenever $`R(x)\in PM`$. A section on $PM$ and extension by zero on a complement of $`R^{-1}(PM)`$ suffice. Fix the $a$ rows $`w_l`$ of $B$. We have

```math
 \mathop{\mathrm{rank}}\nolimits(PB-R)\le E .
 \qquad (4)
```

In fact, apply (3) to a separate probe with every twin and the tester free, the pin fixed, and the two spares a complementary pair. The four-word difference varying the tester and any one twin gives their product, so $W$ contains $`\mathrm{im}\,R`$. Hence $`R^{-1}(PM)`$ has codimension at most $E$. The probe has $`2N+2\le r`$ independent bits. In the layer all probes below also leave at least $`r+2`$ zero fillers since at most $`2N+4`$ labels are used.

For each of the $`2^N`$ sign lists $`\sigma\in\{-1,1\}^N`$ call $`i^{\sigma_i}`$ active and the other twin inactive. Take one mask per block, consisting of the $m$ active labels of the block and $q$. In the layer pad with fixed zero fillers outside the reserved labels. Their evaluations on $R$ are the signed sums on the blocks, spanning the $p$-dimensional space

```math
 S_\sigma=\{v:v_i=\sigma_i c_g\ \text{for }i\text{ in block }g\}.
```

Choose a generic positive average of the $p$ masks and write $F$ for its full negative winning list. There are $p$ linearly independent mixtures on these masks with exactly this list, since it is constant in a relative neighborhood. Take the union $I$ of the supports of their negative coefficients. All winning columns vanish on $I$ by nonnegativity, so $`M_F`$ vanishes there. Set $`U=\mathop{\mathrm{span}}\nolimits\{w_l:l\in I\}`$.

On deleting **any** $t$ blocks, let $\pi$ project onto the remaining positions. Then

```math
 \dim\pi U\ge p-t-E .
 \qquad (5)
```

Indeed the $p$ mixtures applied to $PB$ are rows in $U$ by the negative pairing identity. Applied to $R$, they still span rank $`p-t`$ after projection. The difference has rank at most $E$ by (4). This step uses all available rows before selecting a basis.

## All comparisons outside a few blocks

Choose a reference position $`i_g`$ in each block. For $`i\ne i_g`$ in that block write

```math
 C_{g,i}=\sigma_i e_i-\sigma_{i_g} e_{i_g}.
```

The common kernel of their pairings is $`S_\sigma`$. For **each independent choice of one comparison per block** the chosen functionals on $U$ have rank at most $`E+h`$.

To prove this, let $L$ span the $p$ chosen vectors. In each block put a complementary pair on the chosen and reference active labels, leaving all other active labels zero. Leave **every inactive twin** free and also $q$ free. Fix the pin off all $p$ masks, and set everything else to zero. There are $`p+N+1\le r`$ independent bits. Each block mask hits exactly one complementary bit, with the possible extra hit at $q$. Apply (3) sufficiently near the specified average that the new winners all belong to $F$.

The tight-mask space of this probe contains $`R(L)`$. Indeed varying the tester and a complementary bit gives the tester times the difference of the corresponding active labels. Varying the tester and each inactive bit gives the tester times that inactive label. Subtracting the inactive difference gives exactly $`R(C_{g,i})`$. The four-word identity holds even when all other bits vary from probe to probe. No common negative winner across probes is assumed.

It follows that $`L_0=\{x\in L:R(x)\in PM_F\}`$ has codimension at most $E$ in $L$. On $`L_0`$, $Bx$ agrees with a member of $`M_F`$ modulo $H$, by the choice of $B$. In particular $`(Bx)|_I\in H|_I`$. Therefore the map $`x\mapsto (Bx)|_I`$ on $L$ has rank at most $`E+\dim(H|_I)\le E+h`$. This is precisely the comparison rank on $U$, by transposition. The same proof allows any uniform upper bound $h$ on those restricted ranks of $H$ for the supports used.

Take a maximal independent set of comparisons on $U$ with distinct blocks. It extends to a selection of one per block, so its size $t$ is at most $`E+h`$. Discard those $t$ blocks. Every comparison in the remaining blocks belongs on $U$ to the span of that set, since otherwise we could add it. Thus **all** remaining comparisons together have rank at most $t$ on $`\pi U`$. This also holds when one deleted block contained arbitrarily many independent comparisons.

By (5) we can now choose at most $p$ projected rows spanning a space $D_0$ of dimension at least $`p-t-E`$. On intersecting with the signed block space we get

```math
 K=D_0\cap\pi S_\sigma,\qquad
 \dim K\ge p-E-2t\ge p-3E-2h.
 \qquad (6)
```

Picking $p$ rows before projecting can lose far more dimension.

## Counting the possible intersections

Assume $`p\ge6E+4h`$, so $`\dim K\ge p/2`$. There are at most $`2^p`$ choices of discarded blocks and $`(a+1)^p`$ choices of rows, allowing blanks. Fix these two choices. Then $`D_0`$ is fixed independently of the signs. Every possible $K$ is an intersection of kernels on $`D_0`$ of forms from a list of at most $`2mp`$ possibilities, comparing a coordinate with plus or minus the reference in its own block. A basis of at most $p$ such forms determines the same kernel. Hence the number of different $K$ is at most

```math
 \sum_{j=0}^p \binom{2mp}{j}
 \le (2m)^p(1+1/(2m))^{2mp}\le(6m)^p .
```

Every such $K$ of dimension at least $`p/2`$ is nonzero on at least $`p/2`$ retained blocks, since each block contributes at most one dimension. In each of these blocks the ratios to the reference in **one** member of $K$ nonzero there determine all $`m-1`$ relative signs. Allow both absolute orientations, every sign on deleted blocks, and all choices on blocks where $K$ vanishes. A fixed $K$ accounts for at most $`2^{N-(m-1)p/2}`$ sign lists.

All lists must be possible. Cancelling $`2^N`$ gives

```math
 (m-1)/2\le\log_2(12m(a+1)).
 \qquad (7)
```

Set $`p=6E+4h`$ and $`m=\lfloor r/(4p)\rfloor`$ for integer $h$. If $`m\lt64`$ then $`r\lt256p`$ already. For $`m\ge64`$, $`\log_2(12m)\le(m-1)/4`$, so (7) implies $`m\le1+4\log_2(a+1)`$. This proves (2). All observations are exact over the reals. Only the independent presence of the signs in the fixed mask family is being counted.

## Facets, residual faces and supports in a lift

**Intrinsic facets.** Take the image of $Q$ in the space of negative readings. Each vertex has a preimage vertex. Keeping one such column per image vertex preserves the joint factors, minima and deficits on every mixture. Use the image's own facets in its affine hull as the negative description, with equations free. Supporting multipliers and the facet slacks represent the deficits, and $P$ on slack changes is injective. Indeed a displacement preserving all slacks in that affine hull gives a line in a bounded polytope. Thus $`h=0`$ and $`a=f`$ in (2), proving (1). Equivalently one need count only a list of facet rows sufficient for the block prices in the argument, since (3) uses the joint table.

**The same charge on one face.** Take any of the generic exposures in [the projection test](projection.md#proof) at `0759c7afbe6553784e358db8c451cd68027496e2` on $`u=3\lfloor r/3\rfloor`$ independent bits, with a pin and one complementary pair. The exposed face of the reading image has all its differences in the tight-mask space $W$. Use every subset of the independent positions padded by fillers, moving the same short distance from the exposure as in (3). The affine map sending the face to its padded evaluations is injective there by the identification of $W$. It preserves its intrinsic facets. Dividing by the movement fraction, the retained joint width is at most $b$ on the full subset model with $u$ labels. Therefore (1) holds for the number of facets of this face with $u$ in place of $r$.

In a given lift let $I$ now denote an eligible support at this exposure, so mixtures admitting that same support span the tight-mask coordinate space. As in the projection test, $`M_0=M\cap\mathbb R^{\bar I}`$ contains the winning column changes and $`PM_0\subseteq W`$. Use the original negative coefficients on the new hull divided by the movement fraction. Restricted to $`M_0`$, they pair exactly with the padded evaluations of $P$ because the exposure itself vanishes there. **Keeping every subset** makes this evaluation injective on $W$. Thus the new kernel is exactly $`H_{\bar I}`$, the part of $H$ supported off $I$. No extra kernel from truncation to a layer occurs. In particular,

```math
 u=O\big((E+\dim H_{\bar I})\log_2(a+2)\big).
 \qquad (8)
```

For polynomial $b$ the earlier projection test also forces $`|I|-\dim(H|_I)=\Omega(n^2)`$. If the coordinate restrictions on $H$ have full spark, that inequality implies $`H_{\bar I}=0`$. Even arbitrarily high global hidden width then requires superpolynomial $a$. For general polynomial $a,b$, (8) needs $`\dim H_{\bar I}=\Omega(n/\log n)`$, including budgets beyond the earlier near-quadratic width regime.

**Positive dependencies on the hidden space.** There is another interpretation valid even for arbitrary $H$. Consider the cone of nonnegative vectors on the lift rows annihilating $H$. Every negative coefficient vector belongs to it. A nonzero member is a positive combination of members with inclusion-minimal nonempty supports. Indeed subtract the largest possible multiple of a nonzero member on a smaller support, then induct on the support size. On each minimal support the vector is unique up to positive rescaling by the same subtraction argument.

Suppose a fixed list of $c$ such vectors suffices to express the coefficients at the block mixtures, allowing the choice of multipliers there. Repeat the count with the rows $`B^\top v`$ for members $v$ of this list. A member used with positive weight annihilates all winning columns at that price by nonnegativity. It kills $H$ identically. Thus (5) still holds and the comparison loss is at most $E$. The proof of (2) gives $`r=O(E\log_2(c+2))`$ with $`p=6E`$ and $`m=\lfloor r/(4p)\rfloor`$ whenever $`m\ge64`$. In particular, if all required dependencies had support at most $s$, then $`c\le(a+1)^s`$. For polynomial $a,b$ some block mixture must require a dependency with

```math
 s=\Omega\left(\frac{n}{\log^9 n\,(\log\log n)^2}\right)
```

in every such decomposition. This conclusion applies also to the zero-word restriction of the joint factors, using the span of its negative column changes. Different large dependencies can share coordinates. Counting them as distinct lift inequalities would charge reuse without proof.

## Scope, comparisons and checks

This uses [the model and transfer checks](directions.md), including $`B(n)\le V(C_n)`$ and the one fixed order up to the additional factor there. It assumes no inherited floor for $B$. The estimate concerns the geometry of one reading polytope and its presentations. It places no restriction on signed kernel adjustments to the joint rows. A replacement design must still meet (1), but could have an inexpensive projection with a large surviving invisible space. Showing that such a projection cannot also pay the joint table, or exhibiting one that does, is the missing step.

* [SWITCH](../om-switch/intersections.md) at `8a3ab0c9cbda7b7aab9a5485105c301ad301b9f8` obtains a cubic direct charge with the same rank input and polynomial $b$ by comparing two lists at a time. Its [control](../om-switch/control.md) at `df6e7ee6b5e9cfcda98254dabf6634ff8b07ec04` realizes the matching faces cheaply upstairs. The new count uses all signs, with an allowance for a missing part of each required space. [GLUE](../om-glue/blocks.md) at `0a8d48db7c1d276ec9bdf208c3f3ddba938a7626` counts incomparable winner lists and charges the negative rank itself. Counting facets here is a different resource.
* [The dense projection](projection.md#one-projection-with-high-hidden-width) pays all segments and fails on the whole family. [The profile control](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40` handles every fixed bound on support with a different body. The generic further averages in (3) may require many masks even for a short list of initial prices.
* For the general idea of counting zero patterns compare [Rónyai, Babai and Ganapathy, Section 1](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2), [published record](https://doi.org/10.1090/S0894-0347-01-00367-8). Here we only count kernels of restricted linear comparisons by bases, proved directly. For the shifted nonnegative-rank input to DESCENT see [its review](../om-check-rank/review.md) and [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). The reviewed implication concerns the dimension allowance alone. Program semantic results and the [earlier academic snapshots](directions.md#reproduction-and-attribution) were supplemented by title checks on zero patterns and independent transversals. The DOI lookups for the zero-pattern paper and FOCS `10.1109/FOCS.2013.79` returned no resolved S2AG record locally. No matching arXiv edition was identified for those lookups. A full edition and citation comparison is missing. Priority is open.

Run `python3 -B signs.py` here. [The exact tests](signs.py) used 5,520 sign and row-space fixtures, including defects concentrated in one block. They checked 13,504 simultaneous selections, 89 distinct kernels counted within the individual fixtures, 46 of them of dimension at least half the block count, and 74,976 four-word differences in 6,752 batches. Kernel arithmetic uses rational numbers. The change tests use integer identities and nonzero minors modulo 1009. These small tests check the linear algebra, without claiming the asymptotic thresholds at small sizes.

[Signs.lean](Signs.lean), run as in [the width checks](directions.md#reproduction-and-attribution) with the filename replaced, proves the block deletion lemma for arbitrary finite-dimensional comparison spaces, the twin subtraction, the relative sign implication and the rank arithmetic in (6). Lean 4.19.0 with trust zero and warnings as errors reported only standard axioms. The application of (3), projected price ranks, enumeration, model and facet transfers are hand arguments. The new proof has no independent verdict.
