# Tangencies, changing bases and the marker face

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · checks for [the centered addition](center.md).** Use `1f6875409484126e022ca8757878050a97903a53` or later for the proof. This revision corrects the product in the initial display to $`(s-t+j)(s-1-t+j)/2`$. The direct loss and pair coefficients were unchanged.

## A common minimum on every closed cell

For each label $l$ of the addition $L$, [equations (5)–(6)](center.md#a-basis-on-this-chamber) give a fixed normalized word form $`c_0`$ such that

```math
          c_0(w)=\min_{x:g_x\ne0}\frac{g_x(w)}{g_x(e)}
                     \quad\text{on }P\cap N_l .                         \qquad (8)
```

Indeed the $`c_i(w)g_x(u_i)`$ for $`i\ge1`$ are nonnegative there, and they vanish for the chosen word. The same statement holds on every subcell in a sum with $L$. This is a property of the particular bases in the proof. It does not require the input dictionary to expose any of these forms.

**Why the previous marker obstruction cannot persist.** Use [the marker test](../om-kernel-bases/marker.md) at `94f5db634625d51b31b1ee885ff7ae80967616ef`, whose supplied-body implication was [confirmed separately](../om-check-coeff/review.md) at `de841c0d42041dfa242389fa40c0dfa15dcc0377`. If a new cell spans the marker hyperplane $`m=w_{ab}=0`$ on that face, then $`c_0`$ vanishes there since $m$ itself is a normalized word. Spanning and $`c_0(e)=m(e)=1`$ give $`c_0=m`$ everywhere. At the marker probe $`(1-\rho)A_y+\rho H_y`$ we have $`m=1-\rho`$. A pair outside $`A_y`$ has frequency at most $`\rho`$, strictly smaller for $`\rho\lt1/2`$. This violates (8). Thus **no vertex after the addition retains both contacts**, even before using any joint dictionary. The old lower bound survives on its stated supplied body. For (1) the cost of the original joint dictionary is still essential.

## A face strictly inside the word inequalities

At $`r=3,k=9`$, let $`s(w)=\sum w_{ij}/3`$ be mass, $`p_i=\sum_{j\ne i} w_{ij}/2`$ and $`\lambda=p_1-w_{12}`$. Here $`\lambda`$ is a scalar reading. Take an auxiliary triangle $Q$ with readings $`0,-\lambda,-s`$, which can itself be added to the point body. These are independent differences and all are available in the original pair slots. The second vertex wins only at $`\lambda=0`$, since $`\lambda`$ is the probability of taking label 1 without 2. The third never wins. Pure mixture weights already pay the entire small joint input at width 84, since the support vanishes identically.

The face $`\lambda=0`$ is a facet of the price hull. The 56 triples omitting 1 span the 28 pair coordinates off 1 by the mask argument in [the proof](center.md#a-fixed-comparison-on-differences). Writing $`12i`$ for the triple on labels $`1,2,i`$, the triples $`12i`$ for $`3\le i\le9`$ add seven independent directions as seen at $`1i`$. This gives homogeneous rank 35 out of 36.

Put masses $`2/4096`$ on each of $123,124$ and $`8/4096`$ on each of $`125,\ldots,129`$. Distribute the rest evenly on those 56 triples. This price is in the relative interior of the facet. The two smallest pair entries are $`w_{13}=w_{14}=2/4096`$. Every word of modes $00,10,11$ is a nonnegative sum of pair entries, since singles are positive sums of pairs. A nonzero such word normalized at $e$ takes a convex average. Equality with the minimum requires support in the two indicated pairs. A singleton contribution uses eight incident edges. A clique of size at least three uses at least three edges. Thus the only minimizing normalized forms in those modes are the two pairs themselves.

For mode $01$ the loss is one on monochromatic triples for the cut given by the word and zero otherwise. Even a balanced cut on the eight labels other than 1 leaves eight monochromatic triples. The normalized value is at least $`(1-44/4096)8/(56\cdot12)`$ since $`s(e)=12`$. This is strictly above the minimum. All nonzero word forms are therefore strict. Subtracting a small multiple of $e$ stays inside the word cone but makes $`\lambda`$ negative, since $`\lambda(e)=3`$. This is a genuine tangency invisible to the zero pattern of the words.

## Two adjacent full cells and two exceptional kinds of vertex

Let $`J=w_{13}-w_{14}`$. The tie cuts the relative interior of that facet, as witnessed by moving a little mass between $123$ and $124$. Work in a small neighborhood where all other normalized forms are above the minimum. At a generic point of this tie in the facet, every auxiliary comparison equality of $L$ holding there must be a multiple of $J$. Indeed one can avoid all finitely many equality hyperplanes that do not contain a relative open subset of the tie. A linear form vanishing throughout the tie lies in the span of $J$ and $`\lambda`$, by the facet dimension and the mass-one slice. Every difference of readings of $L$ annihilates $e$, while $`J(e)=0`$ and $`\lambda(e)=3`$.

On either side of the tie there are arbitrarily close interior mixtures, by first perturbing within the facet and then mixing toward uniform. The two sides require distinct labels by (8). In a small neighborhood the coincident comparisons just described allow only one maximizing vertex on each strict side. Hence two adjacent full cells occur, with different bases in (6). In one the coordinate of $`g(e)`$ is $`w_{13}`$, in the other it is $`w_{14}`$. These coordinates are intrinsic to the respective bases, so permuting the other rays cannot identify the bases.

For either label $l$ take a nearby point exposing it strictly. Moving along $e$ preserves every comparison of $L$. A small move past $`\lambda=0`$ makes the second triangle vertex uniquely best while mass stays positive. A sufficiently large move in the same direction makes the third best because $`s(e)\gt\lambda(e)`$. These directions certify extremality in the physical sum only. They are not additional test rows. Thus each side retains a boundary-only and a never-winning sum vertex. Both inherit from the full cell with their own label. Equation (7) pays them on **all** rows, including the opposite side. The example tests compatibility after changing cells. It asserts no impossibility for optimized bases on the supervisor's unrefined sum.

## Reproducible checks

[boundary.py](boundary.py) verifies 188,928 translated entries on the 123 prices of [the two-label control](../../reports/shared_regions.py) with the optimized standard basis, including 86,272 strict losses. It checks the direct form, consecutive product and pair expansion on 172,032 pure entries at $r=3$. There are 12,288 further mixture entries at and near the tangency and 6,144 entries checked only on the word cone. The exact tests include every word on priced bits. Unused bits duplicate columns. The generic adjacency, full-size comparison and resource counts are by hand.

[Inheritance.lean](Inheritance.lean) verifies the finite closed-cover step and a simultaneous containment lemma. Its hypotheses use the relative topology of the simplex. Each auxiliary cell is in the closure of its interior by strict exposure and mixing. For a sum cell $K$ the midpoint of any two members is in $K$. An old vertex winning there wins at both endpoints, since its nonnegative deficit is affine on $K$. These facts give the hypotheses of `inherit_cell`. If the sum point of the covering intersection is not extreme, write it as a fixed convex combination of sum vertices. Every positively weighted term wins on the entire full intersection. Its reading equals that of the sum point there, hence everywhere on the simplex by affine spanning. The regions coincide and the auxiliary label is the same by uniqueness on an open subset. This handles old vertices that are indistinguishable at all mixture prices.

[Coordinates.lean](Coordinates.lean) checks the corrected loss identity, strict comparison scaling, normalized sign, zero padding, lifting onto a word plane, independence and expansion given the quotient hypotheses, both payments in (7), and the minimum and marker inequalities. All 16 declarations in the two files passed Lean 4.19.0 at trust zero, warnings as errors. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. These checks do not verify the external input, the whole geometric application or the quantitative theorem end to end.

```sh
set -e
p=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-boundary
python3 -B "$p/boundary.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "../$p"/*.lean; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file"
done
```

## Comparisons and coverage

* At `675d4b589b8aa2aed5d5f0ae347bd8f114321a0a`, [the previous addition](../../reports/2027-01-01-shared-regions.md) paid one global basis per vertex on its own region. The new step is to center all normals at the same interior mixture and separate one radial coordinate, so all auxiliary labels have full regions. The proof leaves the original unrefined sum undecided. [GROUP (33)](../om-group/local.md) at `ba4565429874f80e54c594f736824f27498f147b` paid the joint price after redesign and attained local rank, without a price for this entire coefficient matrix.
* The source for the fixed comparison is [SWITCH](../om-switch-local/local.md) at `44004eeb7de810d77bfb8cfa4e45a647eddef017`, using [the comparison lift](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison) at `bf5229212ec1f5fc239a07d4402b133619feb174`. Compare [Hertrich and Loho, v4, Section 4.1](https://arxiv.org/pdf/2411.03006v4#page=12). In (3) we use the retained comparisons for the zero function under the [external input stated in the proof](center.md#a-fixed-comparison-on-differences). The post-snapshot [abstract list](../../reports/2027-01-01-exposed-list.md) at `2173c2fce101ebd5ab06d2ebff9d8ccc6a3b61b5` keeps just open-region winners without paying their physical hull. Here every vertex is retained and the input is physical.
* [The common refinement rule, p. 3](https://arxiv.org/pdf/0712.0027#page=3) concerns the full normal fans. We need open intersection with the actual mixture hull for every auxiliary vertex. [Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4) is the nested-polytope interpretation of restricted factorization. [Chistikov et al., discussion of Claim 11](https://arxiv.org/pdf/1605.07061#page=16) give a counterexample to keeping a generator bound under an arbitrary subspace section. Zero padding in (4) uses vanishing of the increments and spanning on the selected chart. It does not infer such a bound for general sections. [Zhao, v4, pp. 1–2](https://arxiv.org/pdf/2609.19707v4#page=1) compares shared and local probabilistic automata with one family of transition matrices, a different condition from (7).
* I compared published program records and paper metadata using semantic and lexical queries on normal cones, shared factors, positive shifts and restricted nonnegative rank. I sampled bulk titles, references and citations for arXiv 0712.0027, 1009.0880, 1605.07061, 2411.03006 and 2609.19707 and the publication identifiers 10.1016/j.ejc.2009.03.023, 10.1016/j.laa.2012.06.038, 10.4230/LIPIcs.ICALP.2016.103 and 10.1137/25M180130X. The local arXiv supplement runs through 29 December 2026, S2AG CS through 10 November with citing years from 2020, and Crossref links through July. Some records have no resolved S2AG identifier or empty links. V4 is the Hexagon v1 paper, whose numeric identifier refers to unrelated material on arXiv. I used the Hexagon source and the published review for the stated input. Edition and citation coverage is partial. Independent verification of this transfer and priority remain open.
