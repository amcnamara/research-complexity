# Replacement lower bound and coverage

**REPLACE · [recourse](../../../../../../OBLIGATIONS.md) · author candidate.** No independent verdict. The [unrestricted cubic question](../../../../SPRINT.md) stays open. This work covers the necessary structural conditions. The construction part of the ticket was outside the authorized scope and was left unexamined.

## What changed

In every polynomial-width replacement of $`C_n+Q`$, fix the rows with slack $`(t-1)(t-2)`$ on the binary hull, where $t$ counts intersections. Choose any maximizing translate at each row and arbitrary common word preimages within each group. Each inequality contributes a matrix across rows and words. Except at an exponentially small fraction of disjoint cells, **every positive contribution comes from a matrix of ordinary rank at least a constant times** $`n^2`$. This also holds after splitting the row functions for each inequality among exponentially many spaces as quantified in [the proof](pairs.md) at `137b6e3cc491dc671307fc0bba16480108457be5`. The proof works with signed functions and no size bound on higher intersections.

[The first support bound](support.md) at `f7b89984bd52a60765ee73878f0d3dda19a18bf4` treats the sprint's original single forbidden level. There even $`D^{3/2}`$ common spaces of dimension at most $`k/32`$ cannot supply the exact payments on most disjoint cells of the indicated restriction. Both arguments retain the full vertex, offset and cross matrix. For the padding calculation see [the earlier evidence](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. The source comparisons in the two proofs leave priority open.

## What prevents a cubic charge

Equation (9) of [the two-level argument](pairs.md) bounds readings that cancel a change of translate on a fixed coordinate set. Small sets can overlap freely in the list test. If the sets are disjoint, a putative $`o(D^{3/2})`$ physical budget allows only $`o(n)`$ sets of the necessary quadratic size. To reach the decision by counting these sets would require $`\Omega(n)`$ disjoint large sets or an equivalent bound controlling reuse.

There is a concrete obstruction at the level of this test. The whole coordinate set always cancels the centered change of translate by the cross equations, for *all* prices in the test. Its common readings already contain the needed quadratics, whose span costs at most $`D+1`$ dimensions. Thus the test alone imposes no multiplicity on this one large set. Likewise $G$ uses of the same width $r$ give $`rG`$ in the grouped comparison, while the lift still pays $r$ physical inequalities. The [reviewed physical baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` remains in force. A further lower-bound step would have to exploit constraints beyond the dimension of these readings. No bound on that extra cost is claimed.

## Verification of the two-level proof

[Pairs.lean](Pairs.lean) checks the following claims with Lean 4.19.0, trust level zero and warnings as errors.

* `count` proves the erasure injection and cardinality comparison for an arbitrary family of tagged sets, including all pairs across the two sides.
* `matchings` proves that the cyclic matchings sum to the whole table. A uniform cyclic matching suffices for both averaging arguments.
* `charge` proves the moment inequality for any finite adaptive tree with zero-branch multiplier in $`[1,2]`$ and reciprocal one-branch multiplier, with the bit law of the proof. This handles both the capped first charge and the unit second charge.
* `combine` derives (1) from the conditional estimates and the two scalar lower bounds on logarithms.

Each `#print axioms` lists `propext`, `Classical.choice` and `Quot.sound`. These lemmas leave the probability conditioning and independence, connection to the subspaces, estimates of logarithms, and application to the polytope as hand arguments.

[check_pairs.py](check_pairs.py) uses the rational elimination and finite spaces in [check.py](check.py). It exhausts 287,928 weighted outcomes on two, four and six labels. It checks prediction along cyclic matchings, the two stages of dimension charges, the containment of all marked outside errors among the charged pairs, the conditional success bound from forbidden matchings and the individual mask toggles. In the first stage it uses the rational chord bounds $`2^t\le1+t`$ and $`2^{-t}\le1-t/2`$ on $`[0,1]`$. Three test families and sizes had positive miss mass. The finite checks test the mechanism, with asymptotics coming from the proof.

Run the following from the repository root. [Verification of the first proof](verification.md) at `54183daa321ae57418e6e8da627193fc7de9b404` gives the separate single-level coverage.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace
python3 -B "$t/check_pairs.py"
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
cd lean
LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Pairs.lean"
```
