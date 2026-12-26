# One feedback step attains the early duration

MIX · cr-rounds · rep-dec25 · [partition obligation](../../../../../../OBLIGATIONS.md) · **candidate hand proof**

**Yes.** At $`T=n`$, $`d=10`$ and $`\varepsilon=n^{-1/4}`$, early disclosure saves a factor of order $`n^{1/4}`$ with two acquisition batches. With a single preset batch, knowing the partition has no effect on the order.

| Partition available | One batch | Two batches |
|---|---|---|
| Before measurement | $`\Theta(n^{7/4})`$ | $`\Theta(n^{3/2})`$ |
| After measurement, unlimited storage | $`\Theta(n^{7/4})`$ | $`\Theta(n^{7/4})`$ |

The second batch is the first one that must know the partition in our construction. The first list can be blind. At the optimal early order **both** batches require order $`n^{3/2}`$ worst expected duration, even if the first is allowed to see the partition. Their worst inputs need not coincide.

Use the [original two pooled counts](moments.md#model-and-physical-inputs), masses capped at $`n^{-1/2}`$, unknown damping and efficiency, and one charge per shot of its integer duration. Each batch fixes its entire list before seeing its outcomes. The per-input, per-partition probability of answering **all** unions simultaneously to tolerance is at least two thirds. The partition is balanced and independent of the experimental randomness given the input. Storage and computation are unrestricted.

## The wider claim and how it is proved

For large $n$, $`d=10j`$, $`1\le j\le n/40960`$, $`24\ln n\le T\le n`$, $`0\lt\varepsilon\le1/4096`$, put

```math
 B=\frac{d n^3}{T^2\varepsilon^3},\qquad
 H=\frac{d n^2}{T\varepsilon^2},\qquad
 L=\frac{d^2 n^2}{T^2\varepsilon^3}.
```

The early two-batch price is $`\Theta(\max(H,L))`$ throughout this range. This matches the proposed fully adaptive early order in [cr-prefix](../cr-prefix/decision.md) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe`. The [blind review](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` gives order $B$ even against adaptive lower-bound competitors, with a two-batch upper bound. Hence the two-batch ratio has order $`\max(d/n,\varepsilon T/n)`$. The earlier [timing verdict](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf` checks the fixed-tolerance bounds of cr-early at `f811b73867047803d167a13f3fec04392fc4fefd`. These verdicts do not cover this ticket or the smooth split in cr-prefix.

| Record | Key step |
|---|---|
| [Preset calibration](moments.md) · `ad898652823e4a191490414276bfa2c62c3b6156` | The second moment of a localized smooth estimate has an exponential upper tail in the scale times mass. A large-site request pays for complete streams of length $T$, regardless of where the first hit falls. |
| [Two batches](two.md) · `acda83b236e4d6f8ee6aa0d8aca50aae274e1204` | Prepare small-site weights at uniform labels before seeing any hits. Two terms in the replica count control sampling and clipping separately. All pooled masks run alongside the large-site requests. |
| [Converse](lower.md) · `a1b294afd3b14155560adc8fe7460506aa51ae87` | A fixed list has no information for selecting its own masks. For list costs $`x,y`$, the normalized sum $`(x+y)/B+xy/H^2`$ is bounded below by a positive constant, including on policies with rare long lists. |
| [One batch](one.md) · `1cfc558b6bdf8d38870174e8f294ddef6c3d79ea` | At the test point independent estimates on windows of the duration-one probability attain order $B$ even before the partition is known. The wider one-batch upper bound has an extra term. |

I developed cr-prefix and knew the proposed adaptive rate before this assignment. At the first checkpoint I recorded the possibility of reaching it with randomized scales and the competing risk that rare hits would demand a third list. The original method used waits to construct a weight and **then** pooled with that weight. Running a long follow-up after each hit would still leave the pooling step. Here the pooled coefficients come entirely from batch one. The only second-batch estimates triggered by hits contribute directly to the report. This also addresses the [hour-two concern](../../reports/2026-12-26-062058-hour-two.md) at `999968dad2921c0b3516d95a0bf77e022c82ad7d` about conditional calibration cost. The compact inverse used for saturated sites is inherited and still needs independent review.

## Controls and representation loss

For direct Bernoulli counts with means $`p_i`$ and unit cost, one preset list already gives the early price $`\Theta(d^2/\varepsilon^2)`$ and the blind price $`\Theta(nd/\varepsilon^2)`$. Average order $`d/\varepsilon^2`$ shots per cell or per site respectively. The sum of cell variances is at most a small multiple of $`\varepsilon^2/d`$. The [calibrated lower bounds](../cr-tolerance/calibrated.md#lower-bounds-with-calibration-available) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1` allow arbitrary feedback. The same orders apply to the oscillator with all site parameters except the masses given in advance. The [signed quadratic correction](../cr-tolerance/calibrated.md#low-degrees-in-a-known-cell) uses independent counts with shared signs fixed in advance. The [series samples](../cr-tolerance/calibrated.md#one-random-label) draw their degrees and labels before measuring and pay every trial. At the test point both controls therefore cost order $`n^{1/2}`$ early and $`n^{3/2}`$ blind already with one batch. The earlier independent-miss experiments observe a different random variable and supply no duration bound here.

For the [sprint diagnostic](../../../../observation-loss.md) use the very same fixed partition and block prior as in the converse. Write $Z$ for the full record with tape and partition, or for any report with its decoding side information simulated from that record. Below the respective lower thresholds the mean sign error fraction is at least $`7/16`$, including after the first list alone at the two-batch optimum. For posterior sign probability $v$, the probability of a difference between two posterior draws is $`2v(1-v)\ge\min(v,1-v)`$. Their TV equals $`(4096\varepsilon/99)`$ times the fraction of signs that differ. Hence the probability of a discrepancy above $`2\varepsilon`$ on some union is at least

```math
 D_Z(2\varepsilon)\ge\frac{7/16-198/4096}{1-198/4096}.
```

The nearest-list sign test gives the one-third impossibility. Half this disagreement bound alone would be insufficient. With the two-batch construction at suitable constants, tune the unrounded error to half tolerance and failure at most $`1/12`$. Comparing two posterior draws to the same answers then gives $`D_Z(\varepsilon)\le1/6`$ at completion. The bounds also hold for a rounded report by reserving part of this tolerance for rounding. Under the calibrated paired prior the same argument replaces $`198/4096`$ by $`2/64`$.

For the block prior the midpoint vector has squared Euclidean risk $`(4096\varepsilon/99)^2/d`$ even without data, vanishing at the test point despite the first-list obstruction. Keeping the complete record makes the compression term of the squared-loss decomposition zero. An exact-input control followed by a constant report places the entire midpoint risk in that term. With the partition known at encoding a single rounded histogram of $`O(d\log(1/\varepsilon))`$ bits suffices at the stated exposure. Each union takes at most $d$ additions, and listing all answers costs $`2^d`$ entries. No claim about the computational cost of the smooth inverses is needed.

## Provenance and priority

The closest model results are the pinned tickets above. The antithetic difference is an existing technique. See [Blanchet and Glynn, 2015, Theorem 1 and its construction](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6), [conference record](https://doi.org/10.1109/WSC.2015.7408524), [Wang and Wang, JMLR 2023, Algorithm 1](https://www.jmlr.org/papers/volume24/22-1468/22-1468.pdf#page=8) and the [preprint](https://arxiv.org/abs/2204.04808). We prove the needed moment bounds with the physical stream costs. Generic unbiasedness does not price the precommitted observations, clipping error and pooled duration.

The December 26 UTC search included repository evidence, semantic paper search, academic titles, public primary texts and citation neighborhoods for the conference DOI and Wang preprint. Keywords included two-batch estimation, adaptive pooled counts, antithetic multilevel estimation and functions of expectations. The local S2AG CS snapshot is from November 10, with arXiv changes through December 25 and partial July Crossref links. The conference record had 57 local S2AG citing entries but no outgoing references. The preprint had 15 citing entries and 64 references including the conference work. Coverage and edition comparisons remain incomplete. Priority is open. This is a structural result for the stated channel.

## Replay

Use Python 3.12 with mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout. Run at the repository root.

```sh
R=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25
F="$R/tickets/cr-rounds"
py=.research-cache/venv/bin/python
"$py" -B -Werror "$F/checks.py"
"$py" -B -Werror "$R/tickets/cr-prefix/checks.py"
"$py" -B -Werror "$R/tickets/cr-late/check.py"
for file in "$F/Check.lean" "$R/tickets/cr-prefix/Check.lean" \
  "$R/tickets/cr-early/Counts.lean" "$R/tickets/cr-timing/Selection.lean"
do
  src="$PWD/$file"
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
done
node graph/github_math.cjs "$F"/*.md
```

* [Checks](checks.py) · `75183876e90603eef526d3a1b36f3ad6d64ddd23`. At 100 decimal digits 252 physical settings gave 204 small and 72 saturated inversions, including 24 overlaps. Exact tests enumerate 26,232 full-stream outcomes, 36 antithetic difference levels for a scalar window and 64,512 fixed-mask score cases. There are 162 rounded two-batch schedules with 22,161 scales, 45 tiny-tolerance cases and 207 one-batch controls. Four sizes are on the requested asymptotic sequence. Budget checks set absolute multipliers to one and round normalized error bounds upward on a dyadic grid. A replay with exact sums gave the same decisions. The two earlier Python programs also passed. These checks cover components, without simulating an entire optimal experiment.
* [Lean](Check.lean) · `d17feac43871864878211a2ceb0dd980d025d80c`. `Preset.wait` checks the truncated geometric identity. `rareList` bounds the charge for a random list correlated with posterior divergence. `cellVariance` uses `centered` for the one-cell contribution, and `scale` verifies the summable bound in (6). The four new axiom reports and ten earlier ones in the replay list only `propext`, `Classical.choice` and `Quot.sound`. Physical smoothness, the probability and information premises, the randomized estimator and the full theorem remain by hand.

**Next decision.** Independently challenge (2) on labels outside their intended windows, the use of the saturated inverse with the capped streams, and the simultaneous use of (6)–(8) on repeated labels. The one-batch price when the second term of (14) dominates remains open. The two-batch lower conditions alone do not characterize every possible asymmetric split of the two list costs.
