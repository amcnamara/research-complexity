# One edge suffices to join two hard matching comparisons

**NATIVE candidate.** The four-law logarithmic gain assertion is equivalent to the logarithmic matching band assertion, allowing a change of polynomial degree and constant in the logarithm. The stronger middle hypothesis does not bypass the local problem. Given an isolated pair of matching laws at weight difference $d$, one can satisfy **all** increasing middle tests at gap zero while the total native increase is exactly
```math
\mathbb E|Q_2|-\mathbb E|P_1|=2d+1 .
```
The two forward gaps are preserved at the same absolute price. In particular a sublogarithmic hard pair would give the requested four laws with both forward increases and total increase sublogarithmic. **Existence of such pairs against arbitrarily high polynomial prices remains open.** No logarithmic lower bound on this total is asserted unconditionally.

## The shared experiment

Use native HALF-CLIQUE on $`N=\binom v2`$ independent edge inputs at threshold $`k=\lceil v/2\rceil`$. The gap is the maximum earlier expectation minus later expectation over nonuniform binary positive DAGs of the specified size, with free constants, wires and fan-out, arbitrary depth, sharing and redesign. Each forward pair uses common mixture weights on both signs. Each component uses a common positive projection of subcubic bipartite matching on its entire flag cube and must be hard individually. Interior laws must be identical in the two comparisons that use them.

[The wire control](wires.md) uses a uniform relabelling and spare edges. A triangle on the first pair and a star on the second equalize the two middle weights and every wire expectation. Counting edges that belong to triangles still gives a polynomial positive test with drop one on those same middle laws.

[The actual reduction](switch.md#four-laws) uses a selector for each of two copies of the matching bit $g$, one leaf per host flag and one additional vertex required by every threshold clique. Its edges to the selectors determine whether the respective matching can count. At $`v=8(m+2)`$ for $m$ source flags this realizes the OR of the two enabled copies with every data and control coordinate read once.

Take two independent copies of the source yes and no laws $`Y,Z`$. Use the following four rows in one experiment.

| Native position | First input | Second input | Enabled copies |
|---|---|---|---|
| $`P_1`$ | $`Y_1`$ | $`Y_2`$ | First |
| $`Q_1`$ | $`Z_1`$ | $`Y_2`$ | First |
| $`P_2`$ | $`Z_1`$ | $`Y_2`$ | Both |
| $`Q_2`$ | $`Z_1`$ | $`Z_2`$ | Both |

In the first forward pair fix the future input. In the second fix the past negative. Both restrictions compute $g$ on the entire current cube and preserve its test price. The middle uses exactly the same sampled data and adds one edge. This proves the formula above, also with $d$ equal to the difference of the source means for arbitrary weight laws. [Equation (4)](switch.md#many-slots-in-the-same-graph) extends this to $K$ forward pairs with total gain $`Kd+K-1`$ and capacity at least $`N/(32(m+1))`$ slots.

## Even one fixed projection suffices

[The label transfer](labels.md) couples two original laws with prescribed labels on either side. After revealing the label pair, the mean conditional directed gap at price $s$ is at most the original gap at price $`pq(Rs+2R^2+1)`$ plus
```math
\sqrt{\ln(q+1)/(2R)}+\sqrt{\ln(p+1)/(2R)} ,
```
for $p$ and $q$ labels and any positive integer $R$. Both labelled marginals are exact. Conditional gaps are controlled in the mean. A single prescribed label at an interior position can be carried along a path in both directions with this cost per link.

[The fixed construction](fixed.md) uses the negative matching deficiency as the label. Allow just enough repairs to leave a single missing match and reserve one fixed edge to restore it. Require all copies to pass. Earlier negatives have already been repaired and future positives are present from the start. A single cubic host then gives all the projected laws through the **same** wiring. The original word marginals remain on designated data flags. The projection has no repetitions and all flags are essential. Selected graphs have minimum degree two and expand, and all negatives have deficiency one with central Hall witnesses. When the starting negatives already have deficiency one this version costs no price or error adjustment.

## Consequences and limits

* [The main equivalence](gain.md) compares four laws with the [assigned one-component criterion](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/native.md#equivalent-local-assertions-and-the-remaining-global-issue). For some fixed $`A\gt0,J\ge1`$, logarithmic gain on every qualifying four-law experiment at price $`\lfloor N^A\rfloor`$ and gap $`N^{-J}`$ holds exactly if positive polynomial size suffices on logarithmic matching bands. The equivalence still holds on the fixed projection examples of the stated form. In the other direction the original-marginal calculation (10) charges repetitions, intervening wires and all native coordinates. For mixtures, requiring logarithmic **mean** gain at any specified length $`2\le K(N)\le N^{1-\alpha}`$ for fixed $`0\lt\alpha\lt1`$ also gives the same decision.
* [The middle alone](unit.md) admits a signed test bound. With an affordable ordinary separator of its two supports it costs at least $`1-(3/4+o(1))N\epsilon`$ in expectation. At error $`1/N`$ the limiting quarter is sharp even with only two projections. For single weights and a fixed sufficiently cheap projection it costs at least one edge, attained by the ordered construction.
* [For arbitrary mixtures](ordinary.md), a fixed positive lower bound on the middle increment alone at some polynomial price and inverse polynomial accuracy is equivalent to ordinary polynomial-size circuits for native HALF-CLIQUE. The sharpness example and this separate equivalence use the classical monotone matching lower bound. They do not require a small gap between the starting matching weights.

**Next decision for the native obligation.** A global argument avoiding the band problem must exploit more than logarithmic mean gain over any such shorter length. The construction consumes distinct positions for the data already present in later slots. A test at lengths comparable to $`N/\log N`$ could ask whether many transitions can reuse those data without making a forward pair easy. This return changes no integer negation budget for native HALF-CLIQUE or K3.

See [sources and replay](verification.md) for the premises, finite examples, partial Lean checks and unresolved priority. The starting checkout was [71a741d8](https://github.com/amcnamara/research-complexity/commit/71a741d82f399d753c43692bd819f24fc5eb2f27).
