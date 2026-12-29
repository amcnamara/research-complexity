# Verification and comparisons

[Main proof](proof.md) · [Fixed names at locality two](grid-names.md) · [Replay](check.sh)

The argument has two parts. First the graph construction realizes all independent **short** selections, keeping every endpoint name fixed. Then an arbitrary labelled Boolean polynomial on those selections would give bounded averages on a much longer grid. The latter part needs no graph at any of the extrapolated sizes. The result concerns real polynomial degree in endpoint indicators. We make no claim about the time to evaluate these indicators or a polynomial given the printed descriptions.

## Finite proof of the last grid estimate

Here is an alternative to using the analytic Markov inequality. It closes the univariate step in Lean. Use the notation of the [long grid](proof.md#the-long-grid). Suppose $`2d\lt r`$. A real polynomial $Q$ of degree at most $d$ vanishes at zero and is in the unit interval at the integers through $`r^2`$. Interpolate at $`x_i=4i^2`$ for $`0\le i\le d`$. The node at zero contributes nothing. For $`1\le j\le d`$ the coefficient of $`Q(x_j)`$ at one has magnitude

```math
\begin{aligned}
|L_j(1)|
&=\frac{1}{4j^2}\prod_{\substack{1\le i\le d\\[0pt]i\ne j}}
  \frac{4i^2-1}{4|j-i|(j+i)}\\[0pt]
&\le \frac{1}{4j^2}\cdot\frac{2(d!)^2}{(d-j)!(d+j)!}
\le \frac{1}{2j^2}.
\end{aligned}
```

In the product bound use $`\prod_{i\ne j}|j-i|=(j-1)!(d-j)!`$ and $`\prod_{i\ne j}(j+i)=(d+j)!/(2j\,j!)`$ on the positive indices. The factorial ratio without the two is at most one by pairing the factors below and above $d$. Thus

```math
|Q(1)|\le\sum_{j=1}^{d}\frac{1}{2j^2}
\le \sum_{j=1}^{d}\left(\frac{1}{j}-\frac{1}{j+1}\right)
=1-\frac{1}{d+1}\lt1.
```

This contradicts the forced singleton value. The square-node factorial estimate is classical. Compare [Špalek, A Dual Polynomial for OR, v1, Lemmas 4–5, pp. 3–4](https://arxiv.org/pdf/0803.4516v1#page=3). Here we use just the scaled squares and the exact unit jump. The analytic argument in the main proof uses [Nisan and Szegedy, Computational Complexity 4 (1994), Lemma 3.2 and Theorems 3.3–3.4](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=7) for comparison and the Markov estimate. Either grid argument suffices.

## Prior exposure and the change in the construction

I previously worked out the [signed endpoint formula](https://github.com/amcnamara/research-complexity/blob/859628ee8495bbc88271a49909d0d9dbc79f85e8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model/proof.md) and the [independent matching pools, formal zero, square-root lower and interval upper bounds](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/proof.md). Divisibility, sensitivity and junta approaches had already occurred to me. Before new comparisons I predicted a linear Boolean cost from pointwise constraints and more sink choices than source choices. I planned to test congruences on averages against arbitrary asymmetric completions and to check fixed partners. The actual resolution changes the ratio of **available names to realizable list lengths**. The prime tests on the old family alone did not give the result.

* [Lee, Zenodo v1.0.0, 16 December 2026, Lemmas 3.1–3.4 and Theorem 4.1(1b), pp. 9–12](https://zenodo.org/records/25293698/files/Main.pdf#page=9) supplies the guard, translations and trace slots. That direct construction has a quadratic width guarantee. [The two-input comparison](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) obtains linear width by using slots only for the local circuit of a shared computation. We use that arrangement. [The product construction](https://github.com/amcnamara/research-complexity/blob/0eb6bbbcb294ec30b0b4eff356935c8220f2d589/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels/product.md#paying-for-locality-once) likewise recovers the original endpoint data by projection.
* A bijective projection can still leave a partner flag among the other coordinates of the answer. The [degree-one control](proof.md#domain-and-quantifiers) shows the risk. The additional requirements here are one common address layout across descriptions and a trace at each hub independent of all selected addresses. The transpositions use grouped OR gates, and the two-bit missing-port tests move to the adjacent full registers. At the root the inactive shifted wire convention requires a separate rule. Each of these choices matters to the width or to the name condition.
* The old matching family has only linearly many names. The extra room in the new grid permits us to continue the identity $`F^2=F`$ to quadratically many sizes. The interval control cannot use that identity. The construction neither extends arbitrary functions on a single slice nor requires a bound on the number of coordinates a low-degree function can see.

## Coverage

Run `sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/check.sh` from the repository root. The run used Lean 4.19.0 under `lean/` and the sibling `math/` build of Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Warnings are errors and the trust level is zero.

* [Degree.lean](Degree.lean) proves $`r\le 2d`$ from finite probability spaces, the three moment representations and their degree bounds, matching formal values at zero, the short-row conditions and the singleton value. It proves the variance inequality and applies [Continuation.lean](Continuation.lean) and [Squares.lean](Squares.lean). The latter proves the entire interpolation estimate above. The separate `gridContradiction` checks just the scalar deduction from the analytic inequalities. The binomial moment representations for arbitrary labelled monomials and the lower-bound reduction from graphs are hand proofs.
* [Slots.lean](Slots.lean) proves the two-step guard test, both forbidden-pair rules, exactness of two corresponding prefixes from the common inputs and reciprocal gate equations, and name invariance given the layout property. The layout, gate counts, validity tests, classification of incident words and composition of the maps are proved in [the construction](grid-names.md). These are local Lean results. There is no formalization of the whole printed graph.
* [grid.py](grid.py) builds the lookup and the bounded-depth step circuit using two-input gates. For $`r=2`$ it covers every pair of selections and pairing, 176 cases in total, with 348,296 intended inner edges. It checks the permutation, all proposed hub neighbours including absent ports, trace positions and shifted names, validity, each step both ways, gate updates and the missing-port tests. It also checks root-only and shared-column selections at $`r=3,4,5`$. Depth is nine throughout. Separate tests cover all 32 event and guard combinations and 11,832 projected activity and marker cases for depths zero through 16, after the inactivity and uniqueness checks. These tests do not enumerate arbitrary corrupt physical words or build every guard wire of the outer maps.
* Across the printed Lean declarations the only axioms reported are `propext`, `Classical.choice` and `Quot.sound`. The guard and two pair tests use none. The scripts and hand proofs are author checks. Independent verification remains open.

## Earlier tests on the smaller family

These intermediate deductions concern the linearly sized matching pools. Their residual questions are local to those restrictions. None is needed for the linear bound on the full capped domain.

| Evidence | What it tests |
|---|---|
| [Two faces](axes.md), [Rigidity.lean](Rigidity.lean), [Dyadic.lean](Dyadic.lean) | Obstruction to a low-degree Boolean extension on the two axes. Lean checks the rigidity induction conditional on the division and support lemmas, and the dyadic denominator deduction. |
| [Variable labels](reservoirs.md), [certificates](patches.md), [row degree](row-degree.md) | Necessary label dependence, obstruction to local extensions and residual degree on a single conditional layer. [test_reservoirs.py](test_reservoirs.py) checks 17,392 divided monomials and 2,800 selector tests, including 1,744 with intermediate values outside the interval. |
| [Source equations](negative.md), [coefficient separation](separation.md) | Necessary identities at formal source weight $`-1`$. [test_negative.py](test_negative.py) checks 258 ordered pairs plus controls. [test_separation.py](test_separation.py) checks recovery and cancellation through degree 32. |
| [test_colours.py](test_colours.py) | The altered source colours on the old matchings, using the pinned [parent table script](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/tables.py) after a digest check. It scans 4,097,856 words across 3,224 descriptions. |

The row-degree comparison adapts the disjoint-swap argument of [the integer grid analysis](https://github.com/amcnamara/research-complexity/blob/03d25d0838cdcc9e7f28333d13a195fb0ea7c096/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/degree.md). Compare [Filmus and Ihringer, Section 3.2](https://arxiv.org/pdf/1801.06338#page=5) on local restrictions and [Filmus, Theorem 1.1 and concluding questions](https://arxiv.org/pdf/2203.04760v2#page=15) on juntas and extensions. The allowed junta size can depend on the degree. A linear-cost Boolean extension would have sufficed for the earlier route. We do not establish such a theorem.

## Search limits and next decision

Program and historical searches included Boolean degree, slice, fixed names, sparse subsets, locality two and endpoint graphs. The historical semantic index was flagged stale. Public literature searches also covered sparse Boolean functions, low-degree testing over slices, interpolation and dual polynomials for OR. We checked primary statements and used the local academic graph with arXiv 316 updated through 25 December 2026, S2AG CS of 10 November 2026 and July 2026 Crossref links. Both directions of citation data were queried where possible. S2AG returned 137 incoming links for the [journal degree paper](https://doi.org/10.1007/BF01263419), nine for [the threshold preprint](https://arxiv.org/abs/2203.04760), 19 for [the earlier junta preprint](https://arxiv.org/abs/1801.06338) and seven for [the square-node preprint](https://arxiv.org/abs/0803.4516). Incoming links were sampled. Several lists of references were empty. The [conference edition](https://doi.org/10.1145/129712.129757), the two journal identifiers [10.37236/11115](https://doi.org/10.37236/11115) and [10.1016/j.disc.2019.111614](https://doi.org/10.1016/j.disc.2019.111614), and the two Lee Zenodo identifiers did not resolve to useful local citation records. Later editions and priority remain open.

A useful independent check would attack the physical names and missing-port tests first, especially what happens on inactive prefixes in the root row and column. The next distinct degree question is whether the $`O(m\log m)`$ Boolean ceiling without a sink cap can be reduced to $`O(m)`$. Transferring the present lower bound to time would require a justification that an efficient separator using printed wires produces a low-degree endpoint polynomial. No such implication is supplied.
