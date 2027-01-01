# Checks for the local rank proof

[Claim and proof](local.md) · [model](../../../../MODEL.md) · SWITCH · [pin](../../../../../../OBLIGATIONS.md). Author verification. The proof at `f3280aebbcf669d73a6d2855a89386d02aa496e0` used singleton frequencies for $r=1$. Its projection sentence needs the corresponding singleton slots in that case. The current text specifies $`t v_i`$ for $r=1$ and reversed label-pair slots for $`r\ge2`$.

## What the external input supplies

The input is the marked intermediate signals in [Black et al., Hexagon 2612.00451v1](https://hexagonmath.org/pdf/2612.00451v1#page=10), the [program's V4 preprint](../../../../../../LITERATURE.md#virtual-formulations). The list is used on the mixture frequencies with the zero function. Its size bound holds for a constant zero evaluator with the indicated coefficient bound. Merely taking its final zero output would retain no information.

* In [Lemma 4.3 and (5)](https://hexagonmath.org/pdf/2612.00451v1#page=10) the constants $B,N$ there are $H,8H+1$ here. Their contraction is precisely the strict inequality needed for the added comparison. In each genuine round a largest coordinate is eliminated and zeros stay zero. The number of nonzero rounds is at most the frequency dimension.
* [Sections 6–7](https://hexagonmath.org/pdf/2612.00451v1#page=15) bound each represented digit between zero and the current scale. Even when a transition occurs, extraction clips into this interval, the Boolean gate replacements preserve it, and the change of scale clips from above by the next nonnegative norm. For the residual update, the input coordinates have absolute value at most the current scale by definition. Formula (20) is therefore exact for endpoint digits, including when the scale is zero. Only the residual coordinate of (27) is needed.
* [Sections 8.1–8.4](https://hexagonmath.org/pdf/2612.00451v1#page=19) ensure a genuine copy for each input from a fixed list of $`d(d-1)+1`$ copies. We use the intermediate assertion of Lemma 8.1, the count of Lemma 8.3 and the polynomial size bound. This is a **pointwise** guarantee. Inside one closed region, affinity of the nonnegative bit slacks and of the added comparison outputs supplies the missing uniformity. The interior copy need never be chosen by a rule shared across cells.

The [comparison lift](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison) at `bf5229212ec1f5fc239a07d4402b133619feb174` charges the entire list once, including the added maxima. In brief, split each signal into a difference of convex pieces, exchanging signs on linear combinations. For a binary maximum use $`\max(A-B,E-F)=\max(A+F,E+B)-(B+F)`$ with convex pieces. Minima follow by negation. Sum all the new convex maxima. Wherever this support is affine, every summand has zero convexity gap, so all original signals are affine. Its epigraph description minimizes the sum of variables subject to two lower bounds per maximum. Nonnegative dependence on earlier variables makes the exact values optimal. Dualizing gives the projected body with two nonnegative coordinates per maximum and free equations. The dual image is bounded by the finite support. This accounts for shared intermediate values and does not require bounded fibers of a supplied lift. Compare [Hertrich and Loho, v4, Section 4.1](https://arxiv.org/pdf/2411.03006v4#page=12).

The distinction from V4's [equation (7)](https://hexagonmath.org/pdf/2612.00451v1#page=12) is quantitative. Taking a large fixed multiplier $T$ for the prefixes there would make the coefficient of prefix $i$ equal to $`(a_i-T a_{i+1}/q_{i+1})/P_i`$ for $`i\lt h`$. Contraction alone need not certify its sign. Using $`Cq_{i+1}`$ at that step gives the certified coefficient in (2). Each ray needs only nonnegative evaluations on the given word columns. Membership of the ray in the original mixture set is unnecessary.

## Adverse cases and source scope

The comparison snapshot is `c9e4ddef8ada2220513290f1a20f8a72733c434b`.

* [GROUP](../om-group/local.md) at `ba4565429874f80e54c594f736824f27498f147b` also attains ordinary rank locally and preserves a polynomial **joint** budget given such an input. Here the body is supplied from the target alone. The local result does not bound the width of one table on all pairs of words and negative vertices with their actual deficits.
* [GLUE](../om-glue/fiber.md) at `4f6187b95cd22cefb5a2e85ec5b94e7d43295898` keeps a hard cube if the winning lists depend on only the specified limited projections of mask moments. We use the full pair vector. The hard cube on a single fiber would contradict the nested supports in the proof, so the resulting lists cannot satisfy that restriction at the excluded sizes.
* The [paired-star exclusion](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e` uses a common point for its final cube in the case of covered edge directions. Its padded comparisons use the same quadratic readings on the direct display. Such a cube is excluded here by singleton words. The [historical pure table](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` and [mixture obstruction](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` concern their specified bodies and ambient prices. The [direct fixed-frequency test](../om-switch/orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` is replayed below.

[Frank and Tardos](https://doi.org/10.1007/BF02579200) are the antecedent for the short directions, see also [Kolman, Koreček and Tiwary, v1, Theorem 4.8](https://arxiv.org/pdf/2612.21167v1#page=16). [Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4) treat the related nested-polytope interpretation. Project semantic and lexical searches covered closed optimizer regions and nonnegative rank. The local historical index reported staleness. Academic searches covered restricted nonnegative rank and the V4 title, with citation samples for arXiv 2411.03006, 2612.21167 and 1009.0880 and journal DOIs 10.1137/25M180130X, 10.1016/j.laa.2012.06.038 and 10.1007/BF02579200. The arXiv supplement ran through 29 Dec 2026, S2AG CS through 10 Nov and Crossref links through July. V4 was checked in the v1 text with incomplete citation coverage. Priority and independent review remain open.

## Verification

[Positive.lean](Positive.lean) verifies propagation of a zero using the relative-interior segment property, the first positive prefix and its persistence, and the nonnegative row expansion by telescoping. Its three axiom reports used only standard axioms. The scale and evaluation bounds, identification of the signals, dimension and geometry are hand arguments.

[Finite tests](tests.py) checked 3,936 entries at $r=1,2$, then 129,024 entries over seven mixtures at each of $r=3,4$, including all four modes and all label words. Unpriced bits duplicate columns. Three masks with a common pair give explicit residual fixtures satisfying the identities, including vanishing scales, equality in the comparisons and 7,680 negative intermediate evaluations. These fixtures test (2) under its hypotheses and do not simulate the preprint's graph. The separate padded tests check identical first moments and strict pair ordering and separate all 64 incomparable pairs across the two sizes.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-local
python3 -B "$d/tests.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Positive.lean"
)
```
