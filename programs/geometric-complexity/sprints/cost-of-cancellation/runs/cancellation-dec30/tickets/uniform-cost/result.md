# Which cost would exclude every uniform pair?

**UNIFORM · compile · candidate.** A uniform rational pair for the correlation polytope would, under V3 or V4 separately, give one polynomial-size signed scalar circuit valid at every real price. Therefore it would also admit a uniform integral pair of **two simple combinatorial cubes with a common projection and just one facet moved one unit** in the triangular coordinates below. Excluding every polynomial budget even for these pairs suffices. The corresponding size problem is within one physical maximum of the scalar problem. Neither the current face-count scale nor a fixed-power improvement supplies that exclusion.

## Proofs and status

| Record | Conclusion and dependency |
|---|---|
| [Compilation audit](audit.md) | Published equivalences and first missing implications. V3 and V4 are separate external preprints. A scalar graph may be obtained by redesign. Whole-pair evaluation need not provide rational networks for either supplied term. |
| [Triangular cubes](cubes.md) | For any polytope containing zero, the minimum dimension in the specified class lies between the real scalar maximum count $`G_*`$ and $`G_*+1`$. The proof for a given graph needs no compilation theorem. |
| [Entire cones](cones.md) | An inner positive image that is allowed to fall short of the sum can match few entire vertex cones if the negative graph is shallow. This extends the reviewed register restriction using relative retention under conditioning. |
| [Influence](sensitivities.md) | In the original scalar DAG, permit fractional choices at every tie. There are prices where every choice makes some high maximum have negative downstream influence. Signs of edges alone cannot establish this. |
| [Finite test, equation (9)](finite.md) | For polynomial total binary maxima and polynomial list length, one integer price with $`O(n)`$ bits per coordinate forces this simultaneously above height $`\Omega(n/\log n)`$, given unit error throughout the stated box. For all but an exponentially small fraction of winning words the conditional probability is at least $`1-1/(2n)`$. The probability is for the specified distribution using the graph budget, independent of the individual weights. |

The last three claims are author derivations. They require no December compilation theorem to constrain graphs. Independent checking remains open. The critical finite steps are the single compatible choice in the partial positive lift, the conditioning on the full word **before** bounding margin failure, and counting successful terminal centers **without** conditioning on that word. The one-sided bound is enough at neighboring prices. A price need not identify a common negative gate for all compatible choices.

## What remains

A deep negative influence on many prices still admits repeated use of one physical gate. For example let $`a,b`$ be the two perfect matching scores on $`K_{2,2}`$. Start with $`r_1=(a-b)_+`$ and take $`r_i=\max(0,r_{i-1})`$ up to any height $`p\ge2`$. Return $`b+2r_{p-1}-r_p`$. The final maximum has influence $`-1`$ on every price under every resolution. The graph returns $`\max(a,b)`$ and can be replaced by one maximum. This tests any inference from the fraction of prices alone, even when the support is exact. The necessity result above quantifies over redesigned graphs, whereas the example concerns a supplied graph.

A distinct next test is to bound the number of different **ancestors** forced by negative influences across prices after minimizing graph size. A useful bound needs to survive deletion of the redundant chain above. One candidate is to compare the ancestor sets needed by compatible resolutions on the two sides of a fixed wall under a common price prefix. A high gate alone can have an identical ancestor set on both sides. Without an additional non-reuse bound the argument supplies no asymptotic improvement to the known work scale. The unrestricted real-pair converse and the main decision remain open.

## Verification and replay

The three Lean files passed at trust zero on the repository toolchain 4.19.0 with sibling Mathlib. Each printed theorem uses `propext`, `Classical.choice` and `Quot.sound`.

* [Widths](Widths.lean) checks the global gap, endpoint conditions and cancellation of the shared sum.
* [Density](Density.lean) checks conditional loss arithmetic, the existence step in averaging and the terminal double count given the numerical inputs.
* [Probe](Probe.lean) checks the center and neighbor inequality, row error, centered diagonal and probability subtraction.

These do not formalize DAG conversion, geometry, the conditional sampling law, coverage by rectangles, asymptotics or external results. [Exact checks](checks.py) include 2,592 endpoint comparisons on the translated matching example with 94 tied systems, fractional choices and unreachable strict patterns, 36 conditioned loss checks (maximum $`25/169`$), the flip identity through six bits, 4,608 centered margin grids and 37,448 flipped row checks. These are local tests and do not estimate the asymptotic probability.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
(
  set -e
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Widths Density Probe
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
```

## Attribution and limits of the search

The nearby primary statements are linked at the corresponding claims. V1 and V4 already give linear-size or encoded network-to-formulation conversions. V4 uses common dual constraints with changing right sides. The proposed restriction in this ticket uses strict triangular widths, a single unit change, and a reverse cost count using one set of comparisons. The [reviewed depth argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) and [earlier integer argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) supply the main restriction ideas. Their exact pins and reuse are stated in the proofs. For the distribution comparison, [Bergamo, Hexagon:2612.08422v1, 26 December 2026, abstract](https://hexagonmath.org/2612.08422v1) already uses finite prices drawn independently of the circuit given its budget. That work studies multiplicative approximation by positive arithmetic circuits with division and a count of additions. Equation (9) assumes accurate signed scalar computation and bounds the probability of a resolution with nonnegative downstream influences at high gates.

Search on 30 December 2026 UTC included program and cumulative records, semantic and literal searches for virtual extensions, deformed cubes and ReLU networks, the academic graph and primary preprints. Local coverage included arXiv release 316 with changes through 29 December, S2AG CS v2 of 10 November 2026 (partial years and fields), and July 2026 Crossref links. Both citation directions were queried under arXiv identifiers and available DOI aliases for V1, V3, the complementarity and convexity comparisons and Kaibel–Weltge. The V3 citation refresh returned seven incoming OpenAlex records but no outgoing refresh, and S2 throttled. The V1 journal refresh likewise returned incoming records only, with the preprint S2 refresh covering both directions. For V4 use the Hexagon edition, no corresponding arXiv identity assumed. Follow-up PDF requests for arXiv:2011.07626 and arXiv:2501.03017 and citation refreshes for DOI 10.83249/ydkp-j919 were queued. Primary statements were consulted online. Other editions, missing edges and priority remain unresolved.
