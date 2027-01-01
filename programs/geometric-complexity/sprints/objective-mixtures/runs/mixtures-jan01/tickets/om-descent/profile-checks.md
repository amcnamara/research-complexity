# Evidence for the bounded-pattern control

[Proof](profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40`. Author checks on one mixture family with its common target winner.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/profile_checks.py"
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Profiles.lean"
)
node graph/github_math.cjs "$`d/profiles.md" "`$d/profile-checks.md"
```

[Exact arithmetic](profile_checks.py) uses all 15 partitions of six labels into pairs. Use each pair as an allowed mask of size two. On every partition test an equal mixture, weights $`2^{-60},2^{-120},1-2^{-60}-2^{-120}`$ and a pure mask. Across these 45 rows the checks cover all 22,830 leaf assignments in the selected tests, including collisions. They compare the total expected bit error against the summed disagreement and check the margin separately for every label and leaf. The finite projection list and $`\xi=1/100`$ are specific to these instances.

For the equal mixture on consecutive pairs, the first proposed threshold ties the middle score. The second succeeds. The left child then succeeds at its first threshold. The code checks the actual masses, supports and deficits of this test with 138 inequalities, using one attaining choice and all 729 terminal assignments, varying earlier choices. Some nonterminal choices are untested. The replacement identity is checked independently on all 245,760 choices of a true mask, a provisional binary list, six word bits and the two mode bits. Unpriced bits cannot change these entries.

[Lean 4.19.0](Profiles.lean) proves both clamping identities at a separated threshold, the penalty estimate at a first wrong turn, the finite expansion (7) with signed coefficients, the absolute bound for one mass correction and the payment equality for one label. All five axiom lists are confined to `propext`, `Classical.choice` and `Quot.sound`. These lemmas assume their displayed local hypotheses. Generic projections, simultaneous separation, tree selection and counting, induction on masses, extremality and the full dictionary accounting remain hand arguments.

## Comparisons

* [DENSE, segment result](../om-dense/segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` supplies (9). Its two readings per label handle support size two and serve an additional hidden-width requirement. Our control for bounded patterns handles more rows with no such width requirement.
* The [triangular check](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md#dimension--confirmed) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` records backward bounds and interval elimination. [Sanyal and Ziegler, arXiv 0710.2162v1, definition 2.9 and proposition 2.10](https://arxiv.org/pdf/0710.2162v1#page=6) give the block triangular deformation and preservation of product type under sufficient scaling. The simplex totals in (6) use the same triangular geometry. The present argument needs no general preservation theorem. It establishes positive totals, the exact loss on every column, interval penalties for the chosen projection and payment for wrong assignments.
* The [independent rank review](../om-check-rank/review.md) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec` confirms the signed rank necessity used to test this same body on the full simplex. That review covers neither the diameter version nor this bounded-pattern control.

I checked the programs index and local semantic matches on triangular lifts and deformed products on 1 January 2027. The legacy local index reported staleness. The academic graph identifies both [the published DOI](https://doi.org/10.1007/s00454-009-9146-6) and arXiv `0710.2162`. I checked the preprint statement and citation samples under both identifiers, with no reference edges returned. Coverage includes arXiv 316 through 29 December 2026, the CS portion of S2AG from 10 November 2026, July 2026 Crossref links and selected updates. The journal numbering and much earlier literature remain unchecked. Priority and independent verification of the bounded-pattern result remain open.
