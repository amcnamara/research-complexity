# Four changed bases cannot share a winner

**DESCENT · [faces](../../../../../../OBLIGATIONS.md) · conditional.** Assume each full optimizer cell admits nonnegative target rank equal to ordinary rank $d$ for the [direct model](../../../../MODEL.md). On the tests below, the labels of any intersecting family of negative winning faces form a **simplex face of the binary moment polytope**. On three bits even the four even-parity labels have empty intersection. This concerns the negative body alone, with no bound on joint width.

## Test and proof

Write $`g(t)=(t-1)(t-2)/2`$. Use $`h\ge3`$ complementary pairs of labels. Each displayed word $x$ activates a transversal $`X=X(x)`$ of the pairs. Other bits are fixed. Take genuine mixtures $`\lambda_J`$ indexed by subsets of the $2h$ labels such that

* every target loss at $`\lambda_J`$ is quadratic or lower in membership of $J$,
* the displayed losses are $`\epsilon g(|J\cap X|)`$ for a common $`\epsilon\gt0`$.

For each $x$ take a generic strictly positive average $`\mu_x`$ over the indices with one or two hits on $X$. Avoid the finitely many proper ties between negative vertices on that weight simplex. Thus every winner persists in a relative neighborhood there. Let $`F_x=Q^{u_{\mu_x}}`$.

If faces indexed by a nonempty set $S$ intersect, a single **full** cell contains all those prices. At their positive average the winners are exactly the intersection, by linearity and the common winner. Approach that average by interior prices avoiding all proper ties on the full mixture simplex. A recurring winning vertex gives the required closed cell, including when readings coincide.

On that cell take **any** width $d$ target factorization
```math
G_\lambda(x)=\sum_i L_i(\lambda) H_i(x).
```
The full cell affinely spans, so its column rank is $d$. Both factors have rank $d$. Each $L_i$ thus extends as a linear combination of target columns, giving the identity everywhere. Each $H_i$ is a linear combination of target rows, hence nonnegative and quadratic in the displayed word bits. The extensions of $L_i$ may take either sign elsewhere.

For $`x\in S`$ and $`H_i(x)\gt0`$, nonnegativity forces $L_i$ to vanish throughout the relative neighborhood above, hence at every corresponding $`\lambda_J`$. Therefore
```math
              L_i(\lambda_J)=c_i g(|J\cap X|).
```
Indeed subtract the right side with $`c_i=L_i(\lambda_\varnothing)`$. The residual quadratic has zero constant. Singletons and pairs inside $X$ kill their coefficients. For $`z\notin X`$, testing it with either of two distinct members of $X$ and then with both kills its linear and cross coefficients. Two outsiders with one member kill their mutual term.

For $`|S|\ge2`$, evaluate at $`\mu_y`$ for another $`y\in S`$. The average of this last $g$ is positive by a singleton in $`X(y)\setminus X`$, so $`c_i\ge0`$. At least one such index has $`c_i\gt0`$ for each $x$, by the identity at the empty set. It has zero $H_i$ on every other member of $S$. These quadratic functions certify affine independence of their binary moments.

Sum all $H_i$ vanishing throughout $S$. This nonnegative quadratic exposes precisely $S$ by its zeros. Indeed if it also vanished at $`z\notin S`$, every index used at $z$ would be used at some member of $S$. Each corresponding $L_i$ would be identically zero on the tests or strictly positive at $`\mu_z`$. This contradicts zero loss there and positive loss at the empty test. Singletons already form faces. On three bits the two parity classes have identical average moments. A face containing either class must contain both and cannot be a simplex.

## One charge on the original lift

Suppose the tests refine a parent with winning face $F$, so $`F_x\subseteq F`$. Fix one preimage per vertex and write $j$ for its inequality slacks. Equations cost nothing and fibers may be unbounded. Take any optimal multipliers at each child. A positive index vanishes on **all** preimages of that child's winners. From the positive indices choose a basis of their coordinate restrictions to
$`M_F=\mathrm{span}\{j(q)-j(q'):q,q'\in\mathrm{vert}(F)\}`$.
This index set identifies $F_x$ inside $F$. Indeed zero slacks on the basis imply zero on the remaining positive indices by subtraction of a child winner. The converse follows from tightness. The argument also works for any fixed negative dictionary with arbitrary valid nonnegative representatives.

If at most $t$ indices suffice per child and $a_F$ coordinates vary on those parent columns, then
```math
 2^h\le \binom{h+1}2 \sum_{j=0}^{t}\binom{a_F}j .
```
Each record covers at most the size of a proper simplex face in dimension $`\binom{h+1}2`$. Along a nested path the basis ranks add, since earlier coordinates vanish on later difference spaces. Sibling ranks need not add. This inequality still permits polynomial lifts.

## Adverse cases and scope

* [Corners](../om-descent/corners.md#a-further-refinement-splits-all-intervals), $`r\ge8`$. At the strict vertex after the change of base keep three pairs and freeze the rest. In the last perturbation use all six literal slots, each replaced by its own zero filler when absent, and $`r-6`$ further zeros. Membership is affine in $J$. A sufficiently small common step keeps that vertex. Hence the full-cell premise fails already on the four averages.
* [SWITCH reuse](../om-switch/reuse.md#2-two-kinds-of-perturbation-at-the-same-anchors), $`m\ge3`$. Use three pairs of the second group, the same six replacements and $`r-7`$ further zeros beside $p$. Apply the same marginal correction, affine in membership. At a sufficiently small step these enlarged second-list tests preserve the matching piece and pair order. Their scores on copied words are constant across those words, so the entire repeated factor stays tied by the subtraction in (2) there. This rules out the premise for that body for **any** repeated factor. The first-list restrictions still reuse it.

The [direct loss and one-way transfer](../om-descent/descent.md#entry-from-the-direct-model) apply, including the limit to one specified old order. No floor transfers to the mixture minimum. The [GROUP redesign (33)](../om-group/local.md) is a separate conditional bridge for polynomial budgets. We use neither minimal rank on a restriction nor common bases across cells. The two [kernel ranks](../om-check-ranks/review.md) are not added across mixtures.

[Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4) gives the nested-polytope interpretation of restricted rank. [Tropp, Theorem 2.9](https://arxiv.org/pdf/1801.00749#page=5) concerns random simplicial faces of the elliptope. Here the implication runs from intersections of winning faces to exposed simplices. Compared at `c9e4ddef8` with project and stale legacy indexes, arXiv metadata to 29 December 2026, S2AG CS to 10 November and July Crossref links for both preprints and DOIs. S2AG did not resolve the first paper. Journal versions and citation coverage remain incomplete. Priority and independent verification remain open.

[Bases.lean](Bases.lean) checks separation outside $S$ given the forced rays and evaluated identities, using only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](test_bases.py) cover 11,264 quadratic identities and 64 parity identities on three bits. Geometry and counting are by hand.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent-bases
python3 -B "$t/test_bases.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$t/Bases.lean")
```
