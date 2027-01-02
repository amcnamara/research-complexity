# One observed pair array, many hidden laws and a short substitute

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate on the [clique–cut grid](../../../../MODEL.md)

**Decision.** Retire the aggregate rational square proof and the proposal to split losses in a way compatible with every possible hidden law. Even with unrelated denominators the second proposal can need $`2^{\Omega(r)}`$ different splits at **one** genuine input. The same input admits a polynomial lift using one substitute. The polynomial and quasipolynomial questions for an unrestricted separator on the full grid remain open.

## Why the distinction matters

The loss of a mask at a cut word is $`g(j)=(j-1)(j-2)/2`$ at hit count $j$. The pure identity in the model certifies its sign by a ratio of two sums of squares. In the [parity control](menus.md#checks-and-adaptive-comparison) the observed pairs and actual loss agree for both laws. At the three zero labels the loss is $`1/4`$. Dividing the mean numerator by the mean denominator gives $`4/7`$ under one law and $`1/7`$ under the other.

[The switch construction](switches.md) puts linearly many independent parity choices into a single array with strictly positive entries and laws of full support. A split specifies functions of the word summing to its exact loss. Compatibility means that for each hidden law one can allocate its mask masses fractionally to produce those functions. The allocations may change with the law. Reversing an edge sign while retaining a piece forces its endpoint masses nearly equal. Enough varying edges force a piece containing a nearly uniform average of many disjoint block losses. A tensor product of separating functionals stays negative even after multiplication by any short square on that average.

For all sufficiently large $r$, allow arbitrary real coefficients, every input bit, any number of pieces, and a different certificate $`fQ=P`$ for each positive reading of each piece $f$. Both $P$ and $Q$ are sums of squares on the word cube and $Q$ is positive at the covered word. Here a short identity uses base degree $`o(r^{1/7})`$, or, in a separate cost model, $`\exp(o(r^{1/7}))`$ distinct ordinary multilinear monomials in its bases with unrestricted degrees.

* If each law may choose its own compatible split, covering the family by short proofs requires $`2^{\Omega(r)}`$ whole splits. Even arbitrary positive rescaling and recombination of individual pieces requires a dictionary of size $`2^{\Omega(r^{2/7})}`$. Another parameter choice gives $`2^{r^{1-o(1)}}`$ dictionary entries against every quasipolynomial expanded budget.
* The [substitute test](switches.md#a-polynomial-test-when-a-substitute-is-permitted) regenerates masks with fixed signs and checks **every pair**. At the first parameters it needs $`O(r)`$ fractions of base degree at most three and $`O(k^5(w+k)^2+N)`$ inequalities including the input cube, with $`w=dJ`$ and $N$ as in the model. The [row lift](support.md#a-concrete-rule-without-a-supplied-layout) also covers every relabeling. Thus compatibility with every hidden law would charge work the separator can avoid.

## Other methods tested

| Approach | What the proof rules out | What remains possible |
|---|---|---|
| [Multiply the entire loss](blocks.md) | At one genuine array even one identity covering the empty word needs base degree $`\Omega(r^{1/7})`$ and expanded support $`\exp(\Omega(r^{1/7}))`$. This survives nonnegative shifts through $`1/1024`$. | Sum separately proved losses, or use compact circuits for high-degree functions. |
| [Fixed denominator list](menus.md) | Splitting into arbitrary nonnegative quadratics with short product proofs needs $`2^{r-o(r)}`$ possible denominator functions across a common profile, even when they need no square proofs themselves. | Generate a different denominator from the low bits of each input. |
| [Polynomial splitting on decoded pairs](adaptive.md) | Even degree $`2^{w/8}`$ in the observed pairs and arbitrarily many summands cannot support quasipolynomial expanded proofs for polylogarithmic word degree. The same holds for arbitrary word functions if each covering denominator has maximum at most $`2^r`$ times its value there. | Discontinuous choices and implicit witnesses. |
| [Sums of functions of bit positions](digits.md) | For the same word conditions, a split invariant under duplicate encodings must use more than $`w-16r`$ bit positions jointly somewhere for short proofs. A position includes both fields of every pair. | A small circuit can use all positions or vary individual pieces across duplicates. |

The last three tests require no compatibility with different hidden laws. The polynomial and bit tests use derivatives recovered by interpolation at genuine grid points and two identities with freely chosen denominators. Averaging piece values over encodings does preserve their total. It supplies no proof that their individual square identities stay short.

## What can be put into one lift

[The support construction](support.md#an-explicit-joint-lift) lets a circuit of size $B$ propose $p$ supports. The lift chooses all component pairs and masses continuously. Each normalized component has positive singleton frequencies at least $`1/b`$ and passes the cuts of size at most $`2b`$ with the stated pair and degree constraints. These finite conditions imply a separate rational proof with strictly positive denominator and base degrees at most $`4b+2`$. The lift uses

```math
 O\left(N+B+p\left(k^2+\sum_{j=0}^{\min(2b,k)}\binom kj\right)\right)
```

inequalities, polynomial-bit coefficients and generation work polynomial in this size and the cost of generating the circuit. Feasibility gives one exact sum of losses on **all** words, retaining the common winner. It admits every encoding of zero and excludes negative entries and all strict violations. The free gap may go either way. Completeness depends on the proposed supports.

[Counting within interchangeable classes](counts.md) handles low covariance rank in each connected group of counts, including the rare layer forcing exponential equivariant support lists. The cost is polynomial in $`k,w,k(k+1)^l`$ for group rank cap $l$. Fractional feasibility suffices and a rational witness also yields at most $`1+k+\binom k2`$ pure terms. A [cycle perturbation](counts.md#a-common-failure-for-the-two-branches) defeats the union of this count test and the row rule even at polylogarithmic caps. The perturbation itself has a short asymmetric solution.

**First missing implication.** Supply supports or other safe components from the observed bits at the claimed cost on every genuine array. One distinct test for a successor is to allow an ordered list of supports that breaks all label ties, with free continuous pair and mass variables as in the support lift. Take the rare layer with $`s=\lfloor r/(32b)\rfloor`$ slots. First draw a hidden subset of $`\lfloor s/2\rfloor`$ labels from an arbitrary law, then complete uniformly to $s$ labels. Can a polynomial list cover this whole family at constant $b$? Charge the rule producing the list. Enumerating all prescribed subsets here exceeds the target. The orbit bound alone cannot decide this. For independent verification here, prioritize [the switch argument](switches.md#what-one-piece-reveals) and its [quantitative tensor estimate](menus.md#a-quantitative-form-of-the-product-obstruction), including the common restriction and the discard bound over all patterns.

## Comparison and verification

The [earlier layer argument](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/intervals.md#a-robust-degree-test) and [scalar price test](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/multiplier.md) are pinned at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. The first supplies the interpolation approach, rederived here with explicit constants. The latter charges ranks in prescribed slots. Here the tensor bound obstructs unrestricted real square bases in a specified word identity. At `8914705dcccba338c4d86bfbcc144e3a3b060f39` compare [MOMENT](../cc-moment/result.md) on depth of exact tests, [MARGINAL](../cc-marginal/responses.md) on rational descriptions with exposed value ranges and [DESIGN](../cc-design/result.md) on supports for random-member conditioning. These are different restrictions. The [independent review](../cc-check/review.md) covers the historical upper bound only.

* [Lee, Prakash, de Wolf and Yuen, v2, Theorem 1.1](https://arxiv.org/pdf/1601.02311v2#page=3) gives the ordinary approximation comparison for twice the one-block function. See also [CCC 2016](https://doi.org/10.4230/LIPIcs.CCC.2016.17). [Blekherman, Gouveia and Pfeiffer, v1, Theorem 1.2](https://arxiv.org/pdf/1402.4199#page=3) give the rational comparison near the middle layer, also [published in Mathematische Zeitschrift](https://doi.org/10.1007/s00209-016-1644-7). The mixture used here consists of endpoint quadratics individually admitting degree-three proofs.
* The [count representation of Fontana and Semeraro, Theorem 5.1 and Remark 2](https://iris.polito.it/retrieve/2f194e60-a60a-4a7e-996f-357ed563e661/ExchBern_jspi_Rev2.pdf#page=27) is a comparison for partially exchangeable classes. See the [preprint](https://arxiv.org/abs/2101.07693) and [publication](https://doi.org/10.1016/j.jspi.2022.11.005). For Newton interpolation on lower sets see [Neidinger, pages 5–6 of the PDF](https://neidinger.net/SIAMRevMultiPolyInt.pdf#page=5). The digits proof derives the needed binomial expansion directly. The shattering recurrence, Boolean fourth-moment bound and Carathéodory reduction are classical tools.
* On 2027-01-02 UTC the comparison included project and historical lexical and semantic search, academic searches for rational and ordinary squares on the cube, exchangeable Bernoulli laws and finite differences, and primary text checks. The historical local shard warned of staleness. Project comparisons above use the published files. In [the academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) the searches included references and citations under the three preprint and publication pairs above, and [the Newton article DOI](https://doi.org/10.1137/17M1124188). Coverage includes arXiv 316 with updates through 2026-12-29, July 2026 Crossref links and the 2026-11-10 S2AG CS subset with citing years from 2020. Some identifiers have sparse or missing links. The theorem locators use the linked texts. Version equivalence and priority are open.

For replay from the repository root use the checkout toolchain and adjacent Mathlib cache.

```sh
set -e
S=programs/geometric-complexity/sprints/clique-cut-separator
D=$S/runs/clique-cut-jan02/tickets/cc-rational
python3 -B "$S/controls.py"
for f in "$D"/*.py; do python3 -B "$f"; done
node graph/github_math.cjs "$D"/*.md
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in "../$D"/*.lean; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
 done)
```

The six Python scripts and sprint controls are exact finite checks, including the genuine tie, free array and five negative scales through $`2^{-8192}`$. Lean 4.19.0 checked fourteen supporting declarations with only `propext`, `Classical.choice` and `Quot.sound` in their printed axiom reports. Each proof file lists the premises left to the hand arguments. The asymptotic claims and lift constructions await independent review.
