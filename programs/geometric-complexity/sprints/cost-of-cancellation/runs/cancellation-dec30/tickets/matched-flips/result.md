# How well can one read assigned flips?

**TENSOR · signed · author candidate.** On a genuine triangular product graph the **best** advantage over chance tends to zero, even with the original allocation, both changing banks, exactly the required penalties and one fixed backward line per slot. A vertex-only choice of auxiliary words reads perfectly with the same calibrations. All gates that can ever receive assignments can fit in the counting budget. **The entire balanced graph is still quartic.** Whether such hiding is possible in a balanced graph of counting size with polynomially many lines remains open.

## Test and scope

Take the [parent signed table](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md) and [matched test (12)–(15)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md). Let $G$ count each physical binary maximum once in a deterministic acyclic graph for scalar correlation support on all real prices. Allow arbitrary signed real affine operations, biases, skips, depth and reuse. The product examples are tractable comparison families. Pointwise sublinear error on each dilation ray suffices by homogenization. Allow every choice of actual full-dimensional incident continuations, including different choices at the same winner. Random subsets are a measurement law after fixing this table.

The two binary banks have sizes $t$ by $m$ and $q$ by $m$. Set $`d=tq`$, $`e=m^2`$, $`l=\min(t,q)`$, $`N=de`$, $`D=n(n+1)/2`$. Balanced sizes have $`t,q,m=\Theta(n)`$. The anchored mixed identity [(8)](advantage.md) has the original output and input coordinates of $`X\mapsto (A-A_0)X(C-C_0)^\top`$. At each matched destination, single-pair flips assign $e$ distinct strict labels. A label can occur at many destinations. A fixed average threshold advantage for even one reference and matching implies $`\Omega(n^3/\log n)`$ maxima at polynomial line count by the parent. This ticket tests that premise.

## The obstruction

* [Product (1)–(6)](product.md) gives an all-real choice among products of tetrahedra. Each flagged score uses a common sum less all the other local terms. At the tested ties the common computation counts positive markers. No losing subtree or helper tie can change a reading.
* [Optimized advantage (7)–(11)](advantage.md) gives $`\Gamma_l\sim1/\sqrt{\pi l}`$ after optimizing every reference, positive subbox, matching, determinant assignment, individual reversal and incident word. Each assigned label reports a signed count. Resetting unused rows to the reference gives perfect auxiliary readings. The changes lie in the common transposed raw kernel. A [modified product (23)](rewiring.md) preserves the optimum even over all affine rewiring with the comparison functions fixed. Changing those functions permits perfect readings with fewer gates.
* [Folded counts (40)–(44)](folds.md) give a second implementation with best advantage $`\Theta(1/\sqrt l)`$. Across **all** references at most $`e(1+\lceil\log_2 t\rceil)`$ labels can be assigned. At balanced sizes their common computation costs $`O(D\log D)`$. The other terms still require payment. The total $`3de+o(de)`$ is within a factor $`3+o(1)`$ of minimum for the one-line subclass by the separate dimension test.
* [Budget controls](budget.md) achieve vanishing advantage at actual counting cost in the original price scale with only $`\lfloor\sqrt{\log_2 n}\rfloor`$ rows per bank. This matching is too short for the desired gain. A balanced binary variant is within $`7/2+o(1)`$ of minimum over all redesigns in its larger native dimension $`\Theta(n^4)`$.

## What a small redesign must satisfy

These separate tests apply to **any** graph furnishing the measured identity. Use actual backward covers modulo arbitrary separate functions of either bank. For the following asymptotic statements take balanced sizes and polynomially many affine lines per participating slot. The gate counts do not add.

| Test | Consequence |
|---|---|
| [Actual readings (13) and repairs (14)–(16)](repair.md) | Mark labels whose mixed coordinate can change when other matched pairs are reset. An average deficit of $`\eta e`$ in their forward rank gives actual advantage at least $`\eta/2`$. Sparse combinations annihilating the changes can retain tests even when every label is marked. |
| [Invisible switches (17)–(20)](walls.md) | Within a fixed winner, collinear switching gradients and open ties give kernel generators. Bounded treewidth of a support graph certifying their projected changes suffices for $`\Omega(n^{5/2}/\sqrt{\log n})`$ gates. |
| [Input subspaces (21)–(22)](directions.md) | For any subcubic tree with maximum cut overlap $`\tau`$ of the two forward row spans, $`G=\Omega(n^3/(\sqrt{\tau+1}\log n))`$. |
| [Continuation changes (24)–(25)](changes.md) and [joint calibration ranks (30)–(34)](joint.md) | At $`G=O(D\log D)`$ every space $`B\subseteq K\subseteq\ker U^\top`$ between the measured changes and the kernel of the transposed forward matrix needs tree connectivity $`\Omega(n/(\log n\log\log n))`$. The proof prices simultaneous choices of which pair to flip. |
| [Vector (26)–(29)](conditioning.md) and [scalar (35)–(39)](scalar.md) response spaces | At counting cost, partition labels into groups of size at most $s$. Even after orthonormalizing the scalar functions inside each group, the sum of their projectors has at least $`(1-\epsilon)N`$ positive eigenvalues at most $`O_\epsilon(s\log^3 n/n^2)`$. |
| [Exempted gates and angles (45)–(46)](angles.md) | Remove a set whose centered aggregate leaves $`\Omega(N)`$ target dimensions. If one binary tree on the $b$ remaining labels of height at most $`\lceil\log_2 b\rceil`$ has $`O(G\log^2 n)`$ principal cosines strictly between $`1-2^{-1/3}`$ and one in total at its merges, then $`G=\Omega(n^3/\log^{3/2} n)`$. The empty exemption is allowed. |

**First gap and next decision.** The allocated single-pair tests give no economical way to implement the unassigned corrections in the balanced product. Conversely none of the width or angle hypotheses is forced by the gate count alone here. Test the centered aggregate of all labels with nonzero own calibration in a competitive graph. If it misses a constant fraction of the target directions, test the remaining labels by (45). If it can have almost full span, the next test is to price changes in the output directions of the assigned gates themselves. The product control has aggregate span at most $e$. No bound for general positive lifts, finite price boxes or complexity classes follows.

## Verification and attribution

[Sources](sources.md) identify the dependencies, closest primary comparisons and remaining index gaps. Priority is open. [Scores.lean](Scores.lean) proves the paired threshold success count in (10)–(11) given the signed-sum reading. [RankCut.lean](RankCut.lean) proves (34) for arbitrary linear maps, including a cut after earlier restrictions. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero reported only `propext`, `Classical.choice` and `Quot.sound` for both. Graph validity, combinatorial selection, tree partitions, spectral bounds and other deductions remain hand proofs.

[Exact checks](checks.py) passed for three graphs with 130, 131 and 130 maxima. Each used 1,024 direct scalar comparisons, all 256 small settings, six winning options with two perturbation orders, and 4,096 forced assignments. They also checked joint readings, all sign and subset choices through size eight for the unary statistic, 2,080 adjacent fold boundaries and the folded formula through size nine with equal bank heights. At eight rows the unary and folded optima were $`3/16`$ and $`81/512`$. These computations are finite tests.

Replay from the checkout root with the sibling Mathlib build present.

```sh
set -e
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips
python3 -B "$T/checks.py"
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for file in Scores RankCut
    do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/$file.lean"
    done
)
node graph/github_math.cjs "$T"/*.md
```
