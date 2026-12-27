# Verification of the threshold tests

From the repository root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-thresholds
python3 -B "$ticket/nested.py"
python3 -B "$ticket/formal.py"
```

## Local law

The [rational replay](nested.py) numbers pair positions by masks $10$ and $01$. It checks normalization for each label, cancellation on averaging, and invariance of each skip atom when the still unmeasured bit is changed. The calculation uses a fixed third input since $`(J,w)`$ ranges over all reconstructions at either value.

For a signed gap $z$ toward truth, the probability of hitting $D$ before $`-D`$ is

```math
\frac{1-3^{-(D+z)}}{1-3^{-2D}}.
```

The expression is harmonic for the biased walk with endpoint values zero and one. Apply it separately to each bit for both transitions from the preliminary gap to the low gap and from the low to the high. Enumerate every pair of majority signs at each stage, including all reversals. Conditional likelihoods are cross-multiplied against the product pilot law, and again against [the reweighted law (8)](coupling.md#nested-posterior-test) after conditioning on each possible label and reconstruction. The pilot likelihood depends only on the current gap and sign, even if the exact path is retained. All checks use fractions.

| Target $p$ | Gaps $`(d_0,d_l,d_h)`$ | Wrong first label on a relevant group, per group | Skip |
|---|---|---|---|
| $1/3$ | $`(1,2,4)`$ | $7/54$ | $29/54$ |
| $1/3$ | $`(2,3,5)`$ | $2/27$ | $16/27$ |
| $1/3$ | $`(4,7,9)`$ | $46/1107$ | $692/1107$ |
| $5/16$ | $`(1,2,4)`$ | $515/4096$ | $2125/4096$ |
| $5/16$ | $`(2,3,5)`$ | $37/512$ | $293/512$ |
| $5/16$ | $`(4,7,9)`$ | $215/5248$ | $6335/10496$ |

These are the ideal sampling probabilities. The following budget check separately covers replacing completed bits by estimates.

## A finite instance with raw storage

Use $`n=65536`$, preliminary gap two, completion gap six, $`p=5/16`$, and $20$ fair bits per categorical draw. There are at most eight candidate outcomes plus a residual slot on the first draw and at most eight outcomes on the second. More precisely each draw has at most four reconstruction atoms since one coordinate of $s$ is fixed. The combined rounding loss is at most $`16/2^{20}`$. The error allowance for estimation and rounding is $`a=3/730+16/2^{20}`$. The expected skip fraction is at least $`293/512-a`$. As in the [maximum cost proof](coupling.md#maximum-cost-and-individual-errors-with-raw-storage), use

```math
s_*=\lfloor n(293/512-a-1/32)\rfloor,\qquad T=2(19n-4s_*)=2208888.
```

The skip-count shortfall has probability at most $`256/n`$ by Chebyshev. The signed-reply shortfall has probability at most $`3T/(4n^2)`$. The resulting bound on every question for every input is

```math
5/16+a+256/n+3T/(4n^2)=251544722857/783831531520\lt1/3.
```

This example uses $196608$ report bits. It intentionally exceeds the required rate to test the observation and timing part in isolation. The [rate obstruction (9)](coupling.md#what-fails-at-the-required-rate) explains why this implementation cannot simply be compressed to the original rate while preserving its label law.

## Formal checks

[Thresholds.lean](Thresholds.lean) ran under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [driver](formal.py) uses the built sibling `../math` checkout, checks toolchain and package pins and treats warnings as errors. All three `#print axioms` results used only `propext`, `Classical.choice` and `Quot.sound`.

* `Thresholds.adaptiveBound` proves the conditional product bound in [the adaptive prediction test](pilot.md#why-interleaving-does-not-eliminate-the-test). The inductive type `Play` allows any remaining index and separate continuation trees after correct and incorrect guesses. Its node payoff is the mean multiplier applied to continuation payoffs. The proof assumes the supplied per-index lower bounds on the conditional mistake probabilities.
* `Thresholds.reversal` proves [the switching estimate (3)](bounds.md#a-cost-for-switching) with explicit additive slack, from the joint cost inequality and bounds for the two wrong masses.
* `Thresholds.pilotPrice` combines approximate signed balance, mass, the read charge and the prediction inequality to give the coefficient in (10) with additive slack.

The reference-law comparison, identification of the posterior risks, entropy argument, sampling scheme and budget proofs, including the limiting arguments, remain hand proofs. All checks are by the author.
