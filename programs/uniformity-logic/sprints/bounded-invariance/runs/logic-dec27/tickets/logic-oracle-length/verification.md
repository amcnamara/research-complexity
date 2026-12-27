# Verification record

[Claim and construction](length.md) · [Additional advice bounds](advice.md) · [Source comparisons](prior.md)

**Candidate for independent review.** The machine and oracle claims are mathematical derivations. The checks below address finite trials, aggregate bounds and scheduling. There is no randomness in the final oracle. An initial segment can be extremely expensive to compute. Deterministic and nondeterministic machines get only the charged oracle interface.

## Replay

Run from the repository root with the project's Lean toolchain and graph dependencies available.

```sh
set -eo pipefail
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
d=$p/tickets/logic-oracle-length
f=eaa4402520b36eeb742822d662dc4bb589f2e7fb
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
git show "$f:$p/tickets/logic-proof-prescribed/Diagonal.lean" |
  (cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true --stdin)
(
  cd lean
  for file in Budget Schedule
  do
    "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/$file.lean"
  done
)
```

Tested with Python 3.14.0 and Lean 4.19.0. The two new Lean files import only `Std.Tactic`. The pinned file imports `Std`. The proofs checked with warnings fatal.

## Formal scope

**Capacity and margins.** In [Budget.lean](Budget.lean) the input functions are counts on integer budgets. The hypothesis `thin F` says that for every multiplier and every threshold there is a larger budget exceeding that multiplier times its count. It needs no computable rate.

* `squares` derives this property from the small lower limit of the width sum on squares and a sublinear count at the other scale. `envelope` sums $`2F(\lfloor R/2^e\rfloor)`$ recursively by halving. `thinCount` proves that the accessible count inherits the property given this bound, monotonicity of $F$ and $`F(x)\le2x`$.
* `cheapScale` passes to the clocks $`D(2n+1)^j`$ for $j=1,2$, using monotonicity of $H$. `both` proves the two strict inequalities required of the numbers of vectors and candidate addresses, at arbitrarily late blocks for each type of challenge. This includes rounding the allowed advice down and paying for shorter strings. `short` gives the alternative probe bound for the polynomial raw field.
* `savings` and `bounded` prove the integer inequalities for the [variable savings rule](advice.md#a-single-family-of-stages-against-all-larger-savings), assuming the advice fits and the price is at most a constant times the total width for boundedness. The asymptotic estimates producing these premises and the interpretation of the address envelope are by hand.

**Adaptive trials.** I replayed the pinned [Diagonal.lean](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/Diagonal.lean) from the individual comparison. Its `stage` theorem is used as follows. One tree runs all unary inputs with a common assignment and list of advice strings, its leaves returning output vectors. Keep only questions about the remaining raw bits as tree nodes. Each path has at most $`(n+1)p`$ such nodes. Give a candidate list of raw addresses for every triple consisting of a length, flag and word in range. The vector and probe margins put the data under the theorem's hypotheses. After choosing the missed vector, change only the selected addresses required for that vector. Its `stable` lemma permits the adaptive queries. This interpretation and application of the pinned theorem are by hand.

**Delay.** [Schedule.lean](Schedule.lean) verifies the table recursion in [the order test](order.md). The predicate `Valid` assumes sound detections, eventual detection of each true defect and arbitrarily late defects for every fixed index. Then `defeats` finds a true defect at an input still assigned to that index. `block` verifies the chunk arithmetic, `sublinear` the width bound in the limit and `scale` the clock growth. The actual simulations, time of tabulation and contradiction from a permanently correct index are hand arguments.

The printed dependencies for `Budget.thinCount`, `Budget.short`, `Budget.squares`, `Budget.savings` and `Budget.bounded` are `propext` and `Quot.sound`. `Diagonal.stable` prints `propext` alone. All the other printed theorems list `propext`, `Classical.choice` and `Quot.sound`.

## Finite checks

[checks.py](checks.py) uses exact integer calculations. It neither constructs the infinite oracle nor gives a running-time estimate by sampling.

* Exhaustive reconstruction of a first word with a separate absence bit passed on all 65,814 subsets of single-length binary words for $`0\le h\le4`$. Replacing a minimum-word bit by the existence of a word with that bit set gave the wrong result on 65,778 sets. The existential bits were correct in every singleton case.
* Small adaptive trials gave four flag assignments against eight targets, and 126 joint trials including variable advice against 512 word tuples. Only 30 and 78 distinct raw probes occurred respectively. After inserting missed raw words every trial kept its transcript and missed the chosen tuple. A full-width code can index the entire target set, providing a control where the counting gap disappears.
* For widths with dense bursts, using $`n=2^b`$ at $`b=32,64,128,256`$ with $D=7$ at the linear exponent gave an upper envelope too large to certify the gap. Those adverse choices remain in the test. Moving into the gaps gave strict margins on all four sampled clock and advice combinations. For [the savings example](advice.md), using the larger envelope in place of $H$ gave multipliers 6, 17 and 38 at $D=1,3,7$ respectively, at each of $`\log_2 n=128,256,512`$. They depend on the sample parameters.
* The converse packing test used 11 overlapping dyadic intervals with 14,329 distinct channel and input pairs. The script also checked larger-scale padding, 1,984 chunk decompositions, and 35 successful delayed transitions in a finite schedule.

## Remaining checks

For an independent review, first try to encode several target bits using many differently padded unary queries, then test whether a fresh raw word can be queried through a summary whose answer was fixed at an earlier stage. These target the address count and strict length descent. Also check the reuse of the same finite list of machines in the width converse and the actual costs of recovering the square-root index in the short unary example. No machine-level compiler or full recursive-oracle semantics have been formalized.

A separate quantitative question is which oscillating savings profiles are possible when the allowed advice is shorter only on selected lengths. The present lower bound uses eventual domination so that every allowed list at some stage is tried. A concentration of the required savings away from all its selected blocks would evade that step.
