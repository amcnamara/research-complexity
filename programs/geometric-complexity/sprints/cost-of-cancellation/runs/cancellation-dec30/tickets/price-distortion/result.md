# Which finite-price costs survive a change of marks?

ROBUST · Author findings on [scale](../../../../../../OBLIGATIONS.md) · Same reviewed host throughout · No independent verdict on this ticket

**Decision.** Subdividing the marked loops keeps the exact scalar problem if the terminal readings keep their units. A real affine decoder of bounded norm can preserve the finite **value** lower bound even when some exact ties vanish from every polynomial integer box. A condition on the units is essential.

## Three different requirements

Use even $`n\ge8`$ and normalized moved counts on the [reviewed host](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) at `bd8ae21306fee3b65393bfeaf35a3c0badacad3c`. There are $`13\binom n2`$ disjoint marks before subdivision. A cover need not be unique. A score on readings is evaluated on the whole vector from one cover.

| Requirement | Result and boundary |
|---|---|
| Preserve scores on every constant-row assignment and exclude every off-face winner | [Sharp radius](box.md). For all integer correlation scores of radius $W$, at multiplier two the least worst-case mark radius is $`(n-2)W/2+1`$. A fixed affine price map attains it. The lower bound allows every auxiliary mark and even nonuniform choice at each price. Swapping half a row between two winners forces a single penalty. The same example needs radius $n/2$ for its exact winner set alone. |
| Keep only the ordered-prefix family | [Special slice](host.md). Splitting a selector reward between row endpoints keeps the original integer radius at multiplier two. An unsplit reward can add a false tie. The inherited count in that note explicitly assumes the older finite argument. |
| Approximate one scalar answer on a finite box | [Joint count](tube.md). Put $`d=tm`$ for $t$ selector and $m$ payload rows. For a display with $p$ coordinates the bounds are $`(m!)^t\le 2^G\max_{0\le r\le d+p}\binom{G+2p}{r}`$ for $G$ binary maxima, separately $`(m!)^t\le3^{b+p}`$ for a positive lift of $b$ inequalities with a subtracted convex term. See (A) there for the full box and error. The proof counts the intended and actual price jointly. It does not require exact agreement at a single prescribed tie. |

For the last row assume a balanced split, $`p=O(n^2)`$, sum-norm radius $`O(n^2)`$ about some center, and one fixed real affine decoder with transpose of bounded maximum row sum. The decoded hull may even differ from the reading hull by sum-norm Hausdorff error at most $`1/(4R_0)`$ with $`R_0=32tm^2(m^2+1)`$. Then **unit error at all integer prices in a box of sufficient radius $`O(n^{14})`$** forces

```math
G\ge(1/4-o(1))n^2\log_2 n,\qquad
b\ge t\log_3(m!)-p .
```

These are separate models. The scalar graph may have arbitrary real coefficients, biases, depth, signed reuse and reconvergence. Count each physical comparison once. The positive lift may have free equations and unbounded fibers. The addition may be redesigned and may be removed. One scalar criterion still has to hold on the whole box. The exponent 14 uses classical flatness. A more elementary estimate gives 17. No denominator bound is assumed for either exponent.

[Price transformations with comparisons](charts.md) extend the value count when there is no decoding of individual readings. The required input is a single bounded price and scalar correction on the entire normalized logical grid. If these use $H$ binary maxima, the leading scalar charge applies to the combined graph, counting shared gates once. The positive lift comparison then charges $`H+b\log_2 3`$. A free correction can hide the entire answer even on a four-cycle.

[Exact price maps, subdivision and controls](maps.md) separate the following cases.

* Multiplying a single reading by $`(Q+1)/Q`$ changes one least integer exposure radius from one to $Q+1$ even if all marks can be repriced. Take $`Q=2^n`$. The value hypotheses above still hold.
* Refining edges into $l$ pieces increases the tetrahedra by $`l^3`$ with no change to whole-loop prices or terminal answers. With $l$ copies at weight $1/l$ the same test survives by repeating each price. With weight $`1/l^2`$ the exact reconstruction instead costs a factor $l$ in price radius.
* Uniform rational shrinking can make the zero graph adequate. On a four-cycle with copy weights $`\alpha_j`$ the best affine error on the integer box of radius $B is exactly $`B\sum_j\lvert\alpha_j\rvert`$, including arbitrary biases.

