# One mixed price sequence suffices for the cubic cost

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** [Proof](prefix.md) published at `81c6d816d11722ce51576c148fd810c5cf6df6aa`. [Experiment](../../../../SPRINT.md) · No independent review.

## Decision

Yes. For [RED's paired body](../mf-red/paired.md) $`K_2`$ at `8d6aef0cda9519b38b63a5a01118a93526c5f044`, every nonempty polytope $H$ supported on the mixed entries satisfies

```math
 \mathrm{xc}(K_2+H)\ge\frac{2pm^2}{9\sqrt{\mathrm e}} .
```

This is an exact real inequality count under arbitrary replacement of the positive lift, with all sums, all prices, affine outputs, free equations, arbitrary fibers and no cost for $H$. It includes $p=m$ and is order $`D^{3/2}`$ there. The minimum over $H$ has matching order by taking a point. The conclusion already holds for the fractional rectangle covering number of the support slacks. The order is decisive for the assigned family. The leading constant after optimizing the addition remains open.

* [§2](prefix.md#2-one-translate-and-a-family-of-faces) fixes a single translate before the masks. At every step the two bit prefixes let us choose earlier inequalities so the relevant words attain their minima. Only the new bit pair determines membership in the final face.
* [§§3–4](prefix.md#3-a-binary-prefix-estimate) count how often the **same** inequality can pay. It must determine both next bits on its support at the sampled label and avoid every eligible zero at all other labels. A binary tree counts the forced bits. The simultaneous threshold (5) charges both banks using the densities of their prefixes. This removes a potential logarithmic loss from counting only whole-word densities.
* [§5](prefix.md#5-what-changed) compares a cross-polytope and a permutahedron on the mixed entries. In the latter the minimizing vertex can change at **every** new coordinate. Requiring a common minimizer of the original coordinate objectives, as in [SWITCH](../mf-switch/result.md#a-count-after-changing-optimizers) at `8fe07c16c5203e572210159bdb762edbc49b1ff4`, loses the count.

## A single choice of scalar coefficients

Use (2) of the proof on the active face. There is a decreasing positive sequence of weights such that its **truncations** work for all the tests, regardless of the masks. In fact it suffices to have (2) for all masks at positions in any chosen set $E$. Drop all other positions. For $`d=|E|\gt0`$ order these entries as before, and write $v$ for one lexicographic minimizer on $H$.

Over vertices $h$ take $M$ to be the maximum absolute coordinate difference from $v$ on $E$, and $\delta$ the minimum positive absolute difference when one exists. Choose $`0\lt\epsilon\lt1`$ with $`d\epsilon M\lt\delta`$ if $`M\gt0`$. Use weights $`w_i=\epsilon^{i-1}`$ in this order. For any truncation, a vertex agreeing with $v$ through the truncation ties. Otherwise at the first difference $i$ it pays at least $`w_i\delta`$, while its possible total improvement in the tail is at most $`d w_i\epsilon M`$. Consequently the single translate $v$ minimizes every truncated mixed price on $H$. This permits arbitrarily small gaps and has no bound on coefficient precision.

Combine the visible mask forms chosen in §2 with these same coefficients through the target position $k$. The minimum of the combination on the active outer face is zero, since there is an eligible atom missing the target and each term is nonnegative. At an eligible atom translated by $v$, the slack is exactly $`w_k [x_a=y_b=u_j]`$. The price on the mixed coordinates is independent of all the masks. If desired, on the original sum add a sufficiently large multiple of the guard penalty exposing the active piece. A common multiple exists by finiteness of the rows and vertices. These rows even give the bound for a lift containing the sum with the same supports on just these prices.

Restrict the count to targets in $E$. The required mass becomes $`p|E|/4`$. Dropping positions can only reduce the upper bound on the mass covered per inequality. Thus the same argument gives $`2p|E|/(9\sqrt{\mathrm e})`$ for arbitrary $E$, including the trivial case of no positions. This uses exact validity on the retained entries. Even one invalid earlier mask in the ordered list could discard a needed column.

## Verification

[Faces.lean](Faces.lean) checks equality in additive minimization, domination of the tail by the first difference given its bound, the binary evaluation of the mask row, vanishing at earlier positions, the exact target value and the two forced bits under a safe support. [Motion.lean](Motion.lean) checks the exponential identity and second moment on a full binary suffix tree with arbitrary valid leaves, the two-bank threshold step given the one-sided moment bounds, the product estimate for survival at other labels and the summation through the final cost.

The Lean proof uses a finite alternative to the integral in §4. Order the positions by increasing $`Q_{ab}`$. If the preceding mass is $s$ and the next position has mass $r$ and threshold $q$, then $`s+r\le 9q/8`$ by (5), even with ties. Its weighted contribution satisfies
```math
 r\exp(-q/2)\ \le\ r\exp(-4(s+r)/9)
 \ \le\ \frac94\big(\exp(-4s/9)-\exp(-4(s+r)/9)\big)
```
by $`1+4r/9\le\exp(4r/9)`$. Summing gives $9/4$ before multiplying by $`\sqrt{\mathrm e}/2`$. The files use Lean 4.19, trust zero and warnings fatal. The 15 printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The construction of the geometric faces, duality, the probabilistic model and the identification of supports with the finite estimates are hand arguments. There is no full formalization of extension complexity here.

[replay.py](replay.py) now also checks the scalar truncations for all the earlier cases and one more coupled example. The first differing coordinate can have gap one with a later cost difference above $`10^{12}`$. The survivor counts there are $`(4,3,2,2,1)`$. Across the four examples, 128,000 tests of atom and vertex sums check the entire tied set and the exact slack on eligible words at the fixed translate. The separate enumeration of support statistics in [§6](prefix.md#6-checks-and-sources) again gives $7/32$ as the largest expected contribution per support summed over the four target positions at $`p=m=2`$.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion
python3 -B "$d/replay.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  for f in Faces Motion; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Scope, attribution and next test

The [prefix proof, §6](prefix.md#6-checks-and-sources) gives sources and exact comparison points. After suppressing forced steps, the live tree identity is the classical [Kraft identity for full binary trees](https://web.mit.edu/6.02/www/f2013/handouts/L02_slides.pdf#page=13). The geometric step here combines successive minima of different coordinates with masks that preserve arbitrary earlier bit prefixes. The counting step uses two full-opposite-word projections to bound the total across the position pairs and keeps the attenuation by other labels. Both steps matter. The [earlier mask table](../mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` treats the original body. The [earlier support comparison](../mf-switch/result.md) treats many simultaneous coordinate minima or very small deficits. Neither hypothesis on the mixed addition appears in (1).

I checked the program and history indexes, lexical and semantic results on weighted graphical zonotopes, prefix restrictions and forced bits, the [parent survey](../../../../../cost-of-cancellation/PRIOR-ART.md) and the primary texts linked in the proof. The offline academic searches included graphic and graphical zonotopes, rectangle covering with prefixes and Kraft's inequality. The arXiv 316 metadata ran through 29 December 2026, the S2AG CS slice was dated 10 November 2026 with both endpoints in CS and citing year from 2020, and Crossref links were from July 2026 with selected later updates. Citation checks in both directions used the preprint and journal identifiers linked for Fiorini et al. and Brugger. The S2AG slice gave 20 and two incoming links respectively and no outgoing links. The journal identifier for Brugger alone did not resolve there. Crossref gave seven incoming and eight outgoing matches for the first comparison. I also checked the [McMillan DOI](https://doi.org/10.1109/TIT.1956.1056818) for background on coding, with 42 incoming and no outgoing S2AG matches. The elementary identity is proved directly. The search is partial, some incoming records appear unrelated and priority remains open.

The proof makes no assertion for arbitrary outer redesigns or selector-bank motion. Neither unrestricted benchmark changes. A next quantitative decision within the mixed-only setting would be to determine the leading constant for the minimum over $H$. In particular, does the [mixed permutahedron](prefix.md#5-what-changed) still cost at least $`(2-o(1))pm^2`$ at balance? It has the maximum obstruction to simultaneous minima in this test. The prefix proof settles its order. This is a proposed question only.
