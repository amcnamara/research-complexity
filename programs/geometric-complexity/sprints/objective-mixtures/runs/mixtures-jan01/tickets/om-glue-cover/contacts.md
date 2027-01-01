# The exact cost of a set of common pattern contacts

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. All local references below use `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Write $b$ for the joint width in [the triple problem](../om-dense-triples/reduction.md#statement). Then

```math
                 5b\ge 2H(R).                                      \qquad (1)
```

This is a lower bound for every real lift, with no wall count or restriction on factor reuse. The constant is sharp as a universal ratio for the restricted pattern matrix. On the [matching projection](../om-dense-triples/projection.md#2-which-face-wins) the maximum on the whole matching face for its specified labeling is exactly $`\binom m3`$, including the four-atom changes. On a general body even the union of the faces winning at strictly positive tight laws can miss the largest contact count.

## Applied price and resource

In the [direct model](../../../../MODEL.md), let $j$ count hits on a mask. Substitution gives loss $`t(1-s)+(s-t)j+\binom j2=(l-1)(l-2)/2`$ for $`l=s+1-t+j`$. This is nonnegative at every word and zero at the zero word. Both assertions persist at every probability mixture. For a lift of the sum choose fixed preimages of all word plus vertex columns. Optimal dual multipliers on inequalities pair with the slack at each preimage to give precisely the total loss. The maximum is finite and attained, equation residuals vanish and unbounded fibers cause no problem. Charging the same negative lift gives $`B(n)\le V(C_n)`$, with no inherited lower bound for $B$.

At one fixed order, the [specified extensions](../om-glue/cells.md#which-finite-test-is-exact) have quadratic mask readings. Differences of second-part words from a common winner recover direct evaluations. Singles and doubletons span the moment space and the direct coordinates $`t,tv_i,v_iv_j`$ give all quadratic readings, so the two reading images coincide. Linear sections transport the body in either direction without increasing lift size and preserve every support deficit. Fixed preimages with interpolation give the required columns. The first part going back adds at most one factor for its fixed losses. This proves $`B\le\widetilde B\le B+1`$ for that single order only.

Turn off a fixed core of size $`r-3`$ and take $`(s,t)=(0,1)`$. On $`N=2r+3`$ outsiders put $`w_{ij}=\Pr(i,j\in e)`$ for a random triple $e$. Its total edge mass is three and each singleton frequency is half the incident sum. Thus every negative reading becomes $`w\cdot z`$ by linear projection onto edges. At each coloring $x$ the target loss is the probability of monochromaticity since the only positive losses occur at zero and three hits. A nonconstant triple cuts two edges. The table has entries

```math
            1-\tfrac12\sum_{i\lt j}w_{ij}|x_i-x_j|
                    +h_R(w)-w\cdot z .                              \qquad (2)
```

All laws are allowed, including coincident readings. All vertices $z$ of the projected body have preimages, with fixed interpolation if needed. This proves $`P(2r+3)\le B(n)`$. See also the [edge review](../om-check-edges/review.md) for the scope of the prior check. Equation (1) uses a submatrix of (2). Every losing column is still charged in the original problem. No upper bound on joint width follows from a small value of $H$.

## Counting patterns with row-dependent masses

Fix one labeling by constants and literals on $m$ bits. Let $T$ consist of triples permanently nonmonochromatic on these assignments. Such a triple contains opposite constants or opposite literals of one variable, since otherwise its entries can all be made equal. For a pattern $p$ of three distinct variables signed up to simultaneous reversal, let $`U_p`$ consist of **all** triples displaying it. A row for $p$ has a law supported on $`T\cup U_p`$ with $`\alpha_p=\Pr(U_p)\gt0`$. Allow both signs, repeated physical copies, different tight parts and different scales for different patterns.

Count the distinct patterns having such a row at a common winning point $q$ of $R$, then maximize over points and labelings to obtain $`H(R)`$. For any finite list of these rows every vertex of the minimal face containing $q$ wins on all of them. At this vertex keep all $`2^m`$ assignments, duplicating columns if needed. Each chosen row is $`\alpha_p`$ times one monochromaticity indicator with $`2^{m-2}`$ positive entries. Cases with fewer than three variables are empty.

In a nonempty positive rectangle the participating triples impose consistent relative signs in each connected component of their union. One assignment in the rectangle fixes which pattern on any one triple is possible. If the component sizes are $`v_i\ge3`$, the row and column counts are at most $`\sum_i\binom{v_i}3`$ and $`2^m/\prod_i2^{v_i-1}`$. Each component has two possible orientations. For $`v\ge3`$ we have $`8\binom v3\le5\cdot2^{v-1}`$ by checking through five and using the ratio $`(v+1)/(v-2)\le2`$ thereafter. The sum of the powers is at most their product, by induction since each is at least two. Thus each factor covers at most $`5\cdot2^m/8`$ positives. Division gives (1). This uses only the final nonnegative factors, hence allows all signed changes of coefficients in the kernel, all ties and arbitrarily small amplitudes.

For five free bits take both physical signs of each bit and all 40 patterns with a point body. Complementary columns coincide. The 16 remaining columns give width at most 16 by identity factors, and (1) requires 16 on these assignments. This sharpness concerns just the tested submatrix.

Consequently an affirmative answer to the proposed uniform implication for every fixed $`K\gt0`$ would imply $`P(N)=\omega(N^2\log N)`$. Otherwise a subsequence of bounded total ratio would bound both lift cost and (by (1)) the contact ratio there. The restriction above would also give $`B(n)=\omega(n^2\log n)`$ under that implication.

## A criterion using the whole polytope

Write $`t_e(z)=\sum_{ij\subset e}z_{ij}`$ and let

```math
 D_T(q)=\{z\in R:t_e(z)\ge t_e(q)\text{ for every }e\in T\}.
