# Checks, dependencies and scope

## Replay

From the checkout root, with the repository's Lean 4.19.0 toolchain, run

```sh
set -e
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags
python3 -B "$d/audit.py"
for file in "$d/Stages.lean" "$d/../lb-residual/Cuts.lean" \
    "$d/../lb-residual-one/Charge.lean" "$d/../lb-residual-threshold/Groups.lean" \
    "$d/../lb-residual-unions/Closure.lean"
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$file")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Stages.lean](Stages.lean) checks four deterministic implications.

* `sameClique` takes the original passing clique, the lower and upper label implications, the exclusion of deletions from longer terms, and the conclusions of the three exception filters. It proves that the very same clique passes after all covered deletions. Here `mid` is the isolated intermediate mask and `endMask` also includes the outside words. A successful isolated test (17) implies the corresponding test on `endMask` by monotonicity.
* `outsideCount` bounds how many positions a surviving support can have outside the later mask by subtracting the deletions. `lose` deduces loss from the minimum and strict comparison (21). Apply them with the list of word positions, pulling the putative support back by the bijection.
* `stageExists` sums over finite trajectories with integer weights represented by multiplicity. Given decreasing minima, an error allowance covering removals on bad trials and total removals exceeding initial minima plus errors, it finds a good trial and stage satisfying the strict comparison. The application can take rational mask densities and clear denominators. Its bad trials can be charged $k$ each.

All four report exactly `propext`, `Classical.choice` and `Quot.sound` under `#print axioms`. The earlier checks of [cuts](https://github.com/amcnamara/research-complexity/blob/d96f4ed54dbc6db10fd09581d10872f16844850f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/Cuts.lean), [tree scores](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/Charge.lean), [group projection](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/Groups.lean) and [closure](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/Closure.lean) also replayed with no axioms beyond these. The probabilistic estimates, including the label and exception hypotheses, the affine argument, asymptotics, graph geometry, circuit interpretation and final application remain hand proofs. This is self-verification of parts of the argument. Independent review is open.

## Finite adverse tests

[audit.py](audit.py) uses integer counts, no random trials and no external libraries.

1. For each of all 168 increasing Boolean functions on four bits and all 16 candidate coordinate sets, use all 256 equally likely arrival patterns giving masks at densities $`1/4,1/2,3/4`$. The majority predictor at the middle density uses just the chosen coordinates. The intermediate disagreement bound in [the proof of (6)](pivots.md#outside-the-bounded-set), the tail bound (9) at each integer cutoff through four, and the product estimate from clearing coordinates in (8) hold in all 2,688 cases. Here one can use the actual gap $`1/4`$ in both transitions. The event of an outside activation with later rejection is nonempty in 2,390 cases. Counting positions inside the predictor as well breaks the disagreement bound in 266 cases. Omitting the clearing breaks its product estimate in 1,480 cases.
2. Take $`m=11`$, $`k=4`$, $`c=2`$, with the identity image and all 55 distinct qualifying supports. Enumerate all 177,147 nested mask pairs. In 135,689 the first selected minimizer differs from the sampled image. All 15,610 choices of nested masks and nonempty deletions satisfying (21) make the later word lose. At equality, even requiring the later mask to lose by itself and to avoid all deleted bits, 4,801 of 12,534 tests still pass the seed. For instance take the empty first mask, later mask $`\{5,6,8,9,10\}`$ and delete $`\{2,3,4\}`$ from $`\{1,2,3,4\}`$. The remaining bit completes the support $`\{6,8,10,1\}`$ of $`2t+4`$ modulo eleven.

These examples check the use of strict inequality and the separation of the predictor coordinates. They give no numerical estimate of the large-length threshold.

## Dependency checks

* The first closure needs error small enough for the entire polynomial circuit. The second needs it only for the list of at most $`m^{6/5}`$ edges. A fixed small failure probability per physical edge would be too large for either union bound.
* The product and image estimates on a transformed word are unconditional. Each fixed affine map sends the independent pair of samples to the same law. The separate bound on pairs of positions in $`S'`$ conditions on the untransformed experiment and uses a fresh uniform affine map. We never treat the selected minimizer as a random polynomial.
* The first bounded set of (6) is chosen before the tolerances in (7) and (8). The companion sets may subsequently be much larger. This affects a vanishing pair error. The count in (23) uses the initial reserve, so its positive constant is independent of every later density gap, bounded set size and error tolerance. The number of stages is fixed before using (12).
* Cross-word restoration in (17) keeps the outside failures for all words except at most two. This supplies the exponential weight in $`s_e`$ in the sum over words. Testing a different graph or resampling a mask for each edge would not preserve a single clique.

## Prior work and limits of the search

The controls are the [tree and threshold proof](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md), [union and order extensions](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/result.md), [seed comparison](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md) and [product sampling](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md). The physical count uses the [Bollobás set-pair inequality](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Combinatorics/SetFamily/Bollobas.html), with a direct permutation proof in (5).

[Kardeş v1, §3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) gives the family and recursive lower bound. [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) packs disjoint increasing tests with separate variable edges. [Nunley, 19 December 2026, §14](https://hexagonmath.org/pdf/2612.04373v1#page=23) also considers shared monotone edge circuitry. That argument approximates edge tests, then encodes choices of difficult edges by their endpoints to constrain the spread parameter of a test. The adjacent adaptive price bound (28) uses substitutions by constants or individual bits. Neither comparison gives the count of independent seed bits here with two global positive cofactors and one half-clique response.

The label construction uses [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7) and [Nunley §3](https://hexagonmath.org/pdf/2612.04373v1#page=6). The extra steps are the uniform interval bounds, the use of two different output widths and the average over physical edges after isolation. The bounded-set argument uses [Friedgut's junta theorem](https://doi.org/10.1007/PL00009809) in the form in [O'Donnell §9.6](https://arxiv.org/pdf/2105.10386v1#page=268) and [Margulis–Russo §8.4](https://arxiv.org/pdf/2105.10386v1#page=225). The derivative and passage from unbiased digits to product masks are given in [the pivotal estimate](pivots.md). A single distributional junta approximation would leave both the number of simultaneous threats and their behavior on the sparse probe uncontrolled.

I searched the program and public indexes by physical edges, shared monotone gates, clique projections, negation limits, threshold and junta approximation, low sensitivity and robust sunflowers. Some public vector collections were stale. I checked the academic graph in both directions for the CKR [preprint](https://arxiv.org/abs/2012.03883) and [journal record](https://doi.org/10.1007/s00453-022-01000-3), the [analysis text](https://doi.org/10.1017/CBO9781139814782) and [arXiv version](https://arxiv.org/abs/2105.10386), the Friedgut DOI and the two recent arXiv projection and negation sources above. The snapshot has S2AG CS dated 10 November 2026 with field and year restrictions, Crossref-to-arXiv data through July 2026 and arXiv changes through 25 December 2026. The Friedgut record had no local references, Kardeş had no resolved S2AG entry and the Sheshadri record had conflicting metadata. The Hexagon locator for Nunley is platform specific. I used the versioned texts above. Priority remains open.
