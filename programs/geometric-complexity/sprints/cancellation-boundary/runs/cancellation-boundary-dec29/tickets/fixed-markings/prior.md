# Attribution and verification scope

**Status.** These are author deductions and checks. The combinatorial statements about the inventories depend only on the displayed modules and observations. The claimed geometric realization depends on prior constructions. There is no independent verdict on this combination and no priority claim.

## Closest results

* [The first return](../lift-invariance/result.md) at `e1b104c1b15018cc140d137882fe678b277cfa63` already compares proper sublists, has three terminal alternatives on one manifold, and gets eleven profiles per coupled block by varying fillings. Its [coverage note](../lift-invariance/prior.md) compares the earlier integral-slot adversary, single-meridian boxes and linking literature. Here every filling and every alternative curve is fixed. One circuit of unbounded length attains the rank bound with many settings even when *all* of its proper paired spans are identified compatibly on their named intersections. The separate whole-inventory test bounds the ambiguity even when each partial designation is compared separately.
* [Gill, Lodà and Spiga, v2, page 2 around (1.2)](https://arxiv.org/pdf/2005.03942v2#page=2) give the standard subtuple-orbit formulation of relational complexity. [Cherlin, page 2](https://sites.math.rutgers.edu/~cherlin/Paper/BinaryAffine.pdf#page=2) already points to the natural linear group example. [Freedman, Kelsey and Roney-Dougal, v2, Theorem 1.1](https://arxiv.org/pdf/2309.16111v2#page=2) state Cherlin's result for nonzero vectors, with complexity $`d+1`$ in dimension $d$ over a field of order greater than two. Indeed a basis followed by a combination with all coefficients nonzero has only independent proper sublists. Varying those coefficients directly gives many orbits. This basic mechanism is classical. Their Theorem A treats the action on lines. [Del Valle, Gill and Spiga, v1, Theorem 1](https://arxiv.org/pdf/2610.20077v1#page=2) give the affine value $`d+2`$ for $`d\ge2`$ over fields of order greater than two. None of those field examples alone gives our fixed reductions, sparse Gram matrix, paired circuit and geometric placement.
* [Churikov and Ponomarenko, v1, Theorem 1.3 and Example 1](https://arxiv.org/pdf/2011.12011v1#page=2) discuss closure of abelian permutation groups. Their example has three prime-size orbits with different stabilizers in an elementary abelian group of rank two. Up to a choice of generators this already gives the translation action with one full-support linear constraint on three slots. In particular a group acting on pairs can miss a relation on triples. Our inventory formula identifies which translations extend to ambient isometries in the paired model, then counts the possible totals for arbitrary covering families of pointer sets, including irregular option sets. The subtraction argument after that identification is elementary group theory.
* [Schulze-Pillot, v2, Theorem 1.44](https://arxiv.org/pdf/2008.12847v2#page=22) covers extension of isometries between regularly embedded free finite-rank submodules over a local ring. This gives the general full-type assertion in [circuit.md](circuit.md). In the examples the explicit skew adjoint formula also controls reductions, unused alternatives and restrictions. [Fink and Moci, v6, Section 2](https://arxiv.org/pdf/1209.6571v6#page=4) give the quotient-module data attached to sublists. Rescaling by a unit preserves cyclic subgroups. We use one actual isomorphism of the unpaired diagrams, with a separate paired comparison on proper spans.
* The [installation](realization.md) uses the first return's [geometry](../lift-invariance/geometry.md) at the above pin. In particular it uses the reviewed local source at `2e5b175566e938b4b69abae7ea8fb992f900951a` with [review](../../../../../marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) at `2a9097e08b82d3d3de73ddb2f8b922aea2abc38a`, and the [separate box splitting](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md) at `dca2972a89645dfc14b18f533c58d8437367e1e0`. Hyperbolicity uses the candidate [upstairs zero-linking construction](../../../../../marked-covers/runs/marked-covers-dec29/tickets/lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192`. Only the supplementary single-class option invokes [the contour](../../../../../marked-covers/runs/marked-covers-dec29/tickets/unique-loops/assembly.md) at `0b11c8d638ede05f612345783e455e955aa9975e`. The main comparison keeps all copies of every assignment.

## Search limits

I searched the shared program and historical records on proper sublists, rigidity and lift comparisons, semantic records on local and DOI sources and the offline academic tables on relational complexity and abelian permutation groups. I checked the above primary statements, including the recent affine comparison. The December 29–30, 2026 lookup used arXiv release 316 with the local metadata window through December 29, July 2026 Crossref-to-arXiv records and the November 10 S2AG CS v2 snapshot with its endpoint and date restrictions.

For the height paper the OpenAlex refresh showed $23$ incoming records on both the preprint and [published identifier](https://doi.org/10.1017/nmj.2021.6). For the linear-subspace paper it showed zero on both the preprint and [published identifier](https://doi.org/10.1515/jgth-2023-0262), and for the recent affine preprint zero. There were eight for each identifier of the [abelian closure paper](https://doi.org/10.1080/00927872.2021.1990307) and $23$ for [Cherlin's article](https://doi.org/10.1007/s10801-015-0636-8). These counts overlap. OpenAlex outgoing refreshes were unavailable and the CS snapshot lacked the matching corpus endpoints. I used the primary text bibliographies as well. Journal and preprint versions have not all been compared, and a zero count does not establish absence of related work.

## Replay from the checkout root

```sh
set -e
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/fixed-markings
prev="$d/../lift-invariance"
for check in atlas active orders inventory comparisons; do python3 -B "$d/$check.py"; done
python3 -B "$prev/dictionary.py"
python3 -B "$prev/lifts.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for check in Deletions Inventory; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$check.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The two Python imports from the first ticket use its sibling directory at the pin above, including the dependency of `lifts.py` on `switch.py`.

* [atlas.py](atlas.py) exercises $852$ deletion charts, a sign correction at width $12$, unpaired rescalings, all retained alternative permutations, the discrepancy and transition reconstruction. It enumerates all normalized relations in four small shapes. It samples changes in the larger ones.
* [active.py](active.py) checks $256$ masks on six slots with two additional selectors, including three strict enlargements requiring the correction. It tests dual-coordinate separation and the triangular layouts. [orders.py](orders.py) checks $15$ double transpositions at the second positive slope, $961$ small relations, $180$ deletion charts and full-list layouts through $n=176$.
* [inventory.py](inventory.py) tests the five full inventories tabulated in [inventory.md](inventory.md) by independent enumeration of the possible images of a deletion basis. [comparisons.py](comparisons.py) checks seven matching sizes and five mixed sizes, the slot walks, both raw recodings and $18$ combinations of signed directions and segment scores on one exposed factor. The two pinned scripts rerun the earlier dictionary and selector checks, including $576$ simultaneous rectangle ties at $n=16$ and $18000$ frame tests.
* [Deletions.lean](Deletions.lean) checks the square-zero formulas at modulus $121$, isometry and inverse, and the omitted-column identity. [Inventory.lean](Inventory.lean) checks the characterization, image and locality implication for an additive map given the translation model. With Lean 4.19.0 the axiom reports use `propext` and `Quot.sound`, plus `Classical.choice` for `omitted`. The construction of the paired modules, geometric hypotheses, exact rank and orbit counts, face maps and resource bounds are hand arguments. No triangulation, complete cover enumeration or independent review is provided by these tests.
