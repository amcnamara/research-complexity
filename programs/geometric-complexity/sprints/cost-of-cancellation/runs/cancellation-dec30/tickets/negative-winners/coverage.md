# Evidence for the negative wall counts

Starting main revision `5db491d41715f366ace6b3a2d2549f4790895f11`. The [first checkpoint of the mathematics](polarity.md) is at `4cb5ab3928c775cc0931806366a393e3fc04393d`. The [full-rank control](shadows.md) and [integer replay](check.py) are at `6877627fd3daccf4664600c8756d0c467d4aed4d`. All arguments are structural. The unrestricted rank of a positive support slack matrix and the work of a signed scalar network are separate questions.

## Closest sources and what is used

* [Dewez, Gillis and Glineur, Lemma 3.1 and Lemmas 3.13–3.14](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) ([journal](https://doi.org/10.1016/j.dam.2020.09.028)) supply dimension-by-dimension monotonicity and take the maximum of two bounds from a body and its polar. The optimization variables for extension dimension are separate there. Here the dimensions of a particular pair of extensions are constrained by a sum before bounding either count.
* [Gouveia, Parrilo and Thomas, v2, Proposition 2.8](https://arxiv.org/pdf/1111.3164v2#page=6) ([journal](https://doi.org/10.1287/moor.1120.0575)) already give lift operations under polarity, exposed faces, products and sums. [Padrol and Pfeifle, v2, p. 1](https://arxiv.org/pdf/1404.2443v2#page=1) ([journal](https://doi.org/10.37236/4315)) relate section and extension complexity this way. The normalized multiplier construction here gives the specific dimension for use in the two counts.
* [Burton, v2, Theorem 2.3 and (2.1)](https://arxiv.org/pdf/1004.2605v2#page=9) ([journal](https://doi.org/10.1016/j.jcta.2010.12.011)) gives the dual vertex formula of [McMullen's theorem](https://doi.org/10.1112/S0025579300002850). I used that statement and the face comparison in Dewez et al. [Goucha, Gouveia and Silva, v2, Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6) ([journal](https://doi.org/10.1137/16M1105608)) give the golden-ratio asymptotic of the single vertex test. For a polygon, vertices and edges are equinumerous, so the two extensions here even give $`J\le\min(V(s,d),V(s,s+1-d))`$. The new exponent is a deduction. No publication priority is claimed.
* [Gärtner, Helbling, Ota and Takahashi, v1, Definition 5, Fact 7 and Lemma 12](https://arxiv.org/pdf/1308.2495v1#page=6) give the sparse Klee–Minty cube and distinct shadow vertices. The projection in [the control](shadows.md#producing-the-vertices) uses a quadratic identity at its endpoints. The additional claims concern a single full-dimensional readout working on all correlation walls and a product working near many exposed joins. An arbitrary planar shadow by itself imposes no such simultaneous condition.

**Search on 30 December 2026 UTC.** I checked program evidence and cumulative history, lexical and semantic matches, the offline academic graph, external title and formula searches, and the linked primary passages. Search terms included large and maximal shadows, Goldfarb cubes, deformed products, vertex projections, extension complexity of polygons, polar and dual lift dimensions, face-vector bounds, positive circuits and the constants of the competing estimates. The academic snapshots were arXiv 316 through 29 December, S2AG CS v2 dated 10 November 2026 with CS endpoints and citing years from 2020, and July 2026 Crossref-to-arXiv links. I checked citations and references under the preprint and journal identifiers above where known. The sparse-shadow record linked to the arXiv DOI only. No separate journal edition was established for it.

S2AG incoming and outgoing counts included 5 and 18 for Dewez et al., 29 and 0 for Gouveia et al., 2 and 0 for Padrol–Pfeifle, 3 and 0 for Goucha et al., and 1 and 0 each for Burton and the sparse-shadow preprint. These are partial indexes. The original McMullen DOI did not match locally. At 06:48 UTC the shared requests for pages of `1111.3164`, `1404.2443` and `1308.2495` and supplemental citation data for McMullen, Dewez et al. and the sparse-shadow preprint were pending. Different editions, older references and later papers can be missed. The cited theorem locators refer to the linked texts.

## Reproduction and scope

From this ticket directory run

```sh
python3 -B check.py
python3 -B groups.py
python3 -B paired.py
```

The first script checks the fourth-power inequality by integers on 166,650 dimension triples through 100 rows. Of these, 4,472 give a smaller polar bound at the given dimension. After maximizing over dimension the two finite planar bounds agree at 128 rows and differ at 512 and 2,048. Decimal rates are informational. It checks all 560 triples of four-bit labels, every target interval through six bits, and 122,880 winners of the explicit full-dimensional image on four bits. Along each price interval each vertex score is affine. Two neighboring lines cross strictly between their assigned parameters, so at any listed parameter comparisons with more distant lines follow by transitivity. The fixed added segment test keeps a nontrivial tied fiber.

The group replay checks ten independent shadows on 15 bits. All 560 triples of pinned cut labels leave the required complete group pairs. For one simultaneous assignment it checks all 32,768 target words, including the 8,194 primary winners on that join. Three blocks are explicitly untouched there. The paired replay checks the harmonic factor, complementary binomials and incidence bounds on 292,825 paired face indices in 22,100 dimension triples. It checks the cube allocation and loss estimates on 2,460 parameter choices. The scripts check finite examples and arithmetic. They do not establish the asymptotic or projection theorems.

From the checkout root, using the pinned Lean 4.19 toolchain and local mathlib build, run

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/negative-winners
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Balance Transfer; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/$file.lean" || exit 1
  done
)
```

[Balance.lean](Balance.lean) prints `balance`, `tilt`, `cyclicTerm` and `combine` in namespace `WinnerCount`. [Transfer.lean](Transfer.lean) prints `refineScores` and `transfer` in namespace `WinnerTransfer`. All six declarations use only `propext`, `Classical.choice` and `Quot.sound`. The transfer preserves **every shadow score** on correcting a price to the exact two-way target tie, assuming the primary and separating prices annihilate those scores. The five-feature construction supplies these hypotheses by hand. Convex polarity, the projection and cyclic theorems, the wall count, exposed joins, geometric controls and asymptotic rates remain mathematical arguments. There is no independent verdict on this ticket.