```

For $`U_p\ne\varnothing`$, the pattern is usable at $q$ **if and only if** no point of $`D_T(q)`$ strictly improves every $`t_u`$ for $`u\in U_p`$ simultaneously. Necessity follows by averaging. For sufficiency maximize a scalar $d$ subject to $`z\in D_T(q)`$ and $`t_u(z)-t_u(q)\ge d`$ for every representative. The optimum is zero since $q$ is feasible at zero. In vertex weights on $R$, finite linear duality gives nonnegative numbers $`a_e,b_u`$ with $`\sum_u b_u=1`$ and

```math
 \sum_{e\in T}a_e(t_e(z)-t_e(q))
       +\sum_{u\in U_p}b_u(t_u(z)-t_u(q))\le0
                  \quad\text{at every vertex }z .
```

Indeed the coefficient of the free scalar forces the sum constraint and the dual bound on the vertex simplex is zero. Dividing by total mass gives an actual witnessing law. Checking the improvement separately for each representative could miss a tie achieved by mixing. The improving point itself may require a convex combination.

Now let $F$ be the full maximizing face of a generic strictly positive law on a nonempty $T$. Avoid the finitely many proper hyperplanes where two vertices with different tight readings tie. All tight readings are individually constant on $F$. For every $`q\in F`$ we have $`D_T(q)=F`$ by positivity. Suppose every variable has both signs physically present and there are no constants. On $F$, differences of readings of all representatives of one pattern agree. Indeed for $`E=z-q`$, $`z\in F`$, the tight equations force every opposite pair entry to be the same $g$. Sum the two equations for one pair with either endpoint of another disjoint pair and interchange the pairs. Compare overlapping pairs via a third block. Across blocks $`E_{ij}+g/2`$ changes sign on replacing either endpoint by an opposite copy. Thus on three distinct blocks the difference is a signed sum of three common edge entries minus $`3g/2`$, invariant under all representative choices. This is the [opposite-copy calculation](../om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality).

Hence on $F$ the contact set for $p$ is exactly the full exposed subface maximizing any one representative there. Sufficiency also follows directly by moving the anchor by an arbitrarily small positive amount toward that representative. Finitely many strict external gaps persist. This remains true even if laws witnessing necessity are far from the anchor.

**An upper-bound trap.** Take one copy of each sign on each of $`m\ge3`$ variables. At two points use within-pair entry zero and cross entries $`\pm\sigma_i\sigma_j`$, respectively, with $`\sigma_i`$ the physical sign. Add a third point with within-pair entry $`-5`$ and cross entries 2, and take the convex hull. Every tight triple scores zero on the first two points and $`-1`$ on the third. Every pattern scores either 3 or $`-1`$ on the first and the negative on the second. Thus at most $`3\binom m3`$ contacts occur anywhere on the tight winning segment. The third point scores 6 on every pure pattern and wins all $`4\binom m3`$. This example tests a single labeling and defeats an upper bound based solely on its positive tight laws.

## All contacts at the matching face

Use $`N=2m`$ and the same opposite labeling for a fixed matching. Recall why the [specified projection](../om-dense-triples/projection.md#2-which-face-wins) gives the **entire** winning face. At the uniform law on tight triples the matching edges occur $`2m-2`$ times each, other edges twice. The leading symmetric doubly stochastic term is strictly maximized row by row at the matching permutation $P$. At $`D=P`$, equality of total input and output squared norms forces the actual ordering through every comparator, so both bounded transports give $`B=(I-P)Z(I-P)^\top`$. The prescribed diagonal is $`-w/2`$ in the projection's scalar notation. Opposite rows give within-pair entries $`w/2`$ and cross entries $`\sigma_i\sigma_j u_{ab}`$ on distinct blocks $`a,b`$, where $`0\le w\le1`$, $`|u_{ab}|\le w`$. Conversely $`Z=B/4`$ realizes every such choice. In $`(D+D^\top)/2+\eta(B-w/6)`$ on edges every tight score is one. The bounded lift has finitely many vertices away from $`D=P`$, each with a strict leading gap. One sufficiently small positive $`\eta`$ keeps all of them out of the winning face, also in a neighborhood of the anchor. This covers fractional preimages by interpolation.

Each moving representative on $`a,b,c`$ scores

```math
 \eta(\sigma_i\sigma_j u_{ab}+\sigma_i\sigma_k u_{ac}
                    +\sigma_j\sigma_k u_{bc}-w/2).
