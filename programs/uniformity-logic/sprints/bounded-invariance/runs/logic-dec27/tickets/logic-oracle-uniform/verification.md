# Evidence and limitations

**Status.** Candidate for the oracle obligation. The two [clock separations](uniform.md) are proved on paper. The [proof-system consequence](translation.md) and [program-level transfer](scope.md) use those same oracles. No result about the unrelativized endpoint or independent novelty is claimed. A separate reviewer has not checked these proofs.

## Replay from the repository root

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-uniform
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Uniform.lean")
node graph/github_math.cjs "$d"/*.md
```

### Lean

[Uniform.lean](Uniform.lean) passes under the pinned Lean 4.19.0 toolchain using `Std.Tactic`. A trial is a finite binary query tree. Its result means only that an absence assertion was made within the cap. The following implications are formal.

* `replay` preserves a deterministic outcome from agreement on just its adaptive path.
* `prefix_eq` proves agreement below a fresh marker when any difference there would require an acceptance discrepancy at a smaller horizon.
* `delayed` proves the address inequality from $`m\ge 16`$, $`m\le 4x`$ and $`T\le m^{2d}`$, with $`x=4w+2`$.
* `uncharged` uses replay and soundness to exclude both a mark and a timely assertion on an uncharged visit. `charge_interval` proves that a charged index is below $e$, accepts by $T$ in the final oracle and cannot accept strictly before $m$ there. `distinct_charge` excludes a later charge to that index.
* `count_labels` and `surviving_column` show that one of the $e+1$ columns has no charge, mark or timely assertion on any visit, over an arbitrary type of visits. The schedule ensures that it is visited each round. `exceeds_eventual` checks the extra-power argument for an unbounded subsequence on a fixed source.

The `#print axioms` output for `replay` contains `propext`. For `delayed` and `exceeds_eventual` it contains `propext` and `Quot.sound`. For `prefix_eq` and `surviving_column` it contains those two and `Classical.choice`.

The Lean proof assumes the machine locality and monotonicity laws, the dependence of short discrepancies on smaller horizons, the cap and charge witness, the uncharged decision rule, prefix preservation, soundness and disjointness for visits to different columns. The proof of those premises from the oracle construction is on paper. There is no machine-level formalization of the recursive construction, the schedule, the inspector time analysis or the two transfers.

### Finite checks

[checks.py](checks.py) uses Python integers and symbolic words. It checks structural examples independently of the Lean model.

* It round-trips 15,200 distinct addresses through the integer decoder and matches all 8,268 canonical lengths below 65,536 against direct enumeration.
* It checks 132,355 combinations of threshold and bound, including immediate acceptance, never accepting, bucket boundaries and the slack-three implications at positive times.
* It checks 9,216 delay inequalities at the left endpoint and four tests of closed-interval membership, including $e=0$.
* A three-visit example charges indices one and zero in order. The first change is on a negative indicator for a source whose acceptance itself uses a negative indicator. Keeping the accepting side leaves the column **unmarked**. The next visit keeps a marker, then a third uncharged adaptive replay would force a false assertion. The test checks agreement of the first prefix through length 79,507 and placement of a later interval over an older delayed address. The example uses abstract local predicates and illustrative widths. An initial fixture with $m=16$ failed the required payload count for the chosen cap. The corrected $m=28$ meets it, as enforced by an assertion.
* It tests 685 small path bit strings with both flags and the inclusive bound map. This checks the comparison encoding, without implementing a general graph evaluator.

These finite checks do not exhaust all trial programs or establish asymptotic bounds.

## Decision for the endpoint

A lower bound restricted to computably bounded exponents, even **eventual** ones, needs a further argument before it excludes arbitrary polynomial time per fixed description. Such an upgrade cannot hold at all recursive membership oracles in this charged model. The first example isolates why controlling eventual degree alone does not give effective full time bounds. The second precludes even that degree control. Independent review should attack the persistence of a charged acceptance under nested summaries and the universal search over alternative translators.

A distinct remaining comparison is whether effective time on every bound for globally empty machines alone can fail to give effective time on every pair. Both examples here lack the weaker premise. This is the [non-halting case](scope.md#prior-results-and-what-changes) of particular interest for the distinction between effective proof translation and fully effective inspection.
