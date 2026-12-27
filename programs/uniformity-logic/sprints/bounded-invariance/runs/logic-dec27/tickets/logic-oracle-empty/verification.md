# Verification of the empty-source separation

**Candidate for the oracle obligation.** The [clock theorem](empty.md) and [auxiliary cost test](auxiliary.md) have paper proofs. The finite diagonal argument has a conditional Lean proof. Independent review and priority remain open. The [scope note](scope.md) identifies the precise earlier question, the approximation comparison and the limit of the inference.

## Replay from the repository root

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-empty
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Empty.lean")
node graph/github_math.cjs "$d"/*.md
```

## Formal coverage

[Empty.lean](Empty.lean) imports `Std.Tactic` on the pinned Lean 4.19.0 toolchain. A finite query tree represents each deterministic trial through its cap. The terminal values are a yes, a no or a timeout. The proof uses only the first two possibilities for timely decisions.

* `address_bounds`, `address_unique` and `visible_table` prove the strict size inequality for recursion, injectivity of the summary layout and inclusion of all reachable addresses in the counted table. `one_exception` proves uniqueness of an interval whose endpoints disagree using only monotonicity.
* `cut_spec`, `code_bound`, `same_table` and `decode` give a numerical code and recover the bits of any table of monotone rows. Extend a source's row by zeros before its first legal level. Positions $`0,\ldots,K-1`$ correspond to levels $`1,\ldots,K`$. `pattern_budget` checks the bound by $D$.
* `probe_count` sums the lengths of the adaptive paths for all $mD$ simulations. `fresh_word` and `reserve` select a payload at **each** candidate time outside the union, before partitioning the candidates. `replay` uses agreement only on a simulated path. `hidden` proves preservation of the resulting verdict in the world containing the reserved payload.
* `crowded` obtains a long ordered sublist with one code. `spacing` proves a lower bound on time differences in this list. `diagonal` proves `Wrong B ∨ Slow B`. Either a possible world gets an incorrect timely decision somewhere in the block, or one world has timeouts on every input within radius $w$ of its first time. A single candidate and a single payload witness the whole interval.

The proof takes as input a `Block`. In particular, it assumes times in the block spaced by at least four, more than $2Dw$ candidates, more than $mDT$ distinct payloads per time, a sufficient code budget, monotone rows, query size and count bounds, and agreement off the chosen raw word when a pattern represents that world's table. The paper supplies these facts. At each time one can use just the first $`2^{m-e-2}`$ payloads to obtain the common lower bound. The adaptive-tree argument follows the replay principle of the [previous Lean work](https://github.com/amcnamara/research-complexity/blob/f666876f3fdb1279220060ffc33f410b3b2fe4c3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-uniform/Uniform.lean) with separate verdicts and timeout here.

The machine interpretation, bounded oracle evaluation, diagonal schedule, eventual growth inequalities, infinite prefix preservation, running times and auxiliary compiler are paper arguments. The Lean result does not assert these premises. Its finite existence proof uses classical choice. The paper uses exhaustive finite choices for the recursive oracle.

The `#print axioms` reports for `address_unique`, `visible_table`, `same_table` and `diagonal` list `propext`, `Classical.choice` and `Quot.sound`. The reports for `pattern_budget` and `probe_count` list `propext` and `Quot.sound`. The proof of `one_exception` is axiom-free.

## Finite tests

[checks.py](checks.py) checks the following concrete cases independently of Lean.

* Decoding all lengths below 524,288 gives exactly the 54 canonical addresses in the direct enumeration.
* There are 335,400 combinations of source index, first time and bound. The cases include time zero, empty sources, powers of two and one step to either side. They check the exact decision, the single-interval condition and the factor-two approximation. Across the tested sources and first times, 754 cases use an ambiguous interval.
* Eleven values $`10\le r\le 20`$ pass the exact scale, payload and pattern inequalities using logarithms of powers of two.
* A smaller block uses $m=2048$, four variable levels, three variable source rows and all $125$ monotone tables on those rows. The remaining rows and earlier levels are fixed. One row reads a negative reply to a lower-level summary, including the extra reply step. The test runs 256,000 adaptive probe sequences, then reserves a marker at each of 512 lengths. The resulting patterns distinguish two groups of 256 first times. On three representatives of one group the test replays the transcript at every bound separating its extremes. Either timely bit would be wrong on an extreme. Choosing the median in the timeout case covers the interval $`[2938,3192]`$.
* For 132 framed description and horizon pairs, the initializer model reconstructs both fields and checks the counter scan length, suffix states and padding. Block widths one through five occur.

The smaller trial models symbolic oracle words and charges query lengths and replies. It exercises local threshold predicates. Full machine execution is outside this test. No finite experiment establishes the asymptotic result.

## Remaining questions

The first independent test should try to break the common transcript by letting a low-index source make nested queries about other descriptions. Check especially that no summary outside the counted rectangle can be asked within the cap. The setup estimate also depends on a specified encoding. It would be useful to narrow the gap between the sufficient singly exponential empty-source setup and the lower bound $`2^{\Omega(L^2)}`$ along a sequence of auxiliary code lengths. This comparison is separate from the ordinary unrelativized question.
