# Scope, dependencies and checks

DECIDE · [Comparison](shell.md) · [Shifted calls](forward.md) · [Individual lengths](lengths.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Candidate for fresh review.** The prediction was that clipping and a loss of description length suffice, even if many short tables have different exceptions. The adverse case was a large collection of source lengths landing on the same bad exponent. At a fixed source length the actual table names and the two offset sizes may all vary. The range of possible shifts in (3) still has logarithmic size. In reverse the count of **lengths** with even one failing test is bounded only after restricting the descriptions while keeping the deadline. The proof also permits one early band to affect arbitrarily many later horizons through (12).

## Project comparisons

* The [pointwise rate calculation](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#quantitative-conclusion) and the [pointwise bit calculation](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#quantifiers) give the two numerical scales. I used the exact mixed-count identity and the threshold table in those arguments, including their hand bounds on unary listings and simulation times. A pointwise implication between two eventual estimates alone gives no claim about the frequency of exceptions. The argument here identifies the actual calls. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/f67b12d915052c72e02ae0dbf7533de7eb340e11/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census/review.md) concerns a vanishing-error estimate with a compact range of linear deadlines. Its verdict does not extend to either rate argument or this comparison.
* [SYNTH on density of good horizons](https://github.com/amcnamara/research-complexity/blob/d51712d6b0f0b5aa862aabcdac77f7f4bb53a0b7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-density/density.md) uses a power saving in the horizon on a set of positive lower density. Here a power of its logarithm is gained on average over exponent shells. There is no step recovering a truth vector from a single good horizon. [SYNTH on selected lengths](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers) assumes density-zero errors separately for fixed tables at a linear deadline. A fixed-source limit, including one centered around a chosen reference, supplies no bound uniform in growing descriptions for (7). No centered hypothesis is used here.
* [PRIOR on direct copies](https://github.com/amcnamara/research-complexity/blob/2ad33285ce8d78c32f94efb82a577b09bd9163b3/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/lengths.md) tests length distortion and table-dependent onsets. The present budget bounds the number of exceptions inside each shell for every eligible table with a common constant. The movable test (15) pays for the low bits of the source length in the table. The complementary finite count for direct copies allows arbitrary edits under the stated per-table budgets.
* The [easy square control](https://github.com/amcnamara/research-complexity/blob/9ba0de6dc8b9d50cc00623363709273bf118bdf2/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) still permits counting the unary input, checking divisibility by a constant scale, and comparing the quotient to the square of its integer square root with the required initial-root convention. Repeated polynomial-time unary decisions and cumulative additions give exact polynomial-time batch output. A fixed immediate acceptor has gap answer one at every length. The edits in the individual-length tests are voluntary errors on easy inputs.

## Primary sources and limits of the search

[Goldsmith, Ogihara and Rothe, Theorem 3.5, part 1](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=11) characterize polynomial-time exact censuses for NP sets via a tally function class counting distinct outputs. See the [preprint](https://arxiv.org/abs/cs/9809002) and [publication](https://doi.org/10.1006/inco.1999.2810). The count of distinct words is relevant. Here the accuracy is additive, and the deadline exponent, table size and frequency of errors are all charged.

[Hirschfeldt, Jockusch, McNicholl and Schupp, author version, Theorem 5.9 and Lemma 5.10](https://www.math.uchicago.edu/~drh/Papers/Papers/coarsebound.pdf#page=12) compare densities on dyadic blocks with upper density in a proof attributed to Miller. See [arXiv v1, Theorem 5.8 and Lemma 5.9](https://arxiv.org/pdf/1505.01901v1#page=12) and the [journal record](https://doi.org/10.3233/COM-150035). Their blocks are shifted by one. Here the count must retain a positive polynomial saving under shifted calls and changing table descriptions.

[Hirschfeldt, Jockusch, Kuyper and Schupp, arXiv v1, pp. 4–5 and Proposition 2.3](https://arxiv.org/pdf/1505.01707v1#page=4) use majority on factorial intervals for uniform recovery in coarse computability. See the [journal record](https://doi.org/10.1017/jsl.2015.70). For this task those lengths would exceed the common exponential time allowance for calling the bit procedure. The dyadic subintervals in (15) have linear query length and polynomially many positions.

[Das, Ghosal and Som, arXiv v1, Definition 3.1](https://arxiv.org/pdf/1605.05555v1#page=5) recall lacunary statistical convergence of order $\alpha$ for real sequences. See the [published version](https://doi.org/10.1016/j.ajmsc.2014.06.002) and the [earlier article of Şengül and Et](https://www.sciencedirect.com/science/article/abs/pii/S0252960214600217). The definition uses a fixed deviation threshold and a power of the block length. The comparison here has a moving threshold after extraction and sums the actual normalized losses. I checked the definition in Das et al. and the earlier abstract, with no dependence on a summability theorem.

I checked the published project evidence, semantic program and paper matches, the local history and title searches for exceptional lengths, coarse computability, and order of statistical convergence. The offline snapshots included S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and July 2026 Crossref-to-arXiv links. I checked reference and citing records for the four comparisons under both preprint and publication identifiers, including samples from available OpenAlex updates. S2AG covers CS citations with citing year from 2020 onward. The Das et al. record had no resolved S2AG identifier there, and the queried CS and Crossref records supplied no outgoing lists for these comparisons. Coverage and version matching remain incomplete. No priority claim follows.

## Verification

[controls.py](controls.py) uses supplied field lengths, integer capacities, rational weights and error patterns. There is no machine search or solver implementation.

| Test | Observations |
|---|---|
| Shifts in (1)–(3) | 110,400 synthetic calls, 43,728 pairs with unequal lengths and 19 cases crossing a horizon seam. One spike reached up to 16 distinct source lengths. The exponent identity includes the actual query size on each side. |
| Data lengths | 31,132 terms at illustrative $`\epsilon=1/3`$ with 16,070 even and 15,062 odd exponents. The supplied error pattern reached 771 bands. Seven cases have the exact boundary $`L=8N`$. The fields test the arithmetic independently of table validity. |
| Clipping and delay | 14,976 interval projections and 385,426 band and horizon pairs. The delay test uses the exact rational majorant of (12) with bound $`16p^2-2p`$, comparing the two summation orders. |
| Single lengths | 2,031,616 disjoint assignments at $`\gamma=1/4`$ and $`\eta=3`$, 112,336 recovered slots in (15), 848 strict majority patterns and three easy square scales through 16,384. |

I also replayed [the gate checks](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/arithmetic.py) and [the sampling checks](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/controls.py). They include 280,584 source timing comparisons, 741 deliberate mismatches using the wrong second length, the 68-bit seed population grouped for two-letter predicates and 10,454 grid readouts. The illustrative sizes do not supply compiler constants.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked ten declarations with trust zero and warnings as errors.

* [Transfer.lean](Transfer.lean) proves `shiftedFailures` for the shared offset set, `pastBands` for a finite nonnegative kernel, `sparseUnion`, `badBands` and `seam`. All five `#print axioms` results use `propext`, `Classical.choice` and `Quot.sound`.
* [Copies.lean](Copies.lean) proves integer `clip`, `recover`, `copiesFit`, `majority` and `heavyLabels`. All use `propext` and `Quot.sound`. The first, third and fifth also use `Classical.choice`.

**Open checks.** The actual gate and sample realizations, bounds on all branches, population calculations, uniform costs and asymptotic summation are hand proofs. The graph image is assumed. A fresh test should try to concentrate failure at a seam with two unequal gate sizes and many threshold descriptions. It should also check that the same table is used across (15). The first missing implication for the decision obligation is a construction of either qualifying procedure. Even a shell gain can still conceal one changed word. No unrestricted lower bound follows.

Replay at the repository root.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Transfer Copies; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
python3 -B "$here/../l2-decide-rate/arithmetic.py"
python3 -B "$here/../l2-decide-bit/controls.py"
node --test graph/test_markdown_math.cjs
```
