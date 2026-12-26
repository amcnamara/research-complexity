# Controls and verification

Throughout use the [same pivotal event](entropy.md) under independent fair labels. All examples below have $`c=0`$ and $`2P`$ nonconstant coordinates and use fixed wiring. Gates count binary AND and OR with free wires and fan-out. None is claimed to implement a HALF-CLIQUE placement.

## Disjoint sorted blocks

Take $`P=k^2`$ in $k$ blocks of $k$ labels. Sort each block into the vector of its positive thresholds and repeat the entire vector twice. This costs at most $`2k^3`$ gates by the recurrence for adding each bit to the prefix thresholds. Summing the ranks gives exact conservation. A conjunction reduces to at most one threshold per block, the strictest one. At an accepting word the block contributes pivotal labels exactly when the selected positive threshold is attained with equality. Then every one in that block is pivotal.

Consequently at least $`\lceil k/8\rceil`$ blocks must be tight. For each block the probability of a particular count is at most $`2/\sqrt k`$ by the central binomial estimate. A union bound over the tight blocks gives at most $`2^k(2/\sqrt k)^{\lceil k/8\rceil}`$ for large $k$. Conversely require rank $`h=\lceil k/2\rceil`$ in every block. The event with all counts exactly $h$ has probability at least $`(k+1)^{-k}`$ since this is a mode. Thus the largest mass here is $`\exp(-\Theta(k\ln k))`$.

For that same fixed conjunction the exact number of words in the event is

```math
\sum_{\substack{0\le j\le k\\8jh\ge k^2}}
\binom k j\left(\binom k h\right)^j
\left(\sum_{i=h+1}^k\binom k i\right)^{k-j}. \qquad (8)
```

Here $j$ is the number of tight blocks. The global control without locality is different. Sort all $P$ bits at once and duplicate, costing at most $`2P^2`$. One median threshold contributes all present bits as pivots at its boundary, of probability $`\Theta(P^{-1/2})`$. The coordinate arity there is $P$.

## Overlap

**Rows and columns.** Sort once by rows and once by columns of a $`k\times k`$ grid, for at most $`4k^3`$ gates. Each input occurs essentially in $`2k`$ outputs, and only one rank in each orientation changes per insertion. At acceptance the pivots are the union of the present labels in tight rows and columns. They must occupy at least $`k/16`$ tight rows or at least $`k/16`$ tight columns to reach the required count. Within either orientation the blocks are disjoint. The preceding argument in each orientation and a union bound give the same exponential order as an upper bound. Requiring only row ranks attains the order. Independence between the two orientations is unnecessary.

**Almost all outputs can share the same inputs.** Combine $k$ seed bits by AND, keeping the OR at each comparison. Feed the resulting bit into a binary tree. At each branch compare a current wire with a fresh bit and propagate both sorted outputs. Split leaves in breadth-first order until all $`P-k`$ other labels have been used. Duplicate the final vector including the earlier ORs. This costs $`2(P-1)`$ gates. It is a version of [the essential incidence example](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/force.md#incidence-and-certification-are-different-counts).

Every one of the $`2(P-k+1)`$ leaf positions depends on **all** $k$ seeds. For any seed set all others high and set the fresh bits on a chosen path to the neutral values for the operations on that path. The maximum arity is at most $`k+\lceil\log_2(P-k+1)\rceil`$. A comparison preserves total weight, so even a seed insertion changes exactly two positions. This disproves any deduction of small essential incidence from the insertion count. The proof of (2) uses the latter only, so also covers any fixed conjunction here.

## Verification boundaries

[Pivots.lean](Pivots.lean) proves the following finite steps using real arithmetic.

* `pattern` and `opposed` prove the local two-bias probability comparison and its sum over any finite list of derivative patterns. Use $`4bt^2\le1/2`$ on each support of size $b$.
* `paying_fiber` gives a surviving exposed pattern of deficit at most $`D-H/32`$ with $`H=\gamma^2R`$. Its inputs include the chain rule, the lower bound on squared uniform mean loss, the two mean inequalities, $`pD'\le H/32`$ and discard at most $`H/32`$. Squaring (6) gives the required $`M H`$ lower bound.
* `total_cost` telescopes the simultaneous debits for density increments and exposure. `preserve` proves the remaining pivot fraction exceeds $`1/16`$ from the normalized recurrence and the cumulative limits.

All five declarations report only `propext`, `Classical.choice` and `Quot.sound`. The underlying distribution identities, derivative interpretation, integration, marking argument, asymptotics and native transfer are hand proofs. The imports were present at the pinned revision for this ticket. Reproduce with Lean 4.19.0 in an already built project at that revision. From this directory set `mathlib_project` to its path and run

```sh
file="$PWD/Pivots.lean"
(
  cd "$mathlib_project" || exit 1
  lib=.lake/packages/mathlib
  test "$(git -C "$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b || exit 1
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0 || exit 1
  for dep in Data/Real/Sqrt Algebra/Order/BigOperators/Ring/Finset Tactic/Linarith Tactic/Ring Tactic/Positivity Analysis/SpecialFunctions/Log/Basic
  do
    test -s "$lib/.lake/build/lib/lean/Mathlib/$dep.olean" || exit 1
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  lean --trust=0 -DwarningAsError=true "$file"
)
python3 -B controls.py
```

[The finite controls](controls.py) remove constants and order the remaining output functions to test every three-bit increasing vector obeying (1), up to output permutation. They check all 92 vectors, 5,888 conjunctions and 14,642 nonempty families at pivotal cutoffs from one to three. They check the two-bias inequality with $`t=1/8`$, and the conditional means and entropy accounting on 117,136 splits. Counts and polynomial tests are exact. The entropy checks use floating point tolerance $`10^{-10}`$.

The script checks (8) directly through side four and computes block counts through side 128. For the grid requiring all median ranks it gives the following counts. The last column instead refers to the common seed tree on the same number of bits.

| Side | Words | Grid accepts | Grid accepts with enough pivots | Minimum essential occurrences per seed |
|---|---|---|---|---|
| 2 | 16 | 7 | 6 | 8 |
| 3 | 512 | 34 | 33 | 16 |
| 4 | 65,536 | 7,343 | 7,134 | 28 |

These sizes test the identities. They are far below the asymptotic regime of (2).
