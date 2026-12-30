# One transcript can keep many independently priced blocks

**MIMIC · Candidate for signed.** For three adaptive batches, unit error on all real prices, polynomial comparison and optional positive envelope budgets and ordinary maximum depth $`o(n/\log^6 n)`$, some execution requires incremental rank at least $`D_n-o(n^2)`$ for $`D_n=n(n+1)/2`$. At bounded depth the positive deficit is $`O(n^{13/7}\log^{6/7}(2n))`$. For $`d=O(n^\alpha)`$, fixed $`0\le\alpha\lt1`$, the near-full conclusion extends through $`(1-\alpha)\log n/(4\log\log n)`$ batches.

* [Theorem and finite parameters](rank.md) state the timing, formal rank, absolute error, depth loss and terminal experiment.
* [Simultaneous restriction](repack.md) proves the repeated step. After fixing the second answer at a fixed fractional deficit, at least order $`\log^8 n`$ independent blocks can reach read three on the same transcript. Different children may use the same physical coordinates.
* [Continuous box](radius.md) gives an explicit sufficient price radius with polynomial bit length even at unrestricted real observation heights. The coordinates inside this box may be arbitrary reals.
* [Integer version](precision.md) separately assumes bounded height for raw observation directions. Replacing a basis in the original coordinates keeps the required bit length polynomial for polynomial row bit length in the indicated regimes.
* [Source comparison](comparison.md) separates the two-read review, older many-read tradeoff and independent matching test. The antecedent review does not check this extension. Priority remains open.

The key change is **when to choose a single block**. Each nonfinal read is followed by a simultaneous extraction on the residual kernel. After processing each parent the remaining projection there is small, even if movements cannot be supported on individual parents. All retained alternatives have a common center value. The last observation can then be met using a single projected block. A compactness estimate for the entire extraction and uniform bounds for ordinary layers let us fix the input radius before the answers.

## Exact checks

[controls.py](controls.py) checks the following finite instances. It uses rational arithmetic and evaluations on fixed configurations.

1. At $`p=2,3,4,8,16,32`$, set $`n=2^{128p}`$, $`d=2^{8p}`$, comparison cap $`n^3`$ and fractional deficit $`1/8`$. All rounding, capacity inequalities and losses in (2) of [the parameter calculation](rank.md#parameter-choices) pass. At three reads the final order has binary length 219. These are symbolic size parameters.
2. A small nested face uses three root flags, two child flags per parent, six triples of bits and one separately priced bit. The first batch reads the price $`t\in\{-1,-H\}`$ of that last bit, where $`H=2^{240}+1`$. It is always optimal to leave the bit off. The only ordinary gate in the test is $`g=\max(0,t+H+1,t+H+1)`$, with a repeated winning slot. The second batch reads $g$, redundant rows and the following three vector differences for six price vectors ordered $`a,b,d,c,e,f`$. Each vector has three singles and three pairs. Use $`\rho=-1/t`$.

```math
d-b,\qquad e-\rho(a+b),\qquad f-\rho(b+c).
```

The three differences are fixed to zero. The formal increments across all three batches are $`1,19,12`$. The second read has actual slope rank 18 after fixing $t$. Each parent projection of this 18-dimensional kernel has dimension 12 and there are no nonzero single-parent movements.

3. The root and child selection rewards are $`10^6`$ and $`10^4`$. At the root use $`2s-s^2`$ for flag sum $s$ and penalize every set bit in an inactive parent. In the first parent use the same rule on its two children. In the second reward the second flag and penalize the first flag and all data in that first child. In the third give no reward. The literal coefficients for all pins are in `selectors`. All 512 flag choices give just the intended active alternatives $`a,b,c`$. In particular the second parent loses one child and the third loses both.

4. The third batch observes $`b-\eta a`$ and $`c+2a`$ with redundant rows, using $`\eta=H`$ for $`g=1`$ and $`\eta=1/H`$ otherwise. Vary the three surviving vectors by multiples $`(1,\eta,-2)/\max(1,\eta)`$ of the same vector supported on the second and third bits and their pair. Center the better conditioned of $`a,b`$ at a first-bit reward of 100 before reading. For all 125 price triples with entries from $`-2`$ through $2$ on each path, the answers stay identical on that path and all selected scores agree with the two-bit target plus the common offset. There were 12,000 word checks, including 694 cases where a suppressed word had data score at least 100. This checks the choice of a common answer and the need to exclude inactive alternatives. The miniature face uses disjoint data positions to exercise the restriction identities, without asserting the large-dimensional packing threshold at this size.

5. Three changes of an integral basis in 12 raw coordinates give determinants of absolute value two at every step. Children reuse some raw positions. Every lifted unit price satisfies the frozen rows, integrality, equality of old and new raw substitutions and common scale. The [matching control](comparison.md#baselines-and-the-first-missing-implication) compares 15,625 two-star price tuples against direct branch choices, with 361 branch ties.

## Verification boundary and replay

[Repack.lean](Repack.lean) verifies selection of simultaneous readings from the local premise and the residual dimension bound. [Coordinates.lean](Coordinates.lean) verifies preservation of disjoint row counts inside one child, surjectivity with raw frozen rows, compatibility of the rescaled lift and telescoping of dimension debits. [Margins.lean](Margins.lean) verifies uniqueness of a bad separated tuple, the diagonal norm estimate from a mixed difference and the dimension bound for the two small singular subspaces. All nine printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. The geometric exposure, choice of a uniformly bounded inverse, column reselection, probability estimates, asymptotics, adaptive induction, determinant bounds and terminal probe application remain written proofs.

Replay from the repository root with Lean 4.19.0 and the sibling mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/third-batch
python3 -B "$ticket/controls.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for module in Repack Coordinates Margins
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$module.lean"
  done
)
node --test graph/test_markdown_math.cjs
```

**Next decision.** Independently challenge the iteration on a kernel with overlapping projections and unequal local flag counts. Check that the inverse is bounded for the full list before later answers and that the finite version needs disjointness only within each child. For more rounds the next quantitative gap is preserving larger orders at each extraction. For unrestricted work the missing implication is a reason cheap representations must avoid full-rank reads or pay for processing them. The rank bound alone permits reading all $`D_n`$ prices immediately.
