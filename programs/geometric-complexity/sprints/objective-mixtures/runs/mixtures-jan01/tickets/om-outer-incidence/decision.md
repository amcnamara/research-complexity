# OUTER decision on simultaneous incidence

**Open above counting order.** The strongest surviving test is on **one face**. Its required winners can come from an arbitrarily small patch of full-support laws with every singleton frequency and every exterior pair frozen. The equivalence below allows the outer, lift, preimages and certificates to change. No uniform lower bound above $`D\log D`$ or full construction at that cost follows.

## The test to retain

Use the [four-type center](interior.md#1-a-mixture-with-exactly-the-designated-tight-words) with $`r=\lfloor n/12\rfloor`$, $`m=\lfloor r/2\rfloor`$, $`r'=\lfloor(m-2)/3\rfloor`$ and $`n'=12r'`$. The center has nonsingular incidence second moment and minimum pair frequency at least $`1/(4r^2)`$. Fix one [block of labels](interior.md#2-the-smaller-family-inside-one-slice) of size $`4r'+5`$. Only pairs inside it can vary. The [four-label exchange](exchange.md) gives full-support laws within this slice. At the exposed face keep the global open winners also winning on open patches there approaching the center, with ties allowed. Mark local facets using just the $`2^m`$ designated matching words tight at the center.

For live outer lift size $`p_0`$ on that face and its local indicator price $`h_0`$,

```math
                        B(n')\le h_0+2p_0 .
```

See [the transfer](interior.md#4-a-single-face-and-its-actual-marked-incidences) and [its strengthened domain](exchange.md#2-consequences-on-the-prescribed-block). A common reweighting preserves every smaller loss up to one scale, and the projected negative body pays all its vertices. Inherited choices give $`h_0\le h`$. Thus a failure locally at counting order gives a failure globally at a constant fractional size by the [capped outer implication](../../reports/2027-01-01-facet-shrink.md#from-any-successful-table-to-a-shifted-matrix), and a global failure restricts locally. See also [the one-center comparison](center.md) and [one pure facet](anchor.md).

## Where the lower argument stops

The [single positive shift](incidence.md#1-which-supports-are-charged) survives arbitrary support choices up to additive linear cost in the outer lift. The [complete monotone cut](carriers.md#4-the-original-indicator-price-and-one-strictly-positive-subtraction) charges one projection on **all** bit sets and word slices to the same accuracy, minimizing over upward classes of touched physical faces. Its [polar version](polar.md) must exclude whole faces through radial mixtures. A hard prescription on [optional vertices](optional.md) can cost exponentially more than either uniform choice there.

**Missing implication.** Force a super-counting charge on the minimum over those classes for every admissible outer of counting-order lift size. Equivalently, force it on the retained local indicator test above. The counting lower bound survives on [pure-facet winners alone](anchor.md#4-the-leading-counting-term-still-occurs-locally). There is no additivity argument for the simultaneous exclusions.

* The [two-mask order hull](../om-outer-blends/blend.md) admits a [common refinement](incidence.md) with exponentially many marked neighbors and one inexpensive projection on open sets approaching every blend. Even the whole open-winner list can avoid the [specified mark sublists](traces.md) cheaply. The cost of excluding the remaining marks on that list is open.
* [Conditioning](conditional.md), [paired dependencies](paired.md) and [ridge sections](sections.md) give necessary restrictions. [Parity](parity.md), [toggles](toggles.md) and [simultaneous patches](patches.md) exhibit the limits. In particular the pairwise sections coexist in linear cost on the bounded-rank control. Neither the cost of [all translations](translations.md) nor that of deleting polar vertices is charged to the input lifts.

The [rank controls](tangents.md), [class symmetry](symmetry.md) and [growing-class bounds](scales.md) give additional restricted domains. Those estimates leave coverage of the whole frozen block open.

## Evidence

Author proofs in the direct known-winner family. [Scope and pin](incidence.md#scope-and-comparison) include the one-way transfer and fixed-order limitation. The comparisons use the run at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. [Exact checks of the local transfer](interior-checks.md), [exchange](exchange.md#verification), [carrier cut](carrier-checks.md) and [optional choices](optional-checks.md) distinguish finite verification from hand arguments. The final replay passed 15 exact Python files and 16 Lean files with 92 axiom reports limited to `propext`, `Classical.choice` and `Quot.sound`. The all-size geometry and cost comparisons are not formalized in full. The local transfer needs no external comparison-body premise. External estimates used in other controls are identified in their checks. Independent review and priority are open.
