# Precision under adaptive measurement

MIX · rep-dec25 · cr-precision · candidate for independent review

**Feedback leaves the high-precision cost in place.** With fixed known detection and $`k=5\cdot2^b`$ positives among $`k^2`$ sites, the worst expected number of rows when the $`2k`$ balanced cells are given early is

```math
 \Theta_\theta\left(k\left(1+\ln\frac{k}{\max(1,\varepsilon k)}\right)\right).
```

Blind measurement costs $`\Theta_\theta(k\ln k)`$ throughout $`0\le\varepsilon\le1/20`$. Exact totals therefore cost the same order under both disclosure times. Each guarantee concerns all unions simultaneously, for each support and partition, with success at least $`2/3`$. Each binary mask returns a single independently thinned count. Both policies may choose masks and stop adaptively. Storage and computation are unrestricted.

* [Rate proof](precision.md) gives the hard input family, the reference experiment and a two-round upper bound.
* [Likelihood comparison](comparison.md) prices multiple additional marks in an adaptive record. Their locations are drawn from a joint posterior in the comparison. Their count is offset by changing the detection probability only in an auxiliary law.
* [Same-input loss analysis](loss.md) puts both lower bounds on one legal distribution, shows posterior disagreement approaching one under insufficient budgets and prices the report separately.

## Transfer decision

The assignment disclosed [SYNTH's nonadaptive estimate](../cr-channel/precision.md) at `0641c08163052d3d96f398b89984d357979c4c19`. After seeing that estimate and before the derivation, the prediction was that its order would survive, with adaptive elimination the first test. There was no independent pre-exposure prediction.

The order survives for the specified balanced family. The single-deletion construction itself takes linear expected rows under feedback. The decisive replacement hides locations in cells with one or two positives. A randomly promoted single cannot be told from an original double in the auxiliary experiment. To tell them apart in the real one, the full record must pay for the locations it has learned and the likelihood change under the additional marks. Both charges use the same observed path.

[cr-feedback](../cr-feedback/proof.md) at `c09ca034765a64d29b3920822905749562e9acfb` supplies the amortized address information bound, fixed-tolerance lower bounds and blind upper bound. The [blind conversion](../cr-channel/agreement.md) at `be2c05f82b19582b1dd4d5f2202d2ec803a82876` concerns a different inference from a uniform late guarantee. Our common-prior calculation uses the independent address columns directly. The [original channel](https://arxiv.org/pdf/2601.11797v2#page=5) is equation (3) of Li et al. v2. Design freedoms and output loss are specified in the rate proof. External priority remains open.

## Checks

[Check.lean](Check.lean) verifies the increasing log increments, the paired inequality and the finite posterior averaging step for any monotone coupling. [Row.lean](Row.lean) verifies the Bernoulli divergence upper bound, the change of detection calculation and the average row bound assuming the matched-mean estimate and the first two moment bounds. All five printed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. The path factorization, subset entropy, representation of the increments as likelihood ratios, matched-mean interpolation, hypergeometric coupling, hidden-set symmetry, truncation, risk and upper bounds are hand arguments.

[Finite checks](checks.py) use exact rational probability masses and floating logarithms and exponentials with absolute tolerance $`10^{-10}`$. They include 2,919 row cases and nine joint experiments with 24 terminal paths each, stopping after one to three rows. For detection $`1/2`$ and two extra marks on four originals, joint divergence is 0.242609 nats. The position contribution is 0.162256 and the path contribution 0.080353. Replacing the latter by the bound with matched occupancies gives 0.127451 for that term. The path term alone can be negative because the extra positions depend on the full path under the original law. At detection $`1/5`$ with three extras it is $`-0.003983`$. Only the joint divergence is used as a divergence.

For a full mask with 128 positives, 64 extras and detection $`1/2`$, the divergence with unchanged detection is 10.892558 nats. Centering gives 0.019020. Additional checks cover 21,000 label selections in 11,550 conditional classes, 25,200 pairs of promoted sets and 5,773 fresh-count tail bounds. The small examples test the finite identities. The label enumeration is abstract and requires no balanced site layout. The two parent replays below test the earlier stopping and deletion calculations.

## Replay

Run from the repository root with assertions enabled, the pinned Lean 4.19.0 toolchain and the built sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
dir=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-precision
python3 -B "$dir/checks.py"
python3 -B "$dir/../cr-feedback/checks.py"
python3 -B "$dir/../cr-channel/deletion.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
for file in Check.lean Row.lean
do
  src="$PWD/$dir/$file"
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
done
```

**Next decision.** Seek independent review of equation (2) in the likelihood comparison, the replacement conditional on the entire record and the uniformity of promoted singles given the augmented histogram. This concerns the [partition obligation](../../../../../../OBLIGATIONS.md) in the independent-miss application. It leaves varying detection, computational costs and the separate physical duration model outside the claim.
