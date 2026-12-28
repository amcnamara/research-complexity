# The actual time to the zero-half cut

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** The [parent](../tape2-motion-budget/checks.md) leaves the cost of producing a folded work tape unrestricted. A second execution from a reflected starting coordinate produces it in place. The setup cost is sharp to order for the parent's layout when the original prefix runs in linear time.

## Findings

Retain the exact machine, seed law, neighborhood, cut and exceptional scale of [timing](../tape2-motion-timing/direction.md#quantifiers). Use the full-domain model and notation of [setup.md](setup.md#statement-and-conventions). Here $`U=U_M(B)`$ is the actual number of steps of the original normalized machine through the advance off its first $B$ zeros. Write $`P^-,T^-`$ for its NO read and marker moves. Use $`K=\Theta(Zn)`$ for scattered changes and $`K=\Theta(Z)`$ for the chunk-supported timing mixtures.

| Construction | Steps from blank through the cut | Steps after arrival on nonzero planting | Moves after arrival on covered NO |
|---|---|---|---|
| [Prepare the image at every trial](setup.md) | $`O_M(Bn+n^2U)`$, sharpening to $`O_M(Bn)`$ for linear prefixes | $`O(BZ)`$ | $`T^-+O_M(K(B+P^-))`$ at most |
| [Delay the image to replay](total.md) | $`O_M(Bn)`$ | $`O(BZ)`$ | $`T^-+O_M(nU+K(B+P^-))`$ at most |

Both keep the linear read for any fixed positive cap by packing, and exclude a left crossing strictly after each nearby edit. Both charge all holds, failed length predictions and motion through halt. In the second row the extra term is absorbed whenever $`U=O(BK/n)`$. The original $`T^-`$ may be large.

[The lower bound](clock.md) gives $`\Omega(Bn)`$ work moves **before** the cut under the parent's pointwise gap guarantee and a linear read. It holds even if the gaps appear only at the marker. It uses windows on the single planting with constant-one suffix. The shared prefix cost then applies on every continuation. A different implementation without the gap property on this word or tags at the cut is outside this lower bound.

For $`BK=o(J)`$ the [total alternative](total.md#implications-for-the-shared-law) would force $`nU+KP^-+T^-=\Omega(J)`$ for every machine without any read cap. Under matched reads, within the class with $`O(Bn)`$ setup it is equivalent to requiring the full price on the original NO return alone whenever its read is linear. There is a factor $n$ on arbitrary prefix time in the unrestricted necessity. Neither the quadratic lower bound nor the existence of a strictly linear setup for a different geometry is settled. There is no change of class status.

## Verification

From the checkout root, with the pinned Lean 4.19.0 and Python 3.12 or later, run

```sh
run=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$run/tickets/tape2-motion-setup
for dir in "$d" "$run/tickets/tape2-motion-budget"
do
  for f in "$dir"/*.lean
  do
    (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f")
  done
  for f in "$dir"/*.py
  do
    python3 -B "$f"
  done
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Setup.lean](Setup.lean) proves preservation of every tape entry, state, head coordinate and advance count on a given zero transition program. It proves the physical displacement for each simulated work move, the two-pass endpoint and both trial-sum estimates. The stopping index in the proof can be any step. Matching advance counts lets the two executions stop at the same first advance threshold. The theorem concerns the represented transitions. Physical implementation of the counter and flag sweeps is a written argument.
* [Windows.lean](Windows.lean) checks the entering-window index, recovery of the last difference under a gap hypothesis, the charge for overlapping windows, and the finite inequality from the number of retained windows and the short-record fiber bounds. The reconstruction argument from local visits and its application to the actual layout are written proofs.
* [Total.lean](Total.lean) adapts [the parent's abstract reduction](../tape2-motion-budget/Reduction.lean). It proves weighted necessity for unrestricted original machines and the equivalence under the stated hypotheses on the preparation class, compiler, scale, exceptions and matched reads. The original distributional theorem, compiler implementation and conditional simulation are premises outside this formalization.
* All three files passed at trust zero with warnings fatal. Printed axioms are among `propext`, `Classical.choice` and `Quot.sound`. The total equivalence uses only `propext` and `Quot.sound`.
* [fold.py](fold.py) tests 140 schedules, 515 trials and 143,966 simulated zero transitions across the two passes. The first destinations are 196 left, 96 at the fold and 223 right. The largest absolute displacement is 4,288. It checks both directions of local counter shifts, erasure, drains, reversals and a parked archive, against a direct simulation. The 3,890,172 unit walks count the instrumented model, without a claim on Python runtime.
* [arrays.py](arrays.py) checks 1,075 trial geometries and 98,727 input cases, including every binary word through length 14 at three packings. They include 2,328 rebuilds, 176 partial groups at the marker and 33 markers at fresh predictions. Each consumed prefix is compared with the word recoverable from the prediction state.
* [windows.py](windows.py) replays 76,319 retained windows on 260 deterministic traces, 6,037 with entries in both phases and 25,028 with entries from both sides. It indexes 40,156 unit moves once per width for five widths, enumerates 24,450 binary-mask and width cases and checks 18 larger integer prices. The tests sample finite machines and explicit layouts. They give no asymptotic guarantee by themselves.

I checked byte equality against the budget parent at `673770eb290987bfbacc62fc8c4970fff38cffc5` and reran its three Lean files and three Python tests, including the 10,290 retirements, 2,048 folded runs and 12,000 affine tests. I also checked the cited timing proof and controls against `8430f286abcce52d07dc53e799b6b7fc7bf006c8`, the [clipped comparison](../tape2-check-joint/review.md) against `5715da9d1367e615b5f11b021493d141dd735091` and [SCALE's conditional comparison](../tape2-scale/suffix.md) against `711955174ba320ab0b79f6cab729cf58eec7528c`. These checks are internal. Independent review of the physical compilation remains open.

## Comparison and coverage

The [earlier spacing argument](../tape2-motion-edits/spacing.md) and the [SOURCE schedule](../tape2-source-preparation/cost.md#pricing-the-whole-batch) use held predictions or moving counters for a prepared strip. The new issue here is a whole, arbitrarily distant work image with a prescribed final head. The [first proof](setup.md) is at `72f3fc42dc4ad901b4f36ad20f12766936ea102b`. The [crossing comparison](clock.md#comparison) gives the primary locators for Hennie and Pighizzini. [Jeandel, Theorem 13](https://arxiv.org/pdf/1302.1170v1#page=12) concerns maximum speed achieved on an ultimately periodic configuration. That theorem supplies no clock or lower bound for this particular finite prefix.

I searched the shared program and history index for power-boundary preparation and translated windows and used the semantic public index for unary tape machines and crossing sequences. I checked primary texts and sampled local titles and both citation directions for [Hennie](https://doi.org/10.1016/S0019-9958%2865%2990399-2), [the early crossing paper](https://doi.org/10.1109/FOCS.1965.5), [Pighizzini](https://doi.org/10.25596/jalc-2009-107) and [Jeandel](https://doi.org/10.4230/LIPIcs.STACS.2014.421), including the two arXiv identifiers. The snapshot includes S2AG CS v2 dated 2026-11-10 with citing years since 2020 and abstracts since 2018, Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25. Earlier reference lists were missing from several local identifier searches. The local history index and DOI vectors reported staleness. The earlier [conditional source audit](../tape2-motion-budget/checks.md#provenance-and-limits) records its unavailable edition. Priority remains open.
