# What feedback costs for thinned counts

**Candidate for independent review.** The [hand proof](proof.md) gives worst expected row costs $`\Theta(k)`$ with the partition known at acquisition and $`\Theta(k\ln k)`$ with disclosure after stopping. It allows feedback, a random stopping time and unrestricted storage in both cases. The [loss comparison](loss.md) shows that below those orders simultaneous success tends to zero on one legal prior. It also separates report length at the same row budgets.

This addresses [partition](../../../../../../OBLIGATIONS.md) in the one-count application, with $`n=k^2`$, $`k=5\cdot2^b`$, $`2k`$ balanced cells and known fixed detection probability strictly between zero and one. The guarantee is joint accuracy within fixed $`0\lt\varepsilon\le1/20`$ on all unions of one partition with probability at least $`2/3`$ for each support and partition. The partition is independent of experimental randomness given the input. The two-pool duration model has different observations and accounting.

## What changed

The prediction before testing was that the logarithmic separation would persist. The first challenge was a history forcing equalities between addresses. Three equal bits already violate the old variance condition. Larger groups give a realized count carrying unbounded conditional information. A uniform bound at each history would be false.

The replacement is a conditional row bound with an extra term depending on information learned about individual blocks. The same positive tilt works for every block. Summing the extra terms over time uses independence only **before** measurement. This gives a uniform charge per expected row even though the posterior need not factor.

* The [parent](../cr-early/thinning.md) at `7447d7c7989c14988897824cf4a52ef41b61ce37` supplies the fixed-occupancy Poisson comparison, the address family and matching nonadaptive constructions. The new step is the feedback converse.
* [Li et al., equation (3), v2](https://arxiv.org/pdf/2601.11797v2#page=5) supplies the count channel. Their default nonadaptive design and exact recovery loss differ from this adaptive partition question. External comparison and priority remain with SYNTH.
* The historical [posterior total correlation test](../../../../../../../../metrics/information-dec20/i20-coins-regular-tests.md#posterior-total-correlation) at `1ee749ecd979c513dc205b87f6dea3f411067f8a` uses a sublinear entropy gap in a block simulation problem. Here only its sign is needed, and no simulation theorem is invoked.

## Verification and replay

From the repository root, use Python with assertions enabled. The Lean command uses the locally installed mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the project's pinned Lean 4.19.0 toolchain.

```sh
dir=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-feedback
python3 -B "$dir/checks.py"
python3 -B "$dir/../cr-early/thinning.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
src="$PWD/$dir/Check.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
```

[Lean](Check.lean) checks the binomial shift and reciprocal, expected log inequality, Bernoulli divergence inequality including deterministic inputs, and `block_charge` with explicit joint and marginal moment assumptions. It also checks the scalar deductions `row_bound` and `amortize`. All six printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic interpretation of the sums, Poisson inequality, data processing, chain rule, entropy comparisons, stopping limit, partition reductions and upper bounds remain hand arguments.

[Python](checks.py) uses rational probability tables and floating-point entropies in nats. It checks all 64 binary membership patterns on each of eight reached three-bit posteriors per detection value, including empty and deterministic pools. At horizons zero through five the sums of row information agree with entropy drops at the stopped leaves to $`10^{-10}`$. The policy has 17 leaves with all lengths from one to five. For this three-bit control the disagreement threshold is $`1/10`$.

| Detection | Expected rows | Joint information | Summed marginal information | Posterior disagreement |
|---|---|---|---|---|
| 0.1 | 2.824025 | 0.084103 | 0.065071 | 0.858189 |
| 0.5 | 2.515625 | 0.539882 | 0.416870 | 0.735069 |
| 0.9 | 2.660025 | 1.476558 | 1.376783 | 0.340433 |

For $`k=320`$ and detection $`1/2`$, a branch with probability $`2^{-741}`$ gives conditional row information 1.916997 against the earlier variance-based bound 1.193147. The layout check covers 500 column-distance cases. The parent replay covers 670 pool sizes, 89,230 histogram comparisons and 28 layouts. Finite tests are diagnostics.

**Next decision.** Independently challenge the conditional charge, the passage to a stopped record and the use of one blind record for separate possible disclosures. The argument gives no sharp rate for varying detection and makes no efficiency claim.