## Comparison, inputs and coverage

The two prior closeouts ([marked covers](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md), [cancellation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md)) and the [sprint review](../../../../PRIOR-ART.md) fix the starting point. The ordered-prefix scores, comparison branches, flatness slicing, incidences and rational shrink test are prior project work. The linked notes give paths and revisions for the exact inputs. The full signed box extension to depth uses the earlier finite-depth claim as a premise. The joint proof of the value bounds instead gives its own section and counting details. The assignment does not cover independent replication.

| Closest primary statement | Comparison |
|---|---|
| [Aboulker et al., v2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3), 18 October 2018, [journal](https://doi.org/10.1016/j.orl.2018.12.001) | Contraction and projection already give the ordinary face comparison. The issue here is the integral radius and error away from the exposed face. |
| [Choi, v1, Theorem 4.2](https://arxiv.org/pdf/0804.4884v1#page=9), 30 April 2008, [journal](https://doi.org/10.1007/s11128-008-0082-9), and [Fang and Warburton, journal Theorem 2.7](https://doi.org/10.1007/s11128-020-02681-x), 2020, [preprint v1](https://arxiv.org/abs/1905.03291v1) | Distributing fields and penalizing broken chains are established approaches. Strict inequalities and actual global ties matter here. No claim of necessity from a sufficient bound in those papers. |
| [Lobe and Kaibel, v1, Theorems 10 and 14](https://arxiv.org/pdf/2302.04162v1#page=15), 8 February 2023, [journal](https://doi.org/10.1007/s11128-023-04058-2) | Closest parameter objective and local improvement test. The two-winner obstruction in [the full box](box.md) applies even without that local requirement, on a fixed measurement graph with extra prefix readings and a common integral score scale. |
| [Banaszczyk, Litvak, Pajor and Szarek, Proposition 2.3 and Theorem 2.4](https://case.edu/artsci/math/szarek/TeX/flatness.pdf#page=9), [1999 publication](https://doi.org/10.1287/moor.24.3.728), [Averkov et al., v1, page 2](https://arxiv.org/pdf/1911.03511v1#page=2), 8 November 2019, [journal](https://doi.org/10.1007/s00229-021-01363-x) | The established nonsymmetric width bound is an input. The moving intervals, projected coordinate count, additional price walls and allowance for decoding error concern this finite representation model. |
| [Dinh and Cong, v1](https://arxiv.org/abs/2503.08303v1), 11 March 2025 | Adjacent scale comparison. The paper studies coupling range, energy gaps and effective temperature. No physical performance model enters these deterministic absolute-error tests. |

I searched published program and historical records, semantic paper matches and the academic graph for integer prices, recoding, subdivision, correlation minors, minor embedding, parameter setting, chain strength, finite support approximation and flatness. Citation checks used preprint and publication identifiers where available. Snapshots used arXiv release 316 with changes through 29 December 2026, S2AG CS of 10 November 2026, Crossref-to-arXiv of July 2026 and selected updates. Several publication identifiers lack direct CS matches, earlier references can be absent, and the journal and preprint editions were not fully reconciled. The shared queue supplied the Choi, Fang–Warburton, Dinh–Cong and Averkov et al. page texts. The Choi OpenAlex update returned HTTP 401. The Aboulker et al., Fang–Warburton and Averkov et al. journal requests supplied incoming citations only. At 05:43 UTC on 30 December the BLPS and Lobe–Kaibel journal updates and Lobe–Kaibel page request were still queued. The linked primary texts were consulted directly. These comparisons establish no priority.

**Verification.** Four exact Python replays and eleven local Lean declarations passed. The linked notes state the coverage, assumptions and axiom reports. The global proofs remain mathematical arguments. No class separation or superlinear gain beyond the face-count scale is asserted.

**First remaining gap.** A scalar evaluator need not give scores on individual assignments or expose the same optimizers. The sharp full-box lower bound does not transfer by that route. The joint count requires enough integer directions near a controlled price map. A distinct test would allow some prices in the middle of a branch to be missing. How many can be omitted before the same midpoint argument fails? The corner prices by themselves all have the same answer. A useful positive answer would preserve the leading bound using fewer calibration points per order. Repeating the subdivision alone adds no evidence about scalar work.
