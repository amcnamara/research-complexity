# Finite integer prices suffice without a gate height bound

RED · Candidate for [signed](../../../../../../OBLIGATIONS.md) · Initial revision `87cc67088f81022ba6d79f7827d7cdabb4a5f0ce` · No independent verdict

## Decision

**Retire the coefficient-height premise for the finite comparison lower bound.** The [supervisor's prefix family](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` gives the orders and the all-real comparison target. Its finite extrapolation uses rational coefficient data. [The finite theorem here](grid.md) attains the same leading order using arbitrary real intermediate values, coefficients, biases and sharing. Only the final scalar has to meet unit absolute error, and only at integer inputs in the stated box.

Take $n=t+m$ correlation bits with $t$ selectors and $`m\ge2`$ payload bits. For $b$ independently priced copies on one input set $d=btm$. One copy means $b=1$. A signed affine and maximum graph answering the tuple or its scalar sum satisfies

```math
(m!)^{bt}\le 2^G\binom{G}{\min(d,\lfloor G/2\rfloor)},\qquad R=65536d^5m^3(m^2+1),
```

where $G$ counts physical binary maxima and $R$ is a sufficient integer radius in maximum norm. An arbitrary extra convex term in the tested output is allowed. For a balanced partition this forces $`G\ge(1/4-o(1))bn^2\log_2 n`$ with $`O(\log(2bn))`$ bits per tested coordinate. Even the subset varying only selector-to-payload prices with the other prices fixed as in the proof suffices. The box contains many points. The theorem bounds representation size, with no requirement to list the probes.

**What replaces extrapolation.** The original tied prices by themselves have constant target value. Move into small cubes on their flat side. On a single affine branch, a pair of same-parity grid points gives a valid midpoint test. Starting in one of these cubes, that test bounds every prefix deficit at the other endpoint, even after convex additions. An arbitrarily thin branch might have very few suitable endpoints. [Slicing](slices.md) partitions its grid points by short integer-width directions until every real point of a section admits a nearby endpoint of the required parity. Losing a dimension also reduces how many grid points that section can cover. This pays for all the slices at once. Minimizing the sum of prefix slacks forces an interior-box vertex of the section that identifies the order array. Its tight comparison rows provide the count. No numerical behavior between grid points is assumed.

## Consequences and limits

* [Adaptive scalar support calls](calls.md) cost at most the logarithm of their vertex and face incidence counts in this argument. In particular, if the difference of two supplied supports approximates the correlation support to unit error on the grid, a positive lift with $f$ inequalities must have $`3^f\ge(m!)^t`$. The negative convex term is free. This finite guarantee is weaker in constant than the supervisor's $`2^f`$ count for exact identities.
* [Matching](calls.md#matching-comparison) tests two possible failures. A product of $D$ four-cycles needs exactly $D$ binary maxima at integer radius six. Even after an explicit common factor makes both supplied supports expensive, wholesale deletion recovers that cost. A scalar perfect matching call on a simple graph with $O(n)$ vertices contributes only $`O(n^2)`$ bits to the count, so $`o(n^2\log n)`$ binary maxima require $`\Omega(\log n)`$ such calls for one correlation target. Large oracles, arbitrary observations of witnesses and unpriced gate changes are outside this statement.
* [Grid changes](prices.md) require a price for the inverse transpose and denominator clearing. An invertible rational shrinking of the output defeats a fixed unit-error grid. The reviewed mixed selector at `5b4c4a34c3cb5082261f5b9682efb0351b181f14` admits a fixed integral priority. Conditional on COMMON's [dense placement](../shared-readers/dense.md) at `2425445c862e38b737189f6fae31433444b8931c` the simultaneous exposed outputs require $`\Omega(M^2\log M)`$ comparisons with $`O(\log M)`$-bit prices on the common display of a host with $M$ labels. This does not infer simultaneous outputs from one scalar evaluation.
* The common addition may change every maximizing face. The finite midpoint obstruction needs only convexity. Removing the entire addition leaves the original scalar bound in place for correlation. This differs from a depth measurement on a removable term alone, as in the previous [aligned addition](../aligned-addition/scope.md) at `a4383f923ab287800741d017d3d93929a5e8b0c9`.

**Next test for BRIDGE and SLACK.** Keep the finite box as an adverse test for a proposed cheap representation. A useful independent attack should challenge parity in a lower-dimensional affine lattice, the charge for one slice tree across all orders, and vertex recovery in a cell with redundant comparisons. The [supervisor audit](../../reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e` bounds the benefit of face counting for binary targets. The present argument gives no superpolynomial lift or network bound and no complexity-class conclusion.

## Attribution and search limits

The selector construction, distinct prefix faces, binary refinement on all real prices and matching odd-cut count are the supervisor's. The slice capacity, parity transport, recovery of a section vertex from finite errors, and the call incidence calculation are candidate deductions in this ticket. They require no positive-lift construction for a hard target.

* The [flatness estimate cited by Averkov, Hofscheier and Nill](https://arxiv.org/pdf/1911.03511v1#page=2) from 2019 is stronger than the width estimate needed. The [published paper](https://doi.org/10.1007/s00229-021-01363-x) treats lattice width and spanning. [The direct estimate](slices.md#a-direct-width-estimate) supplies a self-contained constant here.
* [Montúfar, Ren and Zhang, Theorems 3.6 and 3.12](https://arxiv.org/pdf/2104.08135v2#page=8) in the 2022 revision bound linear regions for shallow and deep maxout architectures. [The published edition](https://doi.org/10.1137/21M1413699) concerns the region count. Here multiple grid tests can belong to one affine region. The additional work controls how many via section vertices.
* [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) in the May 2026 revision relates general network size to virtual extension complexity. See also [the journal edition](https://doi.org/10.1137/25M180130X). The direct finite test needs neither a conversion to lifts nor exact support on real inputs.
* [Edmonds, Theorem P](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf#page=2), [1965 journal publication](https://doi.org/10.6028/jres.069b.013), is the established matching description used for the nonbipartite comparison. It is independent of the grid theorem.

**Priority remains open.** Project and cumulative semantic searches, bulk title and citation checks, primary texts and web searches used integer-grid approximation, flatness, maxout regions, virtual extensions and face counting terminology. The offline graph uses arXiv 316 with updates through December 29, 2026, S2AG CS v2 of November 10 with both endpoints filtered and citing years from 2020, and July 2026 Crossref links. The December 30 OpenAlex refresh for the flatness article returned twelve incoming records under each of its two identifiers with overlap. It did not refresh outgoing references. The CS index resolved the maxout and virtual extension preprints with 48 and 12 incoming records respectively but did not resolve the corresponding journal identifiers. No completeness is assumed.

## Verification

[Grid.lean](Grid.lean) covers the midpoint and slack implications, individual slack bound, coordinate identification and capacity at a branching step. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the five statements. [The prefix tests](probes.py) and [matching tests](controls.py) are finite author checks. Flatness, the slice tree, the geometric and graph implications, and the transfers remain hand proofs. Earlier reviews are restricted to their own pins. This ticket has no independent verdict.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces
python3 -B "$d/probes.py"
python3 -B "$d/controls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

For the separate placement replay use `python3 -B "$d/../shared-readers/dense.py"` with the pinned [shared test](../shared-readers/dense.py). It checks incidence and price corrections, without a review of the general placement.
