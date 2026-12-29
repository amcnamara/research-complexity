# Checking the cost of misleading checkpoints

[Search.lean](Search.lean) verifies the weighted selection and expense argument in [the path protocol](checkpoints.md#finding-a-trial-with-few-false-returns). It uses natural numbers by multiplying *all* weights by two after each unsuccessful operation. Thus a positive reply leaves the earlier weights unchanged and doubles the later ones. A negative reply doubles the earlier weights and zeros the rest. A wrong trial doubles all surviving weights except the removed one.

* `ordered` proves that the surviving weights are nondecreasing. `positive_gap` and `negative_gap` prove that each used cut has every surviving weight to the right at least twice each weight to its left. `preserve` keeps that property after any further operation.
* `available` and `choose` prove that on any surviving search state there is a heavy candidate or a balanced cut without this gap. Such a cut is necessarily fresh. The hand proof allows any balanced fresh cut.
* `shrink` proves the one-step expense. `budget` proves $`8^f\le 2^e L7^f`$ for every sequence of $f$ unsuccessful operations with $e$ positive replies strictly later than the true interval. It allows **any** such replies. Applying the freshness fact gives $`e\le h`$ in (2).

This is an arithmetic lemma for an abstract search with a distinguished correct candidate. The transcript implementation, rank dictionary, reverse test and endpoint verification are hand arguments. Run from the checkout root with the pinned Lean 4.19.0.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap"
(cd lean && lean -t 0 -j 2 -DwarningAsError=true --root="$work" "$work/Search.lean")
```

All eight `#print axioms` reports use at most `propext`, `Classical.choice` and `Quot.sound`. No independent review credit is claimed.
