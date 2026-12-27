# Replay and limits of the high-depth evidence

See [the earlier verification record](verification.md) for the image and transcript bounds. The following checks concern [error incidences](packing.md), [the controls](controls.md) and [the single-query construction](rows.md). All three are candidate hand proofs awaiting independent review.

## Commands

Run from the repository root, with this checkout's Lean 4.19.0 and prebuilt sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
t=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber
python3 -B "$t/edges.py"
python3 -B "$t/row_check.py"
node graph/github_math.cjs "$t"/*.md
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Incidence.lean RowBudget.lean; do
    (cd lean && "$HOME"/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$t/$file")
done
```

## Incidences and controls

[Incidence.lean](Incidence.lean) checks the last counting step of (5). Given uniqueness of collision corners, the allowed pair set, recovery of a cube from a false rejection and its pair, and the lower bound on false rejections in each cube whose corner is rejected, `DistinctFiber.incidence` gives $`Lh\le E_+h+E_-P`$. The affine restriction, choice of pivots, cube count, path argument and conversion to conditional errors remain hand proofs.

[edges.py](edges.py) gave the following finite checks.

* Exact prefix error rates at $`2\le w\le10`$ include an exhaustive list check at $`w=2`$. There the false acceptance rate exceeds $`1/3`$. Both errors are below $`1/3`$ for $`3\le w\le10`$. The script checks round schedules and their failure budgets throughout this range. For the simpler hard block at $`w=256`$, a general small-circuit description has 12,066,470 bits, below the 16,777,216 available bits.
* All 20,160 invertible linear maps on four bits send each nonzero difference uniformly to the nonzero vectors. For the mixture of projection and constant acceptance, the worst error on 1,820 distinct four-element sets is $`2/7`$. A fresh bucket round preserves common elements and satisfies its disjoint-set expectation bound in an enumeration of 90,368 bucket assignments with ordered set pairs.
* At $`w=2`$ we obtain 6,912 cubes with no pivot and 1,008 with one pivot bit fixed by a parity equation. The maximum multiplicity for collisions is one in each case. For distinct lists the maxima are six and three respectively. These small examples exercise the recovery and disagreement counts outside the size hypotheses of (5).

## Grouped rows

[RowBudget.lean](RowBudget.lean) checks four implications in `DistinctRows`.

* `sharedMask` gives the Boolean identity for using one common table, zeroed on groups with no hits.
* `cleanLower` bounds $`(1-\theta)^P`$ below given $`P\theta\le (1-\theta)(T-1)/2`$ and $`\theta\lt1`$.
* `tail` proves the exponential Markov step for a finite seed space given a bound on the exponential moment.
* `witnessCost` sums the costs, assuming the hit terms use at most $`\delta s/32`$, all setup costs at most $`\delta s/8`$, the retained fraction is at most $`1-\delta/2`$ and $`R(A+1)\le s(1+\delta/4)`$.

The output of `#print axioms` is empty for `sharedMask` and lists `[propext, Classical.choice, Quot.sound]` for the other three lemmas and `incidence`. The proof of independence, evaluation of the moments, existence of the hard table, general circuit construction and asymptotic verification of the numerical premises remain handwritten.

[row_check.py](row_check.py) evaluates the witness gates on all 512 addresses for all 4,096 hit patterns on six pairs and two groups. It uses six of eight rows with four columns, so the check includes unused addresses. The computed table equals the required output and the number of gates is within the stated expression in every case. The tiny template was arbitrary and carries no hardness guarantee.

For the separate encoder charge, the script distinguishes all 90 flags from six pairs and 15 possible one-dimensional kernels on lists of four words of four bits. Just 61 lists with at most one nonzero word suffice to separate them. At the four budget sizes below it checks that prescribing one 1 per group still leaves more free bits than the description bound and that $`G^2 T\lt Q`$, sufficient for the retained seed mass to exceed $`1/2`$. The general counting proof for flags is handwritten.

The same script separately evaluates the integer budgets at $`w=2^k`$ without instantiating the list or table. It uses $`T=2^c`$ for deficit $`c=2w-r`$ and the rational choice $`\delta=(1-1/(2T))^{T(T-1)}`$. The inequalities $`-x/(1-x)\le\ln(1-x)\le-x`$ give

```math
-\frac{T-1}{2}-\frac{T-1}{2(2T-1)}
\le \ln\delta\le -\frac{T-1}{2}.
```

The extra term has magnitude below $`1/4`$, placing this choice in the interval in (6).

| $k$ | $c$ | Upper cost divided by $`n^2`$ | Result |
|---:|---:|---:|---|
| 32 | 2 | 2.170390 | Bound insufficient |
| 512 | 1 | 0.780800 | Fits |
| 2048 | 2 | 0.919642 | Fits |
| 8192 | 3 | 0.992353 | Fits |

Ratios are displayed rounded. The comparisons use exact arithmetic and charge $`GT`$ hits and $`\lfloor(1-\delta/2)R\rfloor`$ rows. At the last three sizes the script also checks the sufficient numerical inequalities in `witnessCost`. The first row records a failure of the upper estimate. A smaller circuit could still fit there. None of these costs includes the encoder or the target decision circuit itself.
