# Evidence and replay

**Candidate, pending independent review.** The [degree-101 conversion](slack.md) and [linear-time counterexample](sparse.md) answer the two questions. The [criterion](criterion.md) uses a different oracle layout for tighter setup bounds and widely separated ranges of large slack. The [disjoint-window argument](packing.md) identifies an obstruction that needs no monotonicity. [Prior work and priority](prior.md) are separate from verification.

## Commands

Run from the repository root using the Lean toolchain pinned in `lean/lean-toolchain`. The two historical checks read the exact original files from Git.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
d=$p/tickets/logic-oracle-slack
python3 -B "$d/checks.py"
python3 -B "$d/packing.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  lean --version
  lean -DwarningAsError=true "../$d/Delay.lean" || exit 1
  lean -DwarningAsError=true "../$d/Grid.lean" || exit 1
  git show "aaba142e6bd5d70ffab28385f9f78297d4e56960:$p/tickets/logic-oracle-empty/Empty.lean" |
    lean -DwarningAsError=true --stdin || exit 1
  git show "3b5eb71bfca0f0757d688658f7a8bb3387a74801:$p/tickets/logic-oracle-setup/Setup.lean" |
    lean -DwarningAsError=true --stdin || exit 1
)
```

## Formal coverage

All four Lean runs passed with warnings as errors on Lean 4.19.0.

* [Delay.lean](Delay.lean) checks the integer recurrence, its upper bound and lower increment, and the strict margins for every finite $t$ on both sides of $n$. `root` proves the power comparison by integer arithmetic. `exact` takes the least-root upper-bound property of the rounded radius as input. The local exponentiation threshold allows comparing the exponents 9,999 and 10,000. `finite_choice` takes a good $Y$ in the specified range, regularity up to $Y$ and size hypotheses, and proves existence of an admissible degree with a safe query. Its index $a$ equals $j-4$ in the notation of the criterion.
* [Grid.lean](Grid.lean) uses $`\lfloor\sqrt{\log_2(n+2)}\rfloor=\lfloor\sqrt{\lfloor\log_2(n+2)\rfloor}\rfloor`$. Root floors are specified by neighboring squares. `mesh` uses just the ceiling inequality and those floors. `bracket` includes the next-block endpoint. `fallback` places both polarities in the allowed window. `eligible` and `Slot.decode` check packing and digit uniqueness when the leading bit determines the width. `linear_charge` checks the lower address separation and upper length for one point, and `quadratic_charge` checks the square separation. The formulas choosing the layout and charging the second query are in the mathematical proofs.
* For the printed results, `SlackDelay.increment`, `bound`, `gap`, `root`, `SlackGrid.mesh`, `bracket` and `eligible` report `propext` and `Quot.sound`. The remaining eight printed results add `Classical.choice`. All printed results in the historical files use subsets of those three axioms.

## How the earlier finite lemmas apply

[Empty.lean](https://github.com/amcnamara/research-complexity/blob/aaba142e6bd5d70ffab28385f9f78297d4e56960/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-empty/Empty.lean) proves a general `EmptyClock.diagonal` lemma for monotone rows and protected adaptive query trees. In the [new row count](sparse.md#count-entire-visible-rows), use **row length** $U$ in the older structure's `K` field, and $`1+\lfloor\log_2 K\rfloor`$ in its `H` field. Zero-pad each shorter row on the left and extend constantly after its represented entries. Decode the represented slots with the same fixed padding. The resulting pattern budget is $D$. The common payload count can be taken as $`2^{m-e-2}`$ by using the first that many payloads at each length. The candidate times in increasing order are $`m+1,m+5,\ldots,2m-3`$. The hypothesis on their number follows from $`2Dw\le m/8\lt m/4`$. Agreement away from the candidate raw word is exactly agreement of all reachable summary replies and all other raw answers. The older address-specific lemmas are unnecessary.

[Setup.lean](https://github.com/amcnamara/research-complexity/blob/3b5eb71bfca0f0757d688658f7a8bb3387a74801/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-setup/Setup.lean) gives the conditional finite `Chain.diagonal` lemma for the [layer argument](criterion.md#count-only-slots-that-can-change). Its lists contain only the counted slots. Replies at omitted horizons below $m$ are fixed. The chosen accepting branches give the witness condition because they cannot reach another address in their own layer. Raw avoidance gives the path condition. The width hypothesis $`4D(2w)+4\le m`$ follows from $`16Dw\le m`$ and $`m\ge8`$. Both historical instantiations are mappings on paper. The files do not import or mechanically combine the four results.

The machine semantics, exact implementation by transition lists, asymptotic counts, arbitrary-length oracle construction, resource conversions, and general packing argument remain paper proofs. No end-to-end formal theorem or independent verdict is claimed.

## Finite tests

[checks.py](checks.py) matched explicit head moves and restored counters to the delay polynomial in 64 traces at degrees one through four, including initial acceptance and reply resets. It checked the exact integer margins at degree 101 on 87 bounds and 1,032 endpoint tests for the general degree selection. The linear layout passed 79,680 address checks and 537,120 threshold comparisons, including floor changes and the last two inputs of each tested grid interval. There were 131,070 quadratic packing tests and 12 symbolic budgets computed without constructing the enormous trial lengths.

The adaptive test uses two **synthetic** rows of four points each and 512 bounds. One row can change in response to a negative reply from the other. The 25 monotone cut pairs included all six realized pairs. Avoiding just the empty table would have exposed 80 of 128 candidate words. Avoiding every simulated path preserved all 65,536 tested transcripts. The largest equal-table class had 32 members. This tests the combinatorics and charged addresses. The predicates are not claimed to be the machines of the small indices used in the test.

[packing.py](packing.py) compared greedy and exhaustive disjoint counts on 27,802 blocks. Dropping the extra grid points failed the required two-sided distance test in 12,804 cases. The full grid passed all cases. The separate numerical placement test checked 33,562 strict cuts. The programs do not simulate the infinite construction.

## Next decision

Independent review should first attack the exact transition counts and the count of entire rows in the charged model. For the stronger criterion the critical test is a dense earlier block whose summary addresses are long but whose horizons are small. For a distinct follow-up, decide whether the [polynomial packing condition](packing.md) suffices for unrestricted oscillatory slack. The obstacle is obtaining a realizable acceptance clock when a numerical schedule may take longer to compute than its own output time.
