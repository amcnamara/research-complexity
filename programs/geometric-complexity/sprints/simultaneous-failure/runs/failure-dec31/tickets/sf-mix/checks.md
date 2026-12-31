# Verification and scope of the mixture result

The [section bound](sections.md) and its [recourse consequences](recourse.md) are author arguments. They use no assumed virtual upper bound. A hypothetical subcubic sequence enters only in the consequences of (7), the gain test and the shared record argument. There is no result on the unrestricted cost beyond the prior baseline here.

## Checks

* [Mixed.lean](Mixed.lean) checks `FailureMix.deletePair` for every finite symmetric zero-diagonal array with zero row sums. This is the deletion of the matched endpoints in (4). `FailureMix.translate` takes the scaled dual identity with a nonnegative factorization of the translation-dependent remainder. It gives factors on the augmented row set, their signs, the scores increased to a uniform unit shift, and the count $`b+\mathrm{rank}_+(G)+1`$ when given a minimizing factorization. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The sampling and separation arguments, moment realizability, existence of support multipliers, quantifiers over lifts and application of the rank theorem are outside these declarations.
* [moments.py](moments.py) checks the within-block expectation behind (4) by exact polarization on alternating cycles. At sizes four, six and eight it checks 4, 144 and 900 ordered tests over all 3, 15 and 105 matchings, respectively. The exact multiplier on these tests is $(r-2)/(r-3)$. In two blocks of four signs it checks 144 pin, pairing and orientation choices for (6), with a small rational mean change both within the surplus block and across blocks. Here the odd density correction can be taken linear. In three blocks of four it verifies simultaneous constancy of six physical pair readings and all twelve score-column entries on two logical bits. This last example uses a smaller signal mass and proportionally smaller one-block masses. These are arithmetic tests of the proof steps, with no inference from small sizes to (1).

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mix
python3 -B "$d/moments.py"
(
  file="$PWD/$d/Mixed.lean"
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file"
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Closest comparisons

[The earlier mixture argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/mixtures.md) at `594fd602220e6fbd72ac01eaf55c79ed240f4120` requires the external pair columns to span the internal changes for its general compensation rule. [The adverse marking](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/limits.md) at `8647f8ee2d78c23f94331abf62fb4b2fa0730884` measures actual internal pairs. Here the whole direction space is prescribed. The signed blocks are selected afterward. The allowed common row shift permits variation on the single-block surplus components. Balanced mixtures then absorb the remaining error simultaneously. [Selection by exposed faces](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c` instead avoids specified direction spaces. A hard section parallel to a prescribed space need not be a face.

The rank input is [Braun and Pokutta, Theorem 4.4, ECCC revision 5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), [Algorithmica 76, 2016](https://doi.org/10.1007/s00453-016-0132-0), external published, with the local [grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e`. Its scope is the rank lower bound from the two prescribed levels. [Kaibel and Weltge, Theorem 1 and Section 3, v6](https://arxiv.org/pdf/1307.3543v6#page=3) concern the unrestricted ordinary hull and the exact zero pattern. [Aboulker et al., Observation 5, v2](https://arxiv.org/pdf/1806.00541v2#page=2), [Operations Research Letters 47](https://doi.org/10.1016/j.orl.2018.12.001), use projections and faces for minors. Neither statement supplies a hard section parallel to an arbitrary real kernel. These two comparisons are not additional premises.

The local comparison used the programs index, lexical and semantic search across the available collections, and the academic graph on 31 December 2026. Terms included measured pairs, common face mixtures, balanced slices, equicut polytope and virtual extension complexity. The cumulative shard reported stale data. I checked the published proofs directly. The academic snapshot included arXiv metadata through 29 December, the partial 10 November S2AG CS snapshot and July Crossref matches, with selected OpenAlex updates on 30 December. I checked references and citations under the Algorithmica DOI, the correlation minor preprint and DOI, and the virtual formulation preprint and DOI (program V1). The CS graph did not resolve the minor paper's journal DOI, and the journal search for the rank input had incomplete references. I checked the ECCC theorem and the preprint statements above against public copies. Other editions, unindexed literature on sections of cut bodies, and later corrections remain possible. No priority claim.