```

Its maximum on the face is $`5\eta/2`$. It is attained exactly at $`w=1`$ with the three signed terms all equal to one. Both orientations have identical scores. Any actual law for this pattern adds a constant on the face and multiplies this expression by a positive mass, so the same conditions are necessary there, even if other vertices can win on that law. They suffice by moving slightly from uniform. At a base point count precisely those triangles with three saturated entries of product one. Such entries determine the unique relative signs by fixing the first sign positive. All other points have zero contacts. The maximum is $`\binom m3`$, attained for example at the all-positive base corner. This gives $`H(R)=\Theta(N^3)`$ using the trivial global bound $`4\binom N3`$. It makes no claim of an exact maximum outside the matching face.

For any oriented moving triple $`ijk`$ and mates $`i',j'`$ use the [four changes](../om-dense-triples/radius.md#the-smallest-possible-change-with-fixed-singles)

```math
        \mu+\epsilon(\delta_{ijk}+\delta_{jj'i'}
                         -\delta_{ii'j}-\delta_{jj'k}).
```

Every other changed atom is tight. Total mass and singles cancel in the change and the edge displacement divided by $`\epsilon`$ is $`e_{ik}+e_{i'j'}-e_{ii'}-e_{j'k}`$. Strict positivity at the anchor and finitely many external gaps allow one sufficiently small $`\epsilon\gt0`$ for every orientation. Thus exactly the same subfaces win for the four changes as for simple interpolation. The same proof works with separate smaller scales or mixtures of the two representatives. The count uses all winning choices. A chosen vertex per row could hide the common corner.

## Evidence and scope

The rectangle step uses [Fiorini, Kaibel, Pashkovich and Theis, section 2.4, equation (2)](https://arxiv.org/pdf/1111.0444v2#page=9) and the sharper instance counts of [KERNEL](../om-kernel/triples.md#four-columns-per-triple), [DENSE](../om-dense-triples/walls.md#the-cubic-charge) and the [word-signature review](../om-check-edges/review.md#counting-by-word-signatures). DENSE already had the all-positive cubic witness. The extra conclusions here are the price for an arbitrary subfamily with unrelated amplitudes, sharpness on the restricted matrix, the full contact criterion and exact face counts with both orientations. The lift-size estimate for that example uses the sorting network size premise cited in [the construction](../om-dense-triples/projection.md#1-one-lift-transports-the-same-matrix-in-both-coordinates). The present calculation only needs the stated face.

Semantic and paper checks included monochromatic triples, positive rectangles and common exposed faces. Offline arXiv snapshot 316 through 2026-12-29, S2AG CS v2 of 2026-11-10 and Crossref linkage through 2026-07 have incomplete coverage. Both `arxiv:1111.0444` and `doi:10.1016/j.disc.2012.09.015` gave 20 and 7 citing records and 0 and 8 references in the two citation sources respectively. The primary rectangle statement was checked in the preprint. Full journal correspondence and priority remain open.

[cover.py](cover.py) checks all positive support intersections, oriented exchanges on every assignment and all sign corners for three through five free bits. Maximum rectangle areas were 2, 8, 20 and the matching maxima were 1, 4, 10. [Cover.lean](Cover.lean) checks the strict gain obstruction, scaled saturation equivalence, sign identities and last counting inequality. The other steps, including duality, projection, component counting and the asymptotic implication, are hand proofs. Lean 4.19 with `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. Reproduce from the checkout root with

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover
python3 -B "$d/cover.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cover.lean")
```

The unresolved implication in this calculation is from an inexpensive arbitrary lift to sufficiently many simultaneous pattern contacts. A bound for a short list of walls or one family of matching projections does not give that implication.
